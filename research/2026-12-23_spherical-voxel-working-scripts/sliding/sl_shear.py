"""Q2020. A foam without order, sheared slowly, all voxels giving way, none jiggling: does it slide
or snap, and what pull does it take?

The cell is sheared by a small step at a time. After each step all voxels go to the lowest level they
can reach. The pull is the slope of the level with the shear.

Usage: sl_shear.py seed voxels steps step
"""
import sys
import time

import numpy as np
from scipy.optimize import minimize

import sl_common as s

seed, n, steps = map(int, sys.argv[1:4])
D = float(sys.argv[4])
t0 = time.time()
sys.path.insert(0, str(s.HERE.parent / "handover"))
import ho_common as h                                                   # noqa: E402

pts, side = h.fn.throw(n, 700 + seed)
cell = side * np.eye(3)


def settle(p, cell, rounds):
    def f(x):
        E, g = s.level(x.reshape(-1, 3), cell, slope=True)
        return E, np.array(g).ravel()

    r = minimize(f, p.ravel(), jac=True, method="L-BFGS-B", options=dict(maxiter=rounds, maxfun=rounds, ftol=1e-10, maxcor=20))
    return r.x.reshape(-1, 3), r.fun


raw = s.level(pts, cell)
x, E = settle(pts, cell, 400)
print(f"foam {seed}: as it fell {raw / n:.3f} beats a voxel, settled {E / n:.3f}; {time.time() - t0:.0f} s", flush=True)
rows = [(0.0, E, E)]
for i in range(1, steps + 1):
    tilt = np.eye(3)
    tilt[2, 0] = D
    x, cell = x @ tilt, cell @ tilt
    before = s.level(x, cell)
    x, E = settle(x, cell, 45)
    rows.append((i * D, before, E))
    if i % 10 == 0:
        print(f"   shear {i * D:.2f}: {(E - rows[0][2]) / n:.4f} beats a voxel over the start; {time.time() - t0:.0f} s", flush=True)
r = np.array(rows)
e = r[:, 2] / n
d = np.diff(e)
half = len(e) // 2
print(f"foam {seed}: steps down of over 0.3 beats in all {(-d * n > 0.3).sum()}, sizes {np.sort(-d * n)[::-1][:6].round(2)}; "
      f"level at the end {e[-1] - e[0]:.3f} a voxel over the start; {time.time() - t0:.0f} s")
s.save(f"sl_shear_{seed}.json", dict(n=n, step=D, rows=r, raw=raw, last=x, cell=cell))
