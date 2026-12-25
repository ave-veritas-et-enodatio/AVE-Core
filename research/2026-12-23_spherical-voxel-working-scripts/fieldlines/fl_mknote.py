"""Fills the result note of the step on field lines in place of the pointer from the saved outputs, and refuses if any fixed line's verdict no longer follows from them.
Usage: fl_mknote.py <folder of outputs> <repository root> <clock> <prereg> <commit> <what a second run showed, a text file> <out>"""
import glob, json, math, os, re, sys

F, root, clock, prereg, commit, twice, out = sys.argv[1:8]
HERE = os.path.dirname(os.path.abspath(__file__))
J = lambda n: json.load(open(os.path.join(F, n + ".json"), encoding="utf-8"))


def one(p):
    r = glob.glob(os.path.join(root, "research", p))
    assert len(r) == 1, (p, r)
    return os.path.relpath(r[0], root)


def find(f, exc):
    h = [i + 1 for i, l in enumerate(open(os.path.join(root, f), encoding="utf-8").read().split("\n")) if exc in l.replace("**", "")]
    assert h, (f, exc)
    return h[0]


minus = lambda t: t.replace("-", "−")
fix = lambda x, n: minus("%.*f" % (n, x))
comma = "{:,}".format
cells = lambda xs: " | ".join(xs)
LEVEL, OPP = "above charges that exclude", "how far two crossings are from counting opposite"


def sci(x):
    a, b = ("%.0e" % x).split("e")
    return ("$%s\\times10^{%d}$" % (a, int(b))) if a != "1" else "$10^{%d}$" % int(b)


# ---------------------------------------------------------------- Q1800, Q1801
pointer, blk = J("pointer"), J("block")
assert pointer["orders of the ports"] == 24 and pointer["largest difference between a crossing on the lines and the click on the two pointers, after renaming"] < 1e-12 and pointer["ways that belong to one hand and to the other"] == [8, 8]
two, four, big = blk["room for one, 2 charges"], blk["room for one, 4 charges"], blk["the voxel of section 9CH, 8 charges"]
assert two["levels"] == two["levels of charges that exclude, over all patterns"] == 192 and two["patterns of half turns"] == 32 and max(two["largest difference"], four["largest difference"]) < 1e-10
assert abs(big["lowest level"] + 42.332021) < 1e-6

# ---------------------------------------------------------------- Q1802, Q1803
jit, jit6 = J("jitter_10"), J("jitter_6")
jitter = jit["jitter by contact"][0]
assert 1.5 < jitter < 2.5 and max(jit["jitter by contact"]) - min(jit["jitter by contact"]) < 1e-9
cages = [J("cage_%s_10" % s) for s in ("0_1", "0_4", "0_9", "4_5", "4_9")]
apart = [c["distance to plain ends"] for c in cages]
bare = cages[0]["without lines"]["distance"]
less = [100 * (1 - a / bare) for a in apart]
assert max(abs(c["rule against charges that exclude"]) for c in cages) < 1e-13 and all(abs(x) < 15 for x in less)
light = J("light")
assert light["loads"] == 20 and light["largest difference of any level"] < 1e-9
room = [1, 2, 3, 5, 10]
match = [J("match_0_%d" % m)["higher by, if light's ring currents lack the rule"] for m in room]
kept = [J("cage_0_1_%d" % m) for m in room]
assert .8 < match[-1] < 1.2 and max(abs(c["rule against charges that exclude"]) for c in kept) < 1e-13

# ---------------------------------------------------------------- Q1804 to Q1806
search = lambda reads, seeds, tail="": [J("search_%s_%d%s" % (reads, s, tail)) for s in seeds]
runs = {r: search(r, range(12)) for r in ("full", "odd")}
good = {}
for r, ds in runs.items():
    assert all(d["charges"] == 10 and d["swap"] == 1.5 and d["own rule for two charges on a voxel"] and d["137 times the strength of light, in the lines' own energy"] == 0 for d in ds)
    assert min(d[LEVEL] for d in ds) > -1e-4
    good[r] = sum(abs(d[LEVEL]) < 1e-3 for d in ds)
    assert good[r] >= 3 and max(d[OPP] for d in ds if abs(d[LEVEL]) < 1e-3) < .01
assert good == {"full": 12, "odd": 12}
phases = {r: ds[0]["phases that are free"] for r, ds in runs.items()}
assert phases == {"full": 1056, "odd": 64}
every = runs["full"] + runs["odd"]
S = J("strength")
gains = [S[k]["the rule gains"] for k in ("none", "1/137", "3/137", "10/137", "30/137", "100/137")]
assert .7 < gains[1] < .8 and gains[3] > .4
for x in ("_light1", "_light10", "_swap0.5", "_swap1", "_swap2"):
    assert all(abs(d[LEVEL]) < 1e-6 and d[OPP] < .01 for d in search("odd", (0, 1), x)), x

both = {s: J("both_" + s) for s in ("0.5", "1", "1.5", "2")}
WITH, NONE = "crossings read the lines, with the own rule", "crossings read nothing, without the own rule"
own_only, lines_only = "crossings read nothing, with the own rule", "crossings read the lines, without the own rule"
gained = [b[own_only] - b[WITH] for b in both.values()]
without = {"0.5": search("odd", (0, 1), "_own0_swap0.5"), "1": search("odd", (0, 1), "_own0_swap1"), "1.5": search("odd", range(4), "_own0") + search("full", range(4), "_own0"), "2": search("odd", (0, 1), "_own0_swap2")}
own_starts = [d for ds in without.values() for d in ds]
assert min(d[OPP] for d in own_starts) > 1.9 and all(not d["own rule for two charges on a voxel"] for d in own_starts)
no_own = [min((d[LEVEL] for d in ds)) for ds in without.values()]
assert -7e-4 < no_own[0] < 0 < min(no_own[1:])
fills = {r: [min(d[LEVEL] for d in search(r, (0, 1), "_charges%d" % n)) for n in range(4, 10)] + [min(d[LEVEL] for d in runs[r])] for r in ("odd", "full")}
assert all(abs(fills[r][i]) < 2e-5 for r in fills for i in (0, 4, 6)) and all(fills[r][i] < -.03 for r in fills for i in (1, 2, 3, 5))
level = lambda x, n=3: "0" if abs(x) < 2e-5 else fix(x, n)

# ---------------------------------------------------------------- Q1807
whole = J("whole")
voxel, pair = whole["one voxel"], whole["two voxels joined by all four ports, how much their rules change"]
number, half = voxel["with a number at the end of an odd line"], voxel["with half a unit at the end of an odd line"]
assert [number[k]["whole"] for k in ("turns and mirror", "and the film with charges exchanged", "and the film alone", "and both films")] == [True, True, False, False] and all(v["whole"] for v in half.values())
assert max(v for k, v in pair.items() if k != "states") < 1e-12

# ---------------------------------------------------------------- foam, added after
foam = J("foam")
QUARTER, SIGN = "if every odd ring holds a quarter of a turn", "if every ring counts plus or minus"
pick = lambda d, how, words: next(v for k, v in d[how].items() if k.endswith(words))
agree = [pick(d, how, words) for d in foam.values() for how, words in (("plain crossings", QUARTER), ("crossings that count a quarter of a turn", SIGN))]
other = [pick(d, how, words) for d in foam.values() for how, words in (("plain crossings", SIGN), ("crossings that count a quarter of a turn", QUARTER))]
assert max(agree) < 1e-12 and min(other) > .3 and round(max(other), 1) == 1.1

V = {
    "Q1800": "**Holds,** for all 24 orders, to $6\\times10^{-15}$.",
    "Q1801": "**Holds.** To $9\\times10^{-15}$ hop, and the lowest level is $%.6f$ hop." % big["lowest level"],
    "Q1802": "**Holds.** The jitter is %s. The levels agree to $10^{-14}$ hop for all five choices of where the balancing charges sit. Light changes the distance by %s to %s per cent." % (fix(jitter, 2), fix(min(less), 1), fix(max(less), 1)),
    "Q1803": "**Holds.** The levels agree to $3\\times10^{-13}$ hop. Without the rule in light's ring currents the end lies %s hop higher." % fix(match[-1], 3),
    "Q1804": "**Holds.** All 12 end there, within %s hop, and none lower. Crossings count opposite to %s." % (sci(max(abs(d[LEVEL]) for d in runs["full"])), sci(max(d[OPP] for d in runs["full"]))),
    "Q1805": "**Holds.** All 12 again, within %s hop, and crossings count opposite to %s." % (sci(max(abs(d[LEVEL]) for d in runs["odd"])), sci(max(d[OPP] for d in runs["odd"]))),
    "Q1806": "**Holds.** By %s and %s hop." % (fix(gains[1], 3), fix(gains[3], 3)),
    "Q1807": "**Holds.**",
}
fz = []
for x in open(os.path.join(root, prereg), encoding="utf-8").read().split("\n"):
    q = re.match(r'^- (Q\d+): "(.*)"\s*$', x)
    if q:
        fz.append('- Frozen (%s): "%s" %s' % (q.group(1), q.group(2), V.pop(q.group(1))))
assert len(fz) == 8 and not V

files = {"TEST": prereg, "LINKS": one("2026-12-24_half-spin-and-exclusion-both-come-from-one-yes-or-no-rule*_result.md"), "LIVING": "research/2026-12-23_spherical-voxel-effort_WHERE-IT-STANDS.md"}
src = [tuple(x.split("|", 1)) for x in open(os.path.join(HERE, "fl_quotes.txt"), encoding="utf-8").read().strip().split("\n")]
u, w, wo = jit["a line's store U, in hops"], S["1/137"], "lines on a contact, root mean square, with the rule"
hold = {"CLOCK": clock, "PREREG": prereg, "COMMIT": commit, "FROZEN": "\n".join(fz), "ORDERS": str(pointer["orders of the ports"]), "WRONGHAND": str(pointer["how many of the sixteen ways could be matched with two right-handed pointers instead"]),
        "U": fix(u, 3), "K": fix(jit["a ring's hold K, in hops"], 1), "JITTER": fix(jitter, 2), "JITTERWAVE": fix(jit["by the simple sum for waves"], 2), "JITTER6": fix(jit6["jitter by contact"][0], 2), "WAYS": comma(jit["ways"]),
        "DISTLOW": fix(min(apart), 3), "DISTHIGH": fix(max(apart), 3), "DISTBARE": fix(bare, 3), "LESSLOW": "%.0f" % min(less), "LESSHIGH": "%.0f" % max(less), "MISMATCH": fix(match[-1], 3),
        "ROOMDIST": cells(fix(c["distance with lines over distance without"], 2) for c in kept), "ROOMCOST": cells(fix(x, 2) for x in match), "NOTHING": fix(gained[2], 3), "FULLGOOD": "%d of 12" % good["full"], "ODDGOOD": "%d of 12" % good["odd"],
        "ROUNDSLOW": str(min(d["rounds"] for d in every)), "ROUNDSHIGH": str(max(d["rounds"] for d in every)), "NEAR": sci(max(abs(d[LEVEL]) for d in every)), "OPPFULL": sci(max(d[OPP] for d in runs["full"])), "OPPODD": sci(max(d[OPP] for d in runs["odd"])),
        "OWNSTARTS": str(len(own_starts)), "GAINS": cells(fix(x, 3) for x in gained), "NOOWN": cells(("+" if x > 0 else "") + fix(x, 4 if abs(x) < .01 else 3) for x in no_own), "BOTHGAIN": fix(both["1.5"][NONE] - both["1.5"][WITH], 3),
        "FILLODD": cells(level(x) for x in fills["odd"]), "FILLFULL": cells(level(x) for x in fills["full"]), "STRENGTHS": cells(fix(x, 3) for x in gains), "TWOSTATES": comma(pair["states"]),
        "STORED": fix(u / 2 * jitter ** 2, 2), "LIGHTREST": fix(jit["lowest level"], 2), "GAIN137": fix(gains[1], 3), "MORESTORED": fix(4 * u / 2 * (w[wo] ** 2 - w["without the rule"] ** 2), 3), "FOAMNEAR": sci(max(agree)),
        "BLOCK": fix(big["lowest level"], 6), "BLOCKSTATES": comma(big["states"]), "TWICE": open(twice, encoding="utf-8").read().strip(), "SOURCES": "\n".join('- `%s`:%d: "%s"' % (files[f], find(files[f], q), q) for f, q in src)}
assert .6 < both["1.5"][lines_only] - both["1.5"][WITH] < .8 and .45 < 12 * u / 2 * jitter ** 2 / jit["lowest level"] < .55
t = open(os.path.join(HERE, "fl_note_template.txt"), encoding="utf-8").read()
for k, v in hold.items():
    assert "<<%s>>" % k in t, k
    t = t.replace("<<%s>>" % k, v)
assert "<<" not in t, re.findall("<<[A-Z0-9]+>>", t)
assert "—" not in t, "a long dash"
open(out, "w", encoding="utf-8").write(t)
print("written", len(t.split("\n")), "lines;", {k: v for k, v in hold.items() if k not in ("FROZEN", "SOURCES", "PREREG")})
