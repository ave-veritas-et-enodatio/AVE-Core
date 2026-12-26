"""Foams without order: what round trips of one kind bring there, against Kelvin's foam. (Q2130)

Usage: fp_foams.py                         the drive of one kind
       fp_foams.py <kelvin|seed> <0|1>     which vacuum lies lower with 24 kinds, walls alike (0) or by area (1). Added after the fixed lines
Drive: what one voxel gains by round trips of one kind if every wall is lit and dark at once, less what it gains in the dark vacuum, both at
the price at which the electron is light with all walls open, steps as strong as pairs, inertia hbar d / c, each foam with its own speed of
light. Beside it what the halves of the lit walls cost there, and the drive that 24 kinds would need if nothing were given back.
The second use: as in fp_full.py, but the walls are all unlike. Each of 60 walls drawn at random is asked what it costs to turn its sign over
and to be shut. What a wall gives back by not being half lit is worked wall by wall. What a voxel gives back is worked for a voxel whose walls
are all of one mean sort, as many as the foam has on the mean, walls too weak to be lit left out; on Kelvin's foam that is a check against
fp_balance.py.
"""
import sys

import numpy as np
from scipy.interpolate import CubicSpline

from fp_common import KINDS, Sea, foam, save
from fp_dark import dark
from fp_full import star


def drive(which, by_area):
    sea = Sea(foam(which, 3), by_area)
    E = sea.light_price()
    d = dark(sea, E, KINDS, sea.hop, draws=3)
    ring = sea.level(E) / sea.n
    cost = .75 * sea.hop * sea.nw / sea.n
    return dict(foam=which, by_area=by_area, walls_a_voxel=2 * sea.nw / sea.n, price=E, strengths=sea.open_price, hop=sea.hop, joule=sea.joule, rings=ring, dark=d["best"] / KINDS,
                drive=d["best"] / KINDS - ring, halves_cost=cost, enough=KINDS * (d["best"] / KINDS - ring) / cost)


def weigh(which, by_area, draw=60, seed=3):
    sea = Sea(foam(which, 3), by_area)
    A, e, walls = sea.hop, 1.5 * sea.hop, sea.nw / sea.n
    some = np.sort(np.random.default_rng(seed).choice(sea.nw, min(draw, sea.nw), replace=False))
    if which == "kelvin":                               # three square and four six-sided walls to a voxel
        corners = np.diff(sea.f.d1.tocsc().indptr)
        some = np.r_[np.flatnonzero(corners == 4)[:3], np.flatnonzero(corners == 6)[:4]]
    taus = np.r_[0., np.geomspace(5e-3, 2., 11)]
    fine = np.r_[0., np.geomspace(1e-4, 2., 500)]
    light, rows = sea.light_price(), []
    for E in light * np.array([.93, 1.]):
        logs, _ = sea.answers(E, [{w: x} for x in (-1., 0.) for w in some], taus)
        rate = np.array([1 / np.trapezoid(np.exp(KINDS * CubicSpline(taus, y)(fine)), fine) for y in logs])
        # past tau = 2 what is left is under 1 in 1,000 wherever the cost is over 3.5
        over, shut = rate[:len(some)], rate[len(some):]
        alone = over / 2 - np.hypot(over, e) / 2
        strong = over > e                               # a wall that is weaker than that stays mostly dark and has no part in the voxel's sum
        n = int(round(2 * walls * strong.mean()))
        mean_over, mean_shut = 1 / np.mean(1 / over[strong]), 1 / np.mean(1 / shut[strong])
        level, X = star((n,), (mean_over,), (mean_shut,), A)
        own = mean_over / 2 - np.hypot(mean_over, e) / 2
        voxel = level - n * (e / 2 + own)
        m = sea.halves(E, taus)
        m = np.exp(CubicSpline(taus, np.log(m))(fine))
        cost = m[0] / np.trapezoid(m * np.exp(-mean_shut * fine), fine) - mean_shut
        ends = star((n,), (mean_over,), (mean_shut,), A, ends=(KINDS * m[0], cost))[0] - level
        ring = KINDS * sea.level(E) / sea.n
        apart = mean_over / np.hypot(mean_over, e)
        each = over / np.hypot(over, e) - 2 * (apart - X[0]) * strong
        openness = (sea.t[some] * each).sum() / sea.t[some].sum()
        rows.append((E, ring, walls * e / 2, walls * alone.mean(), voxel, ends, dark(sea, E, KINDS, A, draws=2)["best"], light * openness, strong.mean()))
    a, b = np.array(rows)
    f = (a[0] - a[7]) / ((a[0] - a[7]) - (b[0] - b[7]))
    E, ring, cost, alone, voxel, ends, low, _, strong = a + f * (b - a)
    best = ring + cost + alone + voxel + ends
    return dict(foam=which, by_area=by_area, price=E, light_price_all_open=light, ends=ring, halves_cost=cost, walls_give=alone, voxel_gives=voxel, ends_halves_give=ends, best=best, dark=low, share_of_strong_walls=strong,
                margin=low - best, margin_J=(low - best) * sea.joule)


if __name__ == "__main__":
    if len(sys.argv) > 1:
        which = sys.argv[1] if sys.argv[1] == "kelvin" else int(sys.argv[1])
        r = weigh(which, sys.argv[2] == "1")
        print("%-7s %-7s price %.2f; full of rings: ends %.2f, halves +%.2f, given back %.2f %.2f %.2f, together %.2f; dark %.2f; rings lower by %.2f = %.0f J" % (
            "area" if r["by_area"] else "alike", which, r["price"], r["ends"], r["halves_cost"], r["walls_give"], r["voxel_gives"], r["ends_halves_give"], r["best"], r["dark"], r["margin"], r["margin_J"]), flush=True)
        save("foam_%s_%s.json" % (which, "area" if r["by_area"] else "alike"), r)
        sys.exit()
    out = []
    for by_area in (False, True):
        first = None
        for which in ("kelvin", 0, 1, 2, 3, 4):
            r = drive(which, by_area)
            first = first or r
            r["against_kelvin"] = r["drive"] / first["drive"] - 1
            r["against_kelvin_joule"] = r["drive"] * r["joule"] / (first["drive"] * first["joule"]) - 1
            out.append(r)
            print("%-7s %-7s %.2f walls, price %.2f (strengths %.2f), rings %.4f, dark %.4f, drive %.4f = %.1f J (%+.1f in 100, in joules %+.1f); 24 kinds bring %.2f of what the halves cost" % (
                "area" if by_area else "alike", which, r["walls_a_voxel"], r["price"], r["strengths"], r["rings"], r["dark"], r["drive"], r["drive"] * r["joule"], 100 * r["against_kelvin"], 100 * r["against_kelvin_joule"], r["enough"]), flush=True)
    save("foams.json", out)
