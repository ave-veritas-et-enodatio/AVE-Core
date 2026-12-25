"""Fills the result note of the step on whether exclusion comes by itself from the saved outputs in this folder, and refuses if any fixed line's verdict no longer follows from them.
Usage: bi_mknote.py <folder of outputs> <repository root> <clock> <prereg> <commit> <what the second working showed, a text file> <out>"""
import glob, json, os, re, sys

import numpy as np

F, root, clock, prereg, commit, twice, out = sys.argv[1:8]
HERE = os.path.dirname(os.path.abspath(__file__))
J = lambda n: json.load(open(os.path.join(F, n + ".json"), encoding="utf-8"))
AXES, SUM, ABOVE = ("cube axis", "port"), "sum after groups of 0, 1, 2 ... contacts", "above both rules by"


def one(p):
    r = glob.glob(os.path.join(root, "research", p))
    assert len(r) == 1, (p, r)
    return os.path.relpath(r[0], root)


def find(f, exc):
    h = [i + 1 for i, l in enumerate(open(os.path.join(root, f), encoding="utf-8").read().split("\n")) if exc in l.replace("**", "")]
    assert h, (f, exc)
    return h[0]


def words(xs):
    xs = list(xs)
    return ", ".join(xs[:-1]) + " and " + xs[-1]


def sci(x, n=0):
    a, b = (f"%.{n}e" % x).split("e")
    return "$%s\\times10^{%d}$" % (a, int(b))


minus = lambda t: t.replace("-", "−")
signed = lambda x, n=2: "0" if x == 0 else minus("%+.*f" % (n, x))

# ---------------------------------------------------------------- the sums over open groups
both = {}
for M, s, n in ((4, 1.5, 5), (4, .5, 5), (4, .5, 4), (4, 1, 4), (4, 2, 4), (3.5, 1.5, 4), (4.5, 1.5, 4), (5, 1.5, 4)):
    d = J("sum_both_%g_%g_%d" % (M, s, n))
    both[M, s, n] = d["any direction"][SUM]
    both[M, s, "exact"] = d["both rules, endless net, exact"]
both[4, 1.5, 4] = both[4, 1.5, 5][:5]


def lowest(vacuum, M, s, n):
    """The sum after groups of up to n contacts, for the direction in which it is lowest; 6 stands for five contacts and the ring of six."""
    d = J("sum_%s_%g_%g_%d" % (vacuum, M, s, 5 if n > 4 or (vacuum, M, s) in LONG else 4))
    assert all(v < 1.01e-4 for k, v in d.items() if k.startswith("largest miss"))
    return min(d[a][SUM][n] for a in (AXES if vacuum in ("plain", "turning") else ("any direction",)))


LONG = {("plain", 4, 1.5), ("turning", 4, 1.5), ("turning", 4, .5)}
shapes = J("sum_plain_4_1.5_5")
assert [len(shapes[a]["groups"]) for a in AXES] == [85, 117] and [round(sum(g["how often for one voxel"] for g in shapes[a]["groups"] if len(g["contacts"]) == n), 6) for a in AXES for n in range(1, 6)] == [2, 6, 22, 91, 408] * 2
# Q471
q471 = lowest("plain", 4, 1.5, 6) - both[4, 1.5, 5][6]
assert .1 <= q471 <= .4
# Q472
q472 = [lowest("plain", 4, s, 4) - both[4, s, 4][4] for s in (.5, 1, 1.5, 2)]
assert q472[0] > 0 and all(a < b for a, b in zip(q472, q472[1:]))
# Q473
q473 = {M: lowest("plain", M, 1.5, 4) - both[M, 1.5, 4][4] for M in (3.5, 4, 4.5, 5)}
assert min(q473.values()) > 0 and q473[5] < q473[4]
# Q474: fails, the sum does not settle
turning = J("sum_turning_4_1.5_5")
q474 = lowest("turning", 4, 1.5, 6) - both[4, 1.5, 5][6]
assert q474 < 0
port = np.array(turning["port"][SUM]) - np.array(both[4, 1.5, 5])
assert abs(port[6] - q474) < 1e-9 and all((x > 0) == (n % 2 == 0) for n, x in enumerate(port[1:6], 1)) and min(abs(np.diff(port[1:6]))) > 1
# Q475
q475 = lowest("turning", 4, .5, 6) - both[4, .5, 5][6]
assert .002 <= q475 <= .03
# Q476: fails in its second half
plain = {s: lowest("plain", 4, s, 4) for s in (.5, 1.5)}
alone = {(v, s): lowest(v, 4, s, 4) - plain[s] for v in ("turning", "own") for s in (.5, 1.5)}
assert alone["turning", 1.5] > 0 and alone["own", 1.5] > 0 and alone["turning", .5] > 0
# Q477
first = {k: J("first_" + k) for k in ("star", "block")}
KEY = "level by voxels with both rules"
start = {k: min(d[a][KEY]["none"] for a in AXES) for k, d in first.items()}
DEGREES = (20, 40, 60, 80, 100)
way = {k: [0.0] + [min(J("open_%s_%d" % (k, d))[a]["level"] for a in AXES) - start[k] for d in DEGREES] + [first[k]["both rules"] - start[k]] for k in first}
hill = max(way["star"])
assert .2 <= hill <= .7 and way["star"][1] > 0 and all(a > b for a, b in zip(way["block"], way["block"][1:])) and way["star"][-1] < 0
# Q478: fails in both parts
steps = {}
for k, V in (("star", 5), ("block", 4)):
    assert abs(min(first[k][a][KEY][" ".join(map(str, range(V)))] for a in AXES) - first[k]["both rules"]) < 1e-6
    steps[k] = [min(e for a in AXES for c, e in first[k][a][KEY].items() if c != "none" and len(c.split()) == n) - start[k] for n in range(1, V + 1)]
middle = min(first["star"][a][KEY]["0"] for a in AXES) - start["star"]
assert .15 < middle < .2 and steps["block"][0] < 0 and all(a > b for a, b in zip(steps["block"], steps["block"][1:]))
assert max(steps["star"]) < middle and all(x > 0 for x in steps["star"][:4])

# ---------------------------------------------------------------- closed nets, averaged over phases
nets = lambda vacuum, M, s, cells=2, points=4: min(J("closed_%d_%s_%g_%g_%d" % (cells, vacuum, M, s, points))[a][ABOVE] for a in (AXES if vacuum in ("plain", "turning") else ("any direction",)))
SETTINGS = ((4, .5), (4, 1), (4, 1.5), (4, 2), (3.5, 1.5), (4.5, 1.5), (5, 1.5))
four = {(v, M, s): nets(v, M, s) for v in ("plain", "turning") for M, s in SETTINGS}
four["own", 4, 1.5] = nets("own", 4, 1.5)
six = {v: nets(v, 4, 1.5, 3, 2) for v in ("plain", "turning", "own")}
netmiss = max(abs(nets("both", 4, 1.5)), abs(nets("both", 4, 1.5, 3, 2)))
groups = [lowest("plain", M, s, 4) - both[M, s, 4][4] for M, s in SETTINGS]
assert netmiss < .01 and all(four["plain", M, s] > 0 for M, s in SETTINGS) and six["plain"] > 0 and all(four["plain", 4, a] < four["plain", 4, b] for a, b in ((.5, 1), (1, 1.5), (1.5, 2)))
for d in ({v: four[v, 4, 1.5] for v in six}, six):
    assert min(d, key=d.get) == "plain"                                                                              # each rule alone lies above the plain vacuum
weak = json.load(open(os.path.join(HERE, "..", "onekind", "weak.json"), encoding="utf-8"))["by hand, a voxel of the endless net"]["store 4"]["96 points a side"]
law = weak["voxels do not turn"] - weak["voxels turn"]
assert abs(law - .1574) < 1e-3
# would plain charges run in step through the whole net?
step = {x: J("instep_%g_%g" % x) for x in SETTINGS}
SIZES = ("one voxel", "two voxels", "four voxels")
answer = {(n, x): max(step[x]["%s, %s" % (n, a)]["strongest answer"] for a in AXES) for n in SIZES for x in SETTINGS}
gain = {(n, x): max(step[x]["%s, %s" % (n, a)]["gain by running in step, for one voxel"] for a in AXES) for n in SIZES for x in SETTINGS}
assert all(answer[a, x] > answer[b, x] for a, b in zip(SIZES, SIZES[1:]) for x in SETTINGS) and all((gain[n, x] > 1e-6) == (answer[n, x] > 1.0001) for n, x in gain)
assert {x for x in SETTINGS if answer["four voxels", x] > 1} == {(4, 2), (3.5, 1.5)} and .97 < answer["four voxels", (4, 1.5)] < 1 and all(gain[a, x] >= gain[b, x] for a, b in zip(SIZES, SIZES[1:]) for x in SETTINGS)
assert gain["four voxels", (3.5, 1.5)] < .25 * min(q473[3.5], four["plain", 3.5, 1.5]) and .7 < gain["four voxels", (4, 2)] / min(q472[3], four["plain", 4, 2]) < 1
below = J("instep_3.5_0")                                                                                            # a store under the balance and no swap: a strict ceiling for the plain vacuum against the exact level
LOWER = below["both rules, endless net, exact"] - min(x["level of a tile alone, for one voxel"] - x["gain by running in step, for one voxel"] for x in below.values() if isinstance(x, dict))
assert LOWER > .04
named = J("named_4_1.5")
best = min(v[ABOVE] for v in named["two cells"].values())
two = J("closed_2_plain_4_1.5_4")
nearby = min(two[a][ABOVE] for a in AXES) - best
assert abs(nearby) < .01 and best > .1

# ---------------------------------------------------------------- a strict floor, numbers of charges, patches, checks
floor = J("floor_turning_4_1.5")
FLOOR = "above both rules by at least"
least = min(floor[a][FLOOR] for a in AXES)
for a in AXES:
    assert abs(min(floor[a]["by number of charges on the star"].values()) / 2 - both[4, 1.5, "exact"] - floor[a][FLOOR]) < 1e-9
counts = {k: J("counts_" + k) for k in ("star", "block")}
assert all(min(d, key=d.get) == ("10" if k == "star" else "8") for k, c in counts.items() for d in c.values())
known = json.load(open(os.path.join(HERE, "..", "onekind", "rule_star.json"), encoding="utf-8")), json.load(open(os.path.join(HERE, "..", "onekind", "rule_block.json"), encoding="utf-8"))
for d, k in zip(known, ("star", "block")):
    for a, axis in zip(AXES, ("(0, 0, 1)", "(1, 1, 1)")):
        for v, name in (("plain", "not turning, no own rule, up and down along " + axis), ("turning", "turning, no own rule, up and down along " + axis)):
            assert abs(counts[k]["%s, %s" % (v, a)]["10" if k == "star" else "8"] - d[name]) < 1e-6, (k, a, v)
knownmiss = max([abs(counts[k]["%s, %s" % (v, a)]["10" if k == "star" else "8"] - d[n + axis]) for d, k in zip(known, ("star", "block")) for a, axis in zip(AXES, ("(0, 0, 1)", "(1, 1, 1)")) for v, n in (("plain", "not turning, no own rule, up and down along "), ("turning", "turning, no own rule, up and down along "))]
                + [abs(counts[k]["own, cube axis"]["10" if k == "star" else "8"] - d["not turning, own rule"]) for d, k in zip(known, ("star", "block"))])
S = J("signs")
seats = {k: v for k, v in S.items() if isinstance(v, dict) and "seats" in v}
signs = max(abs(v["seats"] - (v["signs"] if "signs" in v else min(v["signs, ring at rest"], v["signs, half a turn through the ring"]))) for v in seats.values())
alike = next(v for k, v in S.items() if k.startswith("both rules on all groups"))
ring = S["ring of six, 12 charges, half a turn through the ring less rest"]
assert len(seats) == 18 and signs < 1e-8 and alike < 1e-6 and min(ring.values()) > 0

other_way = J("check")
assert len(other_way) == 13 and other_way["largest difference"] < 1e-8


def calmed(x):
    """The usual help for a sum that swings to and fro: means of neighboring steps, again and again."""
    x = np.array(x, float)
    while len(x) > 1:
        x = (x[1:] + x[:-1]) / 2
    return float(x[0])


COST = "cost after groups of up to 1, 2 ... contacts"
assert lowest("plain", 4, 1.5, 4) == J("sum_plain_4_1.5_5")["port"][SUM][4]                                          # by these groups the lower of the two plain vacua is the one along a port
patch = {int(k.split()[0]): v[COST] for k, v in J("patch_grow_port_4").items()}
assert list(patch) == [1, 5, 17, 41, 83, 147] and patch[1][2] > 0 and patch[1][3] > 0
seed = {n: calmed(x) for n, x in patch.items()}
assert all((x > 0) == (n <= 17) for n, x in seed.items()) and all((x[3] > 0) == (n <= 5) for n, x in patch.items()) and all(x[2] > 0 for x in patch.values())
other = {int(k.split()[0]): calmed(v[COST]) for k, v in J("patch_grow_cube_4").items()}
assert all((x > 0) == (n <= 5) for n, x in other.items())                                                          # along a cube axis it already pays at 17
lone = patch[1]
swinging = {v: calmed(np.array(J("sum_%s_4_1.5_%d" % (v, n))[a][SUM][1:n + 1]) - np.array(both[4, 1.5, 5][1:n + 1])) for v, n, a in (("turning", 5, "cube axis"), ("own", 4, "any direction"))}
assert all(.4 < x < .6 for x in swinging.values())

two_ = lambda x: "%.2f" % x
three = lambda x: "%.3f" % x
V = {
    "Q471": "**Holds.** It is %s hop a voxel. After groups of up to 1, 2, 3, 4 and 5 contacts it stood at %s, and the ring of six lifts it to that." % (two_(q471), words(signed(min(J("sum_plain_4_1.5_5")[a][SUM][n] for a in AXES) - both[4, 1.5, 5][n]) for n in range(1, 6))),
    "Q472": "**Holds.** It is %s hop a voxel at swaps of 0.5, 1, 1.5 and 2. At a swap of 2 these groups miss something, though: there plain charges could gain up to %s hop by running in step (section 5)." % (words(three(x) for x in q472), two_(gain["four voxels", (4, 2)])),
    "Q473": "**Holds.** It is %s hop a voxel at stores of 3.5, 4, 4.5 and 5." % words(three(q473[M]) for M in (3.5, 4, 4.5, 5)),
    "Q474": "**Fails, and says nothing about the voxel.** The sum puts turning alone %s hop *below* both rules. But it does not settle there: it swings by more than a hop from one size of group to the next (section 4). By closed nets turning alone lies %s to %s hop a voxel above both rules (*added after*)." % (two_(-q474), two_(min(four["turning", 4, 1.5], six["turning"])), two_(max(four["turning", 4, 1.5], six["turning"]))),
    "Q475": "**Holds.** It is %s hop a voxel. At this swap the sum settles." % three(q475),
    "Q476": "**Fails in its second half.** At a swap of 1.5 turning alone lies %s and the own rule alone %s hop a voxel above the plain vacuum, though these two sums do not settle. At a swap of 0.5 turning alone lies %s hop *above* the plain vacuum by these groups and not below it. They say too little there (section 4)." % (two_(alone["turning", 1.5]), two_(alone["own", 1.5]), three(alone["turning", .5])),
    "Q477": "**Holds.** On one voxel with its four neighbors the level first rises by %s hop, highest near %d degrees. On the closed block it falls all the way, by %s hops in all." % (two_(hill), (0, *DEGREES, 120)[way["star"].index(hill)], "%.1f" % -way["block"][-1]),
    "Q478": "**Fails, in one figure and in one direction.** In the middle of five the first voxel costs %s hop, a little less than I had said. In the closed block of four it costs nothing: it gains %s." % (two_(middle), two_(-steps["block"][0])),
}
fz = []
for x in open(os.path.join(root, prereg), encoding="utf-8").read().split("\n"):
    q = re.match(r'^- (Q\d+): "(.*)"\s*$', x)
    if q:
        fz.append('- Frozen (%s): "%s" %s' % (q.group(1), q.group(2), V.pop(q.group(1))))
assert len(fz) == 8 and not V

ONE = one("2026-12-25_one-kind-of-voxel-with-four-fixed-ports*_result.md")
LIVING = "research/2026-12-23_spherical-voxel-effort_WHERE-IT-STANDS.md"
src = [(prereg, "How good it is."), (prereg, "Four vacuums"),
       (ONE, "Open: would a vacuum of plain charges take up both rules at stronger swaps?"),
       (ONE, "There the voxel's own rule plays no part."),
       (ONE, "For the endless vacuum there is a strict floor."),
       (ONE, "That no two charges share a place is really put in."),
       (one("2026-12-25_a-voxel-with-four-fixed-ports-and-half-a-unit-of-turning*_result.md"), "The notch is put in, and the medium would rather do without."),
       (LIVING, "electron”. What does standard physics say that we aren’t looking at through a physical vacuum lens?"),
       (LIVING, "around the expansion of the universe. And if the way that the new voxels are being permutated throughout the material could")]
row = lambda xs: " | ".join(xs)
nearly = four["turning", 4, .5] - four["plain", 4, .5]
weakorder = groups[0] + (law - .0963) * .25 - q475                                                                  # the groups' own weak-swap figure, 0.0963 for up to four contacts, is that of the test note
assert 0 < nearly < .01 and 0 < weakorder < .02
hold = {"OTHERWAY": sci(other_way["largest difference"]), "LOWER": two_(LOWER), "RINGS": "%s and %s" % (two_(ring["both rules"]), two_(ring["turning alone"])), "CLOCK": clock, "PREREG": prereg, "COMMIT": commit, "FROZEN": "\n".join(fz),
        "SIZE": "%s to %s" % (two_(min(six["plain"], four["plain", 4, 1.5])), two_(q471)), "ALONE": "%.1f to %.1f" % (min(four["turning", 4, 1.5], four["own", 4, 1.5]), max(six["turning"], six["own"])), "HILL": "%.1f" % hill, "FIRST": two_(middle), "BLOCKFIRST": two_(-steps["block"][0]), "CELLS": "six",
        "NAMED": three(abs(nearby)), "SWING": words(signed(x) for x in port[1:6]), "ORDER": three(alone["turning", .5]), "WEAKORDER": three(weakorder), "NEARLY": three(nearly),
        "MISS": "%s to %s" % (three(min(abs(both[4, s, 4][4] - both[4, s, "exact"]) for s in (.5, 1, 1.5))), three(max(abs(both[4, s, 4][4] - both[4, s, "exact"]) for s in (.5, 1, 1.5)))), "NETMISS": three(netmiss),
        "TABLEGROUPS": row(three(x) for x in groups), "TABLENETS": row(three(four["plain", M, s]) for M, s in SETTINGS), "MAIN": three(q471), "MAINNETS": three(six["plain"]), "WEAK": three(law * .25),
        "ANSWERS": "\n".join("| tiles of %s | %s |" % (n, row(two_(answer[n, x]) for x in SETTINGS)) for n in SIZES), "GAINS": row(two_(gain["four voxels", x]) if gain["four voxels", x] else "0" for x in SETTINGS),
        "STRONGGAIN": two_(gain["four voxels", (4, 2)]), "STRONG": two_(four["plain", 4, 2]), "SMALLGAIN": two_(gain["four voxels", (3.5, 1.5)]), "MAINANSWER": two_(answer["four voxels", (4, 1.5)]), "ONEGAIN": two_(gain["one voxel", (4, 1.5)]), "TWOGAIN": two_(gain["two voxels", (4, 1.5)]),
        "FOUR": row(two_(four[v, 4, 1.5]) for v in ("plain", "turning", "own")), "SIX": row(two_(six[v]) for v in ("plain", "turning", "own")),
        "FLOOR": "For turning alone the same way gives %s." % ("at least %s" % two_(least) if least > 0 else "no floor that helps, it falls short by %s" % two_(-least)),
        "WAYSTAR": row(signed(x) for x in way["star"]), "WAYBLOCK": row(signed(x) for x in way["block"]), "STEPS": words(signed(x) for x in steps["block"]), "STEPSTAR": words(signed(x) for x in steps["star"]), "LOWHILL": two_(max(steps["star"])), "ALONEENDLESS": "%s and %s" % (two_(lone[2]), two_(lone[3])),
        "PATCHROW": row(signed(x) for x in seed.values()), "PATCHRAW": row(signed(x[3]) for x in patch.values()), "CALMED": "%s and %s" % (two_(swinging["turning"]), two_(swinging["own"])), "AGREE": two_(abs(q471 - six["plain"])), "TREND": "goes from %s to %s" % (three(four["plain", 4, 1.5]), three(six["plain"])), "TWICE": open(twice, encoding="utf-8").read().strip(),
        "KNOWN": sci(knownmiss), "GROUPS": sci(alike), "SIGNS": sci(signs), "SOURCES": "\n".join('- `%s`:%d: "%s"' % (f, find(f, q), q) for f, q in src)}
t = open(os.path.join(HERE, "bi_note_template.txt"), encoding="utf-8").read()
for k, v in hold.items():
    assert "<<%s>>" % k in t, k
    t = t.replace("<<%s>>" % k, v)
assert "<<" not in t, re.findall("<<[A-Z]+>>", t)
assert "—" not in t, "a long dash"
open(out, "w", encoding="utf-8").write(t)
print("written", len(t.split("\n")), "lines;", {k: v for k, v in hold.items() if k not in ("FROZEN", "SOURCES", "PREREG")})
