"""Which vacuum lies lower with steps at the cap and a voxel's inertia at the floor? (Q2135, Q2136, Q2137, Q2139)

Usage: ts_balance.py <alike|area> <r> floor          24 kinds, the inertia at which the rim runs as fast as light
       ts_balance.py <alike|area> <r> inertia        24 kinds, a row of inertias
       ts_balance.py <alike|area> <r> kinds          inertia hbar d / c, a row of kinds
       ts_balance.py <alike|area> all steps          24 kinds, inertia hbar d / c, a row of r
r is steps over pairs, a number or "cap". Kelvin's foam, 54 voxels repeated. In every row the price is the one at which one more electron at
rest weighs nothing in the vacuum full of rings, its own half with the halves on its voxel counted in (ts_common.balance), and the dark vacuum
is taken at the same price. Three ways of adding up, as in section 9PM: second order; the sum over all rounds; one voxel in full. The margin is
that of the last, and beside it stands by how much the first two differ. Joules at 3.5e-29 m.
"""
import json
import sys

import numpy as np

from ts_common import KINDS, OUT, Sea, WithOneMore, balance, dark, foam, full, save

PARTS = ("ends", "halves", "ends_halves", "ends_that_share", "rings", "electron", "units", "lit", "electron_own_half", "electron_walls_shut", "electron_shares", "electron_steps_lost")


def crossing(x, y):
    x, y = np.asarray(x, float), np.asarray(y, float)
    for a in range(len(x) - 1):
        if y[a] * y[a + 1] <= 0:
            return float(x[a] - y[a] * (x[a + 1] - x[a]) / (y[a + 1] - y[a]))
    return float("nan")


class Foam:
    def __init__(self, which, r):
        self.sea, self.known, self.last = Sea(foam("kelvin", 3), which == "area", r), {}, None
        self.last = 1.01 * self.sea.open_price

    def answers(self, E):
        E = round(E, 7)
        if E not in self.known:
            self.known = {E: WithOneMore(self.sea, E)}
        return self.known[E]

    def light(self, N, inertia, to_floor=False):
        """The price at which the electron is light, found step by step, and with it, if asked, the inertia at which the rim runs with light."""
        E, slope, before = self.last, 1.1, None
        for _ in range(14):
            r = balance(self.answers(E), N, self.sea.hop / inertia)
            floor = .5 * np.sqrt(r["units"])
            if abs(r["electron"]) < 1e-4 and (not to_floor or abs(floor - inertia) < 1e-4):
                self.last = E
                return E, inertia, r
            if before and not to_floor and abs(E - before[0]) > 1e-6:
                slope = (r["electron"] - before[1]) / (E - before[0])
            before = E, r["electron"]
            if slope < .2:
                break
            E -= float(np.clip(r["electron"] / slope, -1., 1.))
            inertia = floor if to_floor else inertia
        return float("nan"), inertia, r

    def row(self, N, inertia=None):
        E, inertia, r = self.light(N, inertia or 1., inertia is None)
        A = self.sea.hop / inertia
        out = dict(kinds=N, inertia=inertia, hop=A, ratio=self.sea.ratio, price=E)
        if not np.isfinite(E):
            return out
        out.update({k: r[k] for k in PARTS}, openness=r["openness"])
        old = full(self.answers(E), N, A)
        second = old["second_order"] + r["ends_that_share"]
        rounds = old["upper_limit"] + old["walls_give"] + old["voxel_gives_all_rounds"] + old["ends_halves_all_rounds"] + r["ends_that_share"]
        d = dark(self.sea, E, N, A)
        out.update({"dark_" + k: d[k] for k in ("one_wall", "more_walls", "voxel", "rings", "best")})
        out.update(margin=d["best"] - r["rings"], margin_second_order=d["best"] - second, margin_all_rounds=d["best"] - rounds, ways_differ=rounds - second,
                   rim=float(.5 * np.sqrt(r["units"]) / inertia))
        out["margin_J"] = out["margin"] * self.sea.joule
        return out


def show(r):
    if not np.isfinite(r["price"]):
        return "%4.1f kinds, inertia %.3f: no price at which the electron is light" % (r["kinds"], r["inertia"])
    return "%4.1f kinds, inertia %.3f: price %.3f, rings %.2f, dark %.2f: rings lower by %.2f = %.0f J (second order %.2f, all rounds %.2f, these differ by %.2f); J(J+1) %.2f, rim at %.3f of light" % (
        r["kinds"], r["inertia"], r["price"], r["rings"], r["dark_best"], r["margin"], r["margin_J"], r["margin_second_order"], r["margin_all_rounds"], r["ways_differ"], r["units"], r["rim"])


if __name__ == "__main__":
    which, r, what = sys.argv[1:]
    r = json.loads((OUT / "cap.json").read_text())[which]["cap"] if r == "cap" else 1. if r == "all" else float(r)
    f = Foam(which, r)
    print("walls %s, steps %s of a pair, a pair %.1f J, a hop %.4f of it" % (which, "in a row" if what == "steps" else "%.4f" % r, f.sea.joule, f.sea.hop))
    if what == "floor":
        rows = [f.row(KINDS)]
    elif what == "inertia":
        rows = [f.row(KINDS, x) for x in (1., .8, .7, .6, .5, .4)][::-1] + [f.row(KINDS, 2.)]
    elif what == "steps":
        rows = [Foam(which, x).row(KINDS, 1.) for x in (.5, .7, 1., 1.25, 1.5, 1.75, 2.)]
    else:
        rows = [f.row(N, 1.) for N in (24, 22.5, 20, 18, 16, 14, 11)][::-1]
    for x in rows:
        print("  " + ("r %.2f, " % x["ratio"] if what == "steps" else "") + show(x), flush=True)
    out = dict(walls=which, ratio=r, joule=f.sea.joule, hop=f.sea.hop, rows=rows)
    if what != "floor":
        good = [x for x in rows if np.isfinite(x["price"])]
        for k in ("margin", "margin_second_order", "margin_all_rounds"):
            out["level_" + k] = crossing([x["ratio" if what == "steps" else what] for x in good], [x[k] for x in good])
        print("  level at %.2f %s in full; second order %.2f, all rounds %.2f" % (out["level_margin"], dict(inertia="of hbar d / c", kinds="kinds", steps="steps over pairs")[what], out["level_margin_second_order"], out["level_margin_all_rounds"]))
    save("balance_%s_%s_%s.json" % (which, sys.argv[2], what), out)
