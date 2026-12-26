"""The noise of every known kind of wave on a foam, and how it changes when the bubbles are moved, for the ht_ scripts.

A foam is given by its bubbles' middles in a box that repeats; walls, gaps and seams follow from them (flowing_net/fn_common.py). Every net stands
still. Kinds of waves, as in section 9WC (whirl/wh_lib.py):

light    contacts store by area over gap, lines spring by length over area. Lines come whole: each contact's level is put right by the difference
         between its exact level and its level as a plain spring, for every wall, so that a wall without area has no noise
plain    a plain (push-pull) wave: a voxel stores by its room, a contact pulls by area over gap
halves   a filled sea of the electron's two halves: hop by a contact's area, and a second tie of strength r, "area" (r/2 times area) or "gap"
         (r s/2 times area over gap)

Foam(pts, side)          the cut and its sizes
light, plain, sea        the level of one wave of each kind, with its slope along every bubble's way
Swayed(n, side, mix, u)  the noise of a mix of kinds averaged over the bubbles' own sway, and how to settle a foam under it
drag(foam, ways, mix)    the inertia that each kind lends to given motions of the bubbles ("cranking", as in section 9WC), as tables

A mix is a dict: light and plain by number, "seas" by number, "tie" = (kind, strength).
Lengths in s (the side of a cube with the mean room), levels in beats hbar c/s, inertias in beats/c^2."""
import itertools
import os
import sys

for v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS"):
    os.environ.setdefault(v, "1")
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "whirl"))
import wh_lib as wh                                                                                           # noqa: E402
import mv_net as mv                                                                                           # noqa: E402
import cl_net as cl                                                                                           # noqa: E402
import fn_common as fn                                                                                        # noqa: E402
import numpy as np                                                                                            # noqa: E402
import scipy.linalg as sla                                                                                    # noqa: E402
import scipy.sparse as sp                                                                                     # noqa: E402
from scipy.interpolate import CubicSpline, PchipInterpolator                                                                     # noqa: E402

OUT = os.path.join(HERE, "out")
E2 = 4 * np.pi * 7.2973525643e-3                                             # the charge squared, in hbar c
PAIRS = list(itertools.combinations(range(4), 2))
THREES = list(itertools.combinations(range(4), 3))
KNOWN = dict(light=12, plain=4, seas=24)


# ---------------------------------------------------------------- one contact with whole lines
def _whole(N=220):
    """H/EC = n^2/2 + x (1 - cos): the lowest level less that of the plain spring, as a spline in ln x"""
    n = np.arange(-N, N + 1)
    x = np.exp(np.linspace(np.log(1e-5), np.log(1e6), 301))
    low = [sla.eigvalsh_tridiagonal(0.5 * n ** 2 + q, np.full(2 * N, -0.5 * q), select="i", select_range=(0, 0))[0] for q in x]
    return CubicSpline(np.log(x), np.array(low) - 0.5 * np.sqrt(x))


WHOLE = _whole()


def whole(EJ, EC, alone=False):
    """a contact's level with whole lines (alone=True), or that less its level as a plain spring; and the slopes by ln EJ and ln EC"""
    x = EJ / EC
    u = np.log(np.clip(x, 1e-5, 1e6))
    few = x < 1e-5                                                           # hardly ever a line on it: x - x^2
    h = np.where(few, x - x * x - 0.5 * np.sqrt(x), WHOLE(u))
    dh = np.where(few, x - 2 * x * x - 0.25 * np.sqrt(x), WHOLE(u, 1))
    if alone:
        h, dh = np.where(few, x - x * x, h + 0.5 * np.sqrt(x)), np.where(few, x - 2 * x * x, dh + 0.25 * np.sqrt(x))
        return EC * h, EC * dh, np.where(few, EC * x * x, EC * (h - dh))
    return EC * h, EC * dh, EC * (h - dh)


# ---------------------------------------------------------------- sizes
IMAGES = np.array(list(itertools.product((-1, 0, 1), repeat=3)))
SIGNS = np.array([1.0, -1.0, 1.0])                                           # a line runs over its contacts (b,c), (a,c), (a,b) with these signs


def cells(pts, side, F=None, margin=2.1):
    """the foam of these middles in a box that repeats: blocks, contacts, lines and all sizes. The same cut as flowing_net/fn_common.py, with fewer images
    and nothing that is not needed. With F box and middles are sheared by it, and who touches whom is found in the sheared space"""
    n = len(pts)
    p = pts % side
    img = (p[None] + side * IMAGES[:, None]).reshape(-1, 3)
    keep = np.nonzero(np.all((img > -margin) & (img < side + margin), axis=1))[0]
    img = img[keep]
    simp = fn.Delaunay(img if F is None else img @ F.T).simplices
    simp = np.take_along_axis(simp, np.argsort(keep[simp] % n, axis=1), axis=1)
    simp = simp[keep[simp[:, 0]] // n == 13]                                 # each block once: its first corner lies in the box
    t, s = keep[simp] % n, IMAGES[keep[simp] // n]
    x = p[t] + side * s
    if F is not None:
        x = x @ F.T

    def key(cols):
        k = t[:, cols[0]].astype(np.int64)
        for c in cols[1:]:
            k = k * n + t[:, c]
        for c in cols[1:]:
            d = s[:, c] - s[:, cols[0]] + 2
            k = ((k * 5 + d[:, 0]) * 5 + d[:, 1]) * 5 + d[:, 2]
        return k
    eu, efirst, e_of_t = np.unique(np.stack([key(q) for q in PAIRS], 1), return_index=True, return_inverse=True)
    fu, ffirst, f_of_t = np.unique(np.stack([key(q) for q in THREES], 1), return_index=True, return_inverse=True)
    e_of_t, f_of_t = e_of_t.reshape(-1, 6), f_of_t.reshape(-1, 4)
    nt, ne, nf = len(t), len(eu), len(fu)
    assert nf == 2 * nt and n - ne + nf - nt == 0, "the cut does not close up"
    ft, fc = ffirst // 4, ffirst % 4
    line = np.array([[PAIRS.index((q[1], q[2])), PAIRS.index((q[0], q[2])), PAIRS.index((q[0], q[1]))] for q in THREES])
    P = np.array(PAIRS)
    et, ec = efirst // 6, efirst % 6
    i, j = P[ec, 0], P[ec, 1]
    return dict(n=n, side=side, t=t, x=x, e_of_t=e_of_t, f_of_t=f_of_t, nt=nt, ne=ne, nf=nf, ring=e_of_t[ft[:, None], line[fc]],
                e_ends=np.stack([t[et, i], t[et, j]], 1), e_vec=x[et, j] - x[et, i])


def dot(a, b):
    return np.einsum("...i,...i->...", a, b)


def cross(a, b):
    """as np.cross, without its overhead"""
    return np.stack([a[..., 1] * b[..., 2] - a[..., 2] * b[..., 1], a[..., 2] * b[..., 0] - a[..., 0] * b[..., 2],
                     a[..., 0] * b[..., 1] - a[..., 1] * b[..., 0]], -1)


EDGE = np.array([[[PAIRS.index((q[i], q[j])), q[i], q[j], q[3 - i - j]] for i, j in ((0, 1), (0, 2), (1, 2))] for q in THREES])      # face, side -> edge, its ends, far corner
FAR = np.array([({0, 1, 2, 3} - set(q)).pop() for q in THREES])
T3 = np.array(THREES)


class Foam:
    def __init__(self, pts, side, F=None):
        """pts are the middles in the box that repeats; with F box and middles are sheared"""
        self.pts, self.side, self.F = pts, side, F
        c = None
        for hair in (0, 1e-10, 1e-9, 1e-8, 1e-7, 1e-6):                      # where more than four bubbles meet at a point a hair's move makes the cut one of a kind
            q = pts + hair * np.random.default_rng(1).standard_normal(pts.shape) if hair else pts
            for margin in (2.1, 3.0):
                try:
                    c = cells(q, side, F, margin)
                    break
                except AssertionError:
                    continue
            if c is not None:
                break
        else:
            raise RuntimeError("no cut found")
        self.c, self.n = c, c["n"]
        self.a, self.b = c["e_ends"].T
        self.ring = c["ring"]
        x = c["x"]
        a = x[:, 1:] - x[:, :1]
        self.cen = np.linalg.solve(a, (0.5 * dot(a, a))[..., None])[..., 0] + x[:, 0]
        self.at = a
        q = x[:, T3]                                                          # blocks, faces, three corners, xyz
        nrm = cross(q[:, :, 1] - q[:, :, 0], q[:, :, 2] - q[:, :, 0])
        two = np.sqrt(dot(nrm, nrm))
        nrm = nrm / two[..., None]
        inward = np.sign(dot(x[:, FAR] - q[:, :, 0], nrm))
        self.inn = nrm * inward[..., None]                                   # into the block
        h = dot(self.cen[:, None] - q[:, :, 0], self.inn)
        foot = self.cen[:, None] - h[..., None] * self.inn
        e = x[:, EDGE[..., 2]] - x[:, EDGE[..., 1]]                          # blocks, faces, sides, xyz
        e = e / np.sqrt(dot(e, e))[..., None]
        w = x[:, EDGE[..., 3]] - x[:, EDGE[..., 1]]
        w = w - dot(w, e)[..., None] * e
        self.w = w = w / np.sqrt(dot(w, w))[..., None]
        d = dot(foot[:, :, None] - 0.5 * (x[:, EDGE[..., 1]] + x[:, EDGE[..., 2]]), w)
        self.fe = c["e_of_t"][:, EDGE[..., 0]]                                # the contact of each side of each face of each block
        ne, nf = c["ne"], c["nf"]
        self.L = np.sqrt(dot(c["e_vec"], c["e_vec"]))
        self.u = c["e_vec"] / self.L[:, None]
        self.A = np.maximum(np.bincount(self.fe.ravel(), (0.5 * d * h[..., None]).ravel(), ne), 1e-14)
        self.l = np.maximum(np.bincount(c["f_of_t"].ravel(), h.ravel(), nf), 1e-14)
        self.f = np.zeros(nf)
        self.f[c["f_of_t"]] = two / 2
        self.C, self.K = self.A / self.L, self.l / self.f
        self.V = np.bincount(self.a, self.A * self.L / 6, self.n) + np.bincount(self.b, self.A * self.L / 6, self.n)

    @property
    def raw(self):
        """the same foam as the other scripts of the branch give it, for the drags"""
        if not hasattr(self, "_raw"):
            self._raw = cut(self.pts, self.side, self.F)
        return self._raw

    def around(self, K):
        """for each contact the sum over the lines that run over it"""
        return np.bincount(self.ring.ravel(), np.repeat(K, 3), len(self.C))

    def table(self, K):
        """sum over lines of K (turn round the line)^2, as a matrix over the contacts"""
        ne, r = len(self.C), self.ring
        at = (r[:, :, None] * ne + r[:, None, :]).ravel()
        return np.bincount(at, (K[:, None, None] * (SIGNS[:, None] * SIGNS)[None]).ravel(), ne * ne).reshape(ne, ne)

    def turn(self, field):
        return field[self.ring[:, 0]] - field[self.ring[:, 1]] + field[self.ring[:, 2]]

    def neighbors(self, least=0.05):
        """the contacts with a wall over `least`, each named by its two bubbles and the image of the second"""
        way = self.c["e_vec"] if self.F is None else self.c["e_vec"] @ np.linalg.inv(self.F).T
        img = np.rint((way - (self.pts[self.b] - self.pts[self.a])) / self.side).astype(int)
        return {(int(i), int(j), tuple(int(v) for v in m)): float(A) for i, j, m, A in zip(self.a, self.b, img, self.A) if A > least}


def cut(pts, side, F=None):
    """the foam as flowing_net/fn_common.py gives it"""
    whole_space = fn.Delaunay
    if F is not None:
        fn.Delaunay = lambda img: whole_space(img @ F.T)
    try:
        for hair in (0, 1e-10, 1e-9, 1e-8, 1e-7, 1e-6):
            try:
                raw = mv.settle(pts + hair * np.random.default_rng(1).standard_normal(pts.shape), side)
                return raw if F is None else mv.bend(raw, F)
            except AssertionError:
                continue
    finally:
        fn.Delaunay = whole_space
    raise RuntimeError("no cut found")


def by_place(foam, gA=0.0, gL=0.0, gl=0.0, gf=0.0, gu=None, gV=None):
    """slopes by the sizes (walls' areas, gaps, lines' lengths, faces' areas, directions, rooms) -> slope by every middle.
    A block's four corners set the middle of the ball round it. Walls and lines run between these middles: a middle moved by d changes a line's length by
    d along the line, and a wall's area by half the line's length times d along the wall's plane out of it"""
    c = foam.c
    gA, gL = np.broadcast_to(gA, foam.A.shape).copy(), np.broadcast_to(gL, foam.L.shape).copy()
    if gV is not None:
        v = (gV[foam.a] + gV[foam.b]) / 6
        gA, gL = gA + v * foam.L, gL + v * foam.A
    ft = c["f_of_t"]
    by_cen = ((0.5 * gA[foam.fe] * foam.l[ft][..., None])[..., None] * foam.w).sum((1, 2))
    if np.ndim(gl):
        by_cen += (gl[ft][..., None] * foam.inn).sum(1)
    lam = np.linalg.solve(foam.at.transpose(0, 2, 1), by_cen[..., None])[..., 0]
    x = c["x"]
    r = x - foam.cen[:, None]
    g = np.empty_like(x)
    g[:, 1:] = lam[..., None] * r[:, 1:]
    g[:, 0] = -lam.sum(1)[:, None] * r[:, 0]
    if np.ndim(gf):                                                          # a face's area: each corner pulls square to the far side; half of it by each of its two blocks
        q = x[:, T3]
        nrm = cross(q[:, :, 1] - q[:, :, 0], q[:, :, 2] - q[:, :, 0])
        nrm = nrm / np.sqrt(dot(nrm, nrm))[..., None] * (0.25 * gf[ft])[..., None]
        for k in range(3):
            pull = cross(q[:, :, (k + 1) % 3] - q[:, :, (k + 2) % 3], nrm)
            for f in range(4):
                g[:, T3[f, k]] += pull[:, f]
    out = np.stack([np.bincount(c["t"].ravel(), g[..., k].ravel(), foam.n) for k in range(3)], 1)
    way = gL[:, None] * foam.u
    if gu is not None:
        way = way + (gu - (gu * foam.u).sum(1)[:, None] * foam.u) / foam.L[:, None]
    for k in range(3):
        out[:, k] += np.bincount(foam.b, way[:, k], foam.n) - np.bincount(foam.a, way[:, k], foam.n)
    return out


# ---------------------------------------------------------------- the noise of each kind
FOOT = 0.06


def light(foam, slope=True, tiny=0.02, foot=0.0):
    """a wall narrower than `tiny` swings far faster than all else: it follows the others, and its own level is that of whole lines on it alone.
    A new wall's level rises with its width from the first hair on, a crease. With `foot` it is rounded off for walls narrower than that; only
    settling uses it, and every level that is quoted is worked without"""
    C, K = foam.C, foam.K
    width = np.sqrt(foam.A * 4 / np.sqrt(3))
    out = width < tiny
    B, around = foam.table(K), foam.around(K)
    if out.any():
        i, o = np.nonzero(~out)[0], np.nonzero(out)[0]
        follow = -np.linalg.solve(B[np.ix_(o, o)] + 1e-12 * np.eye(len(o)), B[np.ix_(o, i)])
        B = B[np.ix_(i, i)] + B[np.ix_(i, o)] @ follow
    else:
        i = np.arange(len(C))
    S = 1 / np.sqrt(C[i])
    M = B * S[:, None] * S[None, :]
    M = 0.5 * (M + M.T)
    own = [whole(around[out] / E2, E2 / C[out], True), whole(around[~out] / E2, E2 / C[~out])]
    w0 = own[0][0].sum() + own[1][0].sum()
    low = np.nonzero(width < foot)[0]
    if len(low):
        x = width[low] / foot
        off = whole(around[low] / E2, E2 / C[low], True)
        w0 -= ((1 - x) ** 2 * off[0]).sum()                                  # the share left is x (2 - x)
    if not slope:
        lam = sla.eigvalsh(M, check_finite=False)
        return 0.5 * np.sqrt(lam[lam > 1e-6]).sum() + w0
    lam, u = sla.eigh(M, driver="evd", check_finite=False)
    on = lam > 1e-6
    w, u = np.sqrt(lam[on]), u[:, on]
    field = np.zeros((len(C), len(w)))
    field[i] = u * S[:, None]
    if out.any():
        field[o] = follow @ field[i]
    eJ, gC = np.zeros(len(C)), np.zeros(len(C))
    eJ[out], eJ[~out] = own[0][1], own[1][1]
    gC[out], gC[~out] = -own[0][2], -own[1][2] - 0.25 * (u ** 2 * w).sum(1)  # by ln C
    more = np.zeros(len(C))
    if len(low):
        eJ[low] -= (1 - x) ** 2 * off[1]
        gC[low] += (1 - x) ** 2 * off[2]
        more[low] = 2 * (1 - x) * off[0] * x / (2 * foam.A[low])
    gK = 0.25 * (foam.turn(field) ** 2 / w).sum(1) + (eJ / around)[foam.ring].sum(1)
    g = by_place(foam, gA=gC / foam.A + more, gL=-gC / foam.L, gl=gK / foam.f, gf=-gK * foam.K / foam.f)
    return 0.5 * w.sum() + w0, g


def plain(foam, slope=True):
    a, b, C, V, n = foam.a, foam.b, foam.C, foam.V, foam.n
    M = np.zeros((n, n))
    np.add.at(M, (a, a), C / V[a])
    np.add.at(M, (b, b), C / V[b])
    np.add.at(M, (a, b), -C / np.sqrt(V[a] * V[b]))
    np.add.at(M, (b, a), -C / np.sqrt(V[a] * V[b]))
    if not slope:
        return 0.5 * np.sqrt(np.maximum(sla.eigvalsh(M, check_finite=False), 0)).sum()
    lam, u = sla.eigh(M, driver="evd", check_finite=False)
    w, u = np.sqrt(lam[1:]), u[:, 1:]
    y = u / np.sqrt(V)[:, None]
    gC = 0.25 * ((y[a] - y[b]) ** 2 / w).sum(1)
    gV = -0.25 * (u ** 2 * w).sum(1) / V
    return 0.5 * w.sum(), by_place(foam, gA=gC / foam.L, gL=-gC * C / foam.L, gV=gV)


def ties(foam, tie):
    kind, r = tie
    return 0.5 * r * foam.A * (1 / foam.L if kind == "gap" else 1.0)


def sea_matrix(foam, tie):
    a, b, V, n = foam.a, foam.b, foam.V, foam.n
    root = np.sqrt(V[a] * V[b])
    M = np.einsum("c,ci,ist->cst", -0.5j * foam.A / root, foam.u, cl.SIG)
    G = ties(foam, tie)
    one = np.eye(2)[None]
    Q = np.zeros((n, 2, n, 2), complex)
    np.add.at(Q.transpose(0, 2, 1, 3), (a, b), M - 1j * (G / root)[:, None, None] * one)
    np.add.at(Q.transpose(0, 2, 1, 3), (b, a), M.conj().transpose(0, 2, 1) - 1j * (G / root)[:, None, None] * one)
    np.add.at(Q.transpose(0, 2, 1, 3), (a, a), 1j * (G / V[a])[:, None, None] * one)
    np.add.at(Q.transpose(0, 2, 1, 3), (b, b), 1j * (G / V[b])[:, None, None] * one)
    return Q.reshape(2 * n, 2 * n), G, root


def sea(foam, tie, slope=True):
    """a filled sea of two halves: minus the sum of the singular values of hop + i tie"""
    Q, G, root = sea_matrix(foam, tie)
    if not slope:
        return -sla.svdvals(Q, check_finite=False).sum()
    a, b, V, n = foam.a, foam.b, foam.V, foam.n
    x, s, yh = sla.svd(Q, check_finite=False)
    F = (x @ yh).reshape(n, 2, n, 2).transpose(0, 2, 1, 3)
    ab, ba = F[a, b], F[b, a]
    p = -0.5 * np.einsum("ist,cst->ci", cl.SIG, ab.conj() + ba.transpose(0, 2, 1)).imag                     # by B = area direction / root
    t = -np.trace(F, axis1=2, axis2=3).imag                                  # by the tie's matrix
    mix = t[a, b] + t[b, a]
    gG = t[a, a] / V[a] + t[b, b] / V[b] - mix / root
    pB = (p * foam.u).sum(1)
    gA = pB / root + gG * G / foam.A
    gL = -gG * G / foam.L if tie[0] == "gap" else 0.0
    half = -0.5 * pB * foam.A / root + 0.5 * mix * G / root                  # by ln V of either side
    gV = (np.bincount(a, half - t[a, a] * G / V[a], n) + np.bincount(b, half - t[b, b] * G / V[b], n)) / V
    return -s.sum(), by_place(foam, gA=gA, gL=gL, gu=p * (foam.A / root)[:, None], gV=gV)


def parts(foam, mix, slope=True, foot=0.0):
    """each kind's level and slope, times its number"""
    out = {}
    if mix.get("light"):
        out["light"] = (mix["light"], light(foam, slope, foot=foot))
    if mix.get("plain"):
        out["plain"] = (mix["plain"], plain(foam, slope))
    if mix.get("seas"):
        out["seas"] = (mix["seas"], sea(foam, mix["tie"], slope))
    return {k: (m * v[0], m * v[1]) if slope else m * v for k, (m, v) in out.items()}


def total(foam, mix, slope=True, foot=0.0):
    q = parts(foam, mix, slope, foot).values()
    return (sum(v[0] for v in q), sum(v[1] for v in q)) if slope else sum(q)


# ---------------------------------------------------------------- settling
class RunsAway(Exception):
    pass


def check(foam):
    if foam.L.min() < 0.1 * (foam.side ** 3 / foam.n) ** (1 / 3) or foam.V.min() < 0.1 * foam.side ** 3 / foam.n:
        raise RunsAway


def even(d):
    return d - d.mean(0)


def far(x, y):
    """how far the bubbles are from one pattern to the other, root mean square, the drift of all left out"""
    return float(np.sqrt((even(y - x) ** 2).sum(1).mean()))


class Swayed:
    """the noise of a mix averaged over the bubbles' own sway, a Gaussian of u for each bubble and direction. *With every step new draws are taken,* each
    with its opposite: a foam settled under a few draws that are kept fits itself to them. A step of length h leaves the bubbles at an unrest of
    h/2 times the square of the slopes' scatter for each direction; it is made ever smaller, so the foam is cooled.
    One bubble's slope in a hundred is wild (light's, where three bubbles nearly line up), 3,000 beats/s where the median is 126. Slopes over
    `steepest` are cut to it. That takes the scatter from 320 to 146, and shifts the mean slope by some 11, so the places by under 0.01"""

    def __init__(self, n, side, mix, u, seed=0):
        self.n, self.side, self.mix, self.u, self.F = n, side, mix, u, None
        self.rng = np.random.default_rng(77000 + seed)
        self.steepest = 25.0 * sum(mix.get(k, 0) for k in ("light", "plain", "seas"))
        self.unit = 12.0 / mix.get("light", 12)                              # light alone has a twelfth of the slopes, so the steps are twelve times as long

    def slope(self, x, d=None):
        """of one new draw and its opposite, or of the draw d and its opposite"""
        d, g = self.u * even(self.rng.standard_normal(x.shape)) if d is None else d, 0.0
        back = None if self.F is None else np.linalg.inv(self.F).T           # the sway is the same in the sheared space
        for s in (1, -1):
            f = Foam(x + s * (d if back is None else d @ back), self.side, F=self.F)
            q = total(f, self.mix)[1]
            if self.F is not None:
                q = q @ self.F
            size = np.linalg.norm(q, axis=1)
            g = g + 0.5 * q * np.minimum(1, self.steepest / np.maximum(size, 1e-9))[:, None]
        return even(g)

    def run(self, x, steps, hold=None, keep=0, given=None):
        """steps: their lengths. hold = (a, b, image, distance) keeps two bubbles at a distance. keep: the mean over the last so many is given back.
        given: a slope already worked, for a single step"""
        acc = 0.0
        for k, h in enumerate(steps):
            if k % 20 == 0:                                                  # the resting places may not run together; a swayed pair may come near
                check(Foam(x, self.side, F=self.F))
            d = -self.unit * h * (self.slope(x) if given is None else given)
            most = np.linalg.norm(d, axis=1).max()
            x = x + (d if most < 0.05 else d * 0.05 / most)
            if hold is not None:
                a, b, img, want = hold
                v = x[b] - x[a] + self.side * np.array(img)
                r = np.linalg.norm(v)
                x[b] += 0.5 * (want - r) * v / r
                x[a] -= 0.5 * (want - r) * v / r
            if k >= len(steps) - keep:
                acc = acc + x
        return acc / keep if keep else x

    def settle(self, x, hot=3e-4, cold=1e-5, steps=2500, rest=600):
        x = self.run(x, np.geomspace(hot, cold, steps))
        return self.run(x, np.full(rest, cold), keep=rest)


def table_of_levels(xs, side, u, pairs, seed, ties, F=None, only_light=False, along=None):
    """the levels of single waves of each kind at every pattern of xs, for the same draws of the sway: patterns x pairs x (light, plain, a sea for each tie).
    along: for each pattern a direction in which it is not swayed"""
    rng = np.random.default_rng(880000 + seed)
    out = np.zeros((len(xs), pairs, 1 if only_light else 2 + len(ties)))
    back = np.eye(3) if F is None else np.linalg.inv(F).T
    for k in range(pairs):
        d = u * even(rng.standard_normal(xs[0].shape)) @ back
        for i, x in enumerate(xs):
            e = d if along is None else d - (d * along[i]).sum() * along[i]
            for s in (1, -1):
                f = Foam(x + s * e, side, F=F)
                out[i, k] += 0.5 * np.array([light(f, False)] + ([] if only_light else [plain(f, False)] + [sea(f, q, False) for q in ties]))
    return out


def numbers(mix, ties):
    """how many of each column of that table a mix has"""
    return np.array([mix.get("light", 0), mix.get("plain", 0)] + [mix.get("seas", 0) if mix.get("tie") == q else 0 for q in ties], float)


# ---------------------------------------------------------------- drags
class Halves(wh.Halves):
    def __init__(self, raw, tie):
        self.tie = tie
        super().__init__(raw, r=tie[1])

    def table(self, raw):
        net = cl.make(raw["n"], 0, "foam", net=raw)
        P = cl.bare(net).toarray()
        T = cl.tie(net, self.r) if self.tie[0] == "gap" else area_tie(net, self.r)
        W = np.kron(T.toarray() + self.tiny * np.eye(raw["n"]), np.eye(2))
        return np.block([[P, W], [W, -P]])


def area_tie(net, r):
    a, b, V, N = net["a"], net["b"], net["room"], net["N"]
    g = 0.5 * r * net["area"]
    x = g / np.sqrt(V[a] * V[b])
    return sp.csr_matrix((np.concatenate([g / V[a], g / V[b], -x, -x]), (np.concatenate([a, b, a, b]), np.concatenate([a, b, b, a]))), shape=(N, N))


def _price(N=60):
    """a wall by itself, H/k = (q/2) n^2 + 1 - cos: what it costs, times k, when ln q changes at the rate one (as in bending/bd_slide.py)"""
    n = np.arange(-N, N + 1)
    q = np.logspace(-3, 8, 331)
    out, step = [], []
    for c in q:
        e, v = np.linalg.eigh(np.diag(0.5 * c * n * n + 1) - 0.5 * (np.eye(2 * N + 1, k=1) + np.eye(2 * N + 1, k=-1)))
        x = v[:, 1:].T @ (0.5 * c * n * n * v[:, 0])
        d = e[1:] - e[0]
        out.append(2 * float((x ** 2 / d ** 3).sum()))
        step.append(float(np.sqrt((x ** 2 / d ** 3).sum() / (x ** 2 / d ** 5).sum())))
    return np.log(q), np.array(out), np.array(step)


LOGQ, PRICE, RUNG = _price()                                                 # RUNG: how far up the levels lie that answer, over k


def table(Fs, w, rate=0.0):
    """wh_lib's table; for a motion as quick as `rate` a pair of waves w, w' answers less, by 1/(1 + rate^2/(w + w')^2) (*standard*)"""
    D = w[:, None] + w[None, :]
    den = D ** -1.5 / np.sqrt(1 + (rate / D) ** 2)
    X = np.array([(F * den).ravel() for F in Fs])
    return 0.25 * X @ X.T


def light_drag(raw, gs, cut=0.2, rates=(0.0,)):
    """light's inertia for given rates of the sizes; a wall narrower than `cut` is taken out and put back by itself with whole lines on it. One table
    for each pace of the motion in `rates`"""
    C, K, R = mv.light_parts(raw)
    R = (R if R.shape[1] == len(C) else R.T).tocsr()
    small = np.sqrt(raw["dual_area"] * 4 / np.sqrt(3)) < cut
    keep = np.asarray(abs(R[:, small]).sum(1)).ravel() == 0 if small.any() else np.ones(len(K), bool)
    X = (sp.diags(np.sqrt(K[keep])) @ R[keep][:, ~small] @ sp.diags(1 / np.sqrt(C[~small]))).toarray()
    v, w, uh = sla.svd(X, full_matrices=False, check_finite=False)
    on = w > 1e-7
    w, U, W = w[on], uh[on].T, v[:, on]
    root = np.sqrt(np.outer(w, w))
    Fs = []
    for g in gs:
        G, H = (g["len"] - g["dual_area"])[~small], (g["dual_len"] - g["area"])[keep]
        Fs.append(root * ((W * H[:, None]).T @ W - (U * G[:, None]).T @ U))
    M = np.array([table(Fs, w, x) for x in rates])
    if small.any():
        around = np.asarray(abs(R[:, small]).T @ K).ravel()
        rate = np.array([(g["len"] - g["dual_area"])[small] - np.asarray(abs(R[:, small]).T @ (K * (g["dual_len"] - g["area"]))).ravel() / around for g in gs])
        k = around / E2
        q = E2 / C[small] / k
        own = np.where(q < 1e-3, 1 / (32 * np.sqrt(q)), np.interp(np.log(q), LOGQ, PRICE)) / k
        rung = k * np.where(q < 1e-3, 2 * np.sqrt(q), np.interp(np.log(q), LOGQ, RUNG))
        M = M + np.array([(rate * own / (1 + (x / rung) ** 2)) @ rate.T for x in rates])
    return M


def drag(foam, ways, mix, h=1e-6, rates=None):
    """each kind's inertia, times its number, as a table over the given motions (each: bubbles x 3); with `rates` one table for each pace"""
    paces = (0.0,) if rates is None else rates
    raw = foam.raw
    gs = [wh.by_way(raw, d, h) for d in ways]
    out = {}
    if mix.get("light"):
        out["light"] = mix["light"] * light_drag(raw, gs, rates=paces)
    if mix.get("plain") or mix.get("seas"):
        Ts = [wh.hand_on(raw, wh.swept(raw, d)[0]) for d in ways]
    if mix.get("plain"):
        P = wh.Plain(raw)
        Fs = [P.turn(g, T) for g, T in zip(gs, Ts)]
        out["plain"] = mix["plain"] * np.array([table(Fs, P.w, x) for x in paces])
    if mix.get("seas"):
        H = Halves(raw, mix["tie"])
        turns = []
        for d, T in zip(ways, Ts):
            dH = (H.table(wh.moved(raw, h * d)) - H.table(wh.moved(raw, -h * d))) / (2 * h)
            turns.append(H.turn(dH, T))
        out["seas"] = mix["seas"] * np.array([H.cost(*[q / np.sqrt(1 + (x / H.de) ** 2) for q in turns]) for x in paces])
    return {k: v[0] for k, v in out.items()} if rates is None else out


def throw(n, seed):
    return fn.throw(n, 9100000 + 1000 * n + seed)
