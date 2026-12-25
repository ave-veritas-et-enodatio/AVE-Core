"""Shared parts for the step 'each voxel one material at one potential, as a cell of foam' (Q1917 to Q1928).

A foam is a list of flat walls between voxels, in a box that repeats. A voxel's inside is even, so light lives in the
walls: the voltage across a wall is a smooth function of place on it, and at a seam the voltages of the walls that
meet there add to nought. Fixed foams, one wave number at a time. Nothing is stepped in time.

Units: lengths as given by the foam (each has its space per voxel in .d3), the wall's own speed and own ohms are 1.
"""
import itertools
import json
import os
os.environ.setdefault('OPENBLAS_NUM_THREADS', '1')                 # four jobs side by side, one core each
import numpy as np                                                 # noqa: E402
import scipy.linalg as sla
import scipy.sparse as sp
import scipy.sparse.linalg as spla
from scipy.spatial import Voronoi

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, 'out')
os.makedirs(OUT, exist_ok=True)

HBAR, H, Q, C = 1.054571817e-34, 6.62607015e-34, 1.602176634e-19, 299792458.0
ALPHA, EPS0 = 7.2973525643e-3, 8.8541878188e-12
D = 3.5e-29                                                       # m, the most that four ports allow; a scale only
LP = 1.616255e-35                                                 # m, Planck's length


def save(name, data):
    with open(os.path.join(OUT, name + '.json'), 'w') as f:
        json.dump(data, f, indent=1, default=lambda x: x.tolist() if hasattr(x, 'tolist') else float(x))


def load(name):
    with open(os.path.join(OUT, name + '.json')) as f:
        return json.load(f)


# ------------------------------------------------------------------------------------------------ the foams

class Wall:
    """One wall: the two voxels (number, box shift), its corners in order, and its direction from the first to the second."""

    def __init__(self, a, b, poly, xa, xb):
        self.a, self.b, self.poly = a, b, np.asarray(poly, float)
        self.r = xb - xa                                          # from middle to middle
        self.h = np.linalg.norm(self.r)
        self.n = self.r / self.h
        c = self.poly.mean(0)
        cr = 0.5 * np.cross(self.poly - c, np.roll(self.poly, -1, 0) - c).sum(0)
        if cr @ self.n < 0:                                       # corners run right-handed about the direction
            self.poly = self.poly[::-1]
            cr = -cr
        self.area = np.linalg.norm(cr)


class Foam:
    def __init__(self, pts, cell, name, walls=None, reach=None, meet=True):
        self.name, self.cell = name, np.asarray(cell, float)
        self.pts = np.asarray(pts, float)
        self.N = len(self.pts)
        self.V = abs(np.linalg.det(self.cell))
        self.d3 = self.V / self.N
        self.d = self.d3 ** (1 / 3)
        reach = reach or (3 if self.N == 1 else 2 if self.N < 12 else 1)
        self.shifts = np.array(list(itertools.product(range(-reach, reach + 1), repeat=3)))
        self.all = (self.pts[None] + (self.shifts @ self.cell)[:, None]).reshape(-1, 3)
        self.tag = [(i, tuple(int(x) for x in s)) for s in self.shifts for i in range(self.N)]
        self.walls = self._voronoi() if walls is None else walls(self)
        if meet:
            self._neighbours()

    def _voronoi(self):
        vor = Voronoi(self.all)
        out = []
        for (p, q), rv in zip(vor.ridge_points, vor.ridge_vertices):
            (i, Ti), (j, Tj) = self.tag[p], self.tag[q]
            if -1 in rv or ((0, 0, 0) not in (Ti, Tj)):
                continue
            if Ti != (0, 0, 0) or (Tj == (0, 0, 0) and j < i):
                (i, Ti), (j, Tj), p, q = (j, Tj), (i, Ti), q, p
            if Tj != (0, 0, 0) and i == j and Tj < (0, 0, 0):     # each wall once: a voxel and its own image
                continue
            if Tj != (0, 0, 0) and i > j:                         # the same wall comes again from the other voxel
                continue
            poly = vor.vertices[rv]
            r = self.all[q] - self.all[p]
            e1 = np.linalg.svd(r[None])[2][1]
            e2 = np.cross(r / np.linalg.norm(r), e1)
            c = poly.mean(0)
            poly = poly[np.argsort(np.arctan2((poly - c) @ e2, (poly - c) @ e1))]
            out.append(Wall((i, Ti), (j, Tj), poly, self.all[p], self.all[q]))
        return out

    def _neighbours(self):
        """Which voxels meet at each corner and along each seam, from distances to the middles."""
        for w in self.walls:
            sets = []
            for x in w.poly:
                r = np.linalg.norm(self.all - x, axis=1)
                sets.append(frozenset(self.tag[m] for m in np.nonzero(r < r.min() + 1e-8 * self.d)[0]))
            w.corners = sets
            w.seams = [sets[m] & sets[(m + 1) % len(sets)] for m in range(len(sets))]
            assert all(w.a in s and w.b in s and len(s) >= 3 for s in w.seams), (self.name, [len(s) for s in w.seams])

    # sums over walls
    def share(self, kind):
        """Thickness of each wall for unit scale: 'share' of the distance, or 'equal' (as a share of d)."""
        h = np.array([w.h for w in self.walls])
        return h if kind == 'share' else np.full(len(h), self.d)

    def check(self):
        A = np.array([w.area for w in self.walls])
        h = np.array([w.h for w in self.walls])
        nn = np.array([np.outer(w.n, w.n) for w in self.walls])
        return dict(walls_per_voxel=2 * len(A) / self.N, space=float((A * h).sum() / 3 / self.V),
                    arrows=float(np.abs(np.einsum('i,ijk->jk', A * h, nn) / self.V - np.eye(3)).max()),
                    skin=float(A.sum() / self.V * self.d))


def cubes():
    def walls(f):
        out = []
        for ax in range(3):
            e = np.eye(3)
            u, v = e[(ax + 1) % 3], e[(ax + 2) % 3]
            c = 0.5 * e[ax]
            out.append(Wall((0, (0, 0, 0)), (0, tuple(int(x) for x in e[ax])),
                            [c + .5 * (s * u + t * v) for s, t in ((-1, -1), (1, -1), (1, 1), (-1, 1))], 0 * c, e[ax]))
        return out
    return Foam([[0, 0, 0]], np.eye(3), 'cubes', walls)


def kelvin():
    return Foam([[0, 0, 0]], np.array([[-1, 1, 1], [1, -1, 1], [1, 1, -1]]) / 2 * 2 ** (1 / 3), 'Kelvin')


def rhombic():
    return Foam([[0, 0, 0]], np.array([[0, 1, 1], [1, 0, 1], [1, 1, 0]]) / 2 * 4 ** (1 / 3), 'rhombic dodecahedra')


def weaire_phelan():
    p = [(0, 0, 0), (.5, .5, .5), (.25, .5, 0), (.75, .5, 0), (0, .25, .5), (0, .75, .5), (.5, 0, .25), (.5, 0, .75)]
    return Foam(np.array(p) * 2, 2 * np.eye(3), 'Weaire and Phelan')


def disordered(seed, N=40, even=0):
    """N points thrown at random in a box; 'even' times each point goes to the middle of its own voxel."""
    rng = np.random.default_rng(seed)
    L = N ** (1 / 3)
    p = rng.random((N, 3)) * L
    for _ in range(even):
        f = Foam(p, L * np.eye(3), 'x', reach=1 if N > 30 else 2, meet=False)
        m, vol = np.zeros((N, 3)), np.zeros(N)
        for w in f.walls:
            for (i, T), s in ((w.a, 1), (w.b, -1)):
                x0 = p[i] + np.array(T) @ f.cell
                c, tri = w.poly.mean(0), w.poly
                for a, b in zip(tri, np.roll(tri, -1, 0)):
                    v = abs(np.dot(c - x0, np.cross(a - x0, b - x0))) / 6
                    m[i] += v * ((x0 + a + b + c) / 4 - x0)
                    vol[i] += v
        p = (p + m / vol[:, None]) % L
    return Foam(p, L * np.eye(3), f'without order {seed}{" evened" if even else ""}', reach=1 if N > 30 else 2)


# ------------------------------------------------------------------------------- smooth functions on the walls

MREF = np.array([[6, -1, -1, 0, -4, 0], [-1, 6, -1, 0, 0, -4], [-1, -1, 6, -4, 0, 0],
                 [0, 0, -4, 32, 16, 16], [-4, 0, 0, 16, 32, 16], [0, -4, 0, 16, 16, 32]]) / 180.0
MID = np.array([[.5, .5, 0], [0, .5, .5], [.5, 0, .5]])
CUBIC = [(np.array([1, 1, 1]) / 3, -27 / 48)] + [(np.array(p), 25 / 48) for p in ((.6, .2, .2), (.2, .6, .2), (.2, .2, .6))]


def triangle(P):
    """Six-point triangle: stiffness, store, the integral of each function's slope (three directions in space), and the
    integral of each function times each slope, which the flow of power needs."""
    e1, e2 = P[1] - P[0], P[2] - P[0]
    n = np.cross(e1, e2)
    A = np.linalg.norm(n) / 2
    n = n / (2 * A)
    g = np.array([np.cross(n, P[2] - P[1]), np.cross(n, P[0] - P[2]), np.cross(n, P[1] - P[0])]) / (2 * A)
    K, S, T = np.zeros((6, 6)), np.zeros((6, 3)), np.zeros((3, 6, 6))

    def slopes(l):
        return np.array([(4 * l[i] - 1) * g[i] for i in range(3)]
                        + [4 * (l[i] * g[j] + l[j] * g[i]) for i, j in ((0, 1), (1, 2), (2, 0))])
    for l in MID:
        G = slopes(l)
        K += A / 3 * G @ G.T
        S += A / 3 * G
    for l, wt in CUBIC:
        N = np.r_[l * (2 * l - 1), 4 * l[0] * l[1], 4 * l[1] * l[2], 4 * l[2] * l[0]]
        T += wt * A * np.einsum('i,ja->aij', N, slopes(l))
    return K, A * MREF, S, T


class Sheets:
    """The walls cut into triangles. Nodes are named by where they sit (middle, wall, seam, corner), never by rounding."""

    def __init__(self, foam, s=1):
        self.f, self.s, n = foam, s, 2 * s
        rows, cols, kk, mm, tt, slope, self.wall_of, self.keys, self.x = [], [], [], [], [], [], [], [], []
        off = 0
        for wi, w in enumerate(foam.walls):
            m, c = len(w.poly), w.poly.mean(0)
            idx = {}

            def node(k, c_, p, q):
                if c_ == n:
                    key = ('C',)
                elif q == 0:
                    key = ('r', k, p)
                elif p == 0:
                    key = ('r', (k + 1) % m, q)
                else:
                    key = ('t', k, p, q)
                if key not in idx:
                    idx[key] = off + len(idx)
                    self.wall_of.append(wi)
                    self.x.append((c_ * c + p * w.poly[k] + q * w.poly[(k + 1) % m]) / n)
                    if c_ > 0:
                        self.keys.append(None)
                    elif q == 0:
                        self.keys.append(('corner', w.corners[k], None, None))
                    elif p == 0:
                        self.keys.append(('corner', w.corners[(k + 1) % m], None, None))
                    else:
                        self.keys.append(('seam', w.seams[k], (w.corners[k], w.corners[(k + 1) % m]), (p, q)))
                return idx[key]

            for k in range(m):
                P = np.array([c, w.poly[k], w.poly[(k + 1) % m]])
                tri = P[0] + (P - P[0]) / s
                Ke, Me, Se, Te = triangle(tri)
                for a in range(s):
                    for b in range(s - a):
                        for up in (True, False):
                            if not up and a + b > s - 2:
                                continue
                            # corners of the small triangle in steps of two on the fine lattice (p, q)
                            v = [(2 * a, 2 * b), (2 * a + 2, 2 * b), (2 * a, 2 * b + 2)] if up else \
                                [(2 * a + 2, 2 * b + 2), (2 * a, 2 * b + 2), (2 * a + 2, 2 * b)]
                            v += [tuple((np.array(v[i]) + v[j]) // 2) for i, j in ((0, 1), (1, 2), (2, 0))]
                            ids = [node(k, n - p - q, p, q) for p, q in v]
                            r_, c_ = np.meshgrid(ids, ids, indexing='ij')
                            rows.append(r_.ravel()), cols.append(c_.ravel())
                            kk.append(Ke.ravel()), mm.append(Me.ravel()), tt.append((Te if up else -Te).reshape(3, 36))
                            slope.append((np.array(ids), Se if up else -Se))
            off += len(idx)
        self.n = off
        self.wall_of = np.array(self.wall_of)
        self.x = np.array(self.x)
        rows, cols = np.concatenate(rows), np.concatenate(cols)
        self.K = sp.csr_matrix((np.concatenate(kk), (rows, cols)), shape=(off, off))
        self.M = sp.csr_matrix((np.concatenate(mm), (rows, cols)), shape=(off, off))
        tt = np.concatenate(tt, 1)
        self.T = [sp.csr_matrix((x, (rows, cols)), shape=(off, off)) for x in tt]
        self.S = np.zeros((off, 3))
        for ids, Se in slope:
            np.add.at(self.S, ids, Se)
        self._number()

    def _number(self):
        """Names shared by all copies of a seam or corner under shifts of the box."""
        self.dof, self.shape = {}, []                             # (row, name, voxel or None, sign, shift)
        rows = []
        for i, key in enumerate(self.keys):
            w = self.f.walls[self.wall_of[i]]
            if key is None:
                rows.append([(('w', i), 1.0, (0, 0, 0))])
                continue
            kind, cells, ends, pq = key
            T0 = min(cells)[1]
            mv = lambda c: (c[0], tuple(a - b for a, b in zip(c[1], T0)))
            cs = tuple(sorted(mv(c) for c in cells))
            if kind == 'seam':
                e0, e1 = (tuple(sorted(mv(c) for c in e)) for e in ends)
                pos = pq if e0 < e1 else pq[::-1]
                name = ('s', cs, min(e0, e1), max(e0, e1), pos)
            else:
                name = ('c', cs)
            rows.append([((name, mv(c)), sg, T0) for c, sg in ((w.a, 1.0), (w.b, -1.0)) if mv(c) != cs[-1]])
        names = {}
        r, c, v, t = [], [], [], []
        for i, row in enumerate(rows):
            for nm, sg, T in row:
                r.append(i), c.append(names.setdefault(nm, len(names))), v.append(sg), t.append(T)
        self.r, self.c, self.v, self.t = np.array(r), np.array(c), np.array(v), np.array(t, float)
        self.ndof = len(names)
        # one number at a place, the same on all walls that meet there: for the even magnetic field
        nm1, cc = {}, []
        for i, key in enumerate(self.keys):
            nm = rows[i][0][0] if key is None else rows[i][0][0][0]
            cc.append(nm1.setdefault(nm, len(nm1)))
        self.P1 = sp.csr_matrix((np.ones(self.n), (np.arange(self.n), cc)), shape=(self.n, len(nm1)))

    def B(self, k):
        ph = np.exp(1j * (self.t @ self.f.cell) @ np.asarray(k, float))
        return sp.csr_matrix((self.v * ph, (self.r, self.c)), shape=(self.n, self.ndof))

    def matrices(self, k, thick, coil=None):
        """Slope energy and store for a wave k; thick: thickness of each wall; coil: extra 1/(L C) per wall."""
        B = self.B(k)
        W = sp.diags(1 / np.asarray(thick)[self.wall_of])
        K = W @ self.K
        if coil is not None:
            K = K + sp.diags(np.asarray(coil)[self.wall_of]) @ W @ self.M
        A, S = B.conj().T @ K @ B, B.conj().T @ (W @ self.M) @ B
        return (A + A.conj().T) / 2, (S + S.conj().T) / 2, B

    def waves(self, k, thick, num, coil=None, near=None, vectors=False):
        """Squares of the beats over the wall's own speed: the lowest num, or the num nearest to 'near'."""
        A, S, B = self.matrices(k, thick, coil)
        if self.ndof < 1400 and near is None:
            r = sla.eigh(A.toarray(), S.toarray(), subset_by_index=[0, num - 1], eigvals_only=not vectors)
            return (r[0], r[1], B) if vectors else r
        if self.ndof < 1400:
            w, v = sla.eigh(A.toarray(), S.toarray())
            o = np.sort(np.argsort(abs(w - near))[:num])
            return (w[o], v[:, o], B) if vectors else w[o]
        sig = near if near is not None else -0.05 / self.f.d ** 2
        w, v = spla.eigsh(A.tocsc(), k=num, M=S.tocsc(), sigma=sig, which='LM', tol=1e-12)
        o = np.argsort(w)
        return (w[o], v[:, o], B) if vectors else w[o]


# ------------------------------------------------------------------------------------- the two steady problems

def across(foam, thick):
    """Even electric field on the net of wall capacitors: eps_eff over the wall's own, as a table of three by three."""
    A = np.array([w.area for w in foam.walls]) / thick
    r = np.array([w.r for w in foam.walls])
    n, m = foam.N, len(A)
    i, j = np.array([w.a[0] for w in foam.walls]), np.array([w.b[0] for w in foam.walls])
    F = np.zeros((m, n))                                          # what each wall sees of the voxels' own potentials
    F[np.arange(m), j] += 1
    F[np.arange(m), i] -= 1
    G = F.T @ (A[:, None] * r)
    x = np.linalg.lstsq(F.T @ (A[:, None] * F), -G, rcond=None)[0]
    e = r + F @ x
    return (e.T * A) @ e / foam.V


def along(sh, thick):
    """Even magnetic field along the sheets: mu_eff over the wall's own."""
    f = sh.f
    t = np.asarray(thick)
    W = sp.diags(t[sh.wall_of])
    K = (sh.P1.T @ (W @ sh.K) @ sh.P1).tocsc()
    G = sh.P1.T @ (t[sh.wall_of, None] * sh.S)
    keep = np.arange(1, K.shape[0])
    x = np.zeros_like(G)
    x[keep] = spla.splu(K[keep][:, keep].tocsc()).solve(-G[keep])
    T0 = sum(tt * w.area * (np.eye(3) - np.outer(w.n, w.n)) for tt, w in zip(t, f.walls))
    return (T0 + G.T @ x) / f.V


def speeds(eps, mu, u):
    """Squares of the two speeds of a long wave along u in a medium with these two tables."""
    u = np.asarray(u, float) / np.linalg.norm(u)
    X = np.array([[0, -u[2], u[1]], [u[2], 0, -u[0]], [-u[1], u[0], 0]])
    w = sla.eigh(X.T @ np.linalg.inv(mu) @ X, eps, eigvals_only=True)
    return np.sort(w)[1:]


DIRS = {'axis': (1, 0, 0), 'face diagonal': (1, 1, 0), 'body diagonal': (1, 1, 1), 'oblique': (.36, .48, .8)}
