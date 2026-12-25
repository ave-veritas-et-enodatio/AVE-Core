"""Shared parts of the step 'do three voxels round a seam of foam make a Moebius gear' (Q2100 to Q2116).

A foam is read off a set of points in a box that repeats, by the tetrahedra between points that have no other point in
their sphere: one tetrahedron is one corner, one triangle one seam, one edge one wall. Voxels, walls, seams and corners
carry box shifts, so small boxes (Kelvin's foam has one voxel) are as good as large ones. Foams stand still, nothing is
stepped in time.

Units: d = cube root of a voxel's room = 1. Couplings J >= 0 are for walls that ASK FOR HALF A TURN: E = sum J cos(step).
"""
import ctypes
import itertools
import json
import os
import subprocess
os.environ.setdefault('OPENBLAS_NUM_THREADS', '1')                 # four jobs side by side, one core each
import numpy as np                                                 # noqa: E402
from scipy.spatial import Delaunay                                 # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.environ.get('MO_OUT') or os.path.join(HERE, 'out')         # MO_OUT: put a second run beside the first
os.makedirs(OUT, exist_ok=True)

HBAR, H, Q, C = 1.054571817e-34, 6.62607015e-34, 1.602176634e-19, 299792458.0
ALPHA = 7.2973525643e-3
EPS0 = Q * Q / (4 * np.pi * ALPHA * HBAR * C)
MU0 = 1 / (EPS0 * C * C)
D = 3.5e-29                                                        # m, a scale only
BEAT = HBAR * C / D                                                # J, one 'beat' of energy at that scale


def save(name, data):
    def plain(x):
        if hasattr(x, 'tolist'):
            return x.tolist()
        return float(x)
    with open(os.path.join(OUT, name + '.json'), 'w') as f:
        json.dump(data, f, indent=1, default=plain)


def load(name):
    with open(os.path.join(OUT, name + '.json')) as f:
        return json.load(f)


# ------------------------------------------------------------------------------------------------------------- foams

class Foam:
    """Walls, seams and corners between the voxels round the given points."""

    def __init__(self, pts, cell, name):
        self.name = name
        self.cell = np.asarray(cell, float)
        self.x = np.asarray(pts, float)
        self.N = len(self.x)
        self.vol = abs(np.linalg.det(self.cell))
        s = (self.vol / self.N) ** (1 / 3)                         # to units in which a voxel has room 1
        self.cell, self.x, self.vol = self.cell / s, self.x / s, float(self.N)
        reach = 3 if self.N < 4 else 2 if self.N < 30 else 1
        sh = np.array(list(itertools.product(range(-reach, reach + 1), repeat=3)))
        allp = (self.x[None] + (sh @ self.cell)[:, None]).reshape(-1, 3)
        idx = np.tile(np.arange(self.N), len(sh))
        shift = np.repeat(sh, self.N, axis=0)
        tets = Delaunay(allp).simplices
        P = allp[tets]
        A = 2 * (P[:, 1:] - P[:, :1])
        det = np.linalg.det(A)
        good = abs(det) > 1e-9
        tets, P, A = tets[good], P[good], A[good]
        b = (P[:, 1:] ** 2).sum(2) - (P[:, :1] ** 2).sum(2)
        cen = np.linalg.solve(A, b[..., None])[..., 0]             # the corner itself
        fr = cen @ np.linalg.inv(self.cell)
        keep = np.all((fr > -1e-6) & (fr < 1 + 1e-6), axis=1)
        corners = {}
        for t, c in zip(tets[keep], cen[keep]):
            v = sorted((int(idx[k]), tuple(int(y) for y in shift[k])) for k in t)
            key, T = self._canon(v)
            corners.setdefault(key, c - np.array(T) @ self.cell)
        self.corners = sorted(corners)
        self.corner_x = np.array([corners[k] for k in self.corners])
        self._walls_and_seams()

    @staticmethod
    def _canon(v):
        """The same figure moved so that its first voxel sits in the box itself."""
        v = sorted(v)
        T = v[0][1]
        w = tuple(sorted((i, tuple(a - b for a, b in zip(s, T))) for i, s in v))
        if len({i for i, _ in v}) < len(v):                        # several copies of one voxel: take the smallest form
            best = None
            for _, T2 in v:
                w2 = tuple(sorted((i, tuple(a - b for a, b in zip(s, T2))) for i, s in v))
                if best is None or w2 < best[0]:
                    best = (w2, T2)
            return best
        return w, T

    def pos(self, v):
        return self.x[v[0]] + np.array(v[1]) @ self.cell

    def _walls_and_seams(self):
        wall, seam = {}, {}
        self.corner_seams = []
        for c, (key, cx) in enumerate(zip(self.corners, self.corner_x)):
            for a, b in itertools.combinations(key, 2):
                k, T = self._canon([a, b])
                wall.setdefault(k, []).append(cx - np.array(T) @ self.cell)
            faces = []
            for m in range(4):
                tri = [key[n] for n in range(4) if n != m]
                k, T = self._canon(tri)
                seam.setdefault(k, []).append((c, cx - np.array(T) @ self.cell))
                faces.append((k, T, key[m]))
            self.corner_seams.append(faces)
        self.walls = sorted(wall)
        self.wno = {k: n for n, k in enumerate(self.walls)}
        self.wi = np.array([k[0][0] for k in self.walls])
        self.wj = np.array([k[1][0] for k in self.walls])
        self.wT = np.array([np.array(k[1][1]) - np.array(k[0][1]) for k in self.walls])
        self.r = np.array([self.pos(k[1]) - self.pos(k[0]) for k in self.walls])
        self.h = np.linalg.norm(self.r, axis=1)
        self.n = self.r / self.h[:, None]
        self.area = np.empty(len(self.walls))
        self.wall_x = np.empty((len(self.walls), 3))
        for n, k in enumerate(self.walls):
            p = np.array(wall[k])
            e1 = np.linalg.svd(self.n[n][None])[2][1]
            e2 = np.cross(self.n[n], e1)
            m = p.mean(0)
            o = np.argsort(np.arctan2((p - m) @ e2, (p - m) @ e1))
            p = p[o]
            self.area[n] = np.linalg.norm(0.5 * np.cross(p - m, np.roll(p, -1, 0) - m).sum(0))
            self.wall_x[n] = 0.5 * (self.pos(k[0]) + self.pos(k[1]))
        self.seams = sorted(seam)
        self.sno = {k: n for n, k in enumerate(self.seams)}
        self.seam_v = np.array([[v[0] for v in k] for k in self.seams])
        self.seam_len = np.array([np.linalg.norm(seam[k][0][1] - seam[k][1][1]) for k in self.seams])
        assert all(len(seam[k]) == 2 for k in self.seams), 'a seam has two ends'
        # the three walls round a seam, run a to b, b to c, c to a, and whether each is run its own way
        self.seam_w = np.empty((len(self.seams), 3), int)
        self.seam_s = np.empty((len(self.seams), 3))
        self.seam_a = np.empty((len(self.seams), 3))               # the triangle's area as an arrow, for that way round
        for n, k in enumerate(self.seams):
            for m in range(3):
                a, b = k[m], k[(m + 1) % 3]
                w, T = self._canon([a, b])
                fwd = w[0] == (a[0], tuple(p - q for p, q in zip(a[1], T)))
                if a[0] == b[0]:                                   # a voxel and its own image: compare the shifts
                    fwd = tuple(p - q for p, q in zip(b[1], a[1])) == tuple(self.wT[self.wno[w]])
                self.seam_w[n, m], self.seam_s[n, m] = self.wno[w], 1 if fwd else -1
            p = [self.pos(v) for v in k]
            self.seam_a[n] = 0.5 * np.cross(p[1] - p[0], p[2] - p[0])

    # ---------------------------------------------------------------------------------------- what walls hold and store
    def coupling(self, rule='gap'):
        """Coupling of each wall, mean 1: 'gap' area over gap, 'area' area, 'alike' all the same."""
        J = {'gap': self.area / self.h, 'area': self.area, 'alike': np.ones(len(self.h))}[rule]
        return J / J.mean()

    def check(self):
        nn = np.einsum('w,wa,wb->ab', self.area * self.h, self.n, self.n) / self.vol
        arrows = np.zeros((self.N, 3))
        np.add.at(arrows, self.wi, self.area[:, None] * self.n)
        np.add.at(arrows, self.wj, -self.area[:, None] * self.n)
        return dict(voxels=self.N, walls_per_voxel=2 * len(self.walls) / self.N, seams_per_voxel=len(self.seams) / self.N,
                    corners_per_voxel=len(self.corners) / self.N, room=float((self.area * self.h).sum() / 3 / self.vol),
                    even=float(abs(nn - np.eye(3)).max()), arrows=float(abs(arrows).max()),
                    euler=self.N - len(self.walls) + len(self.seams) - len(self.corners))


def kelvin():
    return Foam([[0, 0, 0]], np.array([[-1, 1, 1], [1, -1, 1], [1, 1, -1]]) / 2, 'Kelvin')


def kelvin_box(m):
    """The same foam as a box of 2 m^3 voxels."""
    g = np.array(list(itertools.product(range(m), repeat=3)), float)
    return Foam(np.r_[g, g + 0.5], m * np.eye(3), f'Kelvin box {m}')


def weaire_phelan(m=1):
    p = np.array([(0, 0, 0), (.5, .5, .5), (.25, .5, 0), (.75, .5, 0), (0, .25, .5), (0, .75, .5), (.5, 0, .25), (.5, 0, .75)])
    g = np.array(list(itertools.product(range(m), repeat=3)), float)
    return Foam((p[None] + g[:, None]).reshape(-1, 3), m * np.eye(3), 'Weaire and Phelan' + (f' box {m}' if m > 1 else ''))


def middles(f):
    """The middle of every voxel's own room."""
    m, v = np.zeros((f.N, 3)), np.zeros(f.N)
    pts = {}
    for (k, cx) in zip(f.corners, f.corner_x):
        for a, b in itertools.combinations(k, 2):
            w, T = f._canon([a, b])
            pts.setdefault(w, []).append(cx - np.array(T) @ f.cell)
    for n, k in enumerate(f.walls):
        p = np.array(pts[k])
        e1 = np.linalg.svd(f.n[n][None])[2][1]
        e2 = np.cross(f.n[n], e1)
        c = p.mean(0)
        p = p[np.argsort(np.arctan2((p - c) @ e2, (p - c) @ e1))]
        q = np.roll(p, -1, 0)
        for vx in k:
            x0 = f.pos(vx)
            vol = abs(np.cross(p - x0, q - x0) @ (c - x0)) / 6
            m[vx[0]] += (vol[:, None] * ((x0 + p + q + c) / 4 - x0)).sum(0)
            v[vx[0]] += vol.sum()
    return f.x + m / v[:, None], v


def thrown(seed, N=200, even=0, near=0.0):
    """N points thrown at random in a box; 'even' times each point goes to the middle of its own voxel."""
    rng = np.random.default_rng(seed)
    L = N ** (1 / 3)
    p = []
    while len(p) < N:
        y = rng.random(3) * L
        if near and any(np.linalg.norm((y - z + L / 2) % L - L / 2) < near for z in p):
            continue
        p.append(y)
    p = np.array(p)
    for _ in range(even):
        p = middles(Foam(p, L * np.eye(3), 'x'))[0] % L
    return Foam(p, L * np.eye(3), f'without order {seed}, ' + ('evened' if even else 'as thrown'))


# ------------------------------------------------------------------------------------------- hands of a phase pattern

def wrap(a):
    return (a + np.pi) % (2 * np.pi) - np.pi


def hands(f, th):
    """For each seam the whole turns once round, the three steps, and the hand's size."""
    d = f.seam_s * wrap(th[f.wj] - th[f.wi])[f.seam_w]
    return np.rint(d.sum(1) / (2 * np.pi)).astype(int), d, 2 / 3 / np.sqrt(3) * np.sin(d).sum(1)


# ------------------------------------------------------------------------- what charges cost and what currents make
# A wall is a capacitor eps0 A/h, a seam a coil mu0 (triangle between its three voxels' middles)/(its length): the net on
# which light runs in this branch's foam steps. Charges in units of e, energies of e^2/(eps0 d), flux of mu0 d times amperes.

def capacitors(f):
    """The inverse of the net of wall capacitors, and what one charge on one voxel costs in J, others neutral."""
    p = f.area / f.h
    Lap = np.zeros((f.N, f.N))
    np.add.at(Lap, (f.wi, f.wj), -p)
    np.add.at(Lap, (f.wj, f.wi), -p)
    Lap[np.arange(f.N), np.arange(f.N)] = 0
    Lap[np.arange(f.N), np.arange(f.N)] = -Lap.sum(1)
    one = np.ones((f.N, f.N)) / f.N
    Ci = np.linalg.inv(Lap + one) - one
    mad = 2.837297 / (8 * np.pi * f.N ** (1 / 3))                  # the box repeats, on an even background
    return Ci, (np.diag(Ci) / 2 + mad) * UNIT


UNIT = Q * Q / (EPS0 * D)                                          # J


class Coils:
    """Steady currents on the walls and the flux they send through the seams."""

    def __init__(self, f):
        self.f = f
        nw, ns = len(f.walls), len(f.seams)
        curl = np.zeros((ns, nw))
        for k in range(3):
            np.add.at(curl, (np.arange(ns), f.seam_w[:, k]), f.seam_s[:, k])
        self.curl = curl
        self.L = np.linalg.norm(f.seam_a, axis=1) / f.seam_len     # in mu0 d
        grad = np.zeros((nw, f.N))
        np.add.at(grad, (np.arange(nw), f.wj), 1)
        np.add.at(grad, (np.arange(nw), f.wi), -1)
        K = (curl.T / self.L) @ curl + grad @ grad.T               # the second part only fixes what no current feels
        self.K = np.linalg.inv(K + 1e-12 * np.eye(nw)) if f.N > 1 else None

    def flux(self, I):
        """Flux through every seam for wall currents I (columns), in mu0 d times amperes."""
        return self.curl @ (self.K @ I)


# --------------------------------------------------------------------------------------------- search for low levels

_so = os.path.join('/tmp', 'mo_search_%d.so' % os.getuid())
_src = os.path.join(HERE, 'mo_search.c')


def _lib():
    if not os.path.exists(_so) or os.path.getmtime(_so) < os.path.getmtime(_src):
        subprocess.check_call(['gcc', '-O3', '-march=native', '-ffast-math', '-shared', '-fPIC', _src, '-o', _so + '.new', '-lm'])
        os.replace(_so + '.new', _so)
    return ctypes.CDLL(_so)


def neighbours(f, J):
    """Neighbor list: starts, neighbor, coupling, direction outward from the voxel."""
    i = np.r_[f.wi, f.wj]
    j = np.r_[f.wj, f.wi]
    w = np.r_[J, J]
    n = np.r_[f.n, -f.n]
    o = np.argsort(i, kind='stable')
    start = np.searchsorted(i[o], np.arange(f.N + 1))
    return start.astype(np.int32), j[o].astype(np.int32), w[o].astype(float), n[o].astype(float)


def _p(a, t):
    return a.ctypes.data_as(ctypes.POINTER(t))


def lowest(f, J, dim, starts, sweeps, seed=1, hot=1.5):
    """Lowest level found for pointers of 'dim' numbers (1 a sign, 2 a circle, 3 a ball) from many starts.
    Returns the level, the pointers, and all the levels found."""
    lib = _lib()
    start, nb, w, _ = neighbours(f, J)
    best, bs, es = None, None, []
    for k in range(starts):
        s = np.zeros((f.N, 3))
        lib.anneal.restype = ctypes.c_double
        e = lib.anneal(ctypes.c_int(f.N), _p(start, ctypes.c_int), _p(nb, ctypes.c_int), _p(w, ctypes.c_double),
                       ctypes.c_int(dim), _p(s, ctypes.c_double), ctypes.c_int(sweeps), ctypes.c_double(hot),
                       ctypes.c_ulonglong(1000003 * seed + 7919 * k + 1))
        es.append(e)
        if best is None or e < best - 1e-12:
            best, bs = e, s
    return best, bs, np.array(es)


def level(f, J, s):
    return float((J * (s[f.wi] * s[f.wj]).sum(1)).sum())
