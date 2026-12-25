"""Fills the result note on the barrier between the electron's two halves from the saved numbers in out/, and stops if a verdict does not follow from them.
Usage: br_mknote.py <repository root> <clock> <test note> <its commit> <out>"""
import glob, json, math, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
root, clock, first, commit, out = sys.argv[1:6]
load = lambda name: json.load(open(os.path.join(HERE, "out", name + ".json")))
DB, V, R = 20 / math.log(10), {}, {}
mean = lambda v: sum(v) / len(v)
to = lambda v, f: f % min(v) if f % min(v) == f % max(v) else (f + " to " + f) % (min(v), max(v))

# Q936
s, w = load("speeds_.22"), load("weaker_1_.945_.854")
speed = {k: s["wound"][k]["top speed"] for k in ("electron", "muon", "tau")}
off, inside = (s[k]["largest difference over the electron's speed"] for k in ("wound", "inside"))
mix = s["largest departure from one speed, families that mix"]
assert .003 < off < .05 and inside < 1e-12 and mix < 1e-12 and s["wound"]["tau"]["levels at rest"][0] > .04 and s["my row against that of oh_load.py"] < 1e-15
V["Q936"] = ("**Holds by its letter, and does not mean what I had said.** The three top speeds differ by %.2f per cent, inside the range. But nearly all of that is the tau's, whose row has lost its light half at that miss: its level at rest is %.3f of a hop. "
             "Electron and muon differ by %.3f per cent. With every step inside all are alike to $10^{-15}$, with families that mix to $%s\\times10^{-15}$. Section 6 has why this does not put the barrier inside the voxel.") % (
    100 * off, s["wound"]["tau"]["levels at rest"][0], 100 * (1 - speed["muon"] / speed["electron"]), "%.0f" % (mix * 1e15))
R["ROWSAME"] = "the last digit"

# Q937
rows = {"W": load("loads_1_wound")["found"], "P": load("loads_1_plain")["found"], "O": json.load(open(os.path.join(HERE, "..", "openlanes", "out", "rows_1_ports.json")))["found"]}
sides = {k: list(v["waves a side"].values()) for k, v in rows.items()}
assert all(15 < n < 28 for n in sides["W"]) and all(14 < n < 15 for n in sides["P"]) and all(abs(v.get("nepers over the row", v.get("nepers")) / 12.739 - 1) < 4e-3 for v in rows.values())
V["Q937"] = "**Holds for a twisted barrier, fails for an even one by less than one wave.** The twisted one takes %s waves a side and favors one hand by %.2f to one. The even one takes %s, at %.2f to one. I had not set the two apart." % (
    to(sides["W"], "%.1f"), rows["W"]["R"], to(sides["P"], "%.1f"), rows["P"]["R"])
for k in "WPO":
    R["N" + k], R["R" + k] = to(sides[k], "%.1f"), "%.2f to one" % rows[k]["R"]

# Q938
J = {"W": load("jitter_wound_2.05_16"), "P16": load("jitter_plain_2.05_16"), "P": load("jitter_plain_2.447_14"), "O": load("jitter_ports_2.556_14")}
left = lambda o, k: o[k]["mean loss left"]
less = {k: [left(o, "left electron") + left(o, "right electron") - left(o, "left quark") - left(o, x) for x in ("right up", "right down")] for k, o in J.items()}
KINDS = {"LQ": "left quark", "RU": "right up", "RD": "right down", "LE": "left electron", "RE": "right electron"}
assert all(4 < x < 8 for x in less["W"]) and all(abs(x) < 1.2 for k in ("P16", "P", "O") for x in less[k])
assert all(len(o[k]["loss left"]) == 12 and min(o[k]["light levels at the outer end"]) == 2 for o in J.values() for k in KINDS.values())
assert all(min(o[k]["loss left"]) > o["loss, still"] for n, o in J.items() if n != "W" for k in KINDS.values())
V["Q938"] = "**Holds for a twisted barrier, fails for an even one.** With 16 waves a side at 2.05 to one the twisted one leaves quarks %s nepers less than the electron. The even one, with the same two numbers, leaves them only %s less." % (to(less["W"], "%.1f"), to(less["P16"], "%.1f"))
for k in "WPO":
    R["T" + k] = "%.0f" % (DB * J[k]["loss, still"])
    for x, name in KINDS.items():
        R[x + k] = "%.0f" % (DB * left(J[k], name))
heavier = {k: math.exp(mean(less[k])) for k in "WPO"}
R["QXW"], R["QXP"], R["QXO"] = "some %.0f" % (10 * round(heavier["W"] / 10)), "%.1f" % heavier["P"], "%.1f" % heavier["O"]
R["LEFTQ"] = "%.0f" % (100 * left(J["W"], "left quark") / J["W"]["loss, still"])
R["PLACES"] = "16, 14 and 14"
o = load("jitter_ports_2.691_13")
assert all(min(o[k]["light levels at the outer end"]) == 2 and left(o, k) > o["loss, still"] for k in KINDS.values()) and o["row"]["j"] == .75
R["N75"] = "%.0f" % mean(list(load("loads_.75_ports")["found"]["waves a side"].values()))
o = load("jitter_ports_2.778_12")
assert o["row"]["j"] == .5
R["LQ5"], R["ST5"], R["LQ5M"] = "%.0f" % (DB * left(o, "left quark")), "%.0f" % (DB * o["loss, still"]), "%.0f" % (DB * min(o["left quark"]["loss left"]))
o = load("jitter_ports_3.575_10")
assert o["row"]["j"] == .25
R["LOST25"] = "%d" % sum(x < 2 for x in o["left quark"]["light levels at the outer end"])

# the miss, and what a row can take
m = load("miss")
for k, name in (("W", "wound"), ("P", "plain"), ("O", "ports")):
    R["M" + k], R["G" + k], R["W" + k] = "%.2f" % m[name]["miss"]["left quark"], "%.2f" % m[name]["most for a light half"], "%.2f" % m[name]["most for the full loss"]
assert R.pop("WW") == "0.00" and m["wound"]["most for the full loss"] == 0 and m["trial, steps of 1"]["most for the full loss"] == 0
R["RATED"], R["LOSTAT"] = to([m[k]["most for the full loss"] for k in ("plain", "ports")], "%.2f"), to([m[k]["most for a light half"] for k in ("plain", "ports")], "%.2f")
r = rows["O"]["R"]
R["ADD"], R["SUB"], R["DIRECT"] = "0.90", "%.2f" % (.9 / r), "%.0f" % (20 * math.log10(r))
z = load("zone")
assert all(z[f"{k}, crossings 1"]["least level over top speed times wave number"] > .4 and z[f"{k}, crossings 1"]["both sides joined, levels at rest"][0] < 1e-5 < .3 < z[f"{k}, crossings 1"]["both sides joined, levels at rest"][2] for k in ("wound", "plain", "ports"))

# top speeds
v = {k: load(f"speed_{n}_1_9") for k, n in (("W", "wound"), ("P", "plain"), ("O", "ports"))}
for k, x in v.items():
    h = x["for each half"]
    R["VQ" + k], R["VE" + k], R["VD" + k] = ("−%.1f" % (-100 * y) for y in (h["left quark"], h["left electron"], x["left quark against left electron"]))
    c = x["change of the top speed over itself, for strength one"]
    assert x["at rest, has to be nought"] < 3e-6 and max(c["along three ways"]) - min(c["along three ways"]) < 1e-9 and abs(c["together"] / load(f"speed_{ {'W': 'wound', 'P': 'plain', 'O': 'ports'}[k]}_1_6")["change of the top speed over itself, for strength one"]["together"] - 1) < .06
assert abs(v["O"]["change of the top speed over itself, for strength one"]["blur"]) < 1e-9 and all(abs(x["top speed"] - 1) < 1e-6 for n in ("1", "0.945", "0.854") for x in w[f"ports, crossings {n}"].values())
assert all(abs(x["top speed"] / float(n) - 1) < 1e-9 for n in ("0.945", "0.854") for x in w[f"inside, plain, crossings {n}"].values())
R["VTIMES"] = "%.0f" % (v["P"]["left quark against left electron"] / v["O"]["left quark against left electron"])

# Q939
a = load("alike_10_.5_10_wound")["mean spread"]
new = {L: [load(f"anew_{L}_10_.5_{i}")["spread"] for i in range(1, 11)] for L in (2, 3)}
assert min(load("alike_10_.5_10_wound")["spread"]) > 1 and mean(new[3]) < a / 4 and 1.4 < mean(new[2]) / mean(new[3]) < 2.4
V["Q939"] = "**Holds.** The same stages at every voxel give %.2f nepers between the best and the worst isolated family, in the mean of ten draws. Drawn anew at each of 54 voxels it is %.2f, a %s of that, and from 16 voxels to 54 it falls by %.2f. One over the root would give 1.84." % (
    a, mean(new[3]), {7: "seventh", 8: "eighth"}[round(a / mean(new[3]))], mean(new[2]) / mean(new[3]))
R["ALIKE"], R["ANEW2"], R["ANEW3"] = "%.1f" % a, "%.2f" % mean(new[2]), "%.2f" % mean(new[3])

# Q940
t = load("mix_strict_8")
p, high, angles = t["best"]["p"], t["highest p"]["p"], t["best"]["three neutrino angles as large as measured"]
near = [x["three neutrino angles as large as measured"] for x in t["grid"] if x["p"] > .02]
assert p < .1 and high < .1 and max(near) < .03
V["Q940"] = "**The first half fails, the second holds.** A draw as far out as nature comes in %.3f of cases at the likeliest setting and in %.3f at the best one, not in 0.1. Three neutrino angles as large as measured come in one of %s draws." % (p, high, f"{round(1 / angles):,}")
R["ANGLES"] = f"{round(1 / angles):,}"

# Q941
ways = {F: {x["with the mixing barrier"]: x for x in load(f"mix_ways_{F}")["ways, best mixing for each"]} for F in (7, 8)}
times = lambda F, k: ways[F][k]["times less likely than the best"]
assert times(8, "QUE") == 1 and times(8, "QE") > 5 and times(8, "QU") > times(8, "QE") and times(8, "QULE") < 5 and len(ways[8]) == 32
without = min(times(F, k) for F in (7, 8) for k in ways[F] if not set("QUE") <= set(k))
power = int(math.log10(times(8, "QE")))
V["Q941"] = "**Fails in one clause.** The likeliest is left quark, right up and right electron, with a chance of %.2f for a draw as far out as nature. To leave out the right up or the right electron makes it more than $10^{%d}$ times less likely. But to add the left lepton makes it only %.1f times less likely, not five." % (
    ways[8]["QUE"]["p"], power, times(8, "QULE"))
R["WAYBAD"] = f"{int(without // 1e5) * 100000:,}"
down = [times(F, "QUDE") / times(F, "QUE") for F in (7, 8)] + [times(F, "QUDLE") / times(F, "QULE") for F in (7, 8)]
R["WAYD"] = "%.0f to %.0f" % (min(down), max(down))

# Q942
ladder = load("ladder")
k0 = "share of chance sets that do as well: "
x, y = ladder["all nine, one offset for all"], ladder["all nine, no offset"]
chance = [q[k] for q in (x, y) for k in q if k.startswith(k0)]
found = ladder["sets with a common stage that the test would find, by stage"]
assert min(chance) > .05 and min(found.values()) >= .999 and min(v for k, q in ladder.items() if k.startswith("without") for n, v in q.items() if n.startswith(k0)) > .05
V["Q942"] = "**Holds.** The best common stage meets the nine with a mean cosine of %.2f, with an offset, and %.2f without. Of chance sets %s per cent do as well with an offset and %s per cent without." % (
    x["best mean cosine"], y["best mean cosine"], to([100 * q for q in chance[:2]], "%.0f"), to([100 * q for q in chance[2:]], "%.0f"))
R["LADDER"] = to([100 * q for q in chance], "%.0f")

# one thickness for all
same = {F: load(f"mix_same_{F}") for F in (6, 7, 8)}
for k in ("QUDLE", "QULE", "QUE", "QUL", "QU"):
    best = [same[F][k]["best"]["p"] for F in (6, 7, 8)]
    nu = [same[F][k]["best with the neutrinos"]["with the neutrinos: p"] for F in (6, 7, 8)]
    f = lambda v: "under 0.001" if max(v) < 1e-3 else ", ".join("under 0.001" if q < 1e-3 else "%.2f" % q if q > .01 else "%.3f" % q for q in v)
    R["P_" + k], R["PN_" + k] = f(best), f(nu)
que = [same[F]["QUE"]["best"]["p"] for F in (6, 7, 8)]
assert min(que) > .1 and max(same[F]["QUDLE"]["highest p"] for F in (6, 7, 8)) < .1 and min(same[F]["QULE"]["highest p"] for F in (6, 7, 8)) > .1
R["ONEIN"] = "five or six"
assert 1 / max(que) > 4.5 and 1 / min(que) < 6.5 and all(16 < 1 / same[F]["QUE"]["best with the neutrinos"]["with the neutrinos: p"] < 21 for F in (6, 7, 8))
b = same[7]["QUE"]["best"]
R["BESTR"], R["BESTG"] = "%.1f" % b["steepness"], "%.1f" % b["mixing"]
fac = [math.exp(q) for F in (6, 7, 8) for q in same[F]["QUE"]["best"]["spread of the draws"][:9]]
R["FACTLO"], R["FACTHI"] = "%.0f" % min(fac), "%.0f" % max(fac)
assert 2 <= min(fac) and max(fac) < 11
off = lambda k, i: [(same[F]["nature, logarithms"][i] - same[F][k]["best"]["middle of the draws"][i]) / same[F][k]["best"]["spread of the draws"][i] for F in (6, 7, 8)]
R["UPOFF"], R["CHARMOFF"], R["TOPOFF"], R["TOPOFF5"] = (to(off(k, i), "%.1f") for k, i in (("QUE", 0), ("QUE", 1), ("QUE", 2), ("QUDLE", 2)))
assert all(abs(x) < 1.6 for i in range(9) if i != 2 for x in off("QUDLE", i)) and all(abs(x) < 1.4 for i in range(3, 9) for x in off("QUE", i))
R["AT2"] = "some %.0f" % mean(list(min(load("loads_1_plain")["tried"], key=lambda x: abs(x["R"] - 2))["waves a side"].values()))
R["DRAWS"] = "2,500 to 20,000"

# the data sheet and the ledger
d = load("sheet")
q, iso = d["data sheet"], d["data sheet"]["isolation at the voxel's level, dB"]
for k in ("e", "u", "d", "s", "mu", "c", "b", "tau", "t"):
    R["S_" + k.upper()] = "%.0f" % iso[k]
R["DBE"], R["HOPDB"], R["COATDB"] = "%.1f" % q["of it the barrier"], "%.0f" % q["electron's weight under one hop, dB"], "%.0f" % q["of it the coat's own smallness"]
R["CAP"] = f"{round(q[chr(97) + ' stray capacitance' + chr(39) + 's leak would grow from the muon at rest to 125.2 GeV by'], -1):,.0f}"
tan = q["loss tangent, at most, from a life of 6.6e28 years"]
R["TAN"] = "$%.0f\\times10^{%d}$" % (math.ceil(tan / 10 ** math.floor(math.log10(tan))), math.floor(math.log10(tan)))
R["SHARE"] = "some %.0f parts in a million" % (1e6 * q["share of each half at its inner end, if both have the same"])
drift = [mean(sides[k]) - 1 - 2 / (rows[k]["R"] ** 2 - 1) for k in "WPO"]
R["DRIFT"] = R["STEPS"] = to(drift, "%.0f")
R["STEPSMEV"] = to([.511 * x for x in drift], "%.0f")
for name in ("wound, balanced", "plain, balanced", "plain, off by 0.22", "plain, off by 0.58"):
    held, turn = d[name]["held by each kind of part, in weights"], d[name]["the same from the change of the weight"]
    assert abs(held["the coat's joint"] - 1) < 1e-7 and abs(sum(held.values()) - 1) < 1e-6 and all(abs(held[k] - turn[k]) < 1e-8 * max(1, abs(held[k])) * 5 for k in held)
filled = d["filled levels under nought, for a voxel and its gap"]
low = [filled[k]["GeV"] / 1e16 for k in ("wound", "plain", "ports")]
R["FILLED"] = "$%.1f\\times10^{16}$ to $%.1f\\times10^{16}$" % (min(low), max(low))
assert 2.6 < filled["trial"]["GeV"] / 1e16 < 2.75

# a second way
u = load("mean")
second = [u[k][h][x] / u[k]["still"] for k in ("plain", "ports") for h in KINDS.values() for x in u[k][h]]
assert min(second) > 1
R["SECONDLO"], R["SECONDHI"] = "%.0f" % (100 * min(second)), "%.0f" % (100 * max(second))
R["SECONDW"] = "%.0f" % (100 * u["wound"]["left quark"]["the mean alone, own number of waves"] / u["wound"]["still"])

# the table of verdicts, with each line as the test note has it
text = open(os.path.join(root, first), encoding="utf-8").read()
R["FROZEN"] = "| line | as fixed | result |\n|---|---|---|\n" + "\n".join("| %s | %s | %s |" % (k, re.search(r'- %s: "(.*?)"\n' % k, text, re.S).group(1).replace("\n", " "), V[k]) for k in sorted(V))
R |= {"CLOCK": clock, "FIRST": first, "COMMIT": commit}
note = open(os.path.join(HERE, "br_note_template.txt"), encoding="utf-8").read()
for k in set(re.findall(r"<<([A-Z0-9_]+)>>", note)):
    note = note.replace(f"<<{k}>>", R.pop(k))
assert "<<" not in note and not R, R
assert "—" not in note and "→" not in note
open(os.path.join(root, out), "w", encoding="utf-8").write(note)
print("written", len(note), "characters")
