"""Ends in general (Q1610): the end of a guided line, and a plain core in the bulk.

Guided line with a stop band: an end that sends the wave back with the phase theta traps it at the rate cos(theta), for theta between
nought and half a turn, with the reach 1 / sin(theta). Checked on a ladder of coils and capacitors. Core in the bulk: which inner phases trap at all.
"""
import math

import numpy as np
from scipy.linalg import eigh_tridiagonal

from le_lib import BIAS, ME, OWN, VOXEL, angle, save

# ---- a ladder: every node a coil and a capacitor to ground (both one), neighbors joined by capacitors that are small and large in turn
NODES, MEAN = 12001, 0.02                                 # an odd number, so that the far end closes with a large one and traps nothing


def ladder(extra, parted):
    """Rate of the one beat inside the stop band, nought in the middle and one at its edges. `extra` is a capacitor added at the first node,
    `parted` is how far the joining capacitors differ, which is also the width of the stop band over the band's."""
    weak, strong = MEAN * (1 - parted), MEAN * (1 + parted)
    joint = np.where(np.arange(NODES - 1) % 2 == 0, weak, strong)
    middle, gap = 1 + weak + strong, strong - weak
    diag = np.full(NODES, middle)
    diag[0] += extra
    store = eigh_tridiagonal(diag, -joint, eigvals_only=True, select="v", select_range=(middle - gap * (1 - 1e-6), middle + gap * (1 - 1e-6)))
    high, low = 1 / math.sqrt(middle - gap), 1 / math.sqrt(middle + gap)
    return [float((1 / math.sqrt(v) - (high + low) / 2) / ((high - low) / 2)) for v in store]


rows, misses, beyond = {}, {}, {}
for parted in (0.05, 0.02, 0.01):
    here = []
    for extra in (-0.95, -0.8, -0.5, -0.2, 0.0, 0.1, 0.35, 0.6, 0.9):
        found = ladder(extra * MEAN, parted)
        assert len(found) == 1
        # the phase of the same end on an even line at mid-band, counted from the end that gives nought
        theta = math.pi / 2 + 2 * math.atan(extra)
        here.append([extra, math.degrees(theta), math.cos(theta), found[0]])
    rows[str(parted)] = here
    misses[str(parted)] = max(abs(a[2] - a[3]) for a in here)
    beyond[str(parted)] = [len(ladder(extra * MEAN, parted)) for extra in (-3.0, -1.3, 1.3, 3.0)]

# ---- which inner phases of a plain core trap anything
still, share = lambda r: 0.0, {}
for core in (0.3, 0.1, 0.03, 0.01):
    ends = []
    for beat in (-0.99999, 0.99999):
        far = 40 / math.sqrt(1 - beat ** 2)
        ends.append(angle(far, core, -math.atan(math.sqrt((1 - beat) / (1 + beat))), beat, -1, still, lambda r: 1.0))
    share[str(core)] = [abs(ends[1] - ends[0]) / math.pi, 2 / math.pi * core]
voxel = VOXEL / OWN
save("phase", {
    "ladder, by width of the stop band: extra capacitor over the joining one, phase in degrees, cosine of it, rate found": rows,
    "largest miss of the cosine, by width of the stop band": misses,
    "ends beyond the trapping half: trapped waves found": beyond,
    "share of end phases that trap on a guided line": 0.5,
    "plain core, radius in own lengths: share of inner phases that trap, own solver and 2a/pi": share,
    "a voxel's size in own lengths": voxel, "share for it": 2 / math.pi * voxel, "share for 1e-19 m": 2 / math.pi * 1e-19 / OWN,
    "electron over bias, the phase has to be right to this many radians": ME / BIAS,
    "share of all end phases on a guided line that give a rate at or below it": 4 * ME / BIAS / (2 * math.pi)})
