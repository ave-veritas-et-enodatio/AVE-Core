"""What inertia light itself lends a voxel (Q2556), for values held, handed on by the least change (two ways of counting) and by the best rule of oz_best.py.
The textbook sum for a slow change ("cranking", as in whirl/wh_lib.py): a moving voxel sets off pairs of waves of light and takes them back.

Where a wall nearly vanishes its store does too, and the sum for held values grows without end; so the tiny walls' floor is an argument here.

oz_drag.py kind voxels first count voxels_each reach floor     reach 0: held and the two least changes; writes out/drag_<kind>_<voxels>_<first>_<reach>_<floor>.json"""
import json
import os
import sys
import time
from multiprocessing import Pool

import oz_lib as oz                                                                                           # first: it holds numpy to one core each
import numpy as np


def one(job):
    kind, n, seed, many, reach, oz.LEAST_STORE = job
    x, side = oz.foams(kind, n, 1, seed)[0]
    net = oz.Net(x, side)
    w, X, R = still(net)
    B, CX = R @ X, net.S0[:, None] * X
    rng = np.random.default_rng(1000 + seed)
    longs = [(0.1 * d, net.light_waves(0.1 * d)) for d in oz.ways(rng, 9)] if reach else None
    den = (w[:, None] + w[None, :]) ** -3.0
    root = np.sqrt(np.outer(w, w))
    out = {}
    for i in rng.permutation(n)[:many]:
        C0 = [(X.T * net.dC[:, i, d]) @ X for d in range(3)]
        K0 = [(B.T * net.dK[:, i, d]) @ B for d in range(3)]
        rules = dict(held=None)
        if reach:
            q, S, _ = oz.best_rule(net, longs, i, (0.9,), reach)
            rules = {f"best, reach {reach}": (q, S)}
        else:
            for name in ("alike", "energy"):
                q, S, _ = net.rule(i, name)
                rules[name] = (q, S)
        for name, r in rules.items():
            for d in range(3):
                C, K = C0[d], K0[d]
                if r is not None:
                    q, S = r
                    Y = CX[q["e"]].T @ (S[:, :, d] @ B[q["f"]])
                    C, K = C + Y + Y.T, K + w[:, None] ** 2 * Y + Y.T * w[None, :] ** 2
                out.setdefault(name, []).append(float(0.25 * ((root * C + K / root) ** 2 * den).sum()))
    return out


def still(net):
    """all waves of light without a twist; the even ones and those without any ring sum left out"""
    R = net.ringed(np.zeros(3)).real
    r = 1 / np.sqrt(net.S0)
    W = (np.sqrt(net.K)[:, None] * R) * r
    lam, y = np.linalg.eigh(W.T @ W)
    on = lam > 1e-6
    return np.sqrt(lam[on]), r[:, None] * y[:, on], R


if __name__ == "__main__":
    kind, n, first, count, many, reach = sys.argv[1], *map(int, sys.argv[2:7])
    floor = float(sys.argv[7])
    t0 = time.time()
    with Pool(4) as pool:
        rows = pool.map(one, [(kind, n, s, many, reach, floor) for s in range(first, first + count)], chunksize=1)
    got = {}
    for name in rows[0]:
        v = np.array([np.mean(r[name]) for r in rows])
        every = np.concatenate([r[name] for r in rows])
        ease = np.array([np.mean(1 / np.array(r[name])) for r in rows])      # how lightly a voxel moves: this is what trembling asks for, and tiny walls can't spoil it
        got[name] = dict(mean=float(v.mean()), error=float(v.std() / np.sqrt(max(len(v) - 1, 1))), middle=float(np.median(every)), by_ease=float(1 / ease.mean()),
                         by_ease_error=float(ease.std() / np.sqrt(max(len(v) - 1, 1)) / ease.mean() ** 2), least=float(every.min()))
        print(f"{kind}, {count} foams of {n}, {many} voxels each, floor {floor:g}, {name}: light lends a voxel {got[name]['mean']:.3f} +- {got[name]['error']:.3f} beats/c^2 in the mean, "
              f"{got[name]['by_ease']:.2f} +- {got[name]['by_ease_error']:.2f} by the mean of its inverse, middle value {got[name]['middle']:.2f}, least {got[name]['least']:.2f}; {time.time() - t0:.0f} s")
    json.dump(got, open(os.path.join(oz.OUT, f"drag_{kind}_{n}_{first}_{reach}_{floor:g}.json"), "w"), indent=1)
