"""Q2019. The same slide with voxels that may give way: at every slide all bubbles go to the lowest
level they can reach, while the two halves are held at that slide against each other.

The slide goes on in small steps, each from where the last one had settled. So if a wall snaps,
the level falls in one step.

Usage: sl_giveway.py m n repeat way steps waves
       repeat: how many times the common repeat is taken along both directions of the sheet
       way: how far the halves are slid in all, in spacings
"""
import sys
import time

import numpy as np
from scipy.optimize import minimize

import sl_common as s

m, n, many = map(int, sys.argv[1:4])
way, steps, waves = float(sys.argv[4]), int(sys.argv[5]), int(sys.argv[6])
t0 = time.time()
A = 2 ** (1 / 3)
N = m * m + n * n
rep = A / np.sqrt(N)
LAY = 3


def start(u):
    p, c, _ = s.halves(m, n, LAY, u, (0.0, 0.0))
    P = np.vstack([p + i * c[0] + j * c[1] for i in range(many) for j in range(many)])
    up = np.tile(np.arange(2 * LAY).repeat(N) >= LAY, many**2)
    C = c.copy()
    C[:2] *= many
    return P, C, up


def settle(p, cell, up, mesh, rounds=60):
    def f(x):
        q = x.reshape(-1, 3)
        E, g = s.level(q, cell, mesh, slope=True)
        g = np.array(g)
        for half in (up, ~up):
            g[half, :2] -= g[half, :2].mean(0)
        g[:, 2] -= g[:, 2].mean()
        return E, g.ravel()

    r = minimize(f, p.ravel(), jac=True, method="L-BFGS-B", options=dict(maxiter=rounds, maxfun=rounds, ftol=1e-10, maxcor=20))
    return r.x.reshape(-1, 3), r.fun, r.nfev, abs(r.jac).max()


rng = np.random.default_rng(3)
mesh = (waves, waves, 1)
p, cell, up = start((0.0, 0.0))
sheet = N * many**2
shake = 0.01 * rng.normal(size=p.shape)
for half in (up, ~up):
    shake[half] -= shake[half].mean(0)
u0 = np.array([0.03, 0.02]) * rep                                       # off the places of high symmetry
x, c = p + shake, cell.copy()
x[up, :2] += u0
c[2, :2] += u0
x, E, k, g = settle(x, c, up, mesh)
rows = [(0.0, E)]
print(f"{N} stages, {sheet} voxels a sheet, {len(p)} in all: settled at {E / len(p):.3f} beats a voxel ({k} rounds, slope {g:.2g}); "
      f"{time.time() - t0:.0f} s", flush=True)
for i in range(1, steps + 1):
    d = np.array([way / steps, 0.0])
    x = x.copy()
    x[up, :2] += d
    c = c.copy()
    c[2, :2] += d
    x, E, k, g = settle(x, c, up, mesh)
    rows.append((i / steps * way, E))
    if i % max(1, steps // 20) == 0:
        print(f"   slid {i / steps * way:.2f}: {(E - rows[0][1]) / sheet:8.3f} beats a voxel of the sheet; {time.time() - t0:.0f} s", flush=True)
r = np.array(rows)
e = (r[:, 1] - r[0, 1]) / sheet
step = np.diff(e)
print(f"{N} stages: highest {e.max():.3f} beats a voxel of the sheet over the start; largest falls in one step "
      f"{np.sort(-step)[::-1][:4].round(2)}; all falls {-step[step < 0].sum():.2f} over a way of {way}; {time.time() - t0:.0f} s")
s.save(f"sl_giveway_{N}_{many}.json", dict(N=N, sheet=sheet, way=way, rows=r, order=11.7399 * len(p), last=x, cell=c))
