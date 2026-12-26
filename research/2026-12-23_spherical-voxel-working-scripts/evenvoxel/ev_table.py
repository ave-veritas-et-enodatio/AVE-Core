"""All lines Q2145 to Q2149 in one table, from the files in out/ (or the folder in EV_OUT).

Usage: ev_table.py [short]
"""
import json
import sys
from collections import defaultdict

import numpy as np

from ev_common import OUT, load
from ev_twostates import table as twostates

PAIR = dict(alike=194., area=199.)                      # joules for a pair on the mean wall, voxels 3.5e-29 m wide


def files(pattern):
    return [json.loads(p.read_text()) for p in sorted(OUT.glob(pattern))]


def exact():
    print("Q2145, all levels against those of free ends with each wall open, turned over or shut (pairs):")
    for name, what in (("two", "two voxels"), ("seam", "three round a seam"), ("corner", "four round a corner")):
        for r in load("exact_%s.json" % name):
            print("   %-20s steps %.2f, price %.1f: %6d levels, apart by at most %.0e; walls lit in the lowest state %s of the time" % (
                what, r["steps"], r["price"], r["levels"], r["off"], ", ".join("%.6f" % x for x in sorted(set(np.round(r["lit"], 6))))))


def together(net):
    out = defaultdict(list)
    for r in files("search_%s_*.json" % net):
        out[r["voxels"], r["foam"], r["by_area"], round(r["steps"], 3)].append(r)
    return out


def searches(net, steps):
    for (voxels, which, area, r), runs in sorted(together(net).items(), key=lambda x: (x[0][0], x[0][3], str(x[0][1]) != "kelvin", str(x[0][1]), x[0][2])):
        if steps is not None and (r in (.85, .849)) != (steps == "cap"):
            continue
        low = [(x["lowest_wrong"], x["wrong_rings_there"]) for x in runs if x["lowest_wrong"] is not None]
        ends = [y[:2] for x in runs for y in x["all"]]
        each = [voxels * a / b for a, b in ends if b]
        print("   %d voxels, foam %-6s %-5s steps %.3f: %3d starts, %3d end without a wrong ring, %3d with some; lowest of those %+.4f a voxel (%d wrong rings), lowest of all %+.0e; a wrong ring costs %.3f to %.3f; one link turned over %.4f to %.4f; random signs %+.3f, at least %+.3f" % (
            voxels, which, "area" if area else "alike", r, len(ends), sum(b == 0 for _, b in ends), sum(b > 0 for _, b in ends), *min(low), min(a for a, _ in ends),
            min(each), max(each), min(x["one_link"][0] for x in runs), max(x["one_link"][1] for x in runs), np.mean([x["chance"][0] for x in runs]), min(x["chance"][1] for x in runs)))


def repeating(steps):
    for r in sorted(files("repeats_*.json"), key=lambda r: (r["steps"], r["by_area"])):
        if (round(r["steps"], 3) in (.85, .849)) != (steps == "cap"):
            continue
        c = r["cells"][0]
        print("   Kelvin's foam, %-5s steps %.3f, cell %-9s: %4d patterns, level %.5f a voxel, the lowest with wrong rings %+.4f (%d a cell), the highest %+.3f" % (
            "area" if r["by_area"] else "alike", r["steps"], "one" if c["cell"] is None or c["cell"] == "one" else "".join(map(str, c["cell"])) if isinstance(c["cell"], list) else c["cell"],
            c["patterns"], c["level"], *c["lowest_wrong"][0], c["highest"]))


def cells(*nets):
    for r in files("cells_*.json"):
        if r["net"] not in nets:
            continue
        print("   Kelvin's foam, 16 voxels, %-5s %-5s steps %.3f, cell %s: %4d patterns, level %.5f a voxel, the lowest with wrong rings %+.4f (%d a cell), the highest %+.3f" % (
            r["net"], "area" if r["by_area"] else "alike", r["steps"], r["cell"], r["patterns"], r["level"], *r["lowest_wrong"][0], r["highest"]))


def cubic():
    x = load("cubic.json")
    for r in x["electron"]:
        print("   net of cubes, 64 voxels, steps %.2f: level %.4f a voxel, all rings wrong %+.4f, chance signs %+.4f to %+.4f" % (
            r["steps"], r["right"], r["wrong"] - r["right"], min(r["chance"]) - r["right"], max(r["chance"]) - r["right"]))
    print("   the same net, things that hop without a half unit, half full: all rings wrong %+.4f (of a step)" % (x["plain"]["wrong"] - x["plain"]["right"]))


def mirrors():
    print("Added after: Kelvin's foam along the seams, by mirrors: a pattern (L, R) against the mean of its two mirrored ones, on an open slab (pairs):")
    for r in sorted(files("mirror_*.json"), key=lambda r: (["seams", "along", "ends", "apart"].index(r["net"]), r["price"] == 0, r["steps"])):
        print("   %-5s steps %5.2f, price %.2f: it lies %+.4f to %+.4f higher, lower in %d of %d draws" % (r["net"], r["steps"], r["price"], r["least"], r["most"], r["below"], r["draws"]))


def costs():
    print("Q2149, what a pair of halves may cost a voxel before the full vacuum is no longer the lower one:")
    rows = sorted((x for f in files("cost_*.json") + files("flywheel_*.json") if f and "rule" in f[0] for x in f), key=lambda x: (x["rule"], str(x["foam"]) != "kelvin", str(x["foam"]), x["walls"], x["kinds"]))
    for x in rows:
        print("   %-8s foam %-6s %-5s %2g kinds: %.4f beats = 1/%.1f = %4.0f J   (price %.3f pairs, inertia if a flywheel %.2f%s)" % (
            x["rule"], x["foam"], x["walls"], x["kinds"], x["cost"], 1 / x["cost"], x["joule"], x["price"], x["inertia"], ", with the electron's own level" if "rows" in x else ""))
    for x in files("next_*.json"):
        print("   Kelvin's foam, %s, one kind, fixed price: the next order adds %+.5f pairs a voxel to the full vacuum, %+.1f in 100 of what the lit walls cost, and %+.5f to the dark one: the level moves by %+.1f in 100" % (
            x["walls"], x["next"], 100 * x["share"], x["dark"], 100 * x["shift"]))
    for x in files("ledger_*.json"):
        print("   ledger, foam %s, %s, %g kinds, two more cost %g J: put in %.0f J a voxel, back %.0f, round trips bring %.0f against %.0f in the dark vacuum, stored less %.0f" % (
            x["foam"], x["walls"], x["kinds"], x["joule"], *(x[k] * x["pair_in_joules"] for k in ("put_in", "back", "trips", "trips_dark", "lead"))))
    print("   four voxels round a corner, every state counted; c against what turning one wall over costs, and by how much the sum lies too high, in 100 of what the lit walls cost:")
    for E in sorted({x["price"] for x in load("cost_corner.json")}):
        rows = [x for x in load("cost_corner.json") if x["price"] == E]
        print("      price %.1f: %s" % (E, ", ".join("%.2f: %+.1f (lit %.2f)" % (x["share"], 100 * x["miss"], x["lit"]) for x in rows)))
        ahead, lit, share = (np.array([x[k] for x in rows]) for k in ("dark", "lit", "share"))
        ahead = ahead - np.array([x["sum"] for x in rows])
        k = np.flatnonzero((ahead[:-1] > 0) & (ahead[1:] <= 0))[0]
        level = share[k] + (share[k + 1] - share[k]) * ahead[k] / (ahead[k] - ahead[k + 1])
        print("         the sums for the full and for the dark vacuum are level at %.3f of it; with every state counted the walls are lit %.2f of the time there, and a quarter of the time at %.3f" % (
            level, np.interp(level, share, lit), np.interp(-.25, -lit, share)))


if __name__ == "__main__":
    exact()
    print("Q2146, the electron alone, steps at light's cap: which signs lie lowest (pairs a voxel above no wrong ring)")
    repeating("cap"), cells("walls"), searches("walls", "cap"), cubic()
    print("Q2147, other steps")
    repeating("other"), searches("walls", "other")
    print("Q2148, along the seams (rings are walls)")
    cells("seams", "along"), searches("seams", None), searches("along", None)
    print("The same, added after: the two other ways to make the electron's pairs")
    cells("ends", "apart"), searches("ends", None), searches("apart", None)
    print("   a long wave against the half unit alone, both light: %s" % ", ".join("%s %.4f" % (k.split()[0], v) for k, v in load("speed.json").items() if k.endswith(" 0.1")))
    mirrors()
    costs()
    print("Added after: what a pair of halves may cost a voxel (walls) or a corner (seams; along, ends, apart: with the charge going along), by two plain states of the vacuum")
    twostates()
