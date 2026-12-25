"""Added after Q2016 had failed: how many stages it takes. If two halves are turned by a small angle
every patch of the plane is in step by itself, at its own stage, and the N stages of one repeat are
spread evenly over the slide in step. So what is left for N stages follows from the level in step:
its mean over an even grid of N slides, as that grid is moved.

Usage: sl_stages.py            (the level in step on 96 x 96 slides, a quarter of them worked)
"""
import time

import numpy as np

import sl_common as s

t0 = time.time()
A = 2 ** (1 / 3)
K = 96
q = np.empty((K // 2, K // 2))
e0 = s.level(*s.halves(1, 0, 3)[:2], (4, 4, 1))
for i in range(K // 2):
    for j in range(i + 1):
        u = ((i + 0.5) / K * A, (j + 0.5) / K * A)
        q[i, j] = q[j, i] = s.level(*s.halves(1, 0, 3, u)[:2], (4, 4, 1)) - e0
e = np.block([[q, q[:, ::-1]], [q[::-1], q[::-1, ::-1]]])
print(f"in step: mean {e.mean():.2f} beats a voxel, highest {e.max():.1f}; {time.time() - t0:.0f} s", flush=True)
line = e[:, 0]
half = np.nonzero(line > 0.5 * line.max())[0]
print("along the easiest way (beats a voxel, every 1/24 of the slide):", line[::4].round(1))
rows = []
for M in (1, 2, 3, 4, 6, 8, 12, 16, 24, 32):
    step = K // M
    f = e.reshape(M, step, M, step).mean((0, 2))
    rows.append((M * M, f.max() - f.min(), (f.max() - f.min()) * M * M, f.std()))
    print(f"{M * M:5d} stages: highest less lowest {rows[-1][1]:.4f} beats a voxel, {rows[-1][2]:.1f} for the whole repeat; spread {rows[-1][3]:.4f}")
s.save("sl_stages.json", dict(e=e, rows=rows))
