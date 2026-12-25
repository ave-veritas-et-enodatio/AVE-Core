"""Q2015 (the very top of the pass in step) and Q2021: the same slide in step if every voxel
jiggles by itself, by u spacings each way. The level is averaged over many draws, the same draws at
every slide.

Usage: sl_jiggle.py draws seed
"""
import sys
import time

import numpy as np

import sl_common as s

draws, seed = int(sys.argv[1]), int(sys.argv[2])
t0 = time.time()
A = 2 ** (1 / 3)
e0 = s.level(*s.halves(1, 0, 3)[:2], (6, 6, 1))
if seed == 0:
    top = [(y, s.level(*s.halves(1, 0, 3, (0.4999 * A, y * A))[:2], (6, 6, 1)) - e0) for y in (0.02, 0.1, 0.2, 0.3, 0.4, 0.48)]
    print("in step, nothing jiggles: the level where the pass is crossed, by the place where it is crossed:",
          "  ".join(f"{y}: {v:.1f}" for y, v in top), "beats a voxel", flush=True)
rng = np.random.default_rng(seed)
SL = [0.0, 0.125, 0.25, 0.375, 0.44, 0.5]
MANY = 2
out = {}
for u in (0.05, 0.1, 0.2, 0.32):
    rows = []
    for _ in range(draws):
        z = u * rng.normal(size=(6 * MANY**2, 3))
        row = []
        for x in SL:
            p, c, _ = s.halves(1, 0, 3, (x * A, 0.05 * A))
            P = np.vstack([p + i * c[0] + j * c[1] for i in range(MANY) for j in range(MANY)])
            C = c.copy()
            C[:2] *= MANY
            row.append(s.level(P + z, C, (1, 1, 1)) / MANY**2)
        rows.append(row)
    r = np.array(rows)
    d = r - r[:, :1]
    out[u] = dict(mean=d.mean(0), err=d.std(0) / np.sqrt(draws), start=(r[:, 0].mean() - e0))
    print(f"jiggle {u}: over the lowest slide, beats a voxel, at {SL} of a repeat:", d.mean(0).round(2), "+-",
          (d.std(0) / np.sqrt(draws)).round(2), f"; the jiggle itself lifts light's noise by {(r[:, 0].mean() - e0) / 6:.2f} a voxel; "
          f"{time.time() - t0:.0f} s", flush=True)
s.save(f"sl_jiggle_{seed}.json", dict(slides=SL, by=out, draws=draws))
