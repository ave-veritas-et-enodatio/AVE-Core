"""The tables of the result note and what became of the fixed lines, from the saved numbers.

Usage: fw_table.py [folder]     (after fw_all.sh)
"""
import json
import sys
from pathlib import Path

HERE = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parent / "out"
WALLS = ("alike", "area")
read = lambda name: json.loads((HERE / name).read_text())


def rows(walls, law, kinds="24"):
    got = [read(p.name)[0] for p in HERE.glob("weight_%s_%s_*_%s.json" % (walls, law, kinds))]
    return {r["x"]: r for r in got}


def line(*cells):
    print("| " + " | ".join(cells) + " |")


def lead(r):
    return "%.2f (%.0f J)" % (r["margin"], r["margin_J"])


def main():
    slow = {w: rows(w, "slow") for w in WALLS}
    print("The old law put in, against section 9PN (3.04 at 1.045 alike, 3.55 at 1.028 by area)")
    for w, at in (("alike", 1.045), ("area", 1.028)):
        r = slow[w][at]
        print("  %-5s halves %.3f, footprints %.3f, dark %.3f, lead %.3f, price %.3f" % (w, r["halves"] + r["ends_halves"] + r["ends_that_share"], r["rings"], r["dark_best"], r["margin"], r["price"]))

    for law in ("ring", "stiff", "shell"):
        r = {w: rows(w, law) for w in WALLS}
        if law != "ring":
            for w in WALLS:
                r[w][0.] = rows(w, "ring")[0.]
        print("\n%s, 24 kinds: lead, two ways differ, by straight lines" % law)
        for m in sorted(set(r["alike"]) & set(r["area"])):
            line("%g" % m, *[x for w in WALLS for x in (lead(r[w][m]), "%.2f" % r[w][m]["ways_differ"], "%.2f" % r[w][m]["margin_by_lines"])])

    print("\nNo body at all, one wave shut up in a ball")
    for w in WALLS:
        r = rows(w, "wave")[0.]
        line(w, lead(r), "%.2f" % r["ways_differ"], "%.2f" % r["margin_by_lines"])

    print("\nA share of the cap: the rim at a voxel's corners, and a ball that just fits between its walls")
    r = {w: rows(w, "cap") for w in WALLS}
    for x in sorted(r["alike"]):
        line("%.3f" % x, *[c for w in WALLS for c in (lead(r[w][x]), "%.2f" % r[w][x]["ways_differ"], "%.2f" % r[w][x]["margin_by_lines"])])

    print("\nThe two vacua in parts: without weight | 2 beats at the stiffest rim | shell of 12.4 beats, each alike and by area")
    parts = [("halves_cost", 1), ("back", 1), ("ends", 1), ("rings", 1), ("dark_best", 1), ("margin", 1), ("ways_differ", 1)]
    four = [rows(w, law)[x] for law, x in (("ring", 0.), ("stiff", 2.), ("shell", 12.4)) for w in WALLS]
    for r in four:
        r["back"] = r["halves"] - r["halves_cost"] + r["ends_halves"] + r["ends_that_share"]
        r["J"] = r["margin_J"] / r["margin"]
    for k, _ in parts:
        line(k, *["%+.2f" % r[k] for r in four])
    line("price", *["%.2f = %.0f J" % (r["price"], r["price"] * r["J"]) for r in four])
    line("in, J", *["%.0f" % (r["halves_cost"] * r["J"]) for r in four])
    line("back, J", *["%.0f" % (-r["back"] * r["J"]) for r in four])
    line("out more from round trips, J", *["%.0f" % ((r["dark_best"] - r["ends"]) * r["J"]) for r in four])
    line("stored less, J", *["%.0f" % r["margin_J"] for r in four])
    line("units on a voxel, in 100", *[" ".join("%.0f" % (100 * r["units"].get(str(j), 0)) for j in range(5)) for r in four])
    line("lit", *["%.0f" % (100 * r["lit"]) for r in four])

    print("\nFewer kinds")
    for law, x, some in (("ring", 0., ("20", "16")), ("ring", 2., ("18", "12")), ("shell", 12.4, ("10", "7"))):
        for n in some:
            line("%s %g" % (law, x), n, *[c for w in WALLS for c in (lead(rows(w, law, n)[x]), "%.2f" % rows(w, law, n)[x]["ways_differ"])])
        level = []
        for w in WALLS:
            got = [(int(n), rows(w, law, n)[x]["margin"]) for n in ("24",) + some]
            (more, high), (fewer, low) = next((a, b) for a, b in zip(got, got[1:]) if b[1] < 0)
            level.append(fewer - low * (more - fewer) / (high - low))
        print("  level at %.1f kinds with walls alike and %.1f by area" % tuple(level))

    print("\nFoams without order, slow law: lead, with nothing turning")
    for w in WALLS:
        for i in ("1.414", "2.067"):
            for f in ("kelvin", "0", "1", "2"):
                p = HERE / ("foam_%s_%s_%s.json" % (f, w, i))
                if p.exists():
                    r = read(p.name)
                    line(w, i, f, lead(r["turning"]), "%.2f" % r["still"]["margin"])

    print("\nThe electron alone: lead, two ways differ, share missing")
    for w in WALLS:
        d = read("alone_%s_1.json" % w)
        for r in d["rows"]:
            line(w, "%g" % r["inertia"], *(["no price"] if r.get("margin") is None or r["price"] != r["price"] else ["%.2f" % r["margin"], "%.2f" % r["ways_differ"], "%.0e" % r["missing"]]))
        print("  level at %.1f" % d["level"])

    print("\nThe corner: miss in 100 of what the lit walls cost, full count and dark count")
    for m in ("0", "2", "slow"):
        for r in read("corner_%s.json" % m):
            line(m, "%.1f" % r["price"], "%.2f" % r["share"], "%+.1f" % (100 * r["miss"]), "%+.1f" % (100 * r["dark_miss"]))

    print("\nQ2140, for weights from 2 beats up: the lead against the two ways' difference, of the row itself and of the slow law that touches it")
    for w in WALLS:
        for law in ("ring", "stiff", "shell"):                              # stiff was added after the lines were fixed
            for m, r in sorted(rows(w, law).items()):
                if m >= 2:
                    print("  %-5s %-5s %5.1f: %.2f against %.2f, touches at %.3f, %s" % (w, law, m, r["margin"], r["ways_differ"], r["touches_at"], "holds" if r["margin"] > r["ways_differ"] else "FAILS"))
        print("  %-5s slow law at 1.414: two ways differ by %.2f" % (w, slow[w][1.414]["ways_differ"]))


if __name__ == "__main__":
    main()
