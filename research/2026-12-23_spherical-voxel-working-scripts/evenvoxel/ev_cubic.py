"""Added after the lines: the same question on a net of cubes, where four walls meet at each seam and the rings are squares.

Usage: ev_cubic.py
There things that hop without a half unit want every ring wrong if the band is half full (Lieb 1994). The electron brings a half unit, and led round
a square it is turned once over, which is a minus of its own. 64 voxels, eight waves of the box, the sea of one electron with its positron at the
price at which it is light, 6 steps; pairs = 1 on every wall. Energies are pairs a voxel.
"""
import itertools

import numpy as np

from ev_common import SIGMA, save

SIDE = 4
PLACES = list(itertools.product(range(SIDE), repeat=3))
AT = {p: i for i, p in enumerate(PLACES)}


def sea(steps, price, sign, half_unit=True):
    n, out = len(PLACES), []
    for wave in itertools.product((.25, .75), repeat=3):
        q = np.zeros((n, 2, n, 2), complex)
        for p in PLACES:
            for a in range(3):
                far = list(p)
                far[a] += 1
                x = sign[p + (a,)] * (np.exp(2j * np.pi * wave[a]) if far[a] == SIDE else 1)
                far[a] %= SIDE
                i, j = AT[p], AT[tuple(far)]
                step, pair = -steps * np.eye(2), SIGMA[a] * half_unit
                q[j, :, i] += x * (step + pair)
                q[i, :, j] += np.conj(x) * (step - pair)
        q = q.reshape(2 * n, 2 * n) + price * np.eye(2 * n)
        out.append(2 * n * price - np.linalg.svd(q, compute_uv=False).sum())
    return np.mean(out) / n


right = np.ones((SIDE,) * 3 + (3,))
wrong = np.array([[1, (-1) ** p[0], (-1) ** (p[0] + p[1])] for p in PLACES], float).reshape(right.shape)       # every square multiplies to -1
draws = [np.random.default_rng(k).choice([-1., 1.], right.shape) for k in range(8)]
runs = []
for steps in (.2, .5, .85, 1., 1.5):
    r = dict(steps=steps, right=sea(steps, 6 * steps, right), wrong=sea(steps, 6 * steps, wrong), chance=[sea(steps, 6 * steps, d) for d in draws])
    runs.append(r)
    print("steps %.2f of a pair: all rings right %.4f, all wrong %+.4f above it, eight draws of chance signs %+.4f to %+.4f" % (
        steps, r["right"], r["wrong"] - r["right"], min(r["chance"]) - r["right"], max(r["chance"]) - r["right"]), flush=True)
plain = dict(right=sea(1., 0., right, False), wrong=sea(1., 0., wrong, False))
print("steps only, no half unit, half full: all rings right %.4f, all wrong %+.4f above it (steps)" % (plain["right"], plain["wrong"] - plain["right"]))
save("cubic.json", dict(electron=runs, plain=plain))
