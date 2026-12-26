"""From what weight of a voxel on do 24 kinds keep the footprints going? (Q2140, Q2141, Q2143)

Usage: fw_weight.py <alike|area> <ring|stiff|shell|slow|cap|wave> <weights in beats, or inertias for slow, places of the rim for cap, 0 for wave> [kinds]
Kelvin's foam, steps at the cap. In every row the price is the one at which one more electron at rest weighs nothing in the vacuum full of
footprints, and the bare price, less what one more half costs, is that of the dark vacuum too. Beside the lead stand
  by how much section 9PN's two ways of adding up differ for the slow law that ties the halves as firmly, and
  the lead that is left if the count of a voxel with this law is not trusted at all: F lies under every slow law A J (J + 1) plus the most that it
  sticks out over it, so the vacuum full of footprints lies under section 9PN's own sum for that slow law plus that much; the best A is taken.
"""
import sys

import numpy as np

from fw_common import CAP, KINDS, Star, add, balance, dark_vacuum, drawn, halves, law, save, walls_of
from fp_full import full
from ts_balance import Foam

STARS = {}


def weigh(f, F, N=KINDS, tie=None):
    """Both vacua for the law F (in pairs). f: the foam, from ts_balance."""
    hop = f.sea.hop
    A = tie or float(F(np.arange(3))[2] - F(np.arange(3))[1]) / 4
    star = STARS.setdefault((6, 8), None) or Star((6, 8))
    STARS[6, 8] = star
    for _ in range(12):
        E, _, r = f.light(N, hop / A)
        ans = f.answers(E)
        ns, over, shut = walls_of(ans, N)
        assert ns == [6, 8]
        ends = drawn(N * ans.number, int(round(4 * N)))
        h = halves(star, over, shut, F, ends)
        if abs(h["tie"] - A) < 1e-4:
            break
        A = h["tie"]
    out = dict(kinds=N, price=E, bare=E - h["one_more"], one_more=h["one_more"], tie=A, touches_at=hop / A, lit=h["lit"], ends_on_a_voxel=N * ans.number,
               ends=N * ans.level, halves=h["halves"], halves_cost=h["halves_cost"], ends_halves=r["ends_halves"], ends_that_share=r["ends_that_share"], electron=r["electron"])
    out["rings"] = out["ends"] + out["halves"] + out["ends_halves"] + out["ends_that_share"]
    # units on a voxel, walls' and ends' halves by chance
    units = {}
    for a, x in h["chance"].items():
        same = [k for k in range(len(ends)) if k % 2 == a % 2]
        whole = sum(ends[k] for k in same)
        for k in same:
            for b, y in add(a, k).items():
                units[b // 2] = units.get(b // 2, 0.) + x * ends[k] / whole * y
    out["units"] = {j: units[j] for j in sorted(units)}
    d = dark_vacuum(f.sea, out["bare"], F, N)
    out.update({"dark_" + k: v for k, v in d.items()})
    out["margin"] = d["best"] - out["rings"]
    out["margin_J"] = out["margin"] * f.sea.joule
    old = full(ans, N, A)
    out["ways_differ"] = (old["upper_limit"] + old["walls_give"] + old["voxel_gives_all_rounds"] + old["ends_halves_all_rounds"]) - old["second_order"]
    J = np.arange(12)
    lines = []
    for touch in (hop / A) * np.array([.8, 1., 1.25]):
        a = hop / touch
        lines.append((balance(f.answers(out["bare"] + .75 * a), N, a)["rings"] + float((F(J) - a * J * (J + 1)).max()), touch))
    out["by_lines"], out["by_lines_at"] = min(lines)
    out["margin_by_lines"] = d["best"] - out["by_lines"]
    return out


def show(r):
    return "price %.3f (bare %.3f), one more half %.3f, ties like the slow law at %.3f; footprints %.2f, dark %.2f (several walls %.2f): footprints lower by %.2f = %.0f J (the two ways differ by %.2f; by straight lines %.2f); %d in 100 lit; units 0 to 4 at %s in 100" % (
        r["price"], r["bare"], r["one_more"], r["touches_at"], r["rings"], r["dark_best"], r["dark_voxel"], r["margin"], r["margin_J"], r["ways_differ"], r["margin_by_lines"], round(100 * r["lit"]), " ".join("%.0f" % (100 * r["units"].get(j, 0)) for j in range(5)))


if __name__ == "__main__":
    which, kind, xs = sys.argv[1:4]
    N = float(sys.argv[4]) if len(sys.argv) > 4 else KINDS
    f = Foam(which, CAP[which])
    beat = 2 * f.sea.hop
    out = []
    for x in map(float, xs.split(",")):
        g = law(kind, x)
        r = weigh(f, lambda J: beat * g(J), N)
        r.update(walls=which, law=kind, x=x)
        out.append(r)
        print("%-5s %s %5.2f:" % (which, kind, x), show(r), flush=True)
    save("weight_%s_%s_%s_%g.json" % (which, kind, xs.replace(",", "_"), N), out)
