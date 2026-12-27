"""How sloppy may light be handed on before short waves run ahead (Q2558)? The rule that serves long waves best over the wider reach, plus a change at random that
leaves even fields alone. Its size is counted in sizes of the least change (root of the sum of squares, all three directions).

oz_sloppy.py kind voxels first count     writes out/sloppy_<kind>_<voxels>_<first>.json"""
import json
import os
import sys
from multiprocessing import Pool

import oz_lib as oz                                                                                           # first: it holds numpy to one core each
import numpy as np
from oz_drag import still
from oz_spare import Voxel


def one(job):
    kind, n, seed = job
    x, side = oz.foams(kind, n, 1, seed)[0]
    net = oz.Net(x, side)
    rng = np.random.default_rng(1000 + seed)
    longs = [(0.1 * d, net.light_waves(0.1 * d)) for d in oz.ways(rng, 9)]
    rest = float(np.mean([(1 - W[0][:2] / 0.1) / 0.01 for _, W in longs]))
    i = rng.permutation(n)[0]
    v = Voxel(net, i, 2, longs, still(net))
    S = v.best(1e7)[0]
    least = np.sqrt((v.S0 ** 2).sum())
    clean = n * oz.takes(net, i, v.q, S, longs, 0.9)
    D = net.free_change(i, rng, v.q)
    D *= least / np.sqrt((D ** 2).sum())
    more = n * (oz.takes(net, i, v.q, S + D, longs, 0.9) + oz.takes(net, i, v.q, S - D, longs, 0.9)) / 2 - clean
    return dict(seed=seed, rest=rest, clean=clean, size_of_best=float(np.sqrt((S ** 2).sum()) / least), one_more=more, turns_at=float(np.sqrt(max(rest - clean, 0) / more)))


if __name__ == "__main__":
    kind, n, first, count = sys.argv[1], *map(int, sys.argv[2:5])
    with Pool(4) as pool:
        rows = pool.map(one, [(kind, n, s) for s in range(first, first + count)], chunksize=1)
    json.dump(rows, open(os.path.join(oz.OUT, f"sloppy_{kind}_{n}_{first}.json"), "w"), indent=1)
    m = lambda k: float(np.median([r[k] for r in rows]))
    print(f"{kind}, {count} foams of {n}: at rest {m('rest'):.4f}, the clean rule takes {m('clean'):.4f} at 0.9 and is {m('size_of_best'):.1f} least changes large; "
          f"one least change at random takes {m('one_more'):.2f} more; the sign turns at {m('turns_at'):.3f} of the least change ({[round(r['turns_at'], 3) for r in rows]})")
