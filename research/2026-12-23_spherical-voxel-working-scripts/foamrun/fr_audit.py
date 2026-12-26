"""Own second working of the point B1 that an independent check raised on 2026-12-26 against sections 9ZB and 9ZC (its page: independent-audit/block-runs-2026-12-26/CHECK.md).

A random foam has a little more wall in one room and a little less in the next. With each wall weighed by its area, the tie's zero stays put and the rest rate too, but the
wave's beat times (wall area in a given room) is what has to match its motion, so an uneven wall area throws a fast wave off. In long waves only the slow part of that
unevenness counts: P = room of a voxel times s0, where s0 = N |sum S exp(-iqx)|^2 / (sum S)^2 at small q. By the golden rule, for a wave of two parts, whose shares in a hit
fall as (1 + cos) / 2, the share thrown off in a unit of way is s0 k^4 d^3 / (2 pi).

Prints s0 on own foams, the share that law gives for the recorded runs, and the widest voxel for the Crab nebula's electrons. Nothing is stepped in time.
Writes out/audit.json."""
import json
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fr_foam import Foam, thrown                                                                              # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
n = 40000
L = np.full(3, n ** (1 / 3))
rows, count = {}, {}
for seed in (301, 302, 303, 304):
    f = Foam(thrown(n, L, seed), L)
    S = f.surface
    m = np.array([(i, j, k) for i in range(-3, 4) for j in range(-3, 4) for k in range(-3, 4) if (i, j, k) > (0, 0, 0)])
    for v in m:
        q2 = int((v**2).sum())
        if q2 > 9:
            continue
        ph = np.exp(-2j * np.pi / L[0] * (f.x @ v))
        rows.setdefault(q2, []).append(n * abs((S * ph).sum())**2 / S.sum()**2)
        count.setdefault(q2, []).append(abs(ph.sum())**2 / n)
s0 = {q: float(np.mean(rows[q])) for q in sorted(rows)}
flat = np.concatenate([rows[q] for q in rows])
mean, err = float(flat.mean()), float(flat.std() / np.sqrt(len(flat)))
number = float(np.mean(np.concatenate([count[q] for q in count])))
print("s0 by the square of the wave's count round the box:", {q: round(v, 4) for q, v in s0.items()})
print(f"s0 = {mean:.4f} +- {err:.4f} on {len(flat)} long waves of four foams of {n:,}; spread of the number of middles over 9: {number / 9:.4f}")
HBARC = 1.973269804e-7                                                         # eV m
E, WAY = 2.3e15, 4.4e15                                                       # the Crab's fastest electrons, eV; one round in 112 microgauss, m
k = E / HBARC
B = 1.12e-8                                                                    # tesla
print(f"round of a 2.3 PeV electron in 112 microgauss: {2 * np.pi * E / 299792458.0 / B:.2e} m")
d = lambda s, w: float((2 * np.pi / (s * k**4 * w)) ** (1 / 3))
print(f"thrown off once in that round: voxel {d(mean, WAY):.2e} m; once in a sixth of it: {d(mean, WAY / 2 / np.pi):.2e} m; at 4.0e-32 m a hit every {2 * np.pi / (mean * k**4 * (4.0e-32)**3):.1e} m")
json.dump(dict(s0=s0, mean=mean, err=err, number_over_9=number / 9, crab_round=d(mean, WAY), crab_radius=d(mean, WAY / 2 / np.pi)), open(os.path.join(HERE, "out", "audit.json"), "w"), indent=1)
