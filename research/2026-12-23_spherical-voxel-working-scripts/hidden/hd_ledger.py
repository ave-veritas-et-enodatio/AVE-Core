"""What goes in, stays and comes out if one pointer looks after a patch: energies at the row's inner end, own part held. Writes out/ledger.json."""
import json, math, os, sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(HERE, "..", "node"), HERE]
from nd_step import VOLUME                                   # noqa: E402

read = lambda n: json.load(open(os.path.join(HERE, "out", n)))
stiff, sh, half = read("pull_stiff_own.json")["found"], read("pull_shape.json")["found"], read("band.json")["smooth, 2 (the lines)"]["half the weight at KD/v"]
v, xi, out = stiff["speed, hop port lengths"], sh["length over which the direction is forgotten, over K"], {}
for D in (.8, 1.):
    r = stiff["found"][str(D)]
    m, rho = r["leftovers' weight, hops"], 16 * r["stiffness by q"]["0.2"]
    K = half * v / m
    gain = 16 * r["filled levels lower than without the grip, hops a cell and two-part wave"] / 2
    out[D] = {"weight if all pointers were alike, hops": m, "patch, port lengths": K, "voxels in a patch": K ** 3 / (VOLUME / 2), "leftovers weigh, hops": m / 2, "first turn of a slow pointer, hops": v / xi / K,
              "filled levels lower by, hops a voxel and family": gain, "a patch": gain * K ** 3 / (VOLUME / 2), "random pointers cost, hops a patch": sh["cost of a patch in random surroundings"] * rho * K}
    for d, hop in ((3.5e-29, 1.973269804e-16 / 3.5e-29 / v), (1e-31, 1.973269804e-16 / 1e-31 / v)):
        out[D][f"at {d} m, GeV"] = {"hop": hop, "leftover": m / 2 * hop, "to make a pair": m * hop, "first turn": v / xi / K * hop, "given off a voxel and family": gain * hop, "pointers out of step, a voxel": out[D]["random pointers cost, hops a patch"] / out[D]["voxels in a patch"] * hop}
    print(D, json.dumps(out[D], indent=1))
json.dump(out, open(os.path.join(HERE, "out", "ledger.json"), "w"), indent=1)
