"""Kelvin's foam, 14 walls to a voxel: what a step is worth if each seam leaves a quarter turn (rows without exclusion), and what the vacuum has in store.

Steps: real and plain (rows with exclusion read from the lines), or i times a sign that turns round with the direction (rows without).
The signs on the walls are the lines' own freedom; two voxels to a cell, all patterns of 14 signs tried.
"""
import itertools
import numpy as np
from scipy.optimize import minimize

eight = np.array(list(itertools.product((-.5, .5), repeat=3)))           # from A to B
six = np.eye(3)                                                         # from A to A, and from B to B


def top(X8, XA, XB, k):
    """largest value of the step table, at waves k (many): A to B real after a turn of all B by a quarter"""
    ab = (np.exp(-1j * k @ eight.T) * X8).sum(-1)
    aa = 2 * (np.sin(k @ six.T) * XA).sum(-1)
    bb = 2 * (np.sin(k @ six.T) * XB).sum(-1)
    return (aa + bb) / 2 + np.sqrt(((aa - bb) / 2) ** 2 + np.abs(ab) ** 2)


rng = np.random.default_rng(1)
grid = rng.uniform(0, 2 * np.pi, (3000, 3)) * np.array([1, 1, 1]) * 2
best = []
E8 = np.exp(-1j * grid @ eight.T)
S6 = 2 * np.sin(grid @ six.T)
sg8 = np.array(list(itertools.product((1, -1), repeat=7)))
sg3 = np.array(list(itertools.product((1, -1), repeat=3)))
for s in sg8:
    X8 = np.r_[1, s]
    ab2 = np.abs(E8 @ X8) ** 2
    for XA in sg3:
        aa = S6 @ XA
        for XB in sg3:
            bb = S6 @ XB
            v = (aa + bb) / 2 + np.sqrt(((aa - bb) / 2) ** 2 + ab2)
            i = int(np.argmax(v))
            best.append((v[i], tuple(X8), tuple(XA), tuple(XB), i))
best.sort(key=lambda b: -b[0])
out = []
for v, X8, XA, XB, i in best[:60]:
    f = lambda k: -float(top(np.array(X8), np.array(XA), np.array(XB), k[None])[0])
    r = minimize(f, grid[i], method="Nelder-Mead", options=dict(xatol=1e-7, fatol=1e-10, maxiter=2000))
    out.append((-r.fun, X8, XA, XB, r.x))
out.sort(key=lambda b: -b[0])
print("patterns tried", len(best), "best top of the step table: %.4f of 14" % out[0][0], "pattern", out[0][1:4], "at wave", np.round(out[0][4], 3))
print("next ones", [round(o[0], 4) for o in out[:12]])
