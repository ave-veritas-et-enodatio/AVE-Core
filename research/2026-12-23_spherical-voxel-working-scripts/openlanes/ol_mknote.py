"""Fills the result note on several lanes at a port with one line in each from the saved numbers in out/, and stops if a verdict does not follow from them.
Usage: ol_mknote.py <repository root> <clock> <test note> <its commit> <out>"""
import glob, json, math, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
root, clock, first, commit, out = sys.argv[1:6]
load = lambda name: json.load(open(os.path.join(HERE, "out", name + ".json")))
V, R = {}, {}
to = lambda v, f: f % min(v) if f % min(v) == f % max(v) else (f + " to " + f) % (min(v), max(v))
listed = lambda v: ", ".join(v[:-1]) + " and " + v[-1]
mean = lambda v: sum(v) / len(v)
MARK, LINE = .495, 113.40

# Q930
t = load("chain_table")
add, need = {int(k): v for k, v in t["what k lanes add to light's line"].items()}, t["lanes for that at every port"]
assert add[4] < 2 and 25 < need < 40 and round(t["left for the lines"]) == 84
V["Q930"] = "**Holds** (*known by head*). Four open lanes add %.2f, and the part of %.0f takes %.1f lanes at every port. Section 9FD's formula gives %.1f of its lanes and not 15 (section 10)." % (
    add[4], t["left for the lines"], need, t["section 9FD's formula, lanes of its kind at every port"])

# Q931
x = {(L, F, M): load(f"chain_exact_{L}_{F}_{M}") for L, Fs in ((4, (2, 4, 6, 8, 12, 16, 20)), (6, (2, 4, 6, 8)), (8, (2, 4))) for F in Fs for M in (".3", ".1")}
own = {k: v["the lines' own share"] for k, v in x.items()}
over = {k: v["cost for each contact"] / v["rule"]["cost for each contact"] for k, v in x.items()}
less = [own[k] < v["rule"]["the lines' own share"] for k, v in x.items() if k[1] in (4, 6)]
assert all(less) and own[6, 8, ".3"] < .2 and own[6, 8, ".1"] < .2 and not all(abs(over[6, F, M] - 1) < .25 for F in (4, 6, 8) for M in (".3", ".1"))
V["Q931"] = "**The first half fails, the second holds.** For 4, 6 and 8 kinds the cost is %s of the rule's with a store of 0.3, and %s with 0.1. Only the eight stay within 25 per cent in both. With eight kinds the lines carry %.3f and %.3f of the flow." % (
    listed(["%.2f" % over[6, F, ".3"] for F in (4, 6, 8)]), listed(["%.2f" % over[6, F, ".1"] for F in (4, 6, 8)]), own[6, 8, ".3"], own[6, 8, ".1"])
assert all(abs(over[6, 8, M] - 1) < .25 for M in (".3", ".1")) and abs(over[6, 6, ".1"] - 1) > .25 and abs(over[6, 4, ".3"] - 1) > .25

# Q932
S = (".003", ".005", ".01", ".02", ".05", ".1", ".25", ".5", ".75", "1", "2")
rows = {s: load(f"rows_{s}_wound")["found"] for s in S} | {"ports": load("rows_1_ports")["found"]}
sides = lambda r: list(r["waves a side"].values())
N = {s: mean(sides(r)) for s, r in rows.items()}
share = {s: r["share of the other hand in a step"] for s, r in rows.items()}
assert all(abs(r["nepers"] / 12.739 - 1) < 3e-3 and max(sides(r)) / min(sides(r)) < 1.021 for r in rows.values())
assert all(14 < n < 20 for n in sides(rows["1"])) and all(5 < n < 7 for n in sides(rows[".02"])) and all(.05 < share[s] < .6 for s in S[2:]) and min(sides(rows[".003"])) > 4
V["Q932"] = "**Holds** for rows with most of the step inside the port. At one hop they take %s waves a side, at a fiftieth %s, and the wrong hand has %.0f to %.0f per cent of a step. At three thousandths of a hop it still takes %.1f. With most of the step through the ports it is %s at one hop, just under my range. The line had not set the two kinds of row apart." % (
    to(sides(rows["1"]), "%.1f"), to(sides(rows[".02"]), "%.1f"), 100 * min(share[s] for s in S[2:]), 100 * max(share[s] for s in S[2:]), N[".003"], to(sides(rows["ports"]), "%.1f"))

# Q933
name = {s: "lanes_%s_%s_6_6" % (s, a) for s, a in ((".01", "10.498_1.34"), (".02", "8.358_1.34"), (".05", "6.171_1.34"), (".1", "4.915_1.34"), (".25", "3.575_1.339"), (".5", "2.778_1.333"),
                                                   (".75", "2.373_1.318"), ("1", "2.099_1.293"), ("2", "1.482_1.132"))} | {"ports": "lanes_1_2.556_1.52_ports_6_6"}
ring = {s: load(n) for s, n in name.items()}
each, open_ = {s: r["a lane for each depth"] for s, r in ring.items()}, {s: r["if nothing tied the lanes"] / N[s] for s, r in ring.items()}
strong, weak = [open_[s] for s in (".1", ".25", ".5", ".75", "1", "2")], [open_[s] for s in (".01", ".02", ".05")]
assert min(each.values()) > 2 * MARK and max(open_.values()) > MARK and all((open_[s] < MARK) == (s not in (".01", ".02", ".05", ".1")) for s in open_)
V["Q933"] = "**The first half holds, the second fails.** With a lane for each depth it is %.1f to %.1f, against a mark of %.3f. With open lanes it is %.2f to %.2f from two hops down to a tenth, and %.2f to %.2f for weaker steps. So it is over the mark for steps of a tenth of a hop and less." % (
    min(each.values()), max(each.values()), MARK, min(strong), max(strong), min(weak), max(weak))

# Q934
d = load("draws_3_6_.055")
assert len(d["rows"]) == 20 and set(d["light levels"]) == {4} and set(d["of them in the outer half"]) == {2} and min(d["loss in the draws"]) < .9 * d["loss, still"]
assert max(d["loss in the draws"]) < .9 * d["loss, still"]
V["Q934"] = "**The first half holds, the second fails.** Each of the 20 draws has four light levels, two of them at the outer end, which is one light half with its two spins. But the loss over one side, %.2f nepers, shrinks to between %.2f and %.2f. I had allowed a tenth." % (
    d["loss, still"], min(d["loss in the draws"]), max(d["loss in the draws"]))

# Q935
c = load("count")
ways = lambda k, n, how: c[f"{k} lanes, {n} strands, " + ("places of their own" if how else "line ends and nothing besides")]
assert [ways(1, n, 0)["ways"] > 0 for n in range(2, 9)] == [True] * 3 + [False] * 4 and all(ways(k, n, 1)["fewest lanes used"] == 0 for k in (1, 2, 4) for n in range(2, 9))
V["Q935"] = "**Holds** (*counting*). With line ends and nothing besides there are %s ways for two to six strands. With places on the voxel there are ways for all numbers from two to eight, with one lane, with two and with four, and always some that use no lane." % listed([str(ways(1, n, 0)["ways"]) for n in range(2, 7)])

# section 1
w = load("window")
start = w["from here on"]
free, held, one = start["every half has its full loss untrimmed"], start["light's line holds, by the mark"], start["the electron's halves have their full loss untrimmed"]
assert .74 < free["step"] < .76 and round(free["waves a side"]) == 15 and 8.5 < held["waves a side"] < 9 and .1 < held["step"] < .25
R.update(OWN2="%.0f" % (100 * own[4, 2, ".3"]), OWN4="%.0f" % (100 * own[4, 4, ".3"]), OWN20="%.0f" % (100 * own[4, 20, ".3"]), NLOW="%.0f" % min(N.values()), NHIGH="%.0f" % max(N.values()),
         NMARK="nine", NFREE="15", LANES="%.0f" % need, DEPLOW="%.0f" % math.floor(min(each.values()) / MARK), DEPHIGH="%.0f" % (max(each.values()) / MARK),
         MISS="%.0f" % (100 * max(abs(over[k] - 1) for k in over if k[0] == 6 and k[1] in (4, 6))))

# section 3
line = lambda f, L, M, Fs: " | ".join(f(L, F, M) if (L, F, M) in x else "" for F in Fs)
KINDS = (2, 4, 6, 8, 12, 16, 20)
for key, L, M in (("43", 4, ".3"), ("41", 4, ".1"), ("63", 6, ".3"), ("61", 6, ".1")):
    R["S" + key] = line(lambda *k: "%.0f" % (100 * own[k]), L, M, KINDS)
    R["C" + key] = line(lambda *k: "%.2f" % over[k], L, M, KINDS)
many = {F: (lambda m: m["cost for each contact"] / m["rule"]["cost for each contact"])(load(f"chain_many_4_{F}")) for F in (4, 8, 12, 16, 24, 32, 40)}
twelve = [abs(over[k] - 1) for k in over if k[1] >= 12] + [abs(many[F] - 1) for F in many if F >= 12]
assert max(twelve) < .135
R.update(LEASTCOST="%.2f" % min(over[k] for k in over if k[1] in (4, 6)), FROM12="%.0f" % (100 * max(twelve)), M8="%.2f" % many[8], M16="%.2f" % many[16], M40="%.2f" % many[40], K1="%.2f" % add[1], K4="%.1f" % add[4])

# sections 4 and 5
T4 = S + ("ports",)
word = lambda s: "1" if s == "ports" else "0" + s if s.startswith(".") else s
T5 = tuple(ring)
assert T5 == T4[2:]
R.update(HS=" | ".join(word(s) for s in T4), HL="---|" * len(T4), HN=" | ".join("%.0f" % N[s] for s in T4), HR=" | ".join("%.3g" % rows[s]["R"] for s in T4), HT=" | ".join("%.2f" % rows[s]["tied"] for s in T4))
R.update(JS=" | ".join(word(s) for s in T5), JL="---|" * len(T5), JO=" | ".join("%.2f" % open_[s] for s in T5), JD=" | ".join("%.1f" % each[s] for s in T5))
tie = {s: 1 - r["a lane for each depth"] / r["if nothing tied the lanes"] for s, r in ring.items()}
assert max(v for s, v in tie.items() if s != "2") < .1 and tie["2"] > .2
R["W4"] = "%d" % ways(1, 4, 0)["ways"]

# section 7
W = (".25", ".5", ".75", "1", "2", "1, most of the step through the ports")
at = w["rows"]
R.update(WS=" | ".join(word(s.split(",")[0]) for s in W), WL="---|" * len(W), WN=" | ".join("%.0f" % at[s]["waves a side"] for s in W), WQ=" | ".join("%.2f" % at[s]["shift"]["quark, left"] for s in W),
         WE=" | ".join("%.2f" % at[s]["shift"]["electron, left"] for s in W), WF=" | ".join("%.2f" % at[s]["most for the full loss"] for s in W),
         WG=" | ".join(("%.1f" if g > 0 else "grows by %.1f") % abs(g) for g in (at[s]["loss given up, nepers"]["electron"] for s in W)))
half = w["strength on its own net"]
assert [("%.4f" % half[k]).lstrip("0") for k in ("quark, left", "up quark, right", "down quark, right", "electron, left", "electron, right")] == [".0935", ".0815", ".0757", ".0353", ".0175"]
depth = {".25": 10, ".5": 12, ".75": 14, "1": 16, "2": 32}
draw = {(s, a): load(f"draws_3_{n}_{a}_{s}") for s, n in depth.items() for a in (".0935", ".0353", ".0175")}
kept = lambda s, a: (sum(v == 4 for v in draw[s, a]["light levels"]), len(draw[s, a]["rows"]))
eaten = lambda s, a, v=None: (lambda q: q["loss, still"] - mean(q["loss in the draws"]))(v or draw[s, a])
electron = {s: eaten(s, ".0353") + eaten(s, ".0175") for s in depth}
quark = [eaten("1", ".0935") + eaten("1", a, load(f"draws_3_16_{a}_1")) for a in (".0815", ".0757")]
assert all(kept(s, a)[0] == kept(s, a)[1] for s in depth for a in (".0353", ".0175")) and kept("1", ".0935") == (12, 12) and kept(".75", ".0935")[0] >= 10 and kept(".5", ".0935")[0] < 6 and kept(".25", ".0935")[0] == 0
assert all(3 < electron[s] / at[s]["loss given up, nepers"]["electron"] < 7.5 for s in (".25", ".5", ".75", "1"))
cell = lambda s, a: "%d of %d" % kept(s, a)
R.update(DQK=" | ".join([cell(s, ".0935") for s in depth] + ["–"]), DEK=" | ".join([cell(s, ".0353") for s in depth] + ["–"]), DEL=" | ".join(["%.1f" % electron[s] for s in depth] + ["–"]),
         DEPTHS=listed([str(n) for n in depth.values()]), SEDRAWS="a quarter", SE="%.1f" % one["step"], DE1="%.1f" % electron["1"], GE="%.1f" % at["1"]["loss given up, nepers"]["electron"],
         RNEW="%.1f" % math.exp((12.739 + electron["1"]) / N["1"]), ROLD="%.1f" % rows["1"]["R"], DQ1=to(quark, "%.1f"), DQX="%.0f" % round(math.exp(mean(quark) - electron["1"]), -2))
quarter, trimmed = load("draws_3_10_.055_.25"), load("draws_3_10_.055_.25_3.785")
assert set(trimmed["light levels"]) == {4} and len(quarter["rows"]) == len(trimmed["rows"]) == 4
R.update(LOSTN={1: "one", 2: "two", 3: "three"}[sum(v < 4 for v in quarter["light levels"])], TRIM="%.2f" % (4 - 3.785))

# section 8
g = load("ledger")
chain, onto, sea = g["chain, four voxels"]["20 kinds, store 0.3"], g["one line through one contact"], g["filled levels under nought, for a voxel and its gap"]
ten = lambda v: "$%.1f\\times10^{%d}$" % (v / 10 ** math.floor(math.log10(v)), math.floor(math.log10(v)))
density = sea["GeV"] * 1.602177e-10 / (16 / (3 * 3 ** .5) / 2 * 3.5e-29 ** 3)                # joules in a cubic meter, one voxel to half a cell
assert abs(chain["put in, hops for each contact"] - x[4, 20, ".3"]["cost for each contact"]) < 1e-7
R.update(E1="%.3f" % chain["put in, hops for each contact"], E1C="%.3f" % chain["crossings the waves lose"], E1S="%.3f" % chain["their store"], E2="%.3f" % onto["hops"], E2G=ten(onto["GeV"]),
         E3="{:,.0f}".format(round(sea["24 kinds, both sides, hops"], -2)), E3G=ten(sea["GeV"]), E3R="$10^{%d}$" % round(math.log10(density / 5.3e-10)))

# sections 10 and 11
check, lanes = load("chain_check"), load("lanes_check")
second = max(v["largest difference"] for v in check.values() if isinstance(v, dict))
R.update(LFD="%.1f" % t["section 9FD's formula, lanes of its kind at every port"], X1="$%.0f\\times10^{-14}$" % math.ceil(second * 1e14), X2="$10^{%d}$" % math.ceil(math.log10(abs(check["with room for any number of lines, less the free levels' sum"]))),
         X3="%.2f" % lanes["a plain net at strength one: square of the angle through a ring; its two speeds"][0], X4="%.2f" % load("loads_check_1_9_1_5")["shift of the balance"], X5="%.2f" % load("loop_miss_1_9_1_6")["N = 5"]["together"])
assert second < 1e-13 and lanes["steady answer to angles that are no field, over the largest entry"] < 6e-15
assert abs(ring["1"]["a lane for each depth"] / load("lanes_1_2.099_1.293_8_8")["a lane for each depth"] - 1) < .1

frozen = dict(re.findall(r'^- (Q\d+): (".*")$', open(os.path.join(root, first), encoding="utf-8").read(), re.M))
assert sorted(frozen) == sorted(V) == ["Q%d" % n for n in range(930, 936)]
R["FROZEN"] = "\n".join("- Frozen (%s): %s %s" % (k, frozen[k], V[k]) for k in sorted(V))


def quoted(pattern, quote):
    (path,) = glob.glob(os.path.join(root, "research", pattern))
    text = open(path, encoding="utf-8").read().split("\n")
    hits = [i + 1 for i, line in enumerate(text) if quote in line.replace("**", "")]
    assert hits, (path, quote)
    return '- `%s`:%d: "%s"' % (os.path.relpath(path, root), hits[0], quote)


R["SOURCES"] = "\n".join(quoted(p, q) for p, q in (
    ("2026-12-25_several-lines-on-every-contact*_result.md", "1/137 asks for at least 41 lanes on a contact of the cubic net, 50 on the four-port net and 64 on the three-port net"),
    ("2026-12-25_renormalization-is-what-loads*_result.md", "Six waves do not go together with one line, as the trial is worked."),
    ("2026-12-25_if-a-port-takes-only-one-line*_result.md", "One line to a port pulls against 1/137."),
    ("2026-12-25_is-68-to-1-a-count*_prereg.md", "To first order the flux through one of its squares then jitters by $1/(2\\times1.011)=0.495$ square radians."),
    ("2026-12-23_spherical-voxel-effort_WHERE-IT-STANDS.md", "If waves can sit on a voxel without their lines, the count of places binds nothing"),
    ("2026-12-23_spherical-voxel-effort_WHERE-IT-STANDS.md", "So contacts have to tell such lanes apart."),
    ("2026-12-23_spherical-voxel-effort_WHERE-IT-STANDS.md", "2 to 5 per cent of the whole, with 240 waves")))
text = open(os.path.join(HERE, "ol_note_template.txt"), encoding="utf-8").read()
R.update(CLOCK=clock, FIRST=first, COMMIT=commit)
for k, v in R.items():
    assert "<<%s>>" % k in text, k
    text = text.replace("<<%s>>" % k, v)
assert "<<" not in text and "—" not in text and "→" not in text, text[text.index("<<"):][:40] if "<<" in text else ""
open(out, "w", encoding="utf-8").write(text.rstrip("\n") + "\n")
print("written", len(text.split("\n")), "lines")
