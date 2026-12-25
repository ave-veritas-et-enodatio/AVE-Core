"""Q2025 to Q2028. A foam of flashes: all that lies nearer to one point than to any other, for points
strewn in all four directions (three of space, and time counted in light's way), one point for each
unit of room and time. A moment is a cut through it. As the cut moves on, the foam one sees changes
only where it passes a corner of the four-way foam; there five cells meet.

Usage: sy_strewn.py side gap seed          (side^4 points, no two nearer than gap)
"""
import itertools
import json
import sys
import time
from pathlib import Path

import numpy as np
from scipy.spatial import Delaunay, cKDTree

HERE = Path(__file__).resolve().parent
L, gap, seed = int(sys.argv[1]), float(sys.argv[2]), int(sys.argv[3])
t0 = time.time()
rng = np.random.default_rng(seed)
N = L**4
if gap == 0:
    pts = rng.random((N, 4)) * L
else:
    pts = np.empty((0, 4))
    while len(pts) < N:
        new = rng.random((N, 4)) * L
        for x in new:
            if len(pts):
                d = pts - x
                d -= L * np.round(d / L)
                if (d * d).sum(1).min() < gap * gap:
                    continue
            pts = np.vstack([pts, x])
            if len(pts) == N:
                break
M = 1.75                                                                # wider than the largest empty ball
P, T = [], []
for s in itertools.product((-1, 0, 1), repeat=4):
    p = pts + L * np.array(s)
    ok = np.all((p > -M) & (p < L + M), axis=1)
    P.append(p[ok])
    T.append(np.nonzero(ok)[0])
P, T = np.vstack(P), np.concatenate(T)
sim = Delaunay(P).simplices
X = P[sim]                                                              # corners x 5 x 4
a = X[:, 1:] - X[:, :1]
full = np.abs(np.linalg.det(a)) > 1e-13                                 # flat ones lie at the outer rim only (tested at the end)
sim, X, a = sim[full], X[full], a[full]
cc = X[:, 0] + np.linalg.solve(a, 0.5 * (a * a).sum(-1)[..., None])[..., 0]
keep = np.all((cc >= 0) & (cc < L), axis=1)                             # each corner once
sim, X, cc = sim[keep], X[keep], cc[keep]
R = np.linalg.norm(cc - X[:, 0], axis=1)
assert R.max() < M, R.max()
n = len(sim)
print(f"{N} points, {n} corners, {n / N:.2f} for each point; largest empty ball {R.max():.2f}; {time.time() - t0:.0f} s", flush=True)

# the way of the five edges out of each corner
A = np.concatenate([X, np.ones((n, 5, 1))], 2)
inv = np.linalg.inv(A)
edge = -np.swapaxes(inv[:, :4, :], 1, 2)                                # corner, the point left out, direction
up = (edge[:, :, 3] > 0).sum(1)
born, opened, shut, gone = [(up == k).sum() for k in (4, 3, 2, 1)]
print(f"corners passed by a cut: {born} voxels come, {gone} go, {opened} walls open by a swap, {shut} shut by one, anything else {n - born - opened - shut - gone}")

# how long a voxel lasts, how many are seen at a moment
dt = cc[:, None, 3] - X[:, :, 3]
hi, lo = np.full(N, -np.inf), np.full(N, np.inf)
np.maximum.at(hi, T[sim], dt)
np.minimum.at(lo, T[sim], dt)
last = hi - lo
rho = last.sum() / L**4                                                 # voxels for each unit of room, at a moment
d = rho ** (-1 / 3)
print(f"seen at a moment: {rho:.4f} voxels for each unit of room, spacing {d:.4f}; a voxel lasts {last.mean() / d:.3f} beat times on the average, "
      f"one in twenty under {np.quantile(last, 0.05) / d:.2f}, one in twenty over {np.quantile(last, 0.95) / d:.2f}; one seen at a moment "
      f"{(last**2).sum() / last.sum() / d:.3f}")
rate = (opened + shut) / L**4 / rho * d
walls_seen = None
print(f"swaps for each voxel and beat time: {rate:.2f}; voxels that come {born / L**4 / rho * d:.3f}")

# how quickly a new wall widens
e3 = edge[up == 3]
which = e3[:, :, 3] > 0
v = (e3[:, :, :3] / e3[:, :, 3:])[which].reshape(-1, 3, 3)
area = 0.5 * np.linalg.norm(np.cross(v[:, 1] - v[:, 0], v[:, 2] - v[:, 0]), axis=1)
wide = np.sqrt(area / (np.sqrt(3) / 4))
print(f"a new wall widens at {np.median(wide):.2f} times light's speed in the middle, one in twenty under {np.quantile(wide, 0.05):.2f}; "
      f"slowest {wide.min():.3f}; under 0.04 of light's speed {np.mean(wide < 0.04):.1e} of {len(wide)}; under light's speed {np.mean(wide < 1):.3f}")


# evenness in the four directions, from signed pieces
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


pairs4 = list(itertools.combinations(range(4), 2))
lines, rings = np.zeros((4, 4)), np.zeros((6, 6))
for tri in itertools.combinations(range(5), 3):
    Qt = X[:, tri]
    ct = center(Qt)
    b1, b2 = Qt[:, 1] - Qt[:, 0], Qt[:, 2] - Qt[:, 0]
    biv = 0.5 * np.stack([b1[:, i] * b2[:, j] - b1[:, j] * b2[:, i] for i, j in pairs4], 1)
    size = np.linalg.norm(biv, axis=1)
    dual = 0.0
    for o in set(range(5)) - set(tri):
        Q4 = X[:, tri + (o,)]
        c4 = center(Q4)
        h1 = np.einsum("na,na->n", c4 - ct, away(Qt, X[:, o]))
        z = (set(range(5)) - set(tri) - {o}).pop()
        h2 = np.einsum("na,na->n", cc - c4, away(Q4, X[:, z]))
        dual = dual + h1 * h2
    rings += np.einsum("n,ni,nj->ij", 0.5 * dual / size, biv, biv)
    for i, j in itertools.combinations(range(3), 2):
        k = 3 - i - j
        e = Qt[:, j] - Qt[:, i]
        ln = np.linalg.norm(e, axis=1)
        mid = 0.5 * (Qt[:, i] + Qt[:, j])
        h0 = np.einsum("na,na->n", ct - mid, away(Qt[:, [i, j]], Qt[:, k]))
        lines += np.einsum("n,na,nb->ab", h0 * dual / 6 / ln, e, e)
lines, rings = lines / L**4, rings / L**4
off = max(np.abs(lines - np.eye(4)).max(), np.abs(rings - np.eye(6)).max())
print(f"evenness: lines {np.diag(lines).round(6)}, rings {np.diag(rings).round(6)}; largest miss {off:.1e}; {time.time() - t0:.0f} s")
(HERE / f"sy_strewn_{L}_{gap}_{seed}.json").write_text(json.dumps(dict(
    L=L, gap=gap, N=N, corners=n, born=int(born), gone=int(gone), opened=int(opened), shut=int(shut), rho=rho, d=d,
    lasts=last.mean() / d, seen=(last**2).sum() / last.sum() / d, swaps=rate, wide=[float(np.quantile(wide, x)) for x in (.05, .25, .5, .75, .95)],
    slow=float(np.mean(wide < 0.04)), slowest=float(wide.min()), many=len(wide), below_light=float(np.mean(wide < 1)), miss=off), indent=1, default=float) + "\n")
