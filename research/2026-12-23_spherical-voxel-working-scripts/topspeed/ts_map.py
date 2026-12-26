"""Where the two free numbers may lie, for one strength of steps. For the picture. (Added after the fixed lines)

Usage: ts_map.py <alike|area> <r>
Kelvin's foam, 24 kinds, prices and sums as in ts_balance.py. Three inertias of a voxel, in hbar d / c: at `floor` its rim runs with light; at
`level` the rings and the dark vacuum are level; at `clear` the rings lie lower by just as much as the two ways of adding up differ.
"""
import sys

import numpy as np

from ts_balance import Foam
from ts_common import KINDS, save

GUESS = {.5: .38, .7: .47, 1.: .6, 1.25: .8, 1.5: 1., 1.75: 1.3, 2.: 1.6}


def root(f, what, a, b):
    """The inertia at which what(row) is nought, by secants in its logarithm."""
    rows = [f.row(KINDS, a), f.row(KINDS, b)]
    for _ in range(7):
        (x, y), (u, v) = [(np.log(z["inertia"]), what(z)) for z in rows[-2:]]
        if abs(v) < 5e-3:
            break
        rows.append(f.row(KINDS, float(np.exp(u - np.clip(v * (u - x) / (v - y), -.4, .4)))))
    return rows[-1]


if __name__ == "__main__":
    which, r = sys.argv[1], float(sys.argv[2])
    f = Foam(which, r)
    floor = f.row(KINDS)
    a = GUESS[min(GUESS, key=lambda x: abs(x - r))]
    level = root(f, lambda z: z["margin"], a, 1.15 * a)
    clear = root(f, lambda z: z["margin"] - z["ways_differ"], 1.5 * a, 1.8 * a)
    keep = ("inertia", "price", "margin", "ways_differ", "units")
    out = dict(walls=which, ratio=r, **{k: {x: z[x] for x in keep} for k, z in dict(floor=floor, level=level, clear=clear).items()})
    print("walls %-5s steps %.3f of a pair: rim runs with light at an inertia of %.3f of hbar d / c, where the rings lie lower by %.2f (two ways differ by %.2f); level at %.3f; lower by as much as the two ways differ at %.3f" % (
        which, r, floor["inertia"], floor["margin"], floor["ways_differ"], level["inertia"], clear["inertia"]))
    save("map_%s_%s.json" % (which, sys.argv[2]), out)
