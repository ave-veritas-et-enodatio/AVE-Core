"""Films between voxels and gaps in a box that repeats: random ones, ordered ones, and what a triangle mesh of them needs.

A film is where a smooth function is nought. A random film is a sum of many waves of one length with random directions and
phases; it has no pattern. Lengths are in box sides until `size` gives the voxel's own radius R.

A mesh holds corners s (as shares of the box's three sides, so a stretched box needs no new mesh), triangles t, and the box
matrix A (its rows are the box's sides).
"""
import json
import pathlib

import numpy as np
import scipy.sparse as sp
import scipy.sparse.linalg as sl
from skimage.measure import marching_cubes

try:
    from pypardiso import PyPardisoSolver               # not needed, but five times faster in `settle`
    from pypardiso.pardiso_wrapper import PyPardisoError
except ImportError:
    PyPardisoSolver = None

HERE = pathlib.Path(__file__).resolve().parent
PI = np.pi


# ------------------------------------------------------------------ films as sums of waves
class Film:
    """f(s) = sum of Re(a exp(2 pi i n.s)) - cut, s in shares of the box, n whole numbers."""

    def __init__(self, n, a, A, cut=0.0, voxels=None, name=""):
        self.n, self.a, self.A, self.cut = np.asarray(n, float), np.asarray(a, complex), np.asarray(A, float), cut
        self.q = 2 * PI * self.n @ np.linalg.inv(self.A).T          # wave vectors in open space
        self.voxels, self.name = voxels, name

    def moved(self, by):
        """the same film, its middle set at `by`: keeps the ordered films' flat places off the grid"""
        return Film(self.n, self.a * np.exp(-2j * PI * self.n @ np.asarray(by)), self.A, self.cut, self.voxels, self.name)

    def on_grid(self, m):
        F = np.zeros((m, m, m), complex)
        k = np.rint(self.n).astype(int) % m
        np.add.at(F, (k[:, 0], k[:, 1], k[:, 2]), self.a)
        return np.fft.ifftn(F).real * m ** 3 - self.cut

    def onto(self, s, rounds=4):
        for _ in range(rounds):
            v, g, _ = self.at(s)
            s = (s - (v / (g ** 2).sum(1))[:, None] * g @ np.linalg.inv(self.A)) % 1
        return s

    def at(self, s, slopes=True):
        """value, slope and second slopes in open space at the points s (shares of the box)"""
        v, g, h = np.empty(len(s)), np.empty((len(s), 3)), np.empty((len(s), 3, 3))
        qq = np.einsum("wi,wj->wij", self.q, self.q).reshape(-1, 9)
        for i in range(0, len(s), 20000):
            e = np.exp(2j * PI * s[i:i + 20000] @ self.n.T) * self.a
            v[i:i + 20000] = e.real.sum(1) - self.cut
            g[i:i + 20000] = -(e.imag @ self.q)
            h[i:i + 20000] = -(e.real @ qq).reshape(-1, 3, 3)
        return v, g, h


def random_film(side, seed, width=0.06):
    """Waves of one length, `side` of them to a box side (kept if within `width` of it), random phases and strengths."""
    r = np.arange(-int(side * 1.2) - 1, int(side * 1.2) + 2)
    n = np.stack(np.meshgrid(r, r, r, indexing="ij"), -1).reshape(-1, 3)
    l = np.linalg.norm(n, axis=1)
    n = n[abs(l / side - 1) < width]
    n = n[(n[:, 0] > 0) | ((n[:, 0] == 0) & ((n[:, 1] > 0) | ((n[:, 1] == 0) & (n[:, 2] > 0))))]
    g = np.random.default_rng(seed)
    a = (g.normal(size=len(n)) + 1j * g.normal(size=len(n))) / np.sqrt(len(n))
    return Film(n, a, np.eye(3), name="random %g %d" % (side, seed))


def mixed_film(side, seed, spread=0.3):
    """Waves of many lengths, strongest at `side` to a box side, their power falling off as a bell of the given relative spread:
    such a sheet forgets its direction within a voxel or two."""
    top = int(side * (1 + 3.2 * spread)) + 1
    r = np.arange(-top, top + 1)
    n = np.stack(np.meshgrid(r, r, r, indexing="ij"), -1).reshape(-1, 3)
    l = np.linalg.norm(n, axis=1)
    n, l = n[(l > 0) & (abs(l / side - 1) < 3.2 * spread)], l[(l > 0) & (abs(l / side - 1) < 3.2 * spread)]
    k = (n[:, 0] > 0) | ((n[:, 0] == 0) & ((n[:, 1] > 0) | ((n[:, 1] == 0) & (n[:, 2] > 0))))
    n, l = n[k], l[k]
    g = np.random.default_rng(70000 + seed)
    w = np.exp(-(l / side - 1) ** 2 / (4 * spread ** 2)) / l                         # like power for each length of wave
    a = (g.normal(size=len(n)) + 1j * g.normal(size=len(n))) * w / np.sqrt((w ** 2).sum())
    return Film(n, a, np.eye(3), name="mixed %g %d" % (side, seed))


def ordered_film(kind):
    """The usual formulas: 'four' ports (two voxels to the repeat), 'six' (one), 'three' (four)."""
    if kind == "four":
        A = PI * np.array([[0, 1, 1], [1, 0, 1], [1, 1, 0.]])
        f = lambda x: (np.sin(x[:, 0]) * np.sin(x[:, 1]) * np.sin(x[:, 2]) + np.sin(x[:, 0]) * np.cos(x[:, 1]) * np.cos(x[:, 2])
                       + np.cos(x[:, 0]) * np.sin(x[:, 1]) * np.cos(x[:, 2]) + np.cos(x[:, 0]) * np.cos(x[:, 1]) * np.sin(x[:, 2]))
        q, vox = np.array([(1, 1, 1), (1, 1, -1), (1, -1, 1), (-1, 1, 1)], float), 2
    if kind == "six":
        A = 2 * PI * np.eye(3)
        f = lambda x: np.cos(x).sum(1)
        q, vox = np.eye(3), 1
    if kind == "three":
        A = PI * np.array([[-1, 1, 1], [1, -1, 1], [1, 1, -1.]])
        f = lambda x: np.sin(x[:, 0]) * np.cos(x[:, 1]) + np.sin(x[:, 1]) * np.cos(x[:, 2]) + np.sin(x[:, 2]) * np.cos(x[:, 0])
        q, vox = np.array([(1, 1, 0), (1, -1, 0), (0, 1, 1), (0, 1, -1), (1, 0, 1), (-1, 0, 1)], float), 4
    x = np.random.default_rng(0).random((80, 3)) * 2 * PI
    M = np.concatenate([np.cos(x @ q.T), np.sin(x @ q.T)], 1)
    y = np.linalg.lstsq(M, f(x), rcond=None)[0]
    assert abs(M @ y - f(x)).max() < 1e-12
    return Film(np.rint(q @ A.T / (2 * PI)), y[:len(q)] - 1j * y[len(q):], A, voxels=vox, name=kind)


def repeat(F, times):
    """the same film with its box repeated `times` along each side (for films whose formula is a sum of waves)"""
    return Film(F.n * times, F.a, F.A * times, F.cut, None if F.voxels is None else F.voxels * times ** 3, F.name)


def cube_of_four(times=1):
    """the four-port film in the cube's own box: eight voxels to a repeat"""
    F = ordered_film("four")
    B = 2 * PI * np.eye(3)
    return Film(np.rint(F.q @ B.T / (2 * PI)) * times, F.a, B * times, voxels=8 * times ** 3, name="four, cube %d" % times)


# ------------------------------------------------------------------ meshes
def wrap(d):
    return d - np.rint(d)


def mesh_of(F):
    """Triangles of the film where the values F on an even grid of the box are nought. Corners of triangles that meet across
    the box's faces are one."""
    m = F.shape[0]
    P = np.pad(F, ((0, 1),) * 3, mode="wrap")
    v, t, _, _ = marching_cubes(P, 0.0, allow_degenerate=False)
    key = np.floor((v / m + 3.7e-7) % 1 * 1e6).astype(np.int64)
    key = (key[:, 0] * 1000003 + key[:, 1]) * 1000003 + key[:, 2]
    _, first, idx = np.unique(key, return_index=True, return_inverse=True)
    s, t = (v[first] / m) % 1, idx.ravel()[t]
    t = t[(t[:, 0] != t[:, 1]) & (t[:, 1] != t[:, 2]) & (t[:, 2] != t[:, 0])]
    return s, t


def edges(s, t, A):
    """The three sides of each triangle, each opposite its corner: e0 = p2 - p1, e1 = p0 - p2, e2 = p1 - p0."""
    a, b = wrap(s[t[:, 1]] - s[t[:, 0]]), wrap(s[t[:, 2]] - s[t[:, 0]])
    return np.stack([(b - a) @ A, -b @ A, a @ A], 1)


def faces(s, t, A):
    e = edges(s, t, A)
    n = np.cross(e[:, 2], -e[:, 1])
    l = np.linalg.norm(n, axis=1)
    return e, n / l[:, None], l / 2


def handles(s, t):
    """corners - edges + faces, and the number of separate pieces"""
    E = np.unique(np.sort(np.concatenate([t[:, [0, 1]], t[:, [1, 2]], t[:, [2, 0]]]), axis=1), axis=0)
    g = sp.coo_matrix((np.ones(len(E)), (E[:, 0], E[:, 1])), shape=(len(s),) * 2)
    return len(s) - len(E) + len(t), sp.csgraph.connected_components(g, directed=False)[0]


def corner_normals(s, t, A, fc=None):
    e, u, ar = fc or faces(s, t, A)
    N = np.zeros((len(s), 3))
    for c in range(3):
        np.add.at(N, t[:, c], u * ar[:, None])
    return N / np.linalg.norm(N, axis=1)[:, None]


def corner_areas(s, t, A, fc=None):
    e, u, ar = fc or faces(s, t, A)
    return np.bincount(t.ravel(), np.repeat(ar / 3, 3), minlength=len(s))


def pull(s, t, A, fc=None):
    """The film's pull divided by its tension, for each unit of space: the mean of (1 - n n) over the film, times film over space."""
    e, u, ar = fc or faces(s, t, A)
    return (np.eye(3) * ar.sum() - np.einsum("t,ti,tj->ij", ar, u, u)) / abs(np.linalg.det(A))


def area_slopes(s, t, A, V, fc=None):
    """How the film's area changes when each corner moves along its direction V: first and second order (exact for the mesh)."""
    e, u, ar = fc or faces(s, t, A)
    m = len(s)
    n2 = 2 * ar                                                     # length of the cross product
    g3 = .5 * np.cross(u[:, None], e)                               # d(area)/d(corner c)
    g = np.bincount(t.ravel(), (g3 * V[t]).sum(2).ravel(), minlength=m)
    vt = V[t]
    ev = np.cross(e, vt)                                            # change of the cross product for a move of corner c along V
    ev = (ev - np.einsum("tci,ti->tc", ev, u)[:, :, None] * u[:, None]) / n2[:, None, None]      # change of the face's direction
    H = .5 * np.einsum("tai,tbai->tab", vt, np.cross(ev[:, :, None], e[:, None]))                # [move b][force on a]
    # change of the opposite side of corner a when corner b moves: e0 = p2 - p1, e1 = p0 - p2, e2 = p1 - p0
    uv = np.cross(u[:, None], vt)
    for a in range(3):
        for b in range(3):
            if a != b:
                sg = 1 if (a - b) % 3 == 1 else -1
                H[:, a, b] += .5 * sg * (vt[:, a] * uv[:, b]).sum(1)
    I, J = np.repeat(t, 3, axis=1).ravel(), np.tile(t, (1, 3)).ravel()
    return g, sp.csr_matrix((H.ravel(), (I, J)), shape=(m, m))


def factor(K):
    return sl.splu(K.tocsc(), permc_spec="MMD_AT_PLUS_A", diag_pivot_thresh=0.0, options=dict(SymmetricMode=True))


def solve_firm(K, b):
    """K x = b for a symmetric K whose levels are all above nought."""
    if PyPardisoSolver is None:
        return factor(K).solve(b)
    U = sp.triu((K + K.T) / 2, format="csr")
    U.sort_indices()
    P = PyPardisoSolver(mtype=2)
    try:
        P.factorize(U)
        return P.solve(U, b)
    except PyPardisoError:                                                               # a level at nought to rounding
        return factor(K).solve(b)
    finally:
        P.free_memory(everything=True)


def even_out(s, t, A, rounds=3):
    """Slides corners along the film toward the middle of their neighbors, so that triangles stay well shaped."""
    for _ in range(rounds):
        fc = faces(s, t, A)
        e, u, ar = fc
        N = corner_normals(s, t, A, fc)
        d, w = np.zeros((len(s), 3)), np.zeros(len(s))
        for c in range(3):                                          # middle of the face seen from its corner
            mid = (e[:, (c + 2) % 3] - e[:, (c + 1) % 3]) / 3
            np.add.at(d, t[:, c], mid * ar[:, None])
            np.add.at(w, t[:, c], ar)
        d /= w[:, None]
        d -= (d * N).sum(1)[:, None] * N
        s = (s + .7 * d @ np.linalg.inv(A)) % 1
    return s


def to_rest(s, t, A, rounds=9, tol=1e-9, damp=1e-7, slide=2):
    """Newton's way to a film whose area does not change to first order (mean bend nought at every corner of the mesh). The three
    bodily moves are left out. Returns the corners and the root mean square of the bend that is left, times (space)^(1/3)."""
    V = abs(np.linalg.det(A))
    left = []
    for r in range(rounds):
        if slide and r < rounds - 4 and (not left or left[-1] > 1e-6):
            s = even_out(s, t, A, slide)
        fc = faces(s, t, A)
        N, M = corner_normals(s, t, A, fc), corner_areas(s, t, A, fc)
        g, H = area_slopes(s, t, A, N, fc)
        left.append(float(np.sqrt((g ** 2 / M).sum() / M.sum()) / 2 * V ** (1 / 3)))
        if left[-1] < tol:
            break
        C = N * M[:, None]
        K = (H + damp * sp.diags(M)).tocsc()
        lu = factor(K)                                              # quick, without choosing pivots; its answer is checked
        a, B = lu.solve(-g), lu.solve(C)
        for _ in range(2):
            a, B = a - lu.solve(K @ a + g), B - lu.solve(K @ B - C)
        if abs(K @ a + g).max() > 1e-6 * abs(g).max() + 1e-14:
            lu = sl.splu(K, permc_spec="MMD_AT_PLUS_A", diag_pivot_thresh=1e-2)
            a, B = lu.solve(-g), lu.solve(C)
        w = a - B @ np.linalg.solve(C.T @ B, C.T @ a)
        s = (s + w[:, None] * N @ np.linalg.inv(A)) % 1
    return s, left


def bends(s, t, A):
    """Mean bend times R at each corner is set by the caller; here: the raw bend (1/length), corner areas, handles."""
    fc = faces(s, t, A)
    N, M = corner_normals(s, t, A, fc), corner_areas(s, t, A, fc)
    g, _ = area_slopes(s, t, A, N, fc)
    return g / M / 2, M


def turn_edges(s, t, A, rounds=4):
    """Where two triangles would be better shaped with the other diagonal, take the other one (corners stay, nothing is cut)."""
    m = len(s)
    t = t.copy()
    for r in range(rounds):
        a = np.concatenate([t[:, 0], t[:, 1], t[:, 2]])
        b = np.concatenate([t[:, 1], t[:, 2], t[:, 0]])
        c = np.concatenate([t[:, 2], t[:, 0], t[:, 1]])
        f = np.tile(np.arange(len(t)), 3)
        key = np.minimum(a, b).astype(np.int64) * m + np.maximum(a, b)
        o = np.argsort(key, kind="stable")
        i, j = o[::2], o[1::2]
        assert (key[i] == key[j]).all()
        p, q, u, v = a[i], b[i], c[i], c[j]                          # shared side p to q, u on its left, v on its right
        d = lambda x, y: wrap(s[y] - s[x]) @ A
        up_, uq, vp, vq = d(u, p), d(u, q), d(v, p), d(v, q)
        cu, cv = np.cross(up_, uq), np.cross(vq, vp)
        lu, lv = np.linalg.norm(cu, axis=1), np.linalg.norm(cv, axis=1)
        cot = (up_ * uq).sum(1) / lu + (vp * vq).sum(1) / lv
        uv = d(u, v)
        n1, n2 = np.cross(uv, uq), np.cross(up_, uv)                 # the two new faces
        fit = ((n1 * cu).sum(1) > 0) & ((n1 * cv).sum(1) > 0) & ((n2 * cu).sum(1) > 0) & ((n2 * cv).sum(1) > 0)
        have = key[i]
        nk = np.minimum(u, v).astype(np.int64) * m + np.maximum(u, v)
        bad = (cot < -1e-3) & fit & (u != v) & ~np.isin(nk, have)
        if not bad.any():
            break
        k = np.nonzero(bad)[0]
        rank = -cot[k]
        best = np.zeros(len(t))
        np.maximum.at(best, f[i[k]], rank)
        np.maximum.at(best, f[j[k]], rank)
        k = k[(best[f[i[k]]] == rank) & (best[f[j[k]]] == rank)]
        _, one = np.unique(nk[k], return_index=True)
        k = k[one]
        t[f[i[k]]] = np.stack([p[k], v[k], u[k]], 1)
        t[f[j[k]]] = np.stack([v[k], q[k], u[k]], 1)
    return t


def tightness(s, t, A, fc, M, g):
    """The sum of the squares of the two bends at each corner (1/length^2), from the turning left at the corner and the mean bend,
    evened out over the neighbors."""
    e = fc[0]
    l = np.linalg.norm(e, axis=2)
    turn = np.full(len(s), 2 * np.pi)
    for c in range(3):
        p, q = (c + 1) % 3, (c + 2) % 3
        turn -= np.bincount(t[:, c], np.arccos(np.clip(-(e[:, p] * e[:, q]).sum(1) / (l[:, p] * l[:, q]), -1, 1)), minlength=len(s))
    k2 = np.maximum((g / M) ** 2 - 2 * turn / M, 0)
    for _ in range(2):
        face = (k2 * M)[t].sum(1) / M[t].sum(1)
        k2 = np.maximum(k2 * 0, np.bincount(t.ravel(), np.repeat(face * fc[2], 3), minlength=len(s)) / np.bincount(t.ravel(), np.repeat(fc[2], 3), minlength=len(s)))
    return k2


def settle(s, t, A, R, rounds=60, goal=0.02, hold=.03, talk=False, keep_shape=True):
    """Lets a film that resists bending come to rest in a box of fixed shape: steps that lower the bend squared over the film,
    by least squares with a hold that eases as the steps succeed and is firmer where the film is tightly bent. Corners move only
    across the film, so nothing is cut or joined; between steps the triangles are kept well shaped, which by itself leaves a bend
    of about 0.03 over R, so the last stretch is done without (keep_shape false). Stops when the root mean square bend times R is
    under `goal`."""
    Ai = np.linalg.inv(A)

    def look(s, t):
        fc = faces(s, t, A)
        N, M = corner_normals(s, t, A, fc), corner_areas(s, t, A, fc)
        g, H = area_slopes(s, t, A, N, fc)
        return N, M, g, H, (g ** 2 / M).sum() / 4, fc

    def tidy(s, t):
        t = turn_edges(s, t, A)
        s = even_out(s, t, A, 2)
        t = turn_edges(s, t, A, 2)
        return s, t

    if keep_shape:
        s, t = tidy(s, t)
    mu, tried = hold, 0
    N, M, g, H, W, fc = look(s, t)
    story = [float(np.sqrt(W / M.sum()) * R)]
    while len(story) < rounds and story[-1] > goal and tried < 9:
        if tried == 0:
            k2 = tightness(s, t, A, fc, M, g)
            firm = M * (k2 ** 2 + 1 / R ** 4)
            HH = H @ sp.diags(1 / M) @ H
            push = H @ (g / M)
        w = -solve_firm((HH + mu * sp.diags(firm)).tocsc(), push)
        w *= np.minimum(1, .4 / np.maximum(abs(w) * np.sqrt(k2 + 1 / R ** 2), 1e-12))
        s2 = (s + w[:, None] * N @ Ai) % 1
        W2 = look(s2, t)[4]
        won = np.isfinite(W2) and W2 < W
        if won:
            s, t = tidy(s2, t) if keep_shape else (s2, t)
            N, M, g, H, W, fc = look(s, t)
            mu = max(mu / (4 if tried == 0 else 1.5), 1e-9)
            tried = 0
            story.append(float(np.sqrt(W / M.sum()) * R))
        else:
            mu *= 5
            tried += 1
        if talk:
            print("   %s bend left %.4f hold %.1e longest step %.2f R" % ("+" if won else "-", story[-1], mu, abs(w).max() / R), flush=True)
    return s, t, story


def runs_through_itself(s, t, m=71):
    """Straight lines through the box, m x m along each side, must meet the sheet from its two faces in turn. Returns how many of the
    lines do not, and how many meet it at all. Nought means that the sheet nowhere passes through itself (as finely as m can see)."""
    wrong = met = 0
    for d in range(3):
        o = [(d + 1) % 3, (d + 2) % 3, d]
        a = s[t[:, 0]][:, o]
        b, c = a + wrap(s[t[:, 1]] - s[t[:, 0]])[:, o], a + wrap(s[t[:, 2]] - s[t[:, 0]])[:, o]
        off = np.array([.377, .613])
        lo = np.ceil((np.minimum(np.minimum(a, b), c)[:, :2]) * m - off).astype(int)
        hi = np.floor((np.maximum(np.maximum(a, b), c)[:, :2]) * m - off).astype(int)
        L, Z, G = [], [], []
        span = (hi - lo).max(0) + 1
        det = (b[:, 0] - a[:, 0]) * (c[:, 1] - a[:, 1]) - (b[:, 1] - a[:, 1]) * (c[:, 0] - a[:, 0])
        for i in range(span[0]):
            for j in range(span[1]):
                q = lo + [i, j]
                k = np.nonzero((q <= hi).all(1) & (det != 0))[0]
                p = (q[k] + off) / m
                u = ((p[:, 0] - a[k, 0]) * (c[k, 1] - a[k, 1]) - (p[:, 1] - a[k, 1]) * (c[k, 0] - a[k, 0])) / det[k]
                v = ((b[k, 0] - a[k, 0]) * (p[:, 1] - a[k, 1]) - (b[k, 1] - a[k, 1]) * (p[:, 0] - a[k, 0])) / det[k]
                g = (u > 0) & (v > 0) & (u + v < 1)
                k, u, v = k[g], u[g], v[g]
                w = q[k] % m
                L.append(w[:, 0] * m + w[:, 1])
                Z.append((a[k, 2] + u * (b[k, 2] - a[k, 2]) + v * (c[k, 2] - a[k, 2])) % 1)
                G.append(np.sign(det[k]))
        L, Z, G = np.concatenate(L), np.concatenate(Z), np.concatenate(G)
        o = np.lexsort((Z, L))
        L, G = L[o], G[o]
        same = (L[1:] == L[:-1]) & (G[1:] == G[:-1])
        ends = np.nonzero(np.r_[True, L[1:] != L[:-1]])[0]
        last = np.r_[ends[1:] - 1, len(L) - 1]
        bad = set(L[1:][same]) | set(L[ends][(G[ends] == G[last])])
        wrong += len(bad)
        met += len(ends)
    return wrong, met


# ------------------------------------------------------------------ light's store
AXES = [(d, sg, e) for d in range(3) for sg in (1, -1) for e in range(3) if e != d]      # the twelve longest waves of a cube


def stores(s, t, A, fc=None):
    """Light's store on the film, in units of the sheet's own store for each unit of space.
    Returns the 3 x 3 store for a steady even field, settled; the same before settling (which is the pull); the 12 x 12 store
    between the twelve longest waves of a cubic box, settled; and the same before settling."""
    e, u, ar = fc or faces(s, t, A)
    m, V = len(s), abs(np.linalg.det(A))
    grad = np.cross(u[:, None], e) / (2 * ar)[:, None, None]          # slope of each corner's hat along the face
    # hats rise toward their corner
    K = np.einsum("tai,tbi,t->tab", grad, grad, ar)
    I, J = np.repeat(t, 3, axis=1).ravel(), np.tile(t, (1, 3)).ravel()
    L = sp.csr_matrix((K.ravel(), (I, J)), shape=(m, m))
    lu = factor(L + 1e-10 * L.diagonal().mean() * sp.eye(m))
    P = np.eye(3) - u[:, :, None] * u[:, None, :]
    # steady fields
    F = np.zeros((m, 3))
    np.add.at(F, t.ravel(), (grad * ar[:, None, None]).reshape(-1, 3))
    raw = np.einsum("t,tij->ij", ar, P) / V
    M3 = raw - F.T @ lu.solve(F) / V
    # the twelve longest waves, taken at the middle of each face
    mid = s[t[:, 0]] + (wrap(s[t[:, 1]] - s[t[:, 0]]) + wrap(s[t[:, 2]] - s[t[:, 0]])) / 3
    ph = {(d, sg): np.exp(2j * PI * sg * mid[:, d]) for d in range(3) for sg in (1, -1)}
    W = np.stack([ph[d, sg][:, None] * P[:, :, c] for d, sg, c in AXES], 2)                     # face, open-space direction, wave
    B = np.zeros((m, 12), complex)
    np.add.at(B, t.ravel(), (np.einsum("tai,tiw->taw", grad, W) * ar[:, None, None]).reshape(-1, 12))
    raw12 = np.einsum("t,tiv,tiw->vw", ar, W.conj(), W) / V
    X = lu.solve(B.real.copy()) + 1j * lu.solve(B.imag.copy())
    M12 = raw12 - B.conj().T @ X / V
    return M3, raw, M12, raw12


def cloudiness(M12, voxels):
    """g for one box: a quarter of the voxels times the mean square stray of the twelve rates squared from their mean. Light then
    loses k^4 v g / (6 pi) of its strength for each unit of path, v being a voxel's space."""
    r = 1 / np.linalg.eigvalsh(M12)
    own = r / r.mean() - 1
    return voxels * (own ** 2).mean() / 4, r


# ------------------------------------------------------------------ the electron's wave
SIGMA = np.array([[[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]]], complex)


def on_film(film, s, t):
    """Points at the middle of each face, put onto the film, with the film's own direction and mean bend there."""
    A, Ai = film.A, np.linalg.inv(film.A)
    ar = faces(s, t, A)[2]
    mid = s[t[:, 0]] + (wrap(s[t[:, 1]] - s[t[:, 0]]) + wrap(s[t[:, 2]] - s[t[:, 0]])) / 3
    mid = film.onto(mid, 3)
    _, g, h = film.at(mid)
    l = np.linalg.norm(g, axis=1)
    n = g / l[:, None]
    bend = (np.trace(h, axis1=1, axis2=2) - np.einsum("pi,pij,pj->p", n, h, n)) / l / 2      # with n toward larger values
    return mid @ A, n, ar, bend


def on_mesh(s, t, A, bend=0.0):
    """The same from the mesh alone: flat faces, and a mean bend that is given."""
    e, u, ar = faces(s, t, A)
    mid = s[t[:, 0]] + (wrap(s[t[:, 1]] - s[t[:, 0]]) + wrap(s[t[:, 2]] - s[t[:, 0]])) / 3
    return mid @ A, u, ar, np.broadcast_to(bend, len(t)).copy()


def electron(X, N, w, bend, A, R, cap=4.0, k=(0, 0, 0), many=40):
    """The electron's wave on a film: a two-way spin, tied to the way it runs along the film, rate = bend - i spin.(N x slope).
    Waves of open space are laid on the film, all those shorter in number than cap / R. The rate leads only from spin along the
    film's direction to spin against it, so its strengths are the levels, each standing for one above nought and one below.
    Returns the `many` lowest, in units of the film's own speed over R, and how many waves were used."""
    B = 2 * PI * np.linalg.inv(A).T
    top = int(np.ceil(cap / R / np.linalg.norm(B, axis=1).min() * 1.8)) + 1
    r = np.arange(-top, top + 1)
    G = np.stack(np.meshgrid(r, r, r, indexing="ij"), -1).reshape(-1, 3) @ B
    G = G[np.linalg.norm(G, axis=1) * R < cap]
    k = np.asarray(k, float)
    n = 2 * len(G)
    O, C = np.zeros((n, n), complex), np.zeros((n, n), complex)
    for i in range(0, len(X), 8000):
        x, nn, ww, hh = X[i:i + 8000], N[i:i + 8000], w[i:i + 8000], bend[i:i + 8000]
        F = np.exp(1j * x @ G.T) * np.sqrt(ww)[:, None]
        th, ph = np.arccos(np.clip(nn[:, 2], -1, 1)) / 2, np.arctan2(nn[:, 1], nn[:, 0])
        up_ = np.stack([np.cos(th), np.sin(th) * np.exp(1j * ph)], 1)
        dn = np.stack([-np.sin(th) * np.exp(-1j * ph), np.cos(th) + 0j], 1)
        b = (F[:, :, None] * up_.conj()[:, None]).reshape(len(x), -1)
        # dn* [bend + spin.(N x (G + k))]: N x q for each wave through the three open directions
        D = np.zeros_like(b)
        for c in range(3):
            unit = np.zeros(3)
            unit[c] = 1
            v = np.cross(nn, unit)
            row = np.einsum("pa,jab,pj->pb", dn.conj(), SIGMA, v)
            D += ((F * (G[:, c] + k[c]))[:, :, None] * row[:, None]).reshape(len(x), -1)
        D += ((F * hh[:, None])[:, :, None] * dn.conj()[:, None]).reshape(len(x), -1)
        O += b.conj().T @ b
        C += D.conj().T @ D
    import scipy.linalg as la
    e, U = la.eigh(O)
    keep = e > 1e-9 * e[-1]
    T = U[:, keep] / np.sqrt(e[keep])
    lev = la.eigvalsh(T.conj().T @ C @ T, subset_by_index=[0, min(many, keep.sum()) - 1])
    return np.sqrt(np.clip(lev, 0, None)) * R, len(G)


def electron_direct(X, N, w, bend, A, R, cap=5.0, many=24, below=.33):
    """The same levels from the rate itself and not from its square: how strongly it leads from spin along the film's direction to
    spin against it, both laid out in waves of open space. For a film with much bend this closes in far faster on the low levels.

    Laid out in a limited set of waves the rate also has some false levels, in pairs. What the rate makes of such a wave falls
    outside the set, so it misses by a lot. Below `below` over R there is nothing but the lowest pair and false levels. The pair is
    cleared of them on both sides: the two waves that miss least on the way there, the two that miss least on the way back, and the
    rate between them. The two levels of a pair must be alike; how nearly they are is a check.
    Returns all levels as laid out, by how much each misses, the count of waves, and the cleared pair with its misses."""
    import scipy.linalg as la
    B0 = 2 * PI * np.linalg.inv(A).T
    top = int(np.ceil(cap / R / np.linalg.norm(B0, axis=1).min() * 1.8)) + 1
    r = np.arange(-top, top + 1)
    G = np.stack(np.meshgrid(r, r, r, indexing="ij"), -1).reshape(-1, 3) @ B0
    G = G[np.linalg.norm(G, axis=1) * R < cap]
    n = 2 * len(G)
    Ou, Od, B, C, E = (np.zeros((n, n), complex) for _ in range(5))
    for i in range(0, len(X), 8000):
        x, nn, ww, hh = X[i:i + 8000], N[i:i + 8000], w[i:i + 8000], bend[i:i + 8000]
        F = np.exp(1j * x @ G.T) * np.sqrt(ww)[:, None]
        th, ph = np.arccos(np.clip(nn[:, 2], -1, 1)) / 2, np.arctan2(nn[:, 1], nn[:, 0])
        u = np.stack([np.cos(th), np.sin(th) * np.exp(1j * ph)], 1)
        d = np.stack([-np.sin(th) * np.exp(-1j * ph), np.cos(th) + 0j], 1)
        bu, bd = ((F[:, :, None] * a.conj()[:, None]).reshape(len(x), -1) for a in (u, d))

        def rate(a, b):
            out = b * hh[:, None]
            for c in range(3):
                row = np.einsum("pa,jab,pj->pb", a.conj(), SIGMA, np.cross(nn, np.eye(3)[c]))
                out += ((F * G[:, c])[:, :, None] * row[:, None]).reshape(len(x), -1)
            return out

        there, back = rate(d, bd), rate(u, bu)
        Ou += bu.conj().T @ bu
        Od += bd.conj().T @ bd
        B += bd.conj().T @ there
        C += there.conj().T @ there
        E += back.conj().T @ back

    def even(O):
        e, U = la.eigh(O)
        k = e > 1e-7 * e[-1]
        return U[:, k] / np.sqrt(e[k])

    Tu, Td = even(Ou), even(Od)
    left, lev, right = la.svd(Td.conj().T @ B @ Tu)
    left, lev, right = left[:, ::-1], lev[::-1], right[::-1].conj().T
    Z = Tu @ right[:, :many]
    miss = np.sqrt(np.clip(np.einsum("ij,ij->j", Z.conj(), C @ Z).real - lev[:many] ** 2, 0, None))
    k = int((lev * R < below).sum())

    def least(T, L, full):
        z = T @ L[:, :k]
        m, W = la.eigh(z.conj().T @ full @ z - np.diag(lev[:k] ** 2))
        return np.sqrt(np.clip(m, 0, None)), W[:, :2]

    mu, Wu = least(Tu, right, C)
    md, Wd = least(Td, left, E)
    pair = la.svdvals(Wd.conj().T @ np.diag(lev[:k]) @ Wu)
    return lev[:many] * R, miss * R, len(G), dict(levels=np.sort(pair) * R, misses=[mu * R, md * R])


def save(name, data):
    (HERE / name).write_text(json.dumps(data, indent=1, default=lambda z: z.tolist() if hasattr(z, "tolist") else float(z)))


def rest_rows(kind):
    """What up_rest.py measured on each sheet, sheets in order. Where a sheet had a second go, the one of the two with less bend
    left; the first go's bend is kept under first_go."""
    rows = {}
    for what in ("rest", "again"):
        for p in sorted(HERE.glob("%s_%s_*.json" % (what, kind))):
            for r in json.loads(p.read_text()):
                old = rows.get(r["seed"])
                if old and r["bend"] > old["bend"]:
                    old["first_go"] = r["first_go"]
                else:
                    rows[r["seed"]] = r
    return [rows[k] for k in sorted(rows)]
