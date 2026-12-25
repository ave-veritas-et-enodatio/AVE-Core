"""Fills the result note of the step on two ends at once in a foam from the saved outputs, and refuses if any fixed line's verdict no longer follows from them.
Usage: te_mknote.py <folder of outputs> <repository root> <clock> <prereg> <commit> <what a second run showed, a text file> <out>"""
import glob
import json
import os
import re
import sys

import numpy as np

F, root, clock, prereg, commit, twice, out = sys.argv[1:8]
HERE = os.path.dirname(os.path.abspath(__file__))
LIVE = "research/2026-12-23_spherical-voxel-effort_WHERE-IT-STANDS.md"
LAST = "research/2026-12-25_the-line-that-neutrons-and-neutrinos-end-is-there-already-every-quark-electron-and-neutrino-is-one-loose-end-and-the-vacuum-may-let-go-of-lines-in-even-numbers-only_result.md"
J = lambda n: json.load(open(os.path.join(F, n + ".json"), encoding="utf-8"))
fix = lambda x, n: ("%.*f" % (n, x)).replace("-", "−")
to = lambda a, b, n: fix(a, n) if fix(a, n) == fix(b, n) else fix(a, n) + " to " + fix(b, n)
comma = "{:,}".format


def sci(x, n=0):
    a, b = ("%.*e" % (n, x)).split("e")
    return ("$%s\\times10^{%d}$" % (a, int(b))) if float(a) != 1 else "$10^{%d}$" % int(b)


def power10(ab, n, digits):
    """A range that shares one power of ten."""
    a, b = (fix(x / 10. ** n, digits) for x in ab)
    return "%s to $%s\\times10^{%d}$" % (a, b, n)


# ---------------------------------------------------------------- Q1816
ALIKE, AREA = "crossings alike", "crossings by wall area"
SPLIT, TWO, ORDERS = "split, least, middle, mean, most", "two lowest alike to 1e-10 at", "their count in the two orders, least and most"
kelvin, wp, none = J("corner_Kelvin"), J("corner_Weaire-Phelan"), [J("corner_%d" % s) for s in range(1, 11)]
for k in (ALIKE, AREA):
    assert kelvin[k][TWO] == kelvin["corners"] and max(abs(x + 1) for x in kelvin[k][ORDERS]) < 1e-9
    assert wp[k][TWO] * 46 == 6 * wp["corners"] and all(d[k][TWO] == 0 for d in none)
middle = {k: [d[k][SPLIT][1] for d in none] for k in (ALIKE, AREA)}
least = min(d[k][SPLIT][0] for d in none for k in (ALIKE, AREA))
assert .5 < min(middle[ALIKE]) and 2 < max(middle[AREA]) < 2.3 and min(middle[AREA]) > 2
flux = max(d["whole turn at each corner, off by at most"] for d in [kelvin, wp] + none)
assert flux < 1e-9
GATHER = "pull %g hops a distance: whole turns gathered"
weak = [d[k][GATHER % .05] for d in none for k in (ALIKE, AREA)]
assert all(set(w) == {"0"} for w in weak) and all(set(kelvin[k][GATHER % p]) == {"1"} for k in (ALIKE, AREA) for p in (.05, 1000))
strong = {k: [100 * d[k][GATHER % 1000].get("1", 0) / sum(d[k][GATHER % 1000].values()) for d in none] for k in (ALIKE, AREA)}
AS = "same as told by the seams' shares at"
agree = [sum(d[k][AS][i] for d in [kelvin, wp] + none for k in (ALIKE, AREA)) for i in (0, 1)]
assert agree[0] / agree[1] > .995

# ---------------------------------------------------------------- Q1817
swaps = {}
for p in glob.glob(os.path.join(F, "swap_*.json")):
    d = json.load(open(p))
    swaps.setdefault(d["arm at least"], {}).setdefault("Kelvin" if "Kelvin" in p else "none", []).append(d)
arms = sorted(swaps)
worst = lambda ds: 100 * max(d["worst swap"] for d in ds)
mean = lambda ds: 100 * max(abs(d["mean off, all swaps"]) for d in ds)
assert arms == [4, 6, 9, 13] and 3 < worst(swaps[4]["none"]) < worst(swaps[4]["Kelvin"]) < 12
falls = [worst(swaps[a]["Kelvin"]) for a in arms]
assert falls == sorted(falls, reverse=True) and worst(swaps[9]["none"]) < 3 and falls[-1] < 3
swaprows = "\n".join("| %d | %s (%s) | %s |" % (a, fix(worst(swaps[a]["Kelvin"]), 1), fix(mean(swaps[a]["Kelvin"]), 1), "%s (%s)" % (fix(worst(swaps[a]["none"]), 1), fix(mean(swaps[a]["none"]), 1)) if "none" in swaps[a] else "not worked") for a in arms)

# ---------------------------------------------------------------- Q1818, Q1819
rule = J("rule")
fill = rule["fillings"]
assert .32 <= fill["share"] <= .35 and fill["just where both are odd"] and all(fill["two units take"][c] == c for c in fill["two units take"]) and fill["one unit of gyrator takes"]["(0, 1)"] == "(1, 1)"
assert all(t["tables"] == t["2^(z-1)"] == t["got from 'every pair counts minus' by new names"] and t["all of these pass"] for t in rule["tables"].values())
ch = rule["changes"]
assert all(c["the same ones"] and c["all corners in order"] for c in ch.values()) and sum(c["times"] for c in ch.values()) == 300 and rule["the last foam"]["kinds of settings in all"] == 1
kinds = ", ".join("%s %d times" % (k, c["times"]) for k, c in ch.items())
small = rule["loose ends as lines, against electrons"]
levels = max(d["levels differ from electrons by at most"] for d in small)
assert levels < 1e-9 and min(d["without the rule they differ by"] for d in small) > 1 and {d["voxels"] for d in small} == {5, 6, 7, 8} and not any(d["rings that clash"] for d in small)

# ---------------------------------------------------------------- Q1820
tie = {(n, k): J("tie_%s_%s" % (n, k)) for n in ("Kelvin", "1", "2", "3") for k in ("alike", "area")}
UP, HOLD, FREE, COST = "with a partner's end and its opposite in the box, lowest level higher by", "hold needed", "hold needed without a partner's end", "cost, in what holds a ring"
assert min(c[UP] for d in tie.values() for c in d["corners"]) > 0
held = {(k, key): [c[key]["radius 6"] for n in "123" for c in tie[n, k]["corners"]] for k in ("alike", "area") for key in (HOLD, FREE)}
endless = {(k, key): tie["Kelvin", k]["corners"][0][key]["endless foam"] for k in ("alike", "area") for key in (HOLD, FREE)}
assert 4 < min(held["area", HOLD]) and max(held["area", HOLD]) < 12 and all(4 < endless[k, HOLD] < 12 for k in ("alike", "area"))
odd_one = min(c[HOLD]["endless foam"] for n in "123" for c in tie[n, "area"]["corners"])
assert odd_one < 4
price_k = tie["Kelvin", "alike"]["corners"][0][COST]
price_n = [c[COST]["one end alone"] for n in "123" for c in tie[n, "alike"]["corners"]]
assert price_k["both stay at their corners"] and 8 < price_k["one end alone"] < 9 and 5 < min(price_n) and max(price_n) < 8

# ---------------------------------------------------------------- Q1821
light = [J("light_" + n) for n in ("Kelvin", "Weaire-Phelan", "1", "2", "3")]
SAME, ROUGH = "left in light's equations with the same value at all corners, in units e^2/h", "a rough border where the value changes by one unit"
assert max(x for d in light for x in d[SAME].values()) < 1e-10
off = max(abs(abs(c["passes sideways, in units e^2/h"]) - 1) for d in light for c in d[ROUGH])
turned = light[0]["light turned at one border, degrees"]
assert off < 1e-9 and abs(turned - .418) < 5e-4

# ---------------------------------------------------------------- Q1822
hop = {k: J("hop_" + k) for k in ("alike", "area")}
WAY, TURN, PH = "round a wall", "each hop turns by, degrees", "after one round, phases in degrees"
turn = {k: max(w["hop turns by at most, degrees"] for w in hop[k]["waves"] if w["cells"] == 6) for k in hop}
rounds = {k: max(abs(x) for w in hop[k][WAY].values() for x in w[PH]) for k in hop}
assert turn["alike"] < 5 < 13 < turn["area"] < 16 and max(rounds.values()) < 45
carry = [x for k in hop for x in hop[k]["waves"][1]["carries over, least and most"]]
power = [hop[k]["the next level lies higher as one over the side to the power"] for k in hop]
assert min(power) > 1.9

# ---------------------------------------------------------------- Q1823
num = J("numbers")
left = num["left over long ways"]
share = [p["left over"] for p in left.values()]
assert min(p["left over"] / p["give or take"] for p in left.values()) > 5
spins = num["spins"]
STILL, MOVES, MOST = "a foam that stands still, s", "a new pattern after 10 beats, s", "the pattern may last at most, beats"
D = ("the Planck length", "1e-31 m", "3.5e-29 m")
seen = spins["a nucleon, 1e-31 m"]["seen, s"]
assert all(spins["a nucleon, " + d][STILL][1] < seen for d in D) and spins["a nucleon, 1e-31 m"][MOVES][0] > seen
assert spins["a nucleon, the Planck length"][STILL][1] < 1e-3


def span(a, b):
    """A range of times in plain words."""
    for size, unit in ((3.156e16, "billion years"), (3.156e7, "years"), (3600, "hours"), (1, "s"), (1e-3, "thousandths of a second"), (1e-6, "millionths of a second"), (1e-9, "billionths of a second"), (1e-12, "trillionths of a second")):
        if a >= .95 * size:
            r = lambda x: comma(int(float("%.1g" % (x / size)))) if x / size >= 9.5 else "%.1g" % (x / size)
            return "%s to %s %s" % (r(a), r(b), unit)


NAME = {"the Planck length": "$1.6\\times10^{-35}$ m, the Planck length", "1e-31 m": "$10^{-31}$ m", "3.5e-29 m": "$3.5\\times10^{-29}$ m"}
spinrows = "\n".join("| %s | %s | %s | 60 hours |" % (NAME[d], span(*spins["a nucleon, " + d][STILL]), span(*spins["a nucleon, " + d][MOVES])) for d in D)
beats = {d: spins["a nucleon, " + d][MOST] for d in D}
two = lambda x: comma(int(float("%.2g" % x))) if x >= 1 else fix(x, 1)
coarse, fine = ("%s to %s" % (two(beats[d][0]), two(beats[d][1])) for d in ("3.5e-29 m", "1e-31 m"))
assert beats["3.5e-29 m"][1] < 25 < beats["1e-31 m"][0]
atoms = [spins["an electron in an atom, " + d] for d in D]
assert atoms[2][STILL][1] < 60 and atoms[1][STILL][0] < 60 < atoms[1][STILL][1] and atoms[0][STILL][0] > 60
hold = num["with the strands' hold, hops"]
pair = num["a pair of double ends at least, hops"]
near = J("uneven_1_600")
planck = 1.616255e-35
stilld = sorted(planck * x / seen for x in spins["a nucleon, the Planck length"][STILL])  # in a still foam a spin lasts as one over the distance of the voxels
assert 5e-46 < stilld[0] < stilld[1] < 5e-44

V = {
    "Q1816": "**Fails in part.** Kelvin's and Weaire and Phelan's foams: holds. Without order it holds nowhere, as said, but the middle split goes up to %s hops. And the motor's constant is one whole unit as the flux that comes out of a corner, but the line's end does not follow a pull everywhere (section 4)." % fix(max(middle[AREA]), 2),
    "Q1817": "**Fails in part.** Half a turn, and nothing for one kind of end alone: holds. But single swaps are off by up to %s parts in 100 with arms of 4, and by less than 3 only from arms of 9 to 13 on." % fix(worst(swaps[4]["Kelvin"]), 0),
    "Q1818": "**Holds.** %s in 100." % fix(100 * fill["share"], 1),
    "Q1819": "**Holds.** Levels as those of electrons to %s hop." % sci(levels),
    "Q1820": "**Fails in part.** No level below without a hold: holds. The hold: %s to %s hops on Kelvin's foam and %s to %s without order, as said. The price: %s times on Kelvin's foam, more than I had fixed, and %s to %s without order." % (
        fix(endless["area", HOLD], 1), fix(endless["alike", HOLD], 1), fix(min(held["area", HOLD]), 1), fix(max(held["area", HOLD]), 1), fix(price_k["one end alone"], 1), fix(min(price_n), 1), fix(max(price_n), 1)),
    "Q1821": "**Holds.** Nothing is left, to the last digit. The border: one unit to %s." % sci(max(off, 1e-16)),
    "Q1822": "**Fails in part.** Plus round the walls, and a plain heavy thing: holds. A hop turns the half unit by %s degrees if crossings are alike, but by %s if they go by wall area." % (fix(turn["alike"], 1), fix(turn["area"], 1)),
    "Q1823": "**Holds.** In a still foam less than a thousandth of a second, at the Planck length too. With a new pattern every 10 beats at $10^{-31}$ m, %s." % span(*spins["a nucleon, 1e-31 m"][MOVES]),
}
frozen = []
for x in open(os.path.join(root, prereg), encoding="utf-8").read().split("\n"):
    q = re.match(r'^- (Q\d+): "(.*)"\s*$', x)
    if q:
        frozen.append('- Frozen (%s): "%s" %s' % (q.group(1), q.group(2), V.pop(q.group(1))))
assert len(frozen) == 8 and not V

failed = ["**Q1816, the split and the motor.** The middle split is %s hops if crossings go by wall area, and I had fixed 2 as the most. And I had taken the flux out of a corner for what a line's end does under a pull. The one is a whole unit everywhere, the other is not." % to(min(middle[AREA]), max(middle[AREA]), 1),
          "**Q1817, how close.** I had counted on the mean over the voxels to do more than it does. The way that a line's end takes beside its partner's end matters too, and that falls only as one over the length.",
          "**Q1820, the price in Kelvin's foam.** %s and not 5 to 8 times what holds a ring. And at one of the 12 corners by wall area the hold is still falling as the ball grows, toward %s hops: there the foam's own lowest wave sits close by." % (fix(price_k["one end alone"], 1), fix(odd_one, 0)),
          "**Q1822, the turn of a hop.** With crossings by wall area it is three times what I had allowed."]

quotes = [(LIVE, "*So no saving of energy picks the minus or the half unit.*"), (LIVE, "The condition:* two charges that change places on one and the same voxel have to count minus already."),
          (LIVE, "Coils, capacitors and gyrators alone, as what makes a charge whole | **No.** They pass any amount"), (LAST, "One voxel among its neighbors has no closed ring in it, and on the endless net the rings decide")]
rows = []
for f, q in quotes:
    lines = open(os.path.join(root, f), encoding="utf-8").read().split("\n")
    rows.append('- `%s`:%d: "%s"' % (f, next(i + 1 for i, l in enumerate(lines) if q in l), q.strip("*").replace("*", "")))

ALT = ("Left: levels of a line's end at a corner. In Kelvin's foam the lowest is one level alone and two alike beside a partner's end; in a foam without order these two stand %s hops apart. Middle: how far a swap of two double ends is off half a turn, for arms of 4 to 13 distances; it falls from up to %s parts in 100 to %s. "
       "Right: how long the spin of a nucleon would last in a foam that stands still, at three distances of voxels, all under a thousandth of a second, against 60 hours as measured; and in a foam with a new pattern every ten beats, where the finer two pass") % (fix(float(np.median(middle[AREA])), 1), fix(worst(swaps[4]["Kelvin"]), 0), fix(falls[-1], 0))
fields = {
    "CLOCK": clock, "PREREG": prereg, "COMMIT": commit, "ALT": ALT, "FROZEN": "\n".join(frozen), "FAILED": "\n".join("- " + x for x in failed), "QUOTES": "\n".join(rows), "TWICE": open(twice, encoding="utf-8").read().strip(),
    "ENDCOST": to(*hold["3.5e-29 m"], 0), "ENDCOSTF": to(*hold["1e-31 m"], 0), "PAIRCOST": fix(pair["3.5e-29 m"], 0), "SPLITS": to(min(middle[ALIKE]), max(middle[AREA]), 1), "LASTFINE": fine, "LASTCOARSE": coarse,
    "KCORN": comma(kelvin["corners"]), "WCORN": comma(wp["corners"]), "WTWO": str(wp[ALIKE][TWO]), "WSPLIT": fix(wp[ALIKE][SPLIT][1], 2), "WSPLITA": fix(wp[AREA][SPLIT][1], 2), "NCORN": comma(sum(d["corners"] for d in none)),
    "NSPLIT": to(min(middle[ALIKE]), max(middle[ALIKE]), 2), "NSPLITA": to(min(middle[AREA]), max(middle[AREA]), 2), "KLOW": fix(kelvin[ALIKE]["lowest level, middle"], 2), "KFREE": fix(kelvin[ALIKE]["without the partner's end, middle"], 0),
    "PULLA": to(min(strong[ALIKE]), max(strong[ALIKE]), 0), "PULLB": to(min(strong[AREA]), max(strong[AREA]), 0), "SWAPROWS": swaprows, "ODDODD": str(fill["loose end excludes"]), "BUNDLES": comma(fill["bundles"]),
    "CHANGES": "300", "CHANGEKINDS": kinds, "SMALL": str(len(small)), "LEVELS": sci(levels), "NORULE": to(min(d["without the rule they differ by"] for d in small), max(d["without the rule they differ by"] for d in small), 1),
    "HK": fix(endless["alike", HOLD], 1), "HK0": fix(endless["alike", FREE], 1), "HKA": fix(endless["area", HOLD], 1), "HKA0": fix(endless["area", FREE], 1), "HN": to(min(held["alike", HOLD]), max(held["alike", HOLD]), 1),
    "HN0": to(min(held["alike", FREE]), max(held["alike", FREE]), 1), "HNA": to(min(held["area", HOLD]), max(held["area", HOLD]), 1), "HNA0": to(min(held["area", FREE]), max(held["area", FREE]), 1), "PRICEK": fix(price_k["one end alone"], 1),
    "PRICEN": to(min(price_n), max(price_n), 1), "CARRY": to(min(carry), max(carry), 2), "TURNA": fix(turn["alike"], 1), "TURNB": fix(turn["area"], 1), "ROUNDA": fix(2 * rounds["alike"], 0), "ROUNDB": fix(2 * rounds["area"], 0), "POWER": fix(min(power), 2),
    "LIGHT": fix(turned, 3), "BACK": sci(light[0]["light sent back there, share of its power"]), "LEFT": to(100 * min(share), 100 * max(share), 0), "FACTOR": to(max(share) ** -.5, min(share) ** -.5, 1), "SPINROWS": spinrows,
    "STILLD": "%s to %s" % (sci(stilld[0]), sci(stilld[1])), "DIPOLEF": power10(num["dipole of a pair for light's charge, e cm"]["1e-31 m"], -30, 1),
    "DIPOLE": power10(num["dipole of a pair for light's charge, e cm"]["3.5e-29 m"], -28, 0), "AGREE": "%s of %s" % (comma(agree[0]), comma(agree[1])),
    "NEAR": " and ".join(sci(near["%d nearest corners against exact, share of the turn off by (typical, most)" % m][0]) for m in (90, 150)),
}
t = open(os.path.join(HERE, "te_note_template.txt"), encoding="utf-8").read()
for k, v in fields.items():
    assert "<<%s>>" % k in t, k
    t = t.replace("<<%s>>" % k, v)
assert "<<" not in t and "\u2014" not in t and "\u2013" not in t, re.findall(r"<<\w+>>", t)
open(out, "w", encoding="utf-8").write(t)
print(repr({k: v for k, v in fields.items() if k not in ("FROZEN", "FAILED", "QUOTES", "ALT", "TWICE", "SWAPROWS", "SPINROWS")}))
