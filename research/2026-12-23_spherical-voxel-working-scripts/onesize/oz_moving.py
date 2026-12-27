"""Light and a plain wave on foams whose voxels tremble (Q1465 to Q1467 for held values, Q2553 to Q2555, Q2557 and Q2558 for values handed on).

For each foam: the slowing at rest, and by the sum of second order what trembling adds to the square of the top speed and takes off the slowing, for values held,
handed on by the least change (counted alike, counted in energy). Three directions, both ways of swinging, two wave numbers (0.1 and 0.2) to part the top speed
from the slowing. The best rule there is: oz_best.py.

oz_moving.py kind voxels first count     writes out/moving_<kind>_<voxels>_<first>.json"""
import json
import os
import sys
import time
from multiprocessing import Pool

import oz_lib as oz                                                                                           # first: it holds numpy to one core each
import numpy as np

INERTIAS = (0.2, 0.3, 0.45, 0.9, 1.5, 3.0, 6.0, 12.0)
KS = (0.1, 0.2)


def one(job):
    kind, n, seed = job
    x, side = oz.foams(kind, n, 1, seed)[0]
    net = oz.Net(x, side)
    rng = np.random.default_rng(1000 + seed)
    dirs = oz.ways(rng, 3)
    rules = dict(held=None, alike=[net.rule(i) for i in range(n)], energy=[net.rule(i, "energy") for i in range(n)])
    # a change at random that leaves even fields alone, as large as the least change is itself
    size = np.sqrt(np.mean([np.square(r[1]).sum() for r in rules["alike"]]))
    rest = {"light": [], "plain": []}
    g = {}
    for K in KS:
        for d in dirs:
            k = K * d
            W, P = net.light_waves(k), net.plain_waves(k)
            rest["light"].append((K, float(np.mean(W[0][:2]) / K)))
            rest["plain"].append((K, float(P[0][0] / K)))
            for name, r in rules.items():
                T = oz.light_turns(net, W, r, k)
                for M in INERTIAS:
                    rate, u2 = oz.sway(M)
                    v = np.mean([oz.second_order(W[0], o, *T[o], rate, (0, 1)) for o in (0, 1)]) * u2 / K ** 2
                    g.setdefault(("light " + name, M), []).append((K, v))
            for name, h in (("held", False), ("handed", True)):
                T, _ = oz.plain_turns(net, P, h, k)
                for M in INERTIAS:
                    rate, u2 = oz.sway(M)
                    g.setdefault(("plain " + name, M), []).append((K, oz.second_order(P[0], 0, *T[0], rate, (0,)) * u2 / K ** 2))

    def split(rows):
        a, b = (np.mean([v for K, v in rows if K == q]) for q in KS)
        by4 = (b - a) / (KS[1] ** 2 - KS[0] ** 2)
        return a - by4 * KS[0] ** 2, by4
    out = dict(kind=kind, voxels=n, seed=seed, change_size=float(size), miss=max(r[2] for r in rules["alike"] + rules["energy"]))
    at_rest = {}
    for name in rest:
        one_, by = split([(K, v ** 2) for K, v in rest[name]])
        at_rest[name] = -by / (2 * one_)
        out[name + " at rest"] = dict(slowing=at_rest[name], top_speed_squared=one_)
    for (name, M), rows in g.items():
        gain, by4 = split(rows)
        b = at_rest[name.split()[0]]
        out.setdefault(name, {})[str(M)] = dict(gain=gain, taken_off=by4 / 2, slowing=(2 * b - by4) / (2 * (1 + gain)))
    return out


if __name__ == "__main__":
    kind, n, first, count = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
    t0 = time.time()
    with Pool(4) as pool:
        rows = pool.map(one, [(kind, n, s) for s in range(first, first + count)], chunksize=1)
    json.dump(rows, open(os.path.join(oz.OUT, f"moving_{kind}_{n}_{first}.json"), "w"), indent=1)
    mean = lambda f: (np.mean([f(r) for r in rows]), np.std([f(r) for r in rows]) / np.sqrt(max(len(rows) - 1, 1)))
    print(f"{kind}, {count} foams of {n}: at rest light {mean(lambda r: r['light at rest']['slowing'])}, plain {mean(lambda r: r['plain at rest']['slowing'])}; largest miss of a rule {max(r['miss'] for r in rows):.0e}; {time.time() - t0:.0f} s")
    for name in ("light held", "light alike", "light energy", "plain held", "plain handed"):
        for M in INERTIAS:
            q = lambda key: mean(lambda r: r[name][str(M)][key])
            print(f"  {name:13s} inertia {M:5.2f}: top speed squared + {q('gain')[0]:.6f} +- {q('gain')[1]:.6f}, off the slowing {q('taken_off')[0]:.4f} +- {q('taken_off')[1]:.4f}, slowing {q('slowing')[0]:.4f} +- {q('slowing')[1]:.4f}")
