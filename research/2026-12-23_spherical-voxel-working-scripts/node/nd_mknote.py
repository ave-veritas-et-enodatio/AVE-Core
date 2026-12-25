"""Fills the result note on the electron's two unseen partner waves and a node on every voxel from the saved numbers in out/, and stops if a verdict does
not follow from them.      Usage: nd_mknote.py <repository root> <clock> <test note> <its commit> <out>"""
import json, math, os, re, sys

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


def plain(x):
    """Two digits, no powers."""
    return f"{float('%.2g' % x):,.0f}" if x >= 10 else "%.1f" % x


to = lambda v, f: f % min(v) if f % min(v) == f % max(v) else (f + " to " + f) % (min(v), max(v))

# Q943
c = load("count")
assert c["channels each way"] == [4, 4] and c["independent joints"] == 4 == c["independent joints of four waves"] and c["common factor of that set"] == 1 and not c["quark count can be kept by all"]
assert c["independent joints that keep the quark count"] == 3 and not c["smaller fluxoids with fewer than eight channels"] and c["largest clash of three labels"] == 0
assert c["labelled waves alone"]["channels"] == 4 and c["labelled waves alone"]["independent joints"] == 1
V["Q943"] = "**Holds.** Eight channels, four each way, and no smaller whole fluxoid. Four independent joints of four waves each stop all eight, and what is left has one lowest state. Only three of the four can keep the number of quarks. The four labelled channels have one joint among themselves, and would need two."
R["NJOINTS"] = str(c["joints of up to six waves"])
QUARKS = {0: "nothing", 3: "three quarks and a lepton", -3: "three quarks and a lepton, all turned round"}
say = lambda t: t.replace("<->", "→").replace(", left", " (left)")
assert all((j["quarks it ends, in thirds"] == 3 * j["leptons"]) for j in c["a set of four-wave joints that stops all"])
R["JOINTS"] = "\n".join(f"| {say(j['joint'])} | {QUARKS[j['quarks it ends, in thirds']]} |" for j in c["a set of four-wave joints that stops all"])

# Q944
runs = {k: v for k, v in load("step_runs").items() if isinstance(v, dict)}
NAMES = ["three directions, time in steps too, four strands on a site", "four directions, the same", "honeycomb, four kinds, a four-wave joint of both signs", "honeycomb, two layers, spins tied across", "the same, charges tied as well"]
found, off, rows, full = [], [], [], {}
for name, (k, v) in zip(NAMES, runs.items()):
    a, b = v["published start and end"]
    s, f = v["short"], v.get("full")
    off.append(s["start"] / a - 1)
    assert abs(off[-1]) < .15 and s["end"] > b
    full[name] = f
    r = lambda x: "none, passage at %s" % x if a == b else x
    seen = f"no stretch, one passage at {a:g}" if a == b else f"a stretch, {a:.2f} to {b:.2f}"
    est = "time in steps, so it does not apply" if f is None else (f"none; pairing would start at {f['start']:.2f}" if not f["end"] else f"a stretch, {f['start']:.2f} to {f['end']:.2f}")
    rows.append(f"| {name} | {seen} | {est} | {s['start']:.2f} to {s['end']:.2f}, width {s['nominal stretch']:.2f} |")
widths = [v["short"]["nominal stretch"] for v in runs.values()]
assert widths.index(max(widths)) == 4 and not full[NAMES[2]]["end"] and not full[NAMES[3]]["end"] and full[NAMES[4]]["end"] > 3.49 and widths[1] < widths[0]
mark = max(widths[i] for i in (0, 2, 3))
assert abs(mark - 1.735) < 1e-3
R["RUNS"], R["STARTOFF"], R["MARK"] = "\n".join(rows), "%.0f" % (100 * max(map(abs, off))), "%.2f" % mark
V["Q944"] = "**Holds, and the full recipe does better than I had asked of it.** The starts are off by −%.0f to +%.0f per cent. The short form ends too late in all five. The full recipe finds no stretch in the two runs that found none, and one in the run that found one, %.2f to %.2f against 2.45 to 3.49." % (
    -100 * min(off), 100 * max(off), full[NAMES[4]]["start"], full[NAMES[4]]["end"])

# Q945 and Q948
alone, pair = load("step_alone"), load("pair")
PLACE = {"cubic net alone": alone["cubic"], "four-port net alone": alone["four-port"], "row, its middle": load("step_middle_6"), "row, inner end, a node for each hand of the last place": load("step_inner_whole_8_10"),
         "the same on the last two places": load("step_inner_two_8_8"), "the same on the last three places": load("step_inner_three_8_6"), "row, inner end, the twins' own part only": load("step_inner_own_8_10")}
EXACT = {"row, its middle": "middle", "row, inner end, a node for each hand of the last place": "whole", "the same on the last two places": "two"}
rows, one, three = [], {}, {}
for name, d in PLACE.items():
    f, s, t = d["one family"]["full"], d["one family"]["short"], d["three families"]["full"]
    one[name], three[name] = f["nominal stretch"], t["nominal stretch"]
    few = [d[k]["full"] for k in ("k = 1, six numbers", "k = 1, four numbers")]
    assert f["nominal stretch"] > 1 and t["nominal stretch"] > 1.7 * f["nominal stretch"] and d["three families"]["short"]["nominal stretch"] > 1.7 * s["nominal stretch"] and not any(x["end"] for x in few)
    p = "%.2f" % pair[EXACT[name]]["one family"]["nominal stretch"] if name in EXACT else ("not worked" if "three" in name else "one node to a voxel")
    rows.append(f"| {name} | {f['start']:.2f} to {f['end']:.2f}, **{f['nominal stretch']:.2f}** | {s['nominal stretch']:.2f} | {p} | {t['nominal stretch']:.2f} | none ({to([x['pull over turning, at most'] for x in few], '%.2f')}) |")
R["STRETCH"] = "\n".join(rows)
own, whole = PLACE["row, inner end, the twins' own part only"], PLACE["row, inner end, a node for each hand of the last place"]
assert own["one family"]["short"]["nominal stretch"] < 1 and all(PLACE[k]["one family"]["short"]["nominal stretch"] > mark for k in PLACE if "own" not in k)
four = {k: one[k] for k in one if "two" not in k and "three" not in k}
V["Q945"] = "**Holds in the full recipe, in all arrangements. In the short form it fails for the twins' own part.** The widths are %s. Three families on one node make it %s times as wide as one. In the short form the widths are %s, against a mark of %.2f, but for the twins' own part, where there is no stretch (%.2f)." % (
    ", ".join("%.2f (%s)" % (four[k], {"cubic net alone": "cubic", "four-port net alone": "four-port", "row, its middle": "middle of the row"}.get(k, "inner end, own part" if "own" in k else "inner end, whole last place")) for k in four),
    to([three[k] / one[k] for k in four], "%.1f"), to([PLACE[k]["one family"]["short"]["nominal stretch"] for k in four if "own" not in k], "%.2f"), mark, own["one family"]["short"]["nominal stretch"])
R["A_WHOLE"], R["B_WHOLE"], R["A3_WHOLE"] = "%.1f" % whole["one family"]["full"]["start"], "%.1f" % whole["one family"]["full"]["end"], "%.1f" % whole["three families"]["full"]["start"]
R["WMIN"], R["WMAX"], R["OWNSHORT"] = "%.1f" % min(one.values()), "%.1f" % max(one.values()), "%.2f" % own["one family"]["short"]["nominal stretch"]
q = own["mean square of the direct steps"] / whole["mean square of the direct steps"]
assert .2 < q < .27
R["QUARTER"] = "a quarter"
lower = [100 * (1 - pair[k]["upper end times"]) for k in ("middle", "whole", "two")]
R["PAIRLO"], R["PAIRHI"] = "%.0f" % min(lower), "%.0f" % max(lower)
assert all(pair[k]["one family"]["nominal stretch"] > 1.9 for k in ("middle", "whole", "two"))
k2 = {k: PLACE[k]["k = 2, six numbers"]["full"]["nominal stretch"] for k in PLACE if k.startswith(("row", "the same"))}
assert k2["row, inner end, a node for each hand of the last place"] == 0 == k2["row, inner end, the twins' own part only"]
R["K2LO"], R["K2HI"] = ("%.2f" % f([x for x in k2.values() if x]) for f in (min, max))
k4 = {k: PLACE[k]["k = 4, six numbers"]["full"]["nominal stretch"] for k in PLACE if k.startswith(("row", "the same"))}
assert k4.pop("row, inner end, the twins' own part only") == 0
R["K4LO"], R["K4HI"] = ("%.1f" % f(k4.values()) for f in (min, max))

short = lambda net, w: alone[net][w]["short"]["nominal stretch"]
wide = lambda net, w: alone[net][w]["full"]["nominal stretch"]
K1, K4 = ("k = 1, six numbers", "k = 1, four numbers"), ("k = 4, six numbers", "k = 4, nine numbers")
assert all(wide(n, w) == 0 for n in ("cubic", "four-port") for w in K1) and all(wide(n, w) > 1 for n in ("cubic", "four-port") for w in K4)
assert all(short("cubic", w) < mark < short("four-port", w) for w in K1) and short("cubic", K4[1]) < mark < min(short("cubic", K4[0]), short("four-port", K4[0]), short("four-port", K4[1]))
V["Q948"] = "**Holds in the full recipe, on both nets. In the short form it fails in two places.** With $k=1$ there is no stretch on either net, with $k=4$ there is one, %s times wide. In the short form a node with $k=1$ on the four-port net lies above the mark, %s, and one with $k=4$ and nine numbers on the cubic net just below it, %.2f. *Added after:* along the row a node with $k=1$ has no stretch in either form." % (
    to([wide(n, w) for n in ("cubic", "four-port") for w in K4], "%.1f"), to([short("four-port", w) for w in K1], "%.2f"), short("cubic", K4[1]))
assert all(PLACE[k][w]["short"]["nominal stretch"] < mark for k in PLACE if k.startswith(("row", "the same")) for w in K1)

# Q946
m = load("step_mixtures")
low, tried = m["k = 8"]["lowest of all mixtures"], m["k = 8"]["mixtures tried"]
assert low < mark and low == m["k = 8"]["charging energy alone"]
known = {f: {n: 100 * m[n][f]["change"] for n in ("cubic", "four-port")} for f in ("short", "full")}
alone_c = {n: m[n + ", charging energy alone"] for n in ("cubic", "four-port")}
assert all(0 < x < 10 for x in known["full"].values()) and 10 < known["short"]["four-port"] < 11 and all(x["short"]["nominal stretch"] > mark and x["full"]["nominal stretch"] > 1 for x in alone_c.values())
V["Q946"] = "**The first half fails, by one per cent. The second holds in the full recipe and fails by a hair in the short form.** Of %s mixtures the lowest is a node of charging energy alone, %.3f against a mark of %.3f. But that is on a net all of whose levels are alike, and no net with light waves is like that. On the cubic net it is %.2f and on the four-port net %.2f. The known forces' own charging energy changes the stretch by %+.1f and %+.1f per cent, in the short form by %+.1f and %+.1f." % (
    f"{tried:,}", low, mark, alone_c["cubic"]["short"]["nominal stretch"], alone_c["four-port"]["short"]["nominal stretch"], known["full"]["cubic"], known["full"]["four-port"], known["short"]["cubic"], known["short"]["four-port"])
R["CHARGE_C"], R["CHARGE_F"] = "%.1f" % alone_c["cubic"]["full"]["nominal stretch"], "%.1f" % alone_c["four-port"]["full"]["nominal stretch"]
R["KNOWN_C"], R["KNOWN_F"] = "%.0f" % known["full"]["cubic"], "%.0f" % known["full"]["four-port"]

# Q947
past, odd, rings, ins = load("behind_past_30"), load("behind_past_31"), load("behind_rings_6"), load("behind_inside_9")
COSTS = (3, 10, 40)
def twin(d, name):
    inner = [x for x in d[name] if not x["at the outer end"]]
    assert len(inner) == 1 == len(d[name]) - 1 and inner[0]["wave number, in halves"] == [0, 0, 0] and inner[0]["hand"] == 1
    return inner[0]
bare = twin(past, "nothing")
on = lambda where, back: [twin(past, f"{where}, one wave costs {c} hops")["shares of the last five depths"][-1 - back] for c in COSTS]
one_back, two_back, three_back = on("whole last depth", 1), on("last two depths", 2), on("last three depths", 3)
assert .6 < min(one_back) and max(one_back) < .7 and max(on("whole last depth", 0) + on("last two depths", 0) + on("last two depths", 1)) < 1e-3
two_places = [a + b for a, b in zip(one_back, on("whole last depth", 3))]
level = lambda d, where: max(twin(d, f"{where}, one wave costs {c} hops")["level, hops"] for c in COSTS)
assert max(level(past, "whole last depth"), level(odd, "last two depths"), level(past, "last three depths")) < 1e-13 and 1e-5 < level(past, "last two depths") < 3e-4
ring = rings["own part"]["rings through a corner of the zone"]
worst = max(x["largest level on it, hops"] for x in ring)
assert len(ring) == 2 and worst < 1e-11 and all(x["closes after steps"] < 399 for x in ring) and all("rings through a corner of the zone" not in rings[k] for k in ("nothing", "whole last depth", "last two depths"))
heavy = {k: ins[k]["heaviest"] for k in ("own part", "whole last depth")}
assert max(heavy.values()) < 1
V["Q947"] = "**The main sentence and the last one hold. Two numbers and one clause fail.** Past the stretch the twins are weightless again, one place further in for each place that is held. But they sit there with %s per cent, not 80. With the next place before that it is %s. At rest they are below a millionth of a hop only if an odd number of places is left; else the row's own leak shows, $%s$ of a hop in a row of 30. And with a node on their own part alone the weightless waves on this net are not seven kinds but three whole rings, and one more at rest. In step they weigh at most %.2f and %.2f of a hop." % (
    to([100 * x for x in one_back], "%.0f"), to([100 * x for x in two_places], "%.0f"), power(level(past, "last two depths")), heavy["whole last depth"], heavy["own part"])
R["L_NOTHING"], R["L_WHOLE"], R["L_TWO"] = "%.0f" % (100 * bare["shares of the last five depths"][-1]), to([100 * x for x in one_back], "%.0f"), to([100 * x for x in two_back + three_back], "%.0f")
R["LEAK"], R["RING"] = power(level(past, "last two depths")), power(worst)
R["HEAVYWHOLE"], R["HEAVYOWN"], R["HEAVY"] = "%.2f" % heavy["whole last depth"], "%.2f" % heavy["own part"], "%.1f" % max(heavy.values())

# Q949
p = load("proton")
F, Q, N = p["all five sorts"], p["Q, U and E"], p["no barrier at all"]
S = "the shortest of all six"
share = "share of draws a thousand times over every limit"
assert Q[share] > .95 > .5 > F[share]
least = lambda d: min((d[k]["middle"], k) for k in p["limits in years"])[1]
assert least(F) == least(Q) == "neutrino and charged kaon"
V["Q949"] = "**Holds for the pattern Q, U, E, fails with all five sorts mixing.** %.0f of 100 draws lie 1,000 times over every limit with the first, and %.0f with the second. There %.0f of 100 break a limit." % (100 * Q[share], 100 * F[share], 100 * (1 - F["share of draws over every limit"]))
gain = [math.log10(d[S]["middle"] / N["middle"]) for d in (F, Q)]
R["GAINLO"], R["GAINHI"] = "%.0f" % min(gain), "%.0f" % max(gain)
R["PQUE"] = "a million" if 7e5 < Q[S]["middle"] < 2e6 else sys.exit("say it anew")
fine = "the shortest of all six at 1e-31 m, one in twenty below"
R |= {"N_MID": power(N["middle"]), "N_LOW": power(N["one in twenty below"]), "F_MID": plain(F[S]["middle"]), "F_LOW": "%.2f" % F[S]["one in twenty below"], "Q_MID": power(Q[S]["middle"]), "Q_LOW": plain(Q[S]["one in twenty below"]),
      "F_SHARE": "%.0f" % (100 * F[share]), "Q_SHARE": "%.0f" % (100 * Q[share]), "F_BREAK": "%.0f" % (100 * (1 - F["share of draws over every limit"])), "Q_BREAK": "%.2f" % (100 * (1 - Q["share of draws over every limit"])),
      "F_FINE": power(F[fine]), "Q_FINE": power(Q[fine]), "N_FINE": power(N["one in twenty below"] * 350 ** 4), "DRAWS": f"{int(p['draws']):,}", "NOBARRIER": power(N["spacing at which the middle draw meets the limits, m"])}
like = "draws whose three lightest weights are within three times nature's"
R["F_LIKE"], R["Q_LIKE"] = ("%s and %s" % (plain(d[like]["middle"]), plain(d[like]["one in twenty below"])) for d in (F, Q))

# the ledger
g = load("ledger")
w, o = g["whole last depth"], g["own part"]
hop = g["one hop, GeV"]
assert abs(w["V at the end"] - whole["one family"]["full"]["end"]) < 1e-9 and abs(o["V at the end"] - own["one family"]["full"]["end"]) < 1e-9
R["HOP"], R["HOPF"], R["LIGHT"], R["LIGHTGEV"] = power(hop["3.5e-29"]), power(hop["1e-31"]), "%.1f" % w["weight of color's waves or of the W in step, hops"], power(w["weight of color's waves or of the W in step, hops"] * hop["3.5e-29"], 0)
R["TWINEND"] = "%.2f" % w["twin's weight at the end of the stretch, hops"]
strip = "strip in which neighbors agree over more than that, per cent"
R["STRIPOWN"], R["STRIPWHOLE"] = "%.0f" % o[strip], "%.2f" % w[strip]
R["XIOWN"], R["XIWHOLE"] = "%.0f" % o["twin's own length there, port lengths"], "%.0f" % w["twin's own length there, port lengths"]
R["TIED"], R["LOOSE"] = ("−%.0f" % -w[k] for k in ("level of one tied node, hops", "untied, on the average"))
off_ = w["given off when one node ties its waves"]
R["TIEOFF"], R["TIEGEV"] = "%.0f" % off_, power(2 * off_ * hop["3.5e-29"])
R["PULL"], R["PAIRGEV"] = "%.0f" % w["most that falling in step gives off, per node"], power(2 * heavy["own part"] * hop["3.5e-29"], 0)
R["TIESHARE"] = to([100 * 3 * -w["in GeV at 3.5e-29 m, per voxel"]["tied node"] / x for x in (1.9e16, 2.9e16)], "%.0f")
lo, hi = sorted(100 * x for x in g["share of the coat's joint that frozen last places pass on at the end of the stretch, by the strong and by the weak step"])
R["PASSEDLO"], R["PASSED"] = "%.0f" % lo, "%.0f" % hi
assert 18 < 3.6 * hi < 22                                    # per cent of 360 GeV, the most that the coat gives a twin
# a contact -V/2 (O1 + O2^+)(O1^+ + O2) a voxel, half of V times the voxel's room, in units of (d / hbar c)^2
R["TIE"] = "%.1f" % (w["V at the end"] / 2 * hop["3.5e-29"] / p["voxel's level at 3.5e-29 m, GeV"] * 8 / (3 * 3 ** .5))

# checks
v = load("voxel")
checks = v if isinstance(v, list) else v.get("checks", v.get("cases"))
R["NCHECK"], R["CHECK"] = str(len(checks)), power(max(x["largest departure from the formulas"] for x in checks))
sets = [[load(f"step_{n}")["one family"]["full"] for n in names] for names in (("inner_own_8_6", "inner_own_8_10", "inner_own_8_14", "inner_own_12_10"), ("inner_whole_8_6", "inner_whole_8_10", "inner_whole_12_8"), ("inner_two_8_6", "inner_two_8_8"), ("middle_4", "middle_6"))]
grids = max(max(x[k] for x in s) / min(x[k] for x in s) - 1 for s in sets for k in ("start", "end"))
assert grids < 2e-3
R["GRIDS"] = "%.1f" % (100 * grids + .05)

lines = dict(re.findall(r'^- (Q9\d\d): "(.*)"$', open(os.path.join(root, first)).read(), re.M))
assert sorted(lines) == sorted(V) == [f"Q{i}" for i in range(943, 950)]
R["FROZEN"] = "| line | as fixed | what became of it |\n|---|---|---|\n" + "\n".join(f"| {k} | {lines[k]} | {V[k]} |" for k in sorted(V))
text = open(os.path.join(HERE, "nd_note_template.txt")).read()
for k, x in R.items():
    assert f"<<{k}>>" in text, k
    text = text.replace(f"<<{k}>>", str(x))
left = re.findall(r"<<\w+>>", text)
assert not left, left
assert "—" not in text and "–" not in text
open(out, "w").write(text)
print(len(text.split()), "words;", R["GRIDS"], R["TIE"], R["TIESHARE"], R["LIGHTGEV"])
