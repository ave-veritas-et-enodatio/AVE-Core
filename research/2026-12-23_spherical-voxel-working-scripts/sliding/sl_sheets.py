"""Q2015 to Q2017. Two halves of a body-centered foam slide over each other, in step or turned.

The level is taken on an even grid of slides over one repeat of the slide, 1.26 spacings in step and
1.26 / sqrt(N) if the halves are turned so that N voxels of a sheet make the common repeat. The grid
stands a little off the places of high symmetry, where many walls open at the same point.
What is left: the lowest pass on the way from the lowest place to the same place one repeat on.

Usage: sl_sheets.py m n steps layers waves
"""
import heapq
import sys
import time

import numpy as np

import sl_common as s

m, n, steps, layers, waves = map(int, sys.argv[1:6])
t0 = time.time()
A = 2 ** (1 / 3)
N = m * m + n * n
rep = A / np.sqrt(N)


def lowest_pass(E):
    """Over all ways from the lowest place to a copy of itself one repeat on, the lowest top."""
    k = len(E)
    i0 = np.unravel_index(E.argmin(), E.shape)
    best = {(*i0, 0, 0): E[i0]}
    heap = [(E[i0], (*i0, 0, 0))]
    while heap:
        top, (i, j, a, b) = heapq.heappop(heap)
        if (i, j) == i0 and (a, b) != (0, 0):
            return top
        if top > best[(i, j, a, b)]:
            continue
        for di, dj in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            x, y = i + di, j + dj
            z = (x % k, y % k, a + x // k, b + y // k)
            if max(abs(z[2]), abs(z[3])) > 1:
                continue
            t = max(top, E[z[0], z[1]])
            if t < best.get(z, np.inf):
                best[z] = t
                heapq.heappush(heap, (t, z))


E = np.empty((steps, steps))
small = []
for i in range(steps):
    for j in range(steps):
        u = ((i + 0.37) / steps * rep, (j + 0.21) / steps * rep)
        p, c, _ = s.halves(m, n, layers, u, (0.137, 0.061))
        net = s.shape(p, c)
        E[i, j] = s.level(p, c, (waves, waves, 1), net=net)
        small.append(net["ne"])
top = lowest_pass(E)
order = s.level(*s.halves(1, 0, 4)[:2], (8, 8, 1)) / 8                  # a voxel in good order
out = dict(m=m, n=n, N=N, layers=layers, waves=waves, steps=steps, low=E.min(), left=(top - E.min()) / N,
           span=(E.max() - E.min()) / N, spread=E.std() / N, whole=top - E.min(), contacts=[min(small), max(small)],
           mean=(E.mean() - 2 * layers * N * order) / N, E=E)
s.save(f"sl_sheets_{N}_{layers}_{waves}_{steps}.json", out)
print(f"{N:3d} stages ({2 * layers * N} voxels, {waves}x{waves} waves, {steps}x{steps} slides): left for each voxel {out['left']:.4g}, for the "
      f"whole repeat {out['whole']:.4g}; highest less lowest {out['span']:.4g}; spread {out['spread']:.3g}; mean over good order, both planes, "
      f"{out['mean']:.2f}; contacts {min(small)} to {max(small)}; {time.time() - t0:.0f} s", flush=True)
