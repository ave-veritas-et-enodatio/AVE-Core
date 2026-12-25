"""Nets of voxels whose walls may turn what crosses them, and what filled levels choose. Used by the other bl_ scripts.

A wall w goes from voxel i to voxel j. Crossing it multiplies by a turn u_w: a number of size one, or for a unit with
two states a rotation. Turns of loops are in whole turns, energies in hops (the mean hop is 1), lengths in mean distances.
"""
import itertools
import os
import sys
from pathlib import Path

for name in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS"):
    os.environ.setdefault(name, "1")
import numpy as np
import scipy.sparse as sp
from scipy.optimize import minimize

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "twoends"))
import te_common as te          # noqa: E402  (foams: voxels, walls, seams, corners)

PAULI = np.array([[[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]]])
UNITS = np.concatenate([np.eye(2, dtype=complex)[None], 1j * PAULI])          # one and the three half turns


class Net:
    """n voxels in a cubic box that goes on without end; loops: rows of +-1 over the walls they cross."""

    def __init__(self, n, side, ends, way, loops, hop, corners=None, along=None):
        self.n, self.side, self.ends, self.way, self.loops, self.hop = n, side, ends, way, loops, hop
        self.corners, self.along, self.level = corners, along, None   # signs out of a corner; a seam's own way; a level for each voxel
        self.width = np.sqrt(2 * (hop**2).sum() / n)
        self.waves = np.array(list(itertools.product((-1, 1), repeat=3))) * np.pi / 2 / side

    def turns(self, phase):
        """The turn round each loop, between minus and plus a half."""
        x = self.loops @ phase / (2 * np.pi)
        return x - np.round(x)

    def poles(self, phase):
        return np.rint(self.corners @ self.turns(phase)).astype(int)


def foam(n, seed):
    f = te.Foam(*te.evened(n, seed))
    a, b = te.seam_ends(f).T
    along = f.middle[b] - f.middle[a]
    along -= f.side * np.round(along / f.side)
    return Net(n, f.side, f.ends, f.way, f.d1, f.crossing(True), f.d2, along)


def crystal(base, m, reach, rings):
    """m^3 cells of side one with the voxels of base; walls between voxels at distance reach; loops of `rings` walls."""
    cells = np.array(list(itertools.product(range(m), repeat=3)))
    pts = (np.array(base)[:, None] + cells[None]).reshape(-1, 3).astype(float)
    n = len(pts)
    ends, way = [], []
    for i in range(n):
        for s in itertools.product((-1, 0, 1), repeat=3):
            d = pts + m * np.array(s) - pts[i]
            for j in np.nonzero(np.abs(np.linalg.norm(d, axis=1) - reach) < 1e-6)[0]:
                v = d[j]
                if tuple(np.round(v, 6)) > (0, 0, 0):
                    ends.append((i, j)), way.append(v)
    ends, way = np.array(ends), np.array(way)
    out = [[] for _ in range(n)]
    for w, (i, j) in enumerate(ends):
        out[i].append((j, w, 1, way[w])), out[j].append((i, w, -1, -way[w]))
    found = {}

    def walk(start, at, off, path):
        for j, w, sg, v in out[at]:
            if path and w == path[-1][0]:
                continue
            o = off + v
            if len(path) == rings - 1:
                if j == start and np.abs(o).max() < 1e-6:
                    key = frozenset(x[0] for x in path + [(w, sg)])
                    if len(key) == rings:
                        found.setdefault(key, path + [(w, sg)])
            elif np.linalg.norm(o) < reach * (rings - len(path) - 1) + 1e-6:
                walk(start, j, o, path + [(w, sg)])

    for s in range(n):
        walk(s, s, np.zeros(3), [])
    rows = [(r, w, sg) for r, p in enumerate(found.values()) for w, sg in p]
    r, w, sg = np.array(rows).T
    loops = sp.csr_matrix((sg.astype(float), (r, w)), shape=(len(found), len(ends)))
    net = Net(n, float(m), ends, way, loops, np.ones(len(ends)))
    net.places = pts
    return net


def cubic(m):
    return crystal([(0, 0, 0)], m, 1, 4)


def four_port(m):
    fcc = [(0, 0, 0), (0, .5, .5), (.5, 0, .5), (.5, .5, 0)]
    return crystal(fcc + [tuple(np.array(p) + .25) for p in fcc], m, np.sqrt(3) / 4, 6)


# ---------------------------------------------------------------- levels and filled levels

def table(net, u, waves):
    """All hops as one table for each wave; u: one number for each wall, or one 2 x 2 table."""
    two = u.ndim == 3
    d = 2 if two else 1
    H = np.zeros((len(waves), net.n * net.n, d, d), complex)
    x = -net.hop * np.exp(1j * waves @ net.way.T)
    vals = x[..., None, None] * (u if two else u[:, None, None])[None]
    where = net.ends[:, 1] * net.n + net.ends[:, 0]
    for k in range(len(waves)):
        np.add.at(H[k], where, vals[k])
    H = H.reshape(len(waves), net.n, net.n, d, d).transpose(0, 1, 3, 2, 4).reshape(len(waves), d * net.n, d * net.n)
    H = H + H.conj().transpose(0, 2, 1)
    if net.level is not None:
        H[:, range(d * net.n), range(d * net.n)] += np.repeat(net.level, d)
    return H


def fill(e, warm):
    """Fill the lower half of all levels; warm smooths the edge a little."""
    s = np.sort(e.ravel())
    h = len(s) // 2
    lo, hi = s[h - 1] - 40 * warm, s[h] + 40 * warm
    for _ in range(60):
        mu = (lo + hi) / 2
        f = 1 / (1 + np.exp(np.clip((e - mu) / warm, -60, 60)))
        lo, hi = (mu, hi) if f.sum() < h else (lo, mu)
    return mu, f


def filled(net, u, waves=None, warm=None):
    """Energy of the filled levels for each voxel and state, and for each wall what the levels would like it to do."""
    waves = net.waves if waves is None else waves
    warm = 0.01 * net.width if warm is None else warm
    e, v = np.linalg.eigh(table(net, u, waves))
    mu, f = fill(e, warm)
    g = np.clip(f, 1e-300, 1 - 1e-16)
    free = (f * e).sum() + warm * (g * np.log(g) + (1 - g) * np.log1p(-g)).sum()
    P = np.einsum("kae,ke,kbe->kab", v, f, v.conj(), optimize=True)
    d = 2 if u.ndim == 3 else 1
    P = P.reshape(len(waves), net.n, d, net.n, d)
    x = -net.hop * np.exp(1j * waves @ net.way.T)
    G = np.einsum("kw,kwab->wab", x, P[:, net.ends[:, 0], :, net.ends[:, 1], :].transpose(1, 0, 2, 3), optimize=True)
    scale = net.n * d * len(waves)
    return free / scale, G / scale, e, mu


def energy(net, u, waves=None):
    """The filled levels' energy for each voxel and state, with a sharp edge."""
    e = np.linalg.eigvalsh(table(net, u, net.waves if waves is None else waves))
    s = np.sort(e.ravel())
    return s[: len(s) // 2].sum() / len(s)


def evenness(net, value):
    return -2 * value / net.width


# ---------------------------------------------------------------- what the filled levels choose

def settle_phases(net, phase, steps=400, waves=None):
    def cost(p):
        val, G, _, _ = filled(net, np.exp(1j * p), waves)
        return val, -2 * np.imag(np.exp(1j * p) * G[:, 0, 0])
    r = minimize(cost, phase, jac=True, method="L-BFGS-B", options=dict(maxiter=steps, maxfun=steps * 2, ftol=1e-13, gtol=1e-8, maxcor=20))
    return r.x, r.fun


def rotation(q):
    q = q / np.linalg.norm(q, axis=1)[:, None]
    return np.einsum("wa,axy->wxy", q, UNITS)


def settle_rotations(net, q, steps=300, waves=None):
    def cost(z):
        q = z.reshape(-1, 4)
        size = np.linalg.norm(q, axis=1)[:, None]
        val, G, _, _ = filled(net, rotation(q), waves)
        g = 2 * np.einsum("axy,wyx->wa", UNITS, G).real
        h = q / size
        return val, ((g - (g * h).sum(1)[:, None] * h) / size).ravel()
    r = minimize(cost, q.ravel(), jac=True, method="L-BFGS-B", options=dict(maxiter=steps, maxfun=steps * 2, ftol=1e-13, gtol=1e-8, maxcor=20))
    return r.x.reshape(-1, 4), r.fun


def cool(net, factor, rng, tries, warm0=0.3, warm1=0.01, start=None):
    """Signs (factor 1) or quarters (factor 1j): first all walls at once, then one wall at a time while it cools."""
    waves = net.waves[net.waves[:, 2] > 0]                       # the opposite waves have the same levels, up to a sign
    s = rng.choice((-1., 1.), len(net.hop)) if start is None else start.copy()
    best = np.inf
    for _ in range(60):
        val, G, _, _ = filled(net, factor * s, waves)
        want = -np.sign((factor * G[:, 0, 0]).real)
        if val > best - 1e-12:
            break
        best, old = val, s
        s = np.where(want == 0, s, want)
    s = old
    now = energy(net, factor * s, waves)
    best, keep = now, s.copy()
    size = np.sqrt(net.hop)                                      # small walls matter less, so they are tried less
    for k in range(tries):
        warm = warm0 * (warm1 / warm0) ** (k / tries)
        w = rng.choice(len(s), p=size / size.sum())
        s[w] *= -1
        new = energy(net, factor * s, waves)
        if new < now or rng.random() < np.exp((now - new) * net.n / warm):
            now = new
            if now < best - 1e-13:
                best, keep = now, s.copy()
        else:
            s[w] *= -1
    return keep, energy(net, factor * keep)


def even_field(net, m, places):
    """Phases of an even field with m = (mx, my, mz) whole turns through the box's three faces."""
    phase = np.zeros(len(net.hop))
    a = places[net.ends[:, 0]]
    b = places[net.ends[:, 1]]
    wrap = np.rint((a + net.way - b) / net.side)                 # the image of j that the wall leads to
    for z in range(3):
        x, y = (z + 1) % 3, (z + 2) % 3
        f = 2 * np.pi * m[z] / net.side**2
        phase += -f * (a[:, y] + net.way[:, y] / 2) * net.way[:, x] + f * net.side * wrap[:, y] * b[:, x]
    return phase
