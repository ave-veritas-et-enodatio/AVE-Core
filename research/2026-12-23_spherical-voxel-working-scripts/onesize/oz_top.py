"""Does handing on leave the top speed alone (Q2553)? The square of the top speed gained at an inertia of 0.9, for the least changes and the best rule over the near
reach, from smaller and smaller wave numbers: what is left at 0.1 and 0.2 belongs to higher powers of the wave number.

oz_top.py kind voxels first count     writes out/top_<kind>_<voxels>_<first>.json"""
import json
import os
import sys
from multiprocessing import Pool

import oz_lib as oz                                                                                           # first: it holds numpy to one core each
import numpy as np

PAIRS = ((0.1, 0.2), (0.03, 0.06), (0.01, 0.02))


def one(job):
    kind, n, seed = job
    x, side = oz.foams(kind, n, 1, seed)[0]
    net = oz.Net(x, side)
    d = oz.ways(np.random.default_rng(1000 + seed), 1)[0]
    longs = [(0.1 * q, net.light_waves(0.1 * q)) for q in oz.ways(np.random.default_rng(1000 + seed), 6)]
    rules = dict(alike=[net.rule(i) for i in range(n)], energy=[net.rule(i, "energy") for i in range(n)],
                 best=[oz.best_rule(net, longs, i, (0.9,), 1)[:2] + (0,) for i in range(n)])
    rate, u2 = oz.sway(0.9)
    out = {}
    for name, r in rules.items():
        for pair in PAIRS:
            g = []
            for K in pair:
                W = net.light_waves(K * d)
                T = oz.light_turns(net, W, r, K * d)
                g.append(np.mean([oz.second_order(W[0], o, *T[o], rate, (0, 1)) for o in (0, 1)]) * u2 / K ** 2)
            by4 = (g[1] - g[0]) / (pair[1] ** 2 - pair[0] ** 2)
            out[f"{name} {pair[0]}"] = float(g[0] - by4 * pair[0] ** 2)
    return out


if __name__ == "__main__":
    kind, n, first, count = sys.argv[1], *map(int, sys.argv[2:5])
    with Pool(4) as pool:
        rows = pool.map(one, [(kind, n, s) for s in range(first, first + count)], chunksize=1)
    json.dump(rows, open(os.path.join(oz.OUT, f"top_{kind}_{n}_{first}.json"), "w"), indent=1)
    for key in rows[0]:
        v = [r[key] for r in rows]
        print(f"{kind}, {count} foams of {n}, {key} and twice that: square of the top speed gains {np.mean(v):.2e}, largest {max(v, key=abs):.2e}")
