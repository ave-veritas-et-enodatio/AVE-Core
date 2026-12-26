"""Which vacuum lies lower, the one full of rings or the dark one? (Q2127, Q2128, Q2129)

Usage: fp_balance.py <alike|area> <steps over pairs> <inertia|kinds>
Kelvin's foam, 54 voxels repeated. For every number of kinds and every inertia the price is the one at which the electron is light in the
vacuum full of rings (fp_full.py, price_there), and the dark vacuum is taken at the same price. Then: with 24 kinds and an inertia hbar d / c,
the parts of both; how many kinds it takes; and at which inertia 24 kinds are just enough. Joules at 3.5e-29 m.
"""
import sys

import numpy as np
from scipy.interpolate import CubicSpline

from fp_common import KINDS, Sea, foam, save
from fp_dark import dark
from fp_full import Answers, full


def crossing(x, y):
    """Where y goes through nought, x rising; nan if it does not."""
    x, y = np.asarray(x, float), np.asarray(y, float)
    for a in range(len(x) - 1):
        if y[a] * y[a + 1] <= 0:
            return float(x[a] - y[a] * (x[a + 1] - x[a]) / (y[a + 1] - y[a]))
    return float("nan")


def main(which, ratio, what):
    sea = Sea(foam("kelvin", 3), which == "area", ratio)
    grid = sea.open_price * np.array([.84, .89, .94, 1.])
    answers = [Answers(sea, E) for E in grid]

    def both(N, inertia):
        A = sea.hop / inertia
        rows = [full(a, N, A) for a in answers]
        there = np.array([r["price_there"] for r in rows])
        E = crossing(grid, grid - there)
        at = lambda y: float(CubicSpline(grid, y)(E))
        out = dict(kinds=N, inertia=inertia, price=E)
        for k in ("ends", "halves_cost", "upper_limit", "walls_give", "voxel_gives", "voxel_gives_all_rounds", "ends_halves_give", "ends_halves_all_rounds", "second_order", "best"):
            out[k] = at([r[k] for r in rows])
        out["openness"] = {str(s): at([r["openness"][s] for r in rows]) for s in rows[0]["openness"]}
        d = dark(sea, E, N, A)
        out.update({"dark_" + k: d[k] for k in ("one_wall", "more_walls", "voxel", "rings", "best")})
        out["margin"] = out["dark_best"] - out["best"]
        out["all_rounds"] = out["upper_limit"] + out["walls_give"] + out["voxel_gives_all_rounds"] + out["ends_halves_all_rounds"]
        out["ways_differ"] = out["all_rounds"] - out["second_order"]
        return out

    joule = sea.joule
    out = dict(walls=which, ratio=ratio, joule=joule, hop=sea.hop)
    show = lambda r: "price %.2f; full of rings: ends %.2f, halves +%.2f, given back %.2f %.2f %.2f, together %.2f; dark %.2f; rings lower by %.2f = %.0f J" % (
        r["price"], r["ends"], r["halves_cost"], r["walls_give"], r["voxel_gives"], r["ends_halves_give"], r["best"], r["dark_best"], r["margin"], r["margin"] * joule)
    print("walls %s, steps %.2f of a pair, a pair %.1f J, a hop %.4f of it" % (which, ratio, joule, sea.hop))
    if what == "inertia":
        out["rows"] = [both(KINDS, x) for x in ((.25, .4, .6, .8, 1., 1.5, 2.5) if ratio == 1 else (.4, .7, 1., 1.5, 2.5))]
    else:
        out["rows"] = [both(N, 1.) for N in (8, 11, 14, 18, 22.5, 24, 30)]
    for r in out["rows"]:
        print("  %4.1f kinds, inertia %.2f: %s" % (r["kinds"], r["inertia"], show(r)), flush=True)
    out["level_at"] = crossing([r[what] for r in out["rows"]], [r["margin"] for r in out["rows"]])
    print("  level at %.2f %s" % (out["level_at"], "of hbar d / c" if what == "inertia" else "kinds"))
    for r in out["rows"]:
        if r["kinds"] == KINDS and r["inertia"] == 1:
            print("  the two ways of summing named beforehand differ by %.2f there, and the second of them has the rings lower by %.2f" % (r["ways_differ"], r["dark_best"] - r["all_rounds"]))
    save("balance_%s_%.2f_%s.json" % (which, ratio, what), out)


if __name__ == "__main__":
    main(sys.argv[1], float(sys.argv[2]), sys.argv[3])
