"""Fills the result note on hiding the electron's two leftover halves from the saved numbers in out/, and stops if a verdict does not follow from them.
Usage: hd_mknote.py <repository root> <clock> <test note> <its commit> <out> [file for the numbers]"""
import json, math, os, re, sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
root, clock, first, commit, out = sys.argv[1:6]
load = lambda name: json.load(open(os.path.join(HERE, "out", name + ".json")))
V, R = {}, {"CLOCK": clock, "FIRST": first, "COMMIT": commit}


def power(x, digits=1):
    e = math.floor(math.log10(x))
    m = f"{x / 10 ** e:.{digits}f}"
    if float(m) == 10:
        m, e = f"{1:.{digits}f}", e + 1
    return m + r"\times10^{%d}" % e


def powers(a, b, digits=1):
    """Two numbers with one power of ten."""
    e = math.floor(math.log10(b))
    x, y = (f"{v / 10 ** e:.{digits}f}" for v in (a, b))
    return (x if x == y else f"{x}$ to ${y}") + r"\times10^{%d}" % e


two = lambda x: f"{float('%.2g' % x):,.0f}" if x >= 10 else "%.1f" % x
to = lambda v, f: f % min(v) if f % min(v) == f % max(v) else (f + " to " + f) % (min(v), max(v))
span = lambda v: two(min(v)) if two(min(v)) == two(max(v)) else f"{two(min(v))} to {two(max(v))}"

# Q950
t = load("ties")
assert [len(t[k]["kinds by their labels"]) for k in "234"] == [1, 4, 8] and not t["3"]["one family on one voxel, with spin"] and len(t["4"]["one family on one voxel, with spin"]) == 7 and t["4"]["independent ties there"] == 10
assert sorted(t["a balanced triple of strands and a lepton"]) == ["QQQL", "uddn", "uude"]
V["Q950"] = "**Holds.** One kind of two waves, four of three waves, eight of four. One family on one voxel allows seven of the eight, with ten independent ties. Three of the kinds are three strands and a lepton."

# Q951, Q952
o, own, whole = load("offset_nets")["found"], load("offset_row_own")["found"], load("offset_row_whole")["found"]
wide = lambda d, deg, fam: d[str(deg)][fam]["nominal stretch"]
assert wide(o["cubic"], 90, "one family") < 1 and wide(o["four-port"], 90, "one family") < 1 and wide(own, 90, "one family") < 1 and wide(o["cubic"], 90, "three families") < 1
assert wide(o["four-port"], 90, "three families") > 1.6 and wide(whole, 90, "one family") > 1
c90, c0 = load("couple_90"), load("couple_0")
assert c90["one family"]["strongest that still locks voxel to voxel"] is None and c90["three families"]["strongest that still locks voxel to voxel"]
R["ONE90"] = "%.2f" % c90["one family"]["largest pull over what it needs, past the start"]
R["THREE90"] = "%.2f to %.2f" % (c90["three families"]["start by a weak grip, V"], c90["three families"]["strongest that still locks voxel to voxel"])
V["Q951"] = "**Fails in two clauses.** One family has no stretch in step on the cubic net, none on the four-port net and none at the inner end with their own part held. But with the whole last place held the recipe finds one, %.2f wide. Three families have none on the cubic net, and on the four-port net it is %.2f wide and not under 1.6. *Added after:* taken as one grip, a family at the inner end does not lock from voxel to voxel with the whole place held either (section 3)." % (
    wide(whole, 90, "one family"), wide(o["four-port"], 90, "three families"))
for net in ("cubic", "four-port"):
    for deg, want in ((0, 1), (90, math.sqrt(.5)), (120, .5), (180, 0)):
        assert all(abs(x - want) < .02 for x in o[net][str(deg)]["weight over D"].values()) and abs(o[net][str(deg)]["pull at second order over that without offset"] - math.cos(math.radians(deg))) < 1e-9
three = load("offset_three")["found"]["along the diagonal, finely"]
assert all(v < 1e-3 * float(k) for k, v in three.items() if float(k) <= 1.5) and all(abs(v - (float(k) - 1.5)) < 1e-6 for k, v in three.items() if float(k) > 1.5)
V["Q952"] = "**Holds.** Exactly so on both nets and at every strength. With three sorts of voxels in balance a weightless wave is left up to 1.5 hops. Above that they weigh what the grip has over 1.5 hops."
cell = lambda deg, fam: ", ".join("%.2f" % w if w > 1 else "none" for w in (wide(d, deg, fam) if fam in d.get(str(deg), {}) else 0 for d in (o["cubic"], o["four-port"], own))) if deg != 45 else ", ".join("%.2f" % wide(o[n], 45, fam) for n in ("cubic", "four-port")) + ", not worked"
R["OFFSETS"] = "\n".join(["| %s | %.2f | %s | %s | %s |" % (name, o["cubic"][str(deg)]["weight over D"]["0.5"], ("%.2f" % o["cubic"][str(deg)]["pull at second order over that without offset"]).replace("-", "−").replace("−0.00", "0.00"), cell(deg, "one family"), cell(deg, "three families"))
                           for deg, name in ((0, "none"), (45, "45 degrees"), (90, "90 degrees, a quarter turn"))]
                          + ["| 120 degrees | %.2f | −0.50 | the rotors of every second voxel turn over, and it is 60 degrees | the same |" % o["cubic"]["120"]["weight over D"]["0.5"], "| 180 degrees, half a turn | 0.00 | −1.00 | the same as none | the same |"])

# Q953
speeds, gaps = [], []
for N in (16, 24):
    s = load(f"seam_{N}_1")
    assert s["whirls"] == 4
    for way in ("three sectors", "smooth turn"):
        for k in ("0.0", "0.1", "0.2"):
            assert len(s[way][k]["levels inside half the weight"]) == 4
        speeds += s[way]["speeds over the wave's own"]; gaps.append(s[way]["0.0"]["next"])
assert all(abs(x - 1) < .05 for x in speeds)
R["SEAMV"] = to(speeds, "%.3f")
V["Q953"] = "**Holds.** Four seams, and exactly four weightless waves run along them for each two-part wave. The next level lies at %s of the weight. Their speed is %s of the wave's own." % (to(gaps, "%.2f"), to(speeds, "%.3f"))

# Q954, Q955
f = load("foam_pull")["found"]
best, strips = {}, []
for name, d in f.items():
    best[name] = min(x["share left"] for k, x in d.items() if isinstance(x, dict))
    assert abs(best[name] - d["bound, share left at least"]) < 1e-3
    strips += [x["strip at 3 spacings, per cent"] for k, x in d.items() if isinstance(x, dict)]
assert .3 < min(strips) and max(strips) < 3
R["STRIP1"] = to(strips, "%.1f")
V["Q954"] = "**Holds.** %s per cent are left, and the best offsets reach the least that is possible. The strip is %s per cent wide." % (", ".join("%.0f" % (100 * x) for x in best.values()), R["STRIP1"])
c = load("foam_contacts")["found"]
flat = [b for b in c["branches of the pull, least and most"] if b[1] - b[0] < 1e-9]
assert len(flat) == 2 and abs(max(b[1] for b in c["branches of the pull, least and most"]) - flat[0][1]) < 1e-9 and c["balanced"]["lowest level over D at D = v per hop"] < .15 and c["balanced"]["largest sum round a voxel"] < 1e-6
R["CONTACT"] = "%.4f" % c["balanced"]["lowest level over D at D = v per hop"]
V["Q955"] = "**Holds.** Two of four branches are flat to %s, right at the top. The leftovers weigh %s of the grip." % ("$" + power(max(b[1] - b[0] for b in flat), 0) + "$", R["CONTACT"])

# Q956
free = {tail: [load(f"free_{s}{tail}") for s in ("16_2", "16_4", "24_6", "24_8", "24_12")] for tail in ("", "_offset")}
low = [x["lowest level over D"] for x in free[""]]
off = [x["lowest level over D"] for x in free["_offset"]]
assert all(len(x) == 4 for x in low + off) and max(low[0]) < .35 and max(map(max, off)) < .35
assert max(low[1]) < .35 and .5 > min(low[2]) and np.mean(low[4]) < .7
R["OFFMAX"] = "%.2f" % max(map(max, off))
V["Q956"] = "**Fails in three of its numbers, all on the light side. The rest holds.** At 1.6 it is %s. At 3.2 it is %s and not 0.35 to 0.75, at 4.8 it is %s and not 0.5 to 0.85, at 9.5 it is %s and not 0.7 to 0.95. With the offset in the grip it is at most %s at every size." % (tuple(to(low[i], "%.2f") for i in (0, 1, 2, 4)) + (R["OFFMAX"],))

# Q957, Q958
edge, b, sh, st = load("pull_edge")["found"], load("band"), load("pull_shape")["found"], load("pull_stiff_own")["found"]
K = [1.587, 3.175, 4.762, 6.35, 9.524]
at = lambda k, fam=1: edge[f"own, D 0.8, KD/v {k}, families {fam}"]
slow = [at(k)["pull over the lock's edge"] for k in K]
xi = sh["length over which the direction is forgotten, over K"]
quick = [r / (xi * k) / 2 for r, k in zip(slow, K)]
assert min(slow) > 1 and min(quick) > 1 and all(edge[k]["band of the opposite pull, in the pull of the filled levels itself"] is None for k in edge if k.startswith(("own", "whole")))
lay = {k: d["share left with the offset"] for k, d in load("pull_layers")["found"].items()}
V["Q957"] = "**Fails.** One family is over the edge at every size, %s times at 1.6, %s at 3.2, %s at 4.8 and %s at 9.5, and three families three times as far. The offset in the grip takes %.0f per cent of the pull away at 1.6. From 3.2 on it makes the pull %s times as strong." % (
    two(slow[0]), two(slow[1]), two(slow[2]), two(slow[4]), 100 * (1 - lay["1.587"]), to([lay[k] for k in lay if k != "1.587"], "%.1f"))
V["Q958"] = "**Fails as fixed.** An opposite pull between nearest patches alone leaves no band at any size, since the vacuum's own pull reaches to the third neighbors. *Added after:* one that copies its reach does leave a band (section 5)."
m, v = st["found"]["0.8"]["leftovers' weight, hops"], st["speed, hop port lengths"]
CELL = 16 / (3 * 3 ** .5) / 2                                # room of a voxel on the four-port net, in ports cubed
R["SIZES"] = "\n".join("| %.1f | %s | %s | at most %.2f | %s | %s |" % (k, two((k * v / m) ** 3 / CELL), to(low[i], "%.2f"), max(off[i]), two(slow[i]), two(quick[i])) for i, k in enumerate(K))
R["FULL8"] = "%.2f" % m
B = b["smooth, 2 (the lines)"]
half = B["half the weight at KD/v"]
name = lambda g, s, fam=1: B[f"{g}, {s}, families {fam}"]
G = ("row, own part, D = 0.8", "empty space, cut at 10", "empty space, cut at 3")
S = (("slow pointer", "%.2f of the full weight, slow" % (1 / xi / half)), ("a pair of leftovers", "one full weight, what a pair of leftovers costs"), ("twice the full weight", "two full weights, past which nothing follows"))
per = lambda x: "%.1f to %.0f" % tuple(x["strip, per cent of the pull"]) if x["strip, per cent of the pull"][0] > 98.95 else "%.0f to %.0f" % tuple(x["strip, per cent of the pull"])
rows = []
for s, says in S:
    r = [name(g, s) for g in G]
    rows.append("| %s | %s (%s; %s) | **%s** (%s; %s) | %s |" % ((says,) + tuple(two(x["pull over the lock's edge"]) for x in r) + tuple(per(x) for x in r) + (per(name(G[0], s, 3)),)))
R["BANDS"] = "\n".join(rows)
kinds = [d for d in b.values() if d.get("half the weight at KD/v")]
every = lambda s: [d[f"{g}, {s}, families 1"]["pull over the lock's edge"] for d in kinds for g in G]
R["RSPAN"], R["RQUICK"] = span(every("slow pointer")), to(every("twice the full weight"), "%.0f")
R["OVER"] = two(name(G[0], "slow pointer")["pull over the lock's edge"])
short = lambda s: 100 - name(G[0], s)["strip, per cent of the pull"][0]
R["BELOWSLOW"], R["BELOWQUICK"] = "%.0f" % (100 / short("slow pointer")), "%.0f" % (100 / short("a pair of leftovers"))
R["BELOWSLOW"], R["BELOWQUICK"] = (str(10 * round(float(x) / 10)) for x in (R["BELOWSLOW"], R["BELOWQUICK"]))
R["ABOVE"] = "%.0f to %.0f" % tuple(name(G[0], s)["strip, per cent of the pull"][1] - 100 for s in ("slow pointer", "a pair of leftovers"))
ratio = [(name(G[0], s)["strip, per cent of the pull"][1] - 100) / short(s) for s, _ in S]
assert all(9 < x < 11 for x in ratio)
R["STIFF"] = "%.0f to %.0f" % tuple(b["stiffness times speed over weight squared"][G[0]] / b["stiffness times speed over weight squared"][g] for g in G[1:])
R["OTHERK"] = to([d["half the weight at KD/v"] for d in kinds], "%.0f")
R["OTHERR"] = span([d[f"{G[0]}, slow pointer, families 1"]["pull over the lock's edge"] for d in kinds if d is not B])
weak = b["grip weaker between patches, 2"]["lowest level by KD/v"]
R["WEAK"] = "%.0f to %.0f per cent" % (100 * min(weak.values()), 100 * max(weak.values()))
inside = load("strip_24_6")["found"]["weight inside the strip"]
ys = sorted(inside, key=float)
R["INSIDE"] = "%.2f at the lower edge, %.2f where the two just cancel, %.2f at the upper one" % (inside[ys[0]]["mean"], inside[min(ys, key=lambda y: abs(float(y) - 1))]["mean"], inside[ys[-1]]["mean"])
q = st["found"]["0.8"]["stiffness by q"]
R["QEVEN"] = "%.0f" % (100 * (1 - q["0.4"] / q["0.1"]))
R["PAIRS"] = "%.0f" % (100 * sh["share of the spread that pairs explain"])

# Q959 to Q961
x = load("mix")
assert all(d["grip on single voxels"]["R"] > .99999 and d["grip on single voxels"]["L"] > .99999 and d["grip on a voxel and the next"]["R"] < 1e-6 and d["grip on a voxel and the next"]["L"] > .99999 for d in x.values())
V["Q959"] = "**Holds.** Both halves alike to 1 part in $10^{5}$ with the first grip. With the second the electron's own half is held with less than $10^{-20}$. It is the arithmetic of a mirror."
s = load("sheet"); near, fine = s["far side"]["3.5e-29"], s["far side"]["1e-31"]
FIELDS = ("the Z at rest", "collisions at 13.6 TeV", "light of 1.4 PeV")
assert max(near[k]["18"] for k in FIELDS) < 1e-4 and near["depth for the Z to miss them"]["places"] > 1e10 and near["reach of light at least, meters"] > s["far side"]["distance of the Sun, meters"]
R["FAR"] = "\n".join("| %s | $%s$; at $10^{-31}$ m $%s$ |" % (k, powers(near[k]["13"], near[k]["18"]), powers(fine[k]["13"], fine[k]["18"])) for k in FIELDS)
R["FARZ"] = "%.0f to %.0f parts in $10^{10}$" % (1e10 * near["the Z at rest"]["13"], 1e10 * near["the Z at rest"]["18"])
R["DEPTHZ"] = "$" + power(near["depth for the Z to miss them"]["places"]) + "$"
V["Q960"] = "**Holds.** At most $%s$ is missing. The far side would have to lie %s places deep for the Z, and more than $%s$ m for light." % (power(max(near[k]["18"] for k in FIELDS), 0), R["DEPTHZ"], power(near["reach of light at least, meters"]))
z, w, col, h = s["Z"], s["fair weather, 100 V/m"], s["color"], s["Higgs out of gluons, over the table"]
assert 2 < z["over measured"] < 2.2 and z["neutrino kinds"] == 6 and w["all"] > 1e23 and col["ratio"] > 100 and h["six more heavy quarks"] > 20
R["ZW"] = "%.1f" % z["over measured"]
V["Q961"] = "**Holds,** as arithmetic. The Z %.2f times as wide, six kinds of neutrino, $%s$ pairs, color locking %s times lower, and Higgs bosons out of gluons %d times as often." % (z["over measured"], power(w["all"]), two(col["ratio"]), h["six more heavy quarks"])

# energies and the proton
L, p = load("ledger"), load("proton")
at35 = [L[D]["at 3.5e-29 m, GeV"] for D in ("0.8", "1.0")]
R["VOX"] = span([L[D]["voxels in a patch"] for D in L])
R["PORTS"] = to([L[D]["patch, port lengths"] for D in L], "%.0f")
R["LENGTH"] = to([L[D]["patch, port lengths"] / half for D in L], "%.1f")
R["FULL"] = to([L[D]["weight if all pointers were alike, hops"] for D in L], "%.2f")
R["LEFT"] = to([L[D]["leftovers weigh, hops"] for D in L], "%.2f")
assert .17 < min(L[D]["leftovers weigh, hops"] for D in L) and max(L[D]["leftovers weigh, hops"] for D in L) < .23      # "a fifth of a hop"
R["HEAVY"] = "$" + powers(min(d["leftover"] for d in at35), max(d["leftover"] for d in at35), 0) + "$"
R["PAIR"] = "$" + powers(min(d["to make a pair"] for d in at35), max(d["to make a pair"] for d in at35)) + "$"
R["GIVES"] = "$" + powers(min(d["given off a voxel and family"] for d in at35), max(d["given off a voxel and family"] for d in at35)) + "$"
R["LOWER"] = to([L[D]["filled levels lower by, hops a voxel and family"] for D in L], "%.1f")
R["OUT"] = to([L[D]["random pointers cost, hops a patch"] for D in L], "%.0f")
R["OUTVOX"] = to([1e3 * L[D]["random pointers cost, hops a patch"] / L[D]["voxels in a patch"] for D in L], "%.0f")
T = p["tie of a patch over one voxel's, by the rotor's first turn"]
R["TIES"] = span([x for k, x in T.items() if k.endswith("slow")])
R["TIESQ"] = span([x for k, x in T.items() if k.endswith("twice the full weight")])
rows, share = [], lambda x: "none" if x == 0 else "%.1g per cent" % (100 * x) if x < .1 else "%.0f per cent" % (100 * x) if x < .995 else "all but %.0f in 10,000" % (1e4 * (1 - x))
for pat, says in (("Q, U and E", "left quark, right up, right electron"), ("all five sorts", "all five sorts of half")):
    a, c = ([p[pat][f"{tie}, slow, voxels {d} m apart"] for tie in ("D 0.6", "D 0.8")] for d in ("3.5e-29", "1e-31"))
    mids = sorted(y["middle"] for y in a)
    mid = "%.2f to %.2f" % tuple(mids) if mids[0] > 1e-3 else "$%s$" % powers(*mids)
    bad, badf = sorted({share(y["share of draws that break a limit"]) for y in a}), sorted({share(y["share of draws that break a limit"]) for y in c})
    bad = bad[0] if len(bad) == 1 else "%s to %s" % (bad[0].replace(" per cent", ""), bad[1]) if "all" not in bad[0] else "all but a few in 10,000"
    badf = badf[0] if len(badf) == 1 else "%s to %s" % (badf[0].replace(" per cent", ""), badf[1])
    rows.append(f"| the whole last place | {says} | {mid} | {bad} | {badf} |")
R["PROTON"] = "\n".join(rows)
key = "largest spacing at which 95 of 100 draws keep every limit, m, D 0.8, slow"
R["NEAR"], R["NEARALL"] = "$" + power(p["Q, U and E"][key]) + "$", "$" + power(p["all five sorts"][key]) + "$"

SHORT = {
    "Q950": "ties that leave color, weak force and light alone: one kind of two waves, four of three, all barred by spin, eight of four. One family on one voxel allows seven of the eight, ten independent. Three kinds are a balanced triple of strands with a lepton",
    "Q951": "with a quarter turn between neighbors one family has no stretch in step: not on the cubic net, the four-port net, or at the row's inner end with their own part or the whole last place held. Three families: none on the cubic net, under 1.6 wide on the four-port net",
    "Q952": "if the pointers agree, the leftovers weigh 1, 0.71, 0.50, 0 of the grip at 0, 90, 120, 180 degrees, and the pull is 1, 0, −0.5, −1. Three sorts of voxels in balance leave them weightless up to 1.5 hops",
    "Q953": "three voxels in balance round a seam: exactly one weightless one-way wave to a seam and two-part wave, within 5 per cent of its speed",
    "Q954": "on Kelvin's foam at least 29, 22, 10 per cent of the pull is left, and the best set leaves at most 1.6 times that. The strip for a grip of one voxel stays 0.3 to 3 per cent wide",
    "Q955": "pointers on contacts, four round a voxel in balance: two of four branches are flat at the top, so they never lock. The leftovers weigh less than 0.15 of the grip",
    "Q956": "one pointer to a patch, pointers by chance: under 0.35 of the full weight at a size of 1.6, 0.35 to 0.75 at 3.2, 0.5 to 0.85 at 4.8, 0.7 to 0.95 at 9.5. With a quarter turn in the grip under 0.35 at every size",
    "Q957": "slow pointers, one family: under the lock's edge at 3.2, over it at 9.5; three families over it from 4.8 on. The offset in the grip takes more than half of the pull away",
    "Q958": "with an opposite pull between nearest patches three families have a band in which nothing locks, at every size from 4.8 to 9.5, its top at least 1.4 times its bottom",
    "Q959": "in a balanced mix a grip on single voxels holds the electron's own half as hard as the leftover. One that reads a voxel and the next holds the leftover in full and the electron's own not at all",
    "Q960": "through a row of 13 to 18 places every known field arrives with less than 1 part in $10^{4}$ missing. To miss the Z takes $10^{10}$ places, to miss light more than the way to the Sun",
    "Q961": "weightless leftovers make the Z 2.0 to 2.2 times as wide, six light neutrinos, over $10^{23}$ pairs a second in each cubic meter of fair weather, color locking 100 times lower. Weighed by the coat they give Higgs bosons out of gluons 20 times too often"}
R["LINES"] = "\n".join(f"| {k} | {SHORT[k]} | {V[k]} |" for k in SHORT)
verdicts = [V[k].split(".")[0].strip("* ") for k in SHORT]
assert sum(v.startswith("Holds") for v in verdicts) == 8 and [k for k, v in zip(SHORT, verdicts) if v.startswith("Fails in")] == ["Q951", "Q956"] and [k for k, v in zip(SHORT, verdicts) if v == "Fails" or v == "Fails as fixed"] == ["Q957", "Q958"]

text = open(os.path.join(HERE, "hd_note_template.txt"), encoding="utf-8").read()
used = set(re.findall(r"@([A-Z0-9]+)@", text))
assert used <= set(R), used - set(R)
for k in used:
    text = text.replace(f"@{k}@", R[k])
assert "@" not in text.replace("`main` @ `", "") and "—" not in text and "–" not in text, re.findall(r".{20}[@—–].{20}", text)
open(os.path.join(root, out), "w", encoding="utf-8").write(text)
if len(sys.argv) > 6:
    json.dump(R | V, open(sys.argv[6], "w"), indent=1)
print("note written,", len(text), "characters; unused:", sorted(set(R) - used))
print({k: R[k] for k in sorted(R) if len(R[k]) < 90})
