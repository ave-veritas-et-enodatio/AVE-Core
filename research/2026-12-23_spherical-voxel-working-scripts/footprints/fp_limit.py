"""A true upper limit for the vacuum full of rings, on Kelvin's foam. (Q2128; added after the first sums)

Usage: fp_limit.py [cubes on a side, even]
Trial state: the ends of all kinds in their lowest state for walls open by u, times a state of the walls alone. The voxels fall into four
sorts A, B, C, D, none next to its like; A meets 6 B through square walls, 4 C and 4 D through six-sided ones. The walls' state is a product
of stars: A with all its 14 walls, B with its 8 to C and D, C with its 6 to D. In each star the halves on the middle voxel turn against each
other as in the lowest state of star(). A half at the far side of a wall stands in no fixed way to any other, so it costs its 3/4 A and no
more. Ends of one kind that share a voxel do not turn at random against each other, since they exclude, and that is counted as well; a price
holds 3/4 A for each of them. The energy of such a state is worked out in full, so the true lowest level lies under it or at it.
"""
import sys

import numpy as np

from fp_common import KINDS, Sea, foam, save
from fp_dark import dark
from fp_full import star


def sorts(f):
    """A, B, C, D as 0 to 3 for the voxels of Kelvin's foam."""
    a = f.side / round((f.n / 2) ** (1 / 3))            # side of one cube
    x = np.round(2 * (f.x if hasattr(f, "x") else f.pts) / a).astype(int)
    x = x - x[0]
    odd = x[:, 0] % 2
    return 2 * odd + ((x.sum(1) - 3 * odd) // 2) % 2


def limit(sea, E, N, A, rounds=12):
    f, s = sea.f, sorts(sea.f)
    square = np.diff(f.d1.tocsc().indptr) == 4
    low = np.minimum(s[sea.i], s[sea.j])                # the star that a wall belongs to
    groups = {"A square": (low == 0) & square, "A six": (low == 0) & ~square, "B six": low == 1, "C square": low == 2}
    count = {k: int(g.sum()) for k, g in groups.items()}
    assert count == {"A square": 6 * f.n // 4, "A six": 8 * f.n // 4, "B six": 8 * f.n // 4, "C square": 6 * f.n // 4}
    u = {k: .97 for k in groups}
    for _ in range(rounds):
        per_wall = sum(u[k] * g for k, g in groups.items())
        slope = sea.pull(E, per_wall)
        field = {k: -N * float(slope[g].mean()) for k, g in groups.items()}
        new, cost = {}, 0.
        for ns, names in (((6, 8), ("A square", "A six")), ((8,), ("B six",)), ((6,), ("C square",))):
            level, X = star(ns, [2 * field[k] for k in names], [field[k] for k in names], A)
            cost += level - sum(n * field[k] * (1 - x) for n, k, x in zip(ns, names, X))
            new.update(zip(names, X))
        moved = max(abs(new[k] - u[k]) for k in u)
        u = new
        if moved < 1e-7:
            break
    per_wall = sum(u[k] * g for k, g in groups.items())
    ends = N * sea.level(E, per_wall) / f.n
    number = (sea.level(E + 1e-3, per_wall) - sea.level(E - 1e-3, per_wall)) / 2e-3 / f.n                                 # ends of one kind, a voxel
    share = N * A * (3 * float(sea.halves(E, np.zeros(1), per_wall)[0]) - .75 * number)
    return dict(ends_of_one_kind_that_share=share, number_of_ends=number, price=E, kinds=N, hop=A, ends=ends, halves_cost=cost / 4, upper_limit=ends + cost / 4 + share, openness=u, field=field,
                mean_strength=float(2 * (per_wall * sea.t).sum() / f.n), plain_product=N * sea.level(E) / f.n + 5.25 * A)


if __name__ == "__main__":
    m = int(sys.argv[1]) if len(sys.argv) > 1 else 2
    out = []
    for by_area in (False, True):
        sea = Sea(foam("kelvin", m), by_area, mesh=4 if m == 2 else 2)
        for E in (14., 13.59 if by_area else 13.55, 13.):
            r = limit(sea, E, KINDS, sea.hop)
            r.update(by_area=by_area, voxels=sea.n, dark=dark(sea, E, KINDS, sea.hop)["best"])
            out.append(r)
            print("walls", "by area" if by_area else "alike  ", "price %.2f: plain product %.3f, upper limit %.3f (ends %.3f, halves %.3f, ends that share %.3f), dark %.3f, difference %+.3f; strengths there %.3f" % (
                E, r["plain_product"], r["upper_limit"], r["ends"], r["halves_cost"], r["ends_of_one_kind_that_share"], r["dark"], r["upper_limit"] - r["dark"], r["mean_strength"]), {k: round(v, 4) for k, v in r["openness"].items()}, flush=True)
    save("limit_%d.json" % m, out)
