"""Every step swaps the wires and turns the whirl, both signs are put in by hand, and only one of the two ways to make a pair is open: is one light electron left alone?

That the two ways need not weigh the same, and that one light electron is then possible, was found by the thread "Document the key vacuum framings"; here it
is repeated with this folder's own table. Steps across walls are 1.
Usage: sw_alone.py kelvin <seams ...> (balances at rest, speed, and the lightest thing at any other wave) | <seed> (a foam without order with 16 voxels, at rest)"""
import sys

import numpy as np
from scipy.optimize import minimize, minimize_scalar

import sw_common as sw

ONE = (2., 0.)                      # one way only, with the strength that both have together where they add
PAIRS = (.3, .6, 1., 1.6, 2.5)


def ordered(seams):
    net = sw.lp.Net("kelvin", 2)
    pl, rest = net.places, sw.special(net.places)["rest"]
    side = np.abs(pl.wd).max()
    base = 2 * np.pi / side * np.array([[0, 1, 1], [1, 0, 1], [1, 1, 0]])
    waves = np.random.default_rng(1).uniform(size=(600, 3)) @ base
    same = np.array(np.meshgrid(*[range(-3, 5)] * 3)).reshape(3, -1).T @ base           # all of these are rest again
    away = lambda k: np.linalg.norm(same - k, axis=1).min() > .3
    out = {}
    for seam in seams:
        for pair in PAIRS:
            f, like = (net.fold(sw.turning(pl, 0., s, (1, 1), 1., seam, pair, ONE)) for s in (-1, 1))
            D = np.diag(sw.signs(f.at(rest)))
            M, rows = np.array([f.at(k) for k in waves]), []
            for p, _ in sw.balances(f.at(rest)):
                m, least, most = sw.speeds(f, rest, p)
                if m != 4 or least < 1e-3:
                    continue
                low = lambda k: np.abs(np.linalg.eigvalsh(f.at(k) + p * D)).min() + (0 if away(k) else 9.)
                first = [i for i in np.argsort(np.abs(np.linalg.eigvalsh(M + p * D)).min(1)) if away(waves[i])][:5]
                other = min(minimize(low, waves[i], method="Nelder-Mead", options={"xatol": 1e-5, "fatol": 1e-8, "maxiter": 160}).fun for i in first)
                rows.append({"price": p, "speed": [least, most], "lightest at any other wave": other})
            out["seams %.1f, pair %.1f" % (seam, pair)] = {"four levels, straight": rows, "balances at rest with like signs": len(sw.balances(like.at(rest)))}
            print("seams %.1f pair %.1f:" % (seam, pair), "; ".join("price %.3f speed %.2f next %.3f" % (r["price"], r["speed"][0], r["lightest at any other wave"]) for r in rows) or "none",
                  "| like signs:", len(sw.balances(like.at(rest))), flush=True)
    return out


def uneven(seed, seam=3., pair=.6, around=(.7, 2.1)):
    pl = sw.jo.Places(sw.lp.uneven(seed))
    out = {}
    for sign in (-1, 1):
        H = sw.turning(pl, 0., sign, (1, 1), 1., seam, pair, ONE).at()
        D, seen = sw.signs(H), {}

        def level(p):
            seen[p] = np.sort(np.abs(np.linalg.eigvalsh(H + p * np.diag(D))))
            return seen[p][0]

        grid = np.linspace(*around, 13)
        w = [level(p) for p in grid]
        i = int(np.clip(np.argmin(w), 1, len(grid) - 2))
        minimize_scalar(level, bounds=(grid[i - 1], grid[i + 1]), method="bounded", options={"xatol": 1e-3, "maxiter": 12})
        p = min(seen, key=lambda q: seen[q][0])
        out["extra minus" if sign < 0 else "like signs"] = {"price": p, "least weight at rest": seen[p][0], "levels there": int((seen[p] < seen[p][0] + 1e-6).sum()), "next": seen[p][4]}
    return out


if __name__ == "__main__":
    if sys.argv[1] == "kelvin":
        res = ordered([float(x) for x in sys.argv[2:]])
        sw.save("alone_kelvin_%s.json" % "_".join(sys.argv[2:]), res)
    else:
        res = uneven(int(sys.argv[1]))
        print("foam without order", sys.argv[1], res)
        sw.save("alone_%s.json" % sys.argv[1], res)
