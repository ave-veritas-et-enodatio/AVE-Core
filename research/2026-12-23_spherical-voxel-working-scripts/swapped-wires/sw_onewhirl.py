"""A net whose every step swaps the wires, plainly: the whirl stays, so the net is two copies of one table, one for each whirl. Is an end light in it?

An end can be even or odd in the two wires, so each step counts +1 or -1, and a cut, two steps, counts +1.
Usage: sw_onewhirl.py kelvin 1 | kelvin -1 (rest and three other waves, then all waves) | <seed> (a foam without order with 16 voxels, at rest)"""
import sys

import numpy as np
from scipy.optimize import minimize

import sw_common as sw


def ordered(step):
    net = sw.lp.Net("kelvin", 2)
    pl, f = net.places, net.fold(sw.one_whirl(net.places, 0., step))
    D = np.r_[np.ones(24), -np.ones(24)]
    out = {"balances": {k: len(sw.balances(f.at(q))) for k, q in sw.special(pl).items()}}
    H = f.at()
    prices = np.arange(0, 12, .02)
    least = [np.abs(np.linalg.eigvalsh(H + p * np.diag(D))).min() for p in prices]
    i = int(np.argmin(least))
    out["least weight at rest over all prices, and at which"] = [least[i], prices[i]]
    side = np.abs(pl.wd).max()
    base = 2 * np.pi / side * np.array([[0, 1, 1], [1, 0, 1], [1, 1, 0]])
    waves = np.random.default_rng(2).uniform(size=(300, 3)) @ base
    M = np.array([f.at(k) for k in waves])
    out["price: weight at rest, least level over all waves"] = {}
    for p in np.arange(0, 9.01, .5):
        low = lambda k: np.abs(np.linalg.eigvalsh(f.at(k) + p * np.diag(D))).min()
        first = np.argsort(np.abs(np.linalg.eigvalsh(M + p * np.diag(D))).min(1))[:5]
        ends = [minimize(low, waves[a], method="Nelder-Mead", options={"xatol": 1e-6, "fatol": 1e-10, "maxiter": 220}).fun for a in first]
        out["price: weight at rest, least level over all waves"]["%.1f" % p] = [low(np.zeros(3)), min(ends)]
    return out


def uneven(seed):
    pl = sw.jo.Places(sw.lp.uneven(seed))
    D, out = np.r_[np.ones(pl.n), -np.ones(pl.n)], {}
    for step in (1, -1):
        H = sw.one_whirl(pl, 0., step).at()
        prices = np.arange(0, 10.01, .1)
        least = [np.abs(np.linalg.eigvalsh(H + p * np.diag(D))).min() for p in prices]
        i = int(np.argmin(least))
        out["each step counts %+d: least weight at rest over all prices, and at which" % step] = [least[i], prices[i]]
    return out


if __name__ == "__main__":
    res = ordered(int(sys.argv[2])) if sys.argv[1] == "kelvin" else uneven(int(sys.argv[1]))
    for k, v in res.items():
        print(" ".join(sys.argv[1:]), "|", k, v)
    sw.save("onewhirl_%s.json" % "_".join(sys.argv[1:]), res)
