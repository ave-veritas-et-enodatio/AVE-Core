"""24 kinds on foams without order, for a voxel that is harder to turn than hbar d / c. (Q2143)

Usage: fw_foams.py <kelvin|seed> <alike|area> <inertia in hbar d / c>
topspeed/ts_foams.py with steps at Kelvin's cap and any inertia, by the slow law. A shell of 12.4 beats has 2.067 at rest, and at any speed the
right law costs less than the slow one, so what is asked of the footprints here is a little too much. Second: the same with nothing turning at
all, every lit wall at 1.5 hops over the inertia, in both vacua and in the electron's price.
"""
import sys

import numpy as np

from fw_common import CAP, FINE, KINDS, dark, save
from ts_common import Sea, foam
from ts_foams import SHORT, Asked
from ts_still import one_wall


def still(x, A):
    """Asked.sums with nothing turning: every wall by itself, a lit one at e. Level a voxel, and one more electron's level."""
    sea, e, k = x.sea, 1.5 * A, len(x.some)
    walls = 2 * sea.nw / sea.n

    def level(more):
        over = np.array([1 / np.trapezoid(np.exp(KINDS * a(SHORT) + more * b(SHORT)), SHORT) for a, b in zip(x.logs[:k], x.logs1[:k])])
        return KINDS * x.level + more * x.bare / sea.n + walls / 2 * (e / 2 + (over / 2 - np.hypot(over, e) / 2).mean())

    return level(0.), sea.n * (level(.5) - level(-.5))


def weigh(which, by_area, inertia, draw=60, seed=3):
    sea = Sea(foam(which, 3), by_area, CAP["area" if by_area else "alike"])
    A = sea.hop / inertia
    some = np.sort(np.random.default_rng(seed).choice(sea.nw, min(draw, sea.nw), replace=False))
    own = None
    if which == "kelvin":
        corners = np.diff(sea.f.d1.tocsc().indptr)
        some = np.r_[np.flatnonzero(corners == 4)[:3], np.flatnonzero(corners == 6)[:4]]
        own = [np.arange(3), np.arange(3, 7)]
    out = {}
    for turning in (True, False):
        E, slope, rows = sea.light_price() * 1.01, 1.1, []
        for _ in range(6):
            x = Asked(sea, E, some)
            if own:
                x.own_sorts = own
            if turning:
                p = x.sums(KINDS, A, parts=True)
                rings, level = p["rings"], sea.n * (x.sums(KINDS, A, .5) - x.sums(KINDS, A, -.5))
            else:
                rings, level = still(x, A)
            rows.append((E, level))
            if abs(level) < 2e-3:
                break
            if len(rows) > 1:
                slope = np.clip((rows[-1][1] - rows[-2][1]) / (rows[-1][0] - rows[-2][0]), .4, 2.)
            E -= float(np.clip(level / slope, -1., 1.))
        d = dark(sea, E, KINDS, A, draws=3)
        low = d["best"] if turning else sum(one_wall(E, 1.5 * A, KINDS, t) for t in sea.t) / sea.f.n + d["more_walls"] + d["rings"]
        out["turning" if turning else "still"] = dict(price=E, electron=level, rings=rings, dark=low, margin=low - rings, margin_J=(low - rings) * sea.joule)
    return dict(foam=which, by_area=by_area, inertia=inertia, **out)


if __name__ == "__main__":
    which = sys.argv[1] if sys.argv[1] == "kelvin" else int(sys.argv[1])
    r = weigh(which, sys.argv[2] == "area", float(sys.argv[3]))
    a, b = r["turning"], r["still"]
    print("foam %-6s walls %-5s inertia %.3f: price %.3f, footprints %.2f, dark %.2f, footprints lower by %.2f = %.0f J | nothing turning: price %.3f, %.2f, %.2f, lower by %.2f" % (
        which, sys.argv[2], r["inertia"], a["price"], a["rings"], a["dark"], a["margin"], a["margin_J"], b["price"], b["rings"], b["dark"], b["margin"]))
    save("foam_%s_%s_%s.json" % tuple(sys.argv[1:4]), r)
