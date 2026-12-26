"""How strong a ring current it takes to make the rows free, and how strong the second line's own is. (Q2119, Q2120)

Usage: rg_tipping.py
Lines count only odd or even. A lit wall costs e(w), a ring in the wrong step 2K(s), so the vacuum's table is
    sum_w e(w) lit(w) - sum_s K(s) X X X   (X lights a wall or puts it out, for the three walls round the seam s).
Two sums of second order, a voxel. Dark: every ring move lights three walls and comes back, -K(s)^2 / (e1 + e2 + e3) for each seam. Liquid: every
wall is lit half the time, -sum K + sum e/2, and e puts the rings round all seams of its wall into the wrong step and back,
-(e/2)^2 / (2 sum of K round the wall). Where they cross is the tipping point.
The numbers of the second line are those of section 9CM (looseends/nl_numbers.py): four strands, the strong push run up from the weight of the
Z, the label as strong as the weak push. There for four ports; here a wall is a capacitor eps0 A / h and a seam a coil mu0 T / s
(T the area of the ring's triangle, s the seam's length), as in version 2.
"""
import math

import numpy as np
from scipy.optimize import brentq, minimize_scalar

from rg_common import JOULE_HOP, save, te
from nl_numbers import run_up, hop

ALPHA = 1 / 137.035999
HALVES = 1.5                                            # hops: two halves, each 3/4 of hbar^2, with an inertia for which a whole unit costs 2 hops


def sums(f, e, K):
    """Dark and liquid, a voxel, for costs e of the walls and holds K of the seams."""
    D = abs(f.d1)                                       # walls -> seams
    dark = -(K ** 2 / (D @ e)).sum() / f.n
    liquid = (-K.sum() + e.sum() / 2 - ((e / 2) ** 2 / (2 * (D.T @ K))).sum()) / f.n
    return dark, liquid


def tipping(f, e, K):
    """By how much all holds can be made smaller until the two sums cross."""
    g = lambda x: np.subtract(*sums(f, e, x * K))       # dark - liquid: more than nought where the liquid lies lower
    xs = np.geomspace(1e-3, 1e2, 400)
    v = np.array([g(x) for x in xs])
    k = np.flatnonzero((v[:-1] < 0) & (v[1:] > 0))
    return brentq(g, xs[k[-1]], xs[k[-1] + 1])


def cubes():
    """The same recipe on cubes: three walls and three seams a voxel, four walls round a seam and four seams round a wall. Exact: K = e/2."""
    return brentq(lambda K: -3 * K ** 2 / 4 - (-3 * K + 1.5 - 3 * .25 / (8 * K)), .3, 1)


def second_line(f, d):
    """Costs of the walls and holds of the seams in hops, for voxels d apart."""
    a3, a2, _, _ = run_up(hop(d))
    light_line = 4 * math.pi * ALPHA / f.store          # e^2 / 2C, C = eps0 (A/h) d, in hops
    light_ring = f.coil / (2 * math.pi * ALPHA)         # (hbar/e)^2 / L, L = mu0 (T/s) d
    strand, label = 2 * ALPHA * a3 * light_ring, 2 * ALPHA * a2 * light_ring
    alone = 3.5 * strand                                # a sixth of a turn on three strands and half a turn on the fourth
    x, y = float(strand[0]), float(label[0])
    share = minimize_scalar(lambda a: x * (3 * (1 - math.cos(a)) + 1 - math.cos(3 * a)) + 2 * y * (1 - math.cos(math.pi - 3 * a)), bounds=(0, math.pi / 2), method="bounded").fun / x
    line = light_line / (ALPHA * a3) * 15 / 8
    with_label = line + light_line / (ALPHA * a2) * 3 / 4
    return dict(a3=a3, a2=a2, light_line=light_line, light_ring=light_ring, strand=strand, wrong=alone, wrong_least=share * strand, line=line, with_label=with_label)


def main():
    f = te.Foam(*te.kelvin(3))
    seams = np.asarray(abs(f.d1).sum(0)).ravel()
    assert f.ns == 12 * f.n and f.nw == 7 * f.n and sorted(set(seams)) == [4, 6]
    out = {"cubes, by the same recipe": cubes()}
    out["walls alike, tipping hold over the cost of a lit wall"] = K1 = tipping(f, np.ones(f.nw), np.ones(f.ns))
    out["by hand"] = brentq(lambda K: -4 * K ** 2 - (-12 * K + 3.5 - (4 / 48 + 3 / 32) / K), .2, .4)
    print("tipping point: cubes %.4f, Kelvin's foam %.4f (by hand %.4f) of a lit wall's cost" % (out["cubes, by the same recipe"], K1, out["by hand"]))
    out["second line"] = []
    for d in (3.5e-29, 1e-30, 1e-31, 1.616255e-35):
        s = second_line(f, d)
        for name, wrong, line in (("strands alone", s["wrong"], s["line"]), ("the dearest choices", s["wrong_least"], s["with_label"])):
            e, K = line + HALVES, wrong / 2
            x = tipping(f, e, K)
            dark, liquid = sums(f, e, K)
            pick = {k: float(v[seams == k][0]) for k, v in ((6, line), (4, line))}
            row = dict(d=d, choice=name, inverse_strong_push=s["a3"], inverse_weak_push=s["a2"], light_line_hops=[float(s["light_line"][seams == k][0]) for k in (6, 4)], light_ring_hops=float(s["light_ring"][0]), strand_hops=float(s["strand"][0]),
                       wrong_ring_hops=float(wrong[0]), line_hops=[pick[6], pick[4]], lit_wall_hops=[pick[6] + HALVES, pick[4] + HALVES], times_the_tipping_point=1 / x,
                       voxel=dict(rings=-float(K.sum() / f.n), lines=float(line.sum() / 2 / f.n), halves=float(HALVES * f.nw / 2 / f.n), rest=liquid + float(K.sum() / f.n) - float(e.sum() / 2 / f.n), in_all=liquid))
            row["voxel_J_at_3.5e-29"] = {k: v * JOULE_HOP for k, v in row["voxel"].items()} if d == 3.5e-29 else None
            out["second line"].append(row)
            print("d = %.3g m, %-19s: 1/strong push %.1f, wrong ring %.1f hops, line %.2f and %.2f hops (six-sided, square), lit wall %.2f and %.2f; %.1f times the tipping point; a voxel: rings %.0f, lines %+.1f, halves %+.1f, rest %+.2f hops" % (
                d, name, s["a3"], wrong[0], pick[6], pick[4], *row["lit_wall_hops"], 1 / x, *(row["voxel"][k] for k in ("rings", "lines", "halves", "rest"))))
            if row["voxel_J_at_3.5e-29"]:
                print("    in joules a voxel:", {k: round(v) for k, v in row["voxel_J_at_3.5e-29"].items()})
    save("tipping.json", out)


if __name__ == "__main__":
    main()
