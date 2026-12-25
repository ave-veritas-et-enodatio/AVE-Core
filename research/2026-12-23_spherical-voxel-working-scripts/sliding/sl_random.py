"""Q2018. A foam without order, cut by a plane, its two halves slid over each other, stiff. How far
the level goes up and down, by the number of voxels on the plane.

Usage: sl_random.py L foams first          (a plane of L x L spacings, 4 spacings deep)
"""
import sys
import time

import numpy as np

import sl_common as s

L, foams, first = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
t0 = time.time()
H = 4.0


def throw(cell, n, rng, gap=0.8):
    inv = np.linalg.inv(cell)
    pts = np.empty((0, 3))
    while len(pts) < n:
        x = rng.random(3) @ cell
        d = (pts - x) @ inv
        d = (d - np.round(d)) @ cell
        if len(pts) == 0 or (d * d).sum(1).min() > gap * gap:
            pts = np.vstack([pts, x])
    return pts


rows = []
for f in range(foams):
    rng = np.random.default_rng(1000 * L + first + f)
    cell = np.diag([float(L), float(L), H])
    p = throw(cell, int(L * L * H), rng)
    up = p[:, 2] > H / 2
    E = []
    for i in range(12):
        u = np.array([0.41 * i, 0.23 * i, 0.0])
        q, c = p.copy(), cell.copy()
        q[up] += u
        c[2] += u
        E.append(s.level(q, c))
    rows.append(E)
r = np.array(rows)
sd = r.std(1, ddof=1)
print(f"{L * L} voxels on the plane, {foams} foams: up and down {np.sqrt((sd**2).mean()):.2f} beats in all, +- "
      f"{sd.std() / np.sqrt(2 * foams) if foams > 1 else 0:.2f}; for each voxel {np.sqrt((sd**2).mean()) / L**2:.3f}; {time.time() - t0:.0f} s", flush=True)
s.save(f"sl_random_{L}_{first}.json", dict(plane=L * L, E=r, sd=sd))
