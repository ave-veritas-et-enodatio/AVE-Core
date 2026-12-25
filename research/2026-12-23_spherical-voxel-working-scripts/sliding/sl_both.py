"""Q2021 with more draws, and added after: jiggle and turn together. Halves in step or turned to
five stages, every voxel jiggling by itself by u spacings each way, the same draws at every slide.
The slides are the lowest place, two in between and the highest one of the stiff halves.

Usage: sl_both.py m n u draws seed
"""
import json
import sys
import time

import numpy as np

import sl_common as s

m, n, u, draws, seed = int(sys.argv[1]), int(sys.argv[2]), float(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5])
t0 = time.time()
A = 2 ** (1 / 3)
N = m * m + n * n
rep = A / np.sqrt(N)
MANY = 2 if N == 1 else 1
if N == 1:
    SL = [(0.0, 0.05), (0.25, 0.05), (0.375, 0.05), (0.5, 0.05)]
    off = (0.0, 0.0)
else:
    d = json.load(open(s.HERE / f"sl_sheets_{N}_3_2_16.json"))
    E = np.array(d["E"])
    order = np.argsort(E.ravel())
    pick = [order[0], order[len(order) // 3], order[2 * len(order) // 3], order[-1]]
    SL = [((i // 16 + 0.37) / 16, (i % 16 + 0.21) / 16) for i in pick]
    off = (0.137, 0.061)
rng = np.random.default_rng(100 + seed)
rows = []
for _ in range(draws):
    z = u * rng.normal(size=(6 * N * MANY**2, 3))
    row = []
    for x, y in SL:
        p, c, _ = s.halves(m, n, 3, (x * rep, y * rep), off)
        P = np.vstack([p + i * c[0] + j * c[1] for i in range(MANY) for j in range(MANY)])
        C = c.copy()
        C[:2] *= MANY
        row.append(s.level(P + z, C) / (N * MANY**2))
    rows.append(row)
r = np.array(rows)
d = r - r[:, :1]
print(f"{N} stages, jiggle {u}, {draws} draws: over the first slide {d.mean(0).round(3)} +- {(d.std(0) / np.sqrt(draws)).round(3)}; {time.time() - t0:.0f} s")
s.save(f"sl_both_{N}_{u}_{seed}.json", dict(N=N, u=u, d=d))
