"""How well can light's fields be handed on at all? Of all rules that leave even fields even, the one that takes least off the slowing (added after the first foams:
the least change takes off far more than light's slowing at rest). Reach 1: a line takes from triangles of its own block. Reach 2: from every triangle of the
blocks that meet at the moved voxel. The rule is the best for an inertia of 0.9 and is then used at every inertia: a rule does not know how heavy a voxel is.
It is fitted on nine directions and tried on three others: on three directions alone the wider rule fits those and no others.
Worked by one big table; reach 2 takes some 6 GB for each voxel of the liquid, so that reach is left to oz_spare.py, which finds the same rule another way.

oz_best.py kind voxels first count reach many     `many` voxels of each foam; writes out/best_<kind>_<voxels>_<first>_<reach>.json"""
import json
import os
import sys
import time
from multiprocessing import Pool

import oz_lib as oz                                                                                           # first: it holds numpy to one core each
import numpy as np
from oz_moving import INERTIAS


def one(job):
    kind, n, seed, reach, many = job
    x, side = oz.foams(kind, n, 1, seed)[0]
    net = oz.Net(x, side)
    rng = np.random.default_rng(1000 + seed)
    longs = [(0.1 * d, net.light_waves(0.1 * d)) for d in oz.ways(rng, 9)]
    others = [(0.1 * d, net.light_waves(0.1 * d)) for d in oz.ways(np.random.default_rng(9000 + seed), 3)]
    rest = np.mean([(1 - W[0][:2] / 0.1) / 0.01 for _, W in longs])
    got, tried = [], []
    for i in rng.permutation(n)[:many]:
        q, S, g = oz.best_rule(net, longs, i, INERTIAS, reach)
        got.append(g)
        tried.append(oz.takes(net, i, q, S, others, 0.9))
    return dict(kind=kind, voxels=n, seed=seed, reach=reach, looked_at=many, slowing_at_rest=float(rest), on_other_directions=n * float(np.mean(tried)),
                best_takes={str(M): n * float(np.mean([g[M][0] for g in got])) for M in INERTIAS},
                least_change_takes={str(M): n * float(np.mean([g[M][1] for g in got])) for M in INERTIAS})


if __name__ == "__main__":
    kind, n, first, count, reach, many = sys.argv[1], *map(int, sys.argv[2:7])
    t0 = time.time()
    with Pool(4) as pool:
        rows = pool.map(one, [(kind, n, s, reach, many) for s in range(first, first + count)], chunksize=1)
    json.dump(rows, open(os.path.join(oz.OUT, f"best_{kind}_{n}_{first}_{reach}.json"), "w"), indent=1)
    mean = lambda f: (np.mean([f(r) for r in rows]), np.std([f(r) for r in rows]) / np.sqrt(max(len(rows) - 1, 1)))
    b = mean(lambda r: r["slowing_at_rest"])
    print(f"{kind}, {count} foams of {n}, {many} voxels each, reach {reach}: slowing at rest {b[0]:.4f} +- {b[1]:.4f}; at 0.9 on directions it was not fitted on it takes "
          f"{mean(lambda r: r['on_other_directions'])[0]:.4f}; {time.time() - t0:.0f} s")
    for M in INERTIAS:
        a, c = mean(lambda r: r["best_takes"][str(M)]), mean(lambda r: r["least_change_takes"][str(M)])
        d = mean(lambda r: r["slowing_at_rest"] - r["best_takes"][str(M)])
        print(f"  inertia {M:5.2f}: the best rule takes {a[0]:.4f} +- {a[1]:.4f}, slowing left {d[0]:.4f} +- {d[1]:.4f}; the least change takes {c[0]:.3f} +- {c[1]:.3f}")
