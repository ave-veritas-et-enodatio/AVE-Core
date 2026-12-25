"""Fills the result note on noise and the vacuum's bias from the saved numbers in out/, and stops if a verdict does not follow from them.
Usage: bi_mknote.py <repository root> <clock> <test note> <its commit> <out>"""
import glob, json, math, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__)); root, clock, first, commit, out = sys.argv[1:6]
load = lambda n: json.load(open(os.path.join(HERE, "out", n + ".json"))); edge, pull, cav, hi, grid, more, check = (load(n) for n in ("edge", "pull", "cavity", "higgs", "grid", "more", "check"))
HC, V, MH, ME, SLOPE = 1.973269804e-16, 246.21964, 125.13, 510.99895e-6, 4 / 3
W, F, P = "5e-28 m", "3.5e-29 m", "Planck length"; SIZE = {W: 5e-28, F: 3.5e-29, P: 1.616255e-35}; ROOM = {"four": 8 / (3 * math.sqrt(3)), "six": 1.}


def p10(x, d=1):
    e = math.floor(math.log10(abs(x))); m = "%.*f" % (d, x / 10 ** e)
    if float(m) >= 10: e += 1; m = "%.*f" % (d, x / 10 ** e)
    return "$10^{%d}$" % e if float(m) == 1 and d == 0 else r"$%s\times10^{%d}$" % (m, e)


def span(a, b, e, d=1): return r"%.*f to $%.*f\times10^{%d}$" % (d, a / 10 ** e, d, b / 10 ** e, e)
def num(x, d=0): return "{:,.{}f}".format(x, d)
def minus(x, f): return (f % x).replace("-", "−")


D, Q = {"CLOCK": clock, "FIRST": first, "COMMIT": commit}, {}
bal = lambda w: more["balance of the known kinds"][w + ", level 1 hbar c/a"]; near = lambda a, b, t=1e-6: abs(a - b) <= t * abs(b)

# ---- one voxel's edges
b5 = edge["balance at 5e-28 m"]; one, all8, four = "six ports, one copy of eight", "six ports, all eight copies", "four ports, one electron wave"; need = {w: bal(w)["ratio above which noise pushes the bias on"] for w in SIZE}
R = {k: b5[k]["I'/I"] for k in (one, all8, four)}; big = [b5[k]["size over the bias's own stiffness"] for k in (one, all8, four)]
assert near(need[W], b5["ratio I'/I above which noise pushes the bias on"]) and not .42 <= need[W] <= .52
assert all(.1 < R[k] < .4 and b5[k]["noise"] == "holds the bias off" for k in (one, four)) and 1.5 < R[all8] < 2.5 and b5[all8]["noise"] == "pushes the bias on" and 1e17 < min(big) and max(big) < 1e20
size = {}
for w in SIZE:
    own = (HC / SIZE[w] / MH) ** 2; x = bal(w)
    size[w] = {four: x["four ports, one electron wave: G I - G' I'"] * own / ROOM["four"], one: x["six ports, one copy"] * own, all8: x["six ports, all copies"] * own}
    assert size[w][four] > 0 and size[w][one] > 0 and size[w][all8] < 0
assert all(near(abs(size[w][k]), edge["balance at " + w][k]["size over the bias's own stiffness"], 1e-5) for w in (W, F) for k in size[w])
Q[1100] = "**Holds but for one clause.** The top quark's sea would have to answer %.3f times as strongly, and not 0.47 give or take 0.05. The rest holds. It answers %.3f and %.3f times as strongly, so noise holds the bias off. With all eight copies it is %.2f times, so noise pushes it on. The push is %s to %s times the bias's own stiffness." % (need[W], R[one], R[four], R[all8], p10(min(big)), p10(max(big)))
D.update(R4="%.3f" % R[four], R61="%.3f" % R[one], R68="%.2f" % R[all8], NEED5="%.2f" % need[W], NEEDF="%.2f" % need[F], NEEDP="%.2f" % need[P], DIGF="%d" % math.floor(math.log10(size[F][four])), DIGP="%d" % math.floor(math.log10(size[P][four])))
D.update(S4F=p10(size[F][four]), S4P=p10(size[P][four]), S61F=p10(size[F][one]), S61P=p10(size[P][one]), S68F=p10(-size[F][all8]), S68P=p10(-size[P][all8]))
wide = {w: more["balance of the known kinds"][w + ", level 3.6 hbar c/a"] for w in SIZE}; own_size, there = "size over the bias's own stiffness: four ports, six ports with all copies", "strengths g^2/4pi there: weak, strong"
moved = lambda key: 100 * max(abs(x / y - 1) for w in SIZE for x, y in zip(wide[w][key], bal(w)[key])); assert all(wide[w]["four ports, one electron wave: G I - G' I'"] > 0 and wide[w]["six ports, one copy"] > 0 and wide[w]["six ports, all copies"] < 0 for w in SIZE) and moved(own_size) < 6 and moved(there) < 4.5
D.update(NEEDF6="%.2f" % wide[F]["ratio above which noise pushes the bias on"], NEEDP6="%.2f" % wide[P]["ratio above which noise pushes the bias on"], SIZE6="%d" % math.ceil(moved(own_size)), STR6="%.0f" % moved(there))
logs = [more["part with the logarithm"][n]["slope against ln m^2 (1 for a smooth vacuum)"] for n in ("six ports", "four ports")]; assert max(abs(x - 1) for x in logs) < .003; D["LOGP"] = "0.3"
n1, n2 = (edge["four-port net of lines, gap of " + g] for g in ("1 piece", "2 pieces")); r2 = edge["a row: that over r squared, r = 0.01, and ln 2/(2 pi)"]; stiff = edge["stiffness, in hbar/delay, that keeps the step at 1e-9"]
assert near(r2[0], r2[1], 1e-4) and abs(-r2[0] - .110) < .001 and .02 < n1["first slope in r"] < .3 and .02 < n2["first slope in r"] < .3 and stiff >= 1e7 and near(*edge["a row with a full step, and -pi/12"])
Q[1101] = "**Holds.** In a row it is %.4f, a closed form ($\\ln2/2\\pi$). On four ports it is %.3f for each unit of $r$ with a gap of one piece and %.3f with two, toward a gap of lower impedance. A step of $10^{-9}$ needs an edge %s times stiffer than the noise's own unit." % (-r2[0], n1["first slope in r"], n2["first slope in r"], p10(stiff))
D.update(ROW="%.3f" % -r2[0], NET1="%.3f" % n1["first slope in r"], NET2="%.3f" % n2["first slope in r"], STIFF=p10(stiff))

# ---- the superconductor's way
empty = {w: pull[w]["empty net: trim"] for w in SIZE}; crowd = {w: pull[w]["crowd up to 1 hop: trim, 1 in"] for w in SIZE}; ln = pull["lines, hops between them 1/100: gap over that hop, trim 1 in"]; lines = {w: pull["lines at " + w + ": trim 1 in, if they are joined by"]["1000 GeV"] for w in SIZE}
assert 18 < crowd[W] < 27 and empty[W] < 1e-16 and ln["10"] < 10 and ln["0.01"] > 1000
Q[1102] = "**Holds.** With the crowd it is 1 in %.1f, on the empty net %s. On the lines a gap ten times the hop between them asks for 1 in %.1f, and a hundredth of it for 1 in %s." % (crowd[W], p10(empty[W]), ln["10"], num(ln["0.01"]))
sp = check["4. speed of a crowd's slides over that of a light load, by the mark (0.577 at most)"]; assert abs(sp["0.1 hop"] - 1 / math.sqrt(3)) < .003 and sp["1 hop"] < .4
Q[1103] = "**Holds for a thin crowd only.** At a mark of a tenth of a hop I find %.3f. For the crowd of Q1102, filled up to one hop, it is %.2f (*added after*). So the crowd is out by even more." % (sp["0.1 hop"], sp["1 hop"])
fd = {w: pull["a push that feeds itself, " + w] for w in SIZE}; c1, c2 = "for a coat of its own at 246.2 GeV", "for a coat of its own at 1,067 GeV"; known = {w: fd[w]["strength there of the weak push, and of the strong one"] for w in SIZE}; law = pull["growth law against published lengths"]
off = [law["a(2.7)/a(2.85): law, published 1.60(6)"] / 1.60, law["a(2.4)/a(2.85): law, published 4.12(2)"] / 4.12]; x = fd[W][c1]
assert 17 < x["trim, 1 in"] < 28 and 8 < x["contact stiffness"] < 9.5 and .033 < x["strength g^2/4pi"] < .040 and known[W][0] < x["strength g^2/4pi"] < 2 * known[W][1] and all(abs(o - 1) < .3 for o in off)
Q[1104] = "**Holds.** The trim is 1 in %.1f, the stiffness %.2f and the strength %.4f. The weak push has %.4f there and the strong one %.4f. The growth law comes out %.0f and %.0f per cent below the published ratios." % (x["trim, 1 in"], x["contact stiffness"], x["strength g^2/4pi"], known[W][0], known[W][1], 100 * (1 - off[0]), 100 * (1 - off[1]))
us = more["strength g^2/4pi at hbar c/d in the usual way of counting, for a coat of its own at that level"]
for k, w in (("5", W), ("F", F), ("P", P)):
    y = us[w]["two kinds of load"]; D["C" + k], D["L" + k], D["T" + k], D["E" + k] = "%.0f" % crowd[w], "%.0f" % lines[w], "%.0f" % fd[w][c1]["trim, 1 in"], "1 in " + p10(1 / empty[w], 0)
    D["K" + k], D["G" + k], D["H" + k], D["U" + k], D["W" + k] = "%.1f" % fd[w][c1]["contact stiffness"], "%.3f" % fd[w][c1]["strength g^2/4pi"], "%.3f" % fd[w][c2]["strength g^2/4pi"], "%.3f and %.3f" % (y["level 246.22 GeV"], y["level 1067 GeV"]), "%.3f and %.3f" % tuple(known[w]); D["ST" + k] = "%.3f" % known[w][1]
rat = {w: sorted(a / b for a in (fd[w][c1]["strength g^2/4pi"], us[w]["two kinds of load"]["level 1067 GeV"]) for b in known[w]) for w in SIZE}; assert .95 < rat[P][0] and rat[P][-1] < 1.55 and all(1.1 < rat[w][0] and rat[w][-1] < 2.25 for w in (W, F))
D.update(CTHIN="%.0f" % pull[F]["crowd up to 0.1 hop: trim, 1 in"], V01="%.3f" % sp["0.1 hop"], V1="%.2f" % sp["1 hop"], QCDF=p10(.0923 / (HC / SIZE[F])), TIMES="some " + num(round(V / .0923, -2)), WMEV="%.0f" % more["the strong force's own coat gives the W, MeV"], OFFA="%.0f" % (100 * (1 - off[0])), OFFB="%.0f" % (100 * (1 - off[1])), CFALL="%.1f" % check["3. crowd: pull weaker by 1 in 21.24, gap falls by a factor of (2.718 to first order)"])

# ---- a cavity
pw = {n: (cav[n]["power of N between 8 and 16"], cav[n]["between 16 and 32"]) for n in ("six ports", "four ports")}; way = [v["way round, m"] for v in cav["way round for 125.13 GeV"].values()]; con = {w: [v["contacts at " + w] for v in cav["way round for 125.13 GeV"].values()] for w in SIZE}
assert all(abs(a + 4) > .1 and abs(b + 4) < .1 for a, b in pw.values()) and all(v < 0 for n in pw for v in cav[n]["loads: height of the bowl"].values()) and all(v > 0 for n in pw for v in cav[n]["plain wave: height of the bowl"].values()) and min(con[W]) > 1e8 and max(con[W]) < 1e10 and min(way) > 5e-20 and max(way) < 5e-18
D.update(PW8="−%.2f" % -pw["six ports"][0], PW16="−%.2f" % -pw["six ports"][1], WAY=span(min(way), max(way), -19), N5=span(min(con[W]), max(con[W]), 9), NF=span(min(con[F]), max(con[F]), 10), NP=span(min(con[P]), max(con[P]), 16), R15=p10(cav["ripple, GeV, if the way round is 15 contacts"][F]), KK="%s to %s" % (num(round(2 * math.pi * HC / max(way), -2)), num(round(2 * math.pi * HC / min(way), -2))))
assert "%.2f" % pw["four ports"][0] == "%.2f" % pw["six ports"][0] and "%.2f" % pw["four ports"][1] == "%.2f" % pw["six ports"][1]
Q[1105] = "**Holds but for one clause, which misses narrowly.** Between 8 and 16 contacts the power is %s on both nets, where I had allowed 0.1. Between 16 and 32 it is %s. The rest holds: the sign for loads, %s contacts and %s m." % (D["PW8"], D["PW16"], D["N5"], D["WAY"])

# ---- the ripple
bw = hi["bowl"]; flat, boil = bw["flat bottom at nought"], bw["boiling point"]; u = "unknown plain waves, (sum of n m^4)^(1/4), GeV"; bend = "bend by itself over the textbook's"
assert 14 < bw["top quark over the rest"] < 16 and abs(flat[u] - 540) < 3 and abs(boil[u] - 632) < 4 and near(flat[bend], 5 / 3) and near(boil[bend], 7 / 3)
Q[1106] = "**Holds** (*arithmetic*). %.1f times; %.1f and %.1f GeV; 5/3 and 7/3. The measured range allows both." % (bw["top quark over the rest"], flat[u], boil[u])
sl = hi["slide of a push with level f"]; s1 = sl["1067 GeV"]; pi = hi["charged pion's extra weight, MeV"]; mine = pi["rho 775.3 and a1 1230"]
assert 1.45 < s1["over f"] < 1.60 and 1550 < s1["partners if alike, GeV"] < 1710 and abs(mine / pi["measured"] - 1) < .3
Q[1107] = "**Holds** (*arithmetic on published formulas*). %.3f times, so %s GeV. The pion's extra weight comes out as %.2f MeV, %.0f per cent too much." % (s1["over f"], num(s1["partners if alike, GeV"]), mine, 100 * (mine / pi["measured"] - 1))
low = hi["self-push at its lowest point"]["as measured"]; two = hi["ripple for two phases equally deep, GeV"]; pw10, val = low["power of ten of the scale, GeV"], low["value"]; assert 16 < pw10 < 19 and abs(val) < .02 and 126 < two["as measured"] < 130
Q[1108] = "**Holds.** It lies at $10^{%.2f}$ GeV and is %s there. For two phases equally deep the ripple would weigh %.1f GeV." % (pw10, minus(val, "%.4f"), two["as measured"])
D.update(PF="%.2f" % s1["over f"], PART=num(round(s1["partners if alike, GeV"], -1)), PA=num(round(s1["other partner 1.5 times as heavy: lighter one, GeV"], -1)), PB=num(round(s1["other partner 3 times as heavy: lighter one, GeV"], -1)), PI="%.1f" % mine, FT="%.0f" % s1["trim, 1 in"], CW="%.0f" % flat[u], BP="%.0f" % boil[u], TOPR="%.1f" % bw["top quark over the rest"], WZ="%.1f" % hi["ripple if only W and Z made the bowl, flat bottom, GeV"])
D.update(LESS="%.1f" % (100 * (1 - s1["answer of the W and Z"])), LESS2="%.1f" % (100 * (1 - sl["1382 GeV"]["answer of the W and Z"])), LESS3="%.1f" % (100 * (1 - sl["2000 GeV"]["answer of the W and Z"])), LOWE="%.1f" % pw10, LOWM=p10(hi["the same as a length for the measured values, m"]), LOWV=minus(val, "%.4f"), MH2="%.1f" % two["as measured"], MH3="%.1f" % two["top 171.5"], MISS="%.1f" % (two["as measured"] - MH), OPEN="%.1f" % math.hypot((two["top 172.86"] - two["top 172.28"]) / 2, (two["strong push 0.1171"] - two["strong push 0.1189"]) / 2))
assert 33 < hi["the same as a length for the measured values, m"] / SIZE[P] < 37

# ---- linked or locked
bl = grid["block of eight, by J over the edge by averages"]; bit, cost = "uncertainty of one voxel, bits", "cost of one more count, U"
assert .05 < bl["0.5"][bit] < .15 and bl["8"][bit] > 1.2 and bl["0.5"][cost] > .25 and bl["8"][cost] < .1 and grid["no hop at all, bits"] == 0
Q[1109] = "**Holds.** %.3f bit and %.2f bits. One more count costs %.3f and %.4f of the voxel's own charging energy." % (bl["0.5"][bit], bl["8"][bit], bl["0.5"][cost], bl["8"][cost])
far = grid["bound for voxels with a state of their own: rate over c k at one metre"]; assert max(far.values()) < 1e-20
Q[1110] = "**Holds,** by a standard bound: at most %s of light's speed at $5\\times10^{-28}$ m. It needs Planck's constant on each voxel (section 8)." % p10(far[W])
near_edge = grid["how close to the edge for 246.2 GeV, by averages"]; t4 = {w: near_edge[w]["a turn in four directions"] for w in SIZE}; assert 1e-19 < t4[W] < 1e-17
Q[1111] = "**Holds, as an estimate by averages.** %s for a turn in four directions, %s for one in a plane. That the vacuum is locked for light's charge and linked for the weak label is standard." % (p10(t4[W]), p10(near_edge[W]["a turn in a plane"]))
D["GRID"] = "\n".join("| %s | %s | %.3f |" % (f, ("%.4f" if v[bit] < .001 else "%.3f" if v[bit] < 1 else "%.2f") % v[bit], v[cost]) for f, v in ((f, bl[f]) for f in ("0.02", "0.1", "0.5", "1", "2", "8")))
D.update(LOBIT="%.2f" % bl["0.5"][bit], HIBIT="%.1f" % bl["8"][bit], L5M=p10(far[W]), LFM=p10(far[F]), LPM=p10(far[P]), B5=p10(t4[W]) + " of itself", BF=p10(t4[F]), BP2=p10(t4[P]), BALF="some 5 parts in $10^{21}$", REACH=p10(grid["reach of the weak push, m, and of light at the least (rest weight under 1e-18 eV)"][0]).strip("$"))
assert 4e-21 < t4[F] < 6.5e-21; vox = more["one voxel of the four-port net: uncertainty in bits (of 4 at the most), filling of its places, charges"]; D["ONEB"] = "%.2f" % vox["0.0"][0]; assert abs(more["change of that by the electron's weight at 5e-28 m, bits"]) < 2e-15

# ---- the electron
sea = edge["what the sea leaves on one voxel, four ports"]; sh = abs(sea["shift of the weight for a push of 0.01 hop, hops"]); over = {w: sh * HC / SIZE[w] / SLOPE / ME for w in SIZE}; six = edge["what the sea leaves on one voxel, six ports, over the weight"]; six = [six[k] for k in ("0.01", "0.001", "0.0001")]
assert .001 < sh < .1 and over[W] > 1e11 and near(over[W], sea["over the electron's weight"][W], 1e-6) and max(six) / min(six) < 1.01
Q[1112] = "**Holds.** The weight shifts by %.4f hop, %s electron weights. On the cubic net the factor is %.4f to %.4f." % (sh, p10(over[W]), min(six), max(six))
Q[1113] = "**Holds** (*it follows from the others*)."
D.update(LEAN="%.3f" % (sh * 100), SHIFT="%.3f" % sh, SH5=p10(over[W]), SHF=p10(over[F]), SHP=p10(over[P]), SIXA="%.4f" % min(six), SIXB="%.4f" % max(six), FADE="%.0f" % round(40 * math.log10(HC / SIZE[F] / 1000), -1))

# ---- the fixed lines, word for word from the test note
test = open(os.path.join(root, first)).read(); fixed = re.findall(r'^- (Q11\d\d): "(.*)"$', test, re.M); assert len(fixed) == 14 and sorted(Q) == [int(q[1:]) for q, _ in fixed]
D["FROZEN"] = "\n".join('- Frozen (%s): "%s" %s' % (q, t, Q[int(q[1:])]) for q, t in fixed)
verdicts = [Q[k] for k in sorted(Q)]; assert sum(v.startswith("**Holds but for one clause") for v in verdicts) == 2 and sum("thin crowd only" in v for v in verdicts) == 1

# ---- sources by line
SOURCES = [("2026-12-25_the-vacuums-coat-is-not-made-of-pairs*_result.md", "Why its level is so low stays open,", "LINEA"), ("2026-12-25_the-vacuums-coat-is-not-made-of-pairs*_result.md", "A slide of a new strong push does explain it.", "LINEB"),
           ("2026-12-22_contact-pattern-medium-one-angle-on-each-sphere_result.md", "This state is a superconductor, and it is the first thing on", None), ("2026-12-22_contact-pattern-medium-one-angle-on-each-sphere_result.md", "**Free light and a moving charge together** need the angles spread", None),
           ("2026-12-24_nothing-in-the-medium-sets-the-voxels-size*_result.md", r"$3.5\times10^{-29}$ on the four-port net", None), ("2026-12-25_a-port-can-pass-some-fifteen-waves*_result.md", "With the trial's steps the line is full at some 15 waves on each side", None),
           ("2026-12-25_the-electron-in-the-vacuums-noise-one-port*_result.md", "jitter of the lines on one port, at 1/137", None), ("2026-12-25_renormalization-is-what-loads-lights-line*_result.md", "A contact of four waves fades by itself.", None), ("2026-12-25_renormalization-is-what-loads-lights-line*_result.md", "it may come down to a few TeV", None),
           ("2026-12-24_*_result.md", "Boiling holds the push, not the weight.", None)]
rows = []
for g, quote, key in SOURCES:
    hits = [(f, i) for f in glob.glob(os.path.join(root, "research", g)) for i, l in enumerate(open(f), 1) if quote in l]; assert len(hits) == 1, (quote, hits)
    f, i = hits[0]; rows.append('- `%s`:%d: "%s"' % (os.path.relpath(f, root), i, quote.replace("**", "")))
    if key: D[key] = str(i)
D["BRANCHSOURCES"] = "\n".join(rows)

text = open(os.path.join(HERE, "bi_note_template.txt")).read(); used = set(re.findall(r"<<([A-Z0-9]+)>>", text)); assert used <= set(D), used - set(D); print("not used:", sorted(set(D) - used))
for _ in range(2):
    for k, v in D.items(): text = text.replace("<<" + k + ">>", v)
assert "<<" not in text and "—" not in text, re.findall(r".{20}<<.{20}|.{20}—.{20}", text)
open(out, "w").write(text); print(len(text.split()), "words")
