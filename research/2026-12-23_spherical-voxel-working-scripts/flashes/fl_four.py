"""Q2029 and Q2030. The noise of a phase on a foam of flashes, strewn in three directions of room and time.

Points are strewn in a box that repeats in all four directions, one for each unit of room and time. A
flash is all that lies nearest to one point. Two flashes that touch are tied by the area of their wall
over its gap. The phase at a place is that of the flash it lies in. For each wave K the script gives
R = K^2 times the noise of that wave, which is one in a smooth vacuum, and for a wave k in room the
noise from one moment to a later one, C(t).

Usage: fl_four.py side gap seed      (side^4 points, no two nearer than gap)
"""
import itertools
import json
import sys
import time
from pathlib import Path

import numpy as np
from scipy.linalg import cho_factor, cho_solve
from scipy.spatial import Delaunay, cKDTree

HERE = Path(__file__).resolve().parent
L, gap, seed = int(sys.argv[1]), float(sys.argv[2]), int(sys.argv[3])
t0 = time.time()
rng = np.random.default_rng(seed)
N = L**4


def strewn():
    if gap == 0:
        return rng.random((N, 4)) * L
    pts = np.empty((0, 4))
    while len(pts) < N:
        for x in rng.random((N, 4)) * L:
            if len(pts):
                d = pts - x
                d -= L * np.round(d / L)
                if (d * d).sum(1).min() < gap * gap:
                    continue
            pts = np.vstack([pts, x])
            if len(pts) == N:
                break
    return pts


def center(Q):
    """The point as far from each of k places, in the plane they span."""
    b = Q[:, 1:] - Q[:, :1]
    g = np.einsum("nia,nja->nij", b, b)
    c = np.linalg.solve(g, 0.5 * np.einsum("nii->ni", g)[..., None])[..., 0]
    return Q[:, 0] + np.einsum("ni,nia->na", c, b)


def away(Q, x):
    """The part of x - Q[0] at right angles to what the places Q span, as a unit vector."""
    b = Q[:, 1:] - Q[:, :1]
    w = x - Q[:, 0]
    c = np.linalg.solve(np.einsum("nia,nja->nij", b, b), np.einsum("nia,na->ni", b, w)[..., None])[..., 0]
    w = w - np.einsum("ni,nia->na", c, b)
    return w / np.linalg.norm(w, axis=1)[:, None]


pts = strewn()
M = 1.75                                                                # wider than the largest empty ball
P, T = [], []
for s in itertools.product((-1, 0, 1), repeat=4):
    p = pts + L * np.array(s)
    ok = np.all((p > -M) & (p < L + M), axis=1)
    P.append(p[ok])
    T.append(np.nonzero(ok)[0])
P, T = np.vstack(P), np.concatenate(T)
sim = Delaunay(P).simplices
X = P[sim]
a = X[:, 1:] - X[:, :1]
full = np.abs(np.linalg.det(a)) > 1e-13
sim, X, a = sim[full], X[full], a[full]
cc = X[:, 0] + np.linalg.solve(a, 0.5 * (a * a).sum(-1)[..., None])[..., 0]
keep = np.all((cc >= 0) & (cc < L), axis=1)
sim, X, cc = T[sim[keep]], X[keep], cc[keep]
assert np.linalg.norm(cc - X[:, 0], axis=1).max() < M

# each wall's area over its gap, from signed pieces, and the table of the ties
W = np.zeros((N, N))
even = np.zeros((4, 4))
for tri in itertools.combinations(range(5), 3):
    Qt = X[:, tri]
    ct = center(Qt)
    dual = 0.0
    for o in set(range(5)) - set(tri):
        Q4 = X[:, tri + (o,)]
        c4 = center(Q4)
        h1 = np.einsum("na,na->n", c4 - ct, away(Qt, X[:, o]))
        z = (set(range(5)) - set(tri) - {o}).pop()
        dual = dual + h1 * np.einsum("na,na->n", cc - c4, away(Q4, X[:, z]))
    for i, j in itertools.combinations(range(3), 2):
        e = Qt[:, j] - Qt[:, i]
        ln = np.linalg.norm(e, axis=1)
        h0 = np.einsum("na,na->n", ct - 0.5 * (Qt[:, i] + Qt[:, j]), away(Qt[:, [i, j]], Qt[:, 3 - i - j]))
        w = h0 * dual / 6 / ln
        even += np.einsum("n,na,nb->ab", w, e, e)
        np.add.at(W, (sim[:, tri[i]], sim[:, tri[j]]), w)
W = W + W.T
miss = np.abs(even / L**4 - np.eye(4)).max()
lap = np.diag(W.sum(1)) - W
low = np.linalg.eigvalsh(lap)[:2] if N < 1000 else None
fac = cho_factor(lap + np.ones((N, N)) / N)
print(f"{N} points; ties even to {miss:.1e}; least tie {W[W != 0].min():.1e}; {time.time() - t0:.0f} s", flush=True)

# how many are seen at a moment gives the spacing
rho = {0.0: 1.5965, 0.8: 1.5519}.get(gap)                              # from syncing/sy_strewn.py
d = rho ** (-1 / 3)

# the waves
q = 2 * np.pi / L
top = 48
waves, tags = [], []
for size in (1, 1.5, 2, 2.5, 3, 3.5, 4, 5, 6, 7, 8, 10, 12, 15, 20):
    got = 0
    seen = set()
    while got < 12:
        v = rng.normal(size=4)
        n = tuple(np.round(v / np.linalg.norm(v) * size).astype(int))
        got += 1
        if any(n) and n not in seen and max(map(abs, n)) <= top:
            seen.add(n)
            waves.append(n)
            tags.append(("R", 0, 0))
base = [(2, 2, 1), (2, -2, 1), (1, 2, 2), (-2, 1, 2), (2, 1, -2), (3, 0, 0)]
for b, k in enumerate(base):
    axis = b % 4                                                        # which direction is taken as time
    for m in range(-top, top + 1):
        n = list(k)
        n.insert(axis, m)
        waves.append(tuple(n))
        tags.append(("C", b, m))
waves = np.array(waves)
S2 = np.zeros(len(waves))
rhs = []
many = 200000
tree = cKDTree(pts, boxsize=L)
for half in range(2):
    x = rng.random((many, 4)) * L
    cell = tree.query(x, workers=1)[1]
    pw = [np.exp(-1j * q * x[:, i])[:, None] ** np.arange(top + 1)[None] for i in range(4)]
    F = np.empty((N, len(waves)), complex)
    for c, n in enumerate(waves):
        z = np.ones(many, complex)
        for i in range(4):
            u = pw[i][:, abs(n[i])]
            z = z * (u if n[i] >= 0 else u.conj())
        F[:, c] = (np.bincount(cell, z.real, N) + 1j * np.bincount(cell, z.imag, N)) * L**4 / many
    F -= F.mean(0)
    rhs.append(F)
G = cho_solve(fac, rhs[1].real) + 1j * cho_solve(fac, rhs[1].imag)
S2 = np.einsum("ic,ic->c", rhs[0].conj(), G).real / L**4                # the noise of each wave
K = q * np.linalg.norm(waves, axis=1)
R = K**2 * S2
tag = np.array([t[0] == "R" for t in tags])
size = K[tag] * d
val = R[tag]
order = np.argsort(size)
rows = []
for lo, hi in ((0, .9), (.9, 1.2), (1.2, 1.55), (1.55, 1.9), (1.9, 2.3), (2.3, 2.7), (2.7, 3.2), (3.2, 3.8), (3.8, 4.5), (4.5, 5.2), (5.2, 6.1), (6.1, 7.5), (7.5, 9), (9, 11.5), (11.5, 20)):
    ok = (size >= lo) & (size < hi)
    if ok.any():
        rows.append([size[ok].mean(), val[ok].mean(), val[ok].std() / np.sqrt(ok.sum()), int(ok.sum())])
        print(f"   wave number {rows[-1][0]:6.2f} per spacing: R = {rows[-1][1]:.4f} +- {rows[-1][2]:.4f} ({rows[-1][3]} waves)")

# the noise from one moment to a later one, and the mirror test
chance = []
for b in range(len(base)):
    ok = np.array([t[0] == "C" and t[1] == b for t in tags])
    m = np.array([t[2] for t in tags])[ok]
    s = S2[ok]
    k = q * np.linalg.norm(base[b])
    C = lambda t: (s * np.cos(q * m * t)).sum() / L
    tau = 0.5 * d
    A = np.array([[C(0), C(tau)], [C(tau), C(2 * tau)]])
    ev = np.linalg.eigvalsh(A)
    chance.append([k * d, ev[0] / ev[1], C(0) * 2 * k, C(tau) * 2 * k, C(2 * tau) * 2 * k, C(3 * tau) * 2 * k, C(4 * tau) * 2 * k])
chance = np.array(chance)
print("waves of", np.round(chance[:, 0], 2), "per spacing: least chance over greatest", np.round(chance[:, 1], 4))
print("   noise times 2k at 0, 0.5, 1, 1.5, 2 beat times, mean of the first five:", np.round(chance[:5, 2:].mean(0), 4),
      "| smooth vacuum:", np.round(np.exp(-chance[0, 0] * np.array([0, .5, 1, 1.5, 2])), 4), f"; {time.time() - t0:.0f} s")
(HERE / f"fl_four_{L}_{gap}_{seed}.json").write_text(json.dumps(dict(L=L, gap=gap, seed=seed, d=d, miss=miss, R=rows, chance=chance.tolist()), indent=1) + "\n")
