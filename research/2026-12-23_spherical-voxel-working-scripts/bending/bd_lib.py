"""Foams thrown into a flat box that repeats and into a closed, evenly bent space, and light's noise on them, for the bd_ scripts.

The bent space is the surface of a ball of radius 1 in four dimensions. Its foam is cut by the hull of its corners: a facet of the hull is a
block of four corners, and the way out of the facet is the point that lies equally far from all four. Walls, gaps, seams and the blocks' faces
are measured in the bent space itself, along its straightest lines.

throw(space, n, seed, a)     n corners, one after another, no two nearer than a (in s, the side of a cube with one voxel's room)
stir(space, sets, a, seed)   many such sets at once, pushed apart to a and stirred as balls of that size until they are a liquid
Bent(pts), Flat(pts)         the foam: C (contact: area over gap), K (seam: its length over the area of its triangle), ring (seams x contacts)
rates(foam)                  light's rates in c/s
noise(w, tick)               half the sum of the rates; with ticks, of 2 arsinh(w tick/2)/tick

Lengths are in s = 1 and energies in beats hbar c/s, in both spaces."""
import os
import sys

os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "whirl"))
import wh_lib as wh                                                                                           # noqa: E402
import numpy as np                                                                                            # noqa: E402
import scipy.linalg as sla                                                                                    # noqa: E402
import scipy.sparse as sp                                                                                     # noqa: E402
from scipy.spatial import ConvexHull                                                                          # noqa: E402

mv = wh.mv
OUT = os.path.join(HERE, "out")
PLANCK = 1.616255e-35
E2 = 4 * np.pi / 137.035999                                                  # one line's charge squared over hbar c
SEVEN = 7100000                                                              # start of this step's seeds


def side_of(n):
    """s in units of the bent space's radius, for n voxels"""
    return (2 * np.pi ** 2 / n) ** (1 / 3)


def bend_of(n):
    """R s^2 for n voxels in the closed bent space"""
    return 6 * side_of(n) ** 2


# ---------------------------------------------------------------- corners

def ball(rng, *shape):
    x = rng.standard_normal(shape + (4,))
    return x / np.linalg.norm(x, axis=-1, keepdims=True)


def throw(space, n, seed, a=0.8):
    rng = np.random.default_rng(SEVEN + 10007 * n + seed + (500000 if space == "bent" else 0))
    if space == "flat":
        L = n ** (1 / 3)
        pts = np.empty((n, 3))
        k = 0
        while k < n:
            x = rng.random(3) * L
            d = pts[:k] - x
            d -= L * np.round(d / L)
            if k and (d * d).sum(1).min() < a * a:
                continue
            pts[k] = x
            k += 1
        return pts
    top = np.cos(min(a * side_of(n), np.pi))
    pts = np.empty((n, 4))
    k = 0
    while k < n:
        x = ball(rng)
        if k and (pts[:k] @ x).max() > top:
            continue
        pts[k] = x
        k += 1
    return pts


def stir(space, sets, a, seed, sweeps=200):
    """sets: many throws at once (m x n x dim). First a move counts if it brings no pair nearer than a, or than it was; so all pairs part until none is
    nearer than a. From then on the sets are moved for `sweeps` rounds as hard balls of size a."""
    P = np.array(sets)
    m, n = P.shape[:2]
    rng = np.random.default_rng(SEVEN * 3 + seed)
    step = 0.15
    L, unit = n ** (1 / 3), side_of(n)
    rows = np.arange(m)

    def near2(i, x):
        """the square of the way from x to the nearest of the others, in s"""
        if space == "flat":
            d = P - x[:, None]
            d -= L * np.round(d / L)
            r2 = (d * d).sum(2)
            r2[:, i] = 9
            return r2.min(1)
        c = np.einsum("mnk,mk->mn", P, x)
        c[:, i] = -1
        return (np.arccos(np.minimum(c.max(1), 1)) / unit) ** 2

    apart, left, round_ = False, sweeps, 0
    while left:
        ok = 0
        for i in rng.permutation(n):
            if space == "flat":
                new = P[:, i] + step * rng.uniform(-1, 1, (m, 3))
            else:
                new = P[:, i] + step * unit * rng.standard_normal((m, 4)) / 1.7
                new /= np.linalg.norm(new, axis=1)[:, None]
            fit = near2(i, new) >= (a * a if apart else np.minimum(a * a, near2(i, P[:, i])))
            P[rows[fit], i] = new[fit]
            ok += fit.mean()
        step = np.clip(step * (1.1 if ok / n > 0.4 else 0.9), 0.01, 0.6)
        round_ += 1
        if apart:
            left -= 1
        else:
            apart = min(nearest(space, p) for p in P) >= a
            assert round_ < 3000, "the balls did not reach their size"
    assert min(nearest(space, p) for p in P) >= a - 1e-9
    return P, round_ - sweeps


def nearest(space, p):
    n = len(p)
    if space == "flat":
        L = n ** (1 / 3)
        d = p[:, None] - p[None]
        d -= L * np.round(d / L)
        r = np.sqrt((d * d).sum(2)) + 9 * np.eye(n)
        return r.min()
    c = p @ p.T - 9 * np.eye(n)
    return np.arccos(c.max()) / side_of(n)


# ---------------------------------------------------------------- foams

def cap(a, b, c):
    """area of a triangle of straightest lines on a unit sphere of two dimensions, wherever that sphere lies in the four; from the differences of
    the corners, so that tiny triangles keep their digits"""
    u, v = b - a, c - a
    au, av, uu, uv, vv = (a * u).sum(-1), (a * v).sum(-1), (u * u).sum(-1), (u * v).sum(-1), (v * v).sum(-1)
    g = uu * vv - uv ** 2 - au * (au * vv - uv * av) + av * (au * uv - uu * av)
    return 2 * np.arctan2(np.sqrt(np.maximum(g, 0)), 1 + (a * b).sum(-1) + (b * c).sum(-1) + (c * a).sum(-1))


def way(a, b):
    return 2 * np.arcsin(np.minimum(np.linalg.norm(a - b, axis=-1) / 2, 1))


class Bent:
    def __init__(self, pts):
        n = len(pts)
        hull = ConvexHull(pts)
        t = np.sort(hull.simplices, 1).astype(np.int64)
        cen = hull.equations[:, :4]                                          # equally far from the four corners, on the near side
        assert (hull.equations[:, 4] < 0).all(), "a block is larger than half the space"
        u = 1 / side_of(n)                                                   # from radii to s
        nt = len(t)
        tri = [(0, 1, 2), (0, 1, 3), (0, 2, 3), (1, 2, 3)]
        key = np.concatenate([t[:, f[0]] * n * n + t[:, f[1]] * n + t[:, f[2]] for f in tri])
        own = np.tile(np.arange(nt), 4)
        o = np.argsort(key, kind="stable")
        assert (key[o][0::2] == key[o][1::2]).all() and len(key) % 2 == 0
        k = key[o][0::2]
        two = np.stack([own[o][0::2], own[o][1::2]], 1)                      # the two blocks on a triangle's sides
        f = np.stack([k // (n * n), k // n % n, k % n], 1)
        nf = len(f)
        ek = np.concatenate([f[:, i] * n + f[:, j] for i, j in ((0, 1), (1, 2), (0, 2))])
        eu, e = np.unique(ek, return_inverse=True)
        ne = len(eu)
        e = e.reshape(3, nf)
        assert n - ne + nf - nt == 0 and nf == 2 * nt
        ends = np.stack([eu // n, eu % n], 1)
        gap = way(pts[ends[:, 0]], pts[ends[:, 1]]) * u
        seam = way(cen[two[:, 0]], cen[two[:, 1]]) * u
        face = cap(pts[f[:, 0]], pts[f[:, 1]], pts[f[:, 2]]) * u * u
        mid = np.zeros((ne, 4))                                              # a point inside each wall, on the wall's own sphere
        for c in range(3):
            np.add.at(mid, e[c], cen[two[:, 0]] + cen[two[:, 1]])
        mid /= np.linalg.norm(mid, axis=1)[:, None]
        area = np.zeros(ne)
        for c in range(3):
            np.add.at(area, e[c], cap(mid[e[c]], cen[two[:, 0]], cen[two[:, 1]]) * u * u)
        self.n, self.ne, self.nf, self.nt = n, ne, nf, nt
        self.gap, self.area, self.seam, self.face, self.ends = gap, area, seam, face, ends
        self.C, self.K = area / gap, seam / face
        self.ring = sp.csr_matrix((np.concatenate([np.ones(2 * nf), -np.ones(nf)]), (np.tile(np.arange(nf), 3), np.concatenate(e))), shape=(nf, ne))
        self.missing = n - 1                                                 # rates that are nought


class Flat:
    def __init__(self, pts):
        n = len(pts)
        self.raw = raw = mv.settle(pts, n ** (1 / 3))
        C, K, R = mv.light_parts(raw)
        self.n, self.ne, self.nf, self.nt = n, raw["ne"], raw["nf"], raw["nt"]
        self.C, self.K, self.ring = C, K, (R if R.shape[1] == len(C) else R.T).tocsr()
        self.gap, self.area, self.seam, self.face, self.ends = raw["len"], raw["dual_area"], raw["dual_len"], raw["area"], raw["e_ends"]
        self.missing = n - 1 + 3


def rates(foam):
    X = (sp.diags(np.sqrt(foam.K)) @ foam.ring @ sp.diags(1 / np.sqrt(foam.C))).tocsr()
    w2 = sla.eigvalsh((X.T @ X).toarray(), driver="evd", check_finite=False)
    assert w2[foam.missing - 1] < 1e-7 * w2[-1] < w2[foam.missing] * 1e3 and w2[foam.missing] > 1e-3, (w2[foam.missing - 1], w2[foam.missing])
    return np.sqrt(w2[foam.missing:])


def noise(w, tick=0.0):
    return 0.5 * w.sum() if tick == 0 else (np.arcsinh(w * tick / 2) / tick).sum()


FOAM = dict(flat=Flat, bent=Bent)
