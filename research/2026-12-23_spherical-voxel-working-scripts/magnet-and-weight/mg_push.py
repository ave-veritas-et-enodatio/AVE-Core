"""Added after the lines were worked: the light end pushed through a foam without order, up to nearly its own top speed.

The inertia only says how a slow end answers. Here the levels themselves are taken at a wave number, and held against the law that the
rest energy and the push times the own top speed add as squares.
Usage: mg_push.py <kind> <voxels> <seed> <steps above the balance>. Writes push_<kind>_<voxels>_<seed>.json"""
import sys

import numpy as np
import scipy.sparse as sp

import mg_common as mg

SHARES = (.1, .3, .5, .7, .9, .99)
WAYS = ((1, 0, 0), (0, 1, 0), (0, 0, 1), (1, 1, 1))


def look(kind, n, seed, above):
    foam = mg.foam(kind, n, seed)
    end = mg.End(foam)
    f = mg.balance(end)
    price = (f.price + above) * sp.diags(end.sign)
    E = float(mg.lowest(end.block(end.H0 + price), 2)[0].mean())
    out = {"voxels": foam.n, "rest energy": E, "pushed": []}
    for share in SHARES:
        miss = []
        for way in WAYS:
            w = np.array(way) / np.linalg.norm(way)
            c = np.linalg.norm(w @ f.c)                                         # the own top speed along this way
            k = E / c * share / np.sqrt(1 - share ** 2)
            s = mg.lowest(end.block((end.t.at(k * w, dense=False) + price).tocsc()), 2)[0]
            miss += list(s / np.hypot(E, c * k) - 1)
        out["pushed"].append({"speed over own top speed": share, "energy over the law's, less one: least and largest": [float(min(miss)), float(max(miss))]})
    return out


if __name__ == "__main__":
    a = sys.argv[1:]
    out = look(a[0], int(a[1]), int(a[2]), float(a[3]))
    mg.save("push_%s_%s_%s.json" % tuple(a[:3]), out)
    print(a, out["rest energy"])
    for r in out["pushed"]:
        print("    ", r)
