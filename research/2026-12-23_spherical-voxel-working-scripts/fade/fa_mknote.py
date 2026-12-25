"""Fills the result note on what a small bias costs every grip on it from the saved numbers in out/, and stops if a verdict does not follow from them.
Usage: fa_mknote.py <repository root> <clock> <test note> <its commit> <correction note on section 9KA> <out>"""
import json, math, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__)); root, clock, first, commit, fix, out = sys.argv[1:7]
load = lambda n, d="": json.load(open(os.path.join(HERE, d, "out", n + ".json")))
g, c, chk, fixed, high, pairs, net = (load(n) for n in ("grips", "check", "limit_check", "limit_fixed", "limit_high", "net_pairs", "net_store")); audit, pull = load("audit", "../bias"), load("pull", "../bias")
T, F, P = "5e-28 m", "3.5e-29 m", "Planck length"; cost, who = g["what a small bias costs"], g["who fits a start at the voxel"]; END = ("far", "near")


def p10(x, d=1):
    e = math.floor(math.log10(abs(x))); m = "%.*f" % (d, x / 10 ** e)
    if float(m) >= 10: e += 1; m = "%.*f" % (d, x / 10 ** e)
    return "$10^{%d}$" % e if float(m) == 1 and d == 0 else r"$%s\times10^{%d}$" % (m, e)


def num(x, n=0): return "{:,.{}f}".format(x, n)
def sig(x, n): return num(round(x, n - 1 - math.floor(math.log10(abs(x)))))
def to(a, b, f="%.1f"): return f % a if f % a == f % b else (f + " to " + f) % (a, b)
def minus(x, f="%.1f"): return (f % x).replace("-", "−")
def inside(a, x, b): return a <= x <= b


D, Q = {"CLOCK": clock, "FIRST": first, "COMMIT": commit, "FIX": fix}, {}
# ---- the limit
r9 = {d: fixed[d]["order 9"] - fixed[d]["published"] for d in fixed}; r7 = {d: fixed[d]["order 7"] - fixed[d]["published"] for d in fixed}; up = {d: v["order 21"] - v["published"] for d, v in high.items() if isinstance(v, dict)}
assert min(r9.values()) > 0 and max(r9.values()) > .6 and min(up.values()) > 0 and max(up.values()) < .035                                 # fails as fixed; comes to the curve at the higher order
x = sorted((float(d), v["order 9"]) for d, v in fixed.items()); i = [k for k, (_, y) in enumerate(x) if y > 4][0]; (a, ya), (b, yb) = x[i - 1], x[i]; at9 = a + (4 - ya) / (yb - ya) * (b - a); assert at9 < 1.52
Q[1114] = "**Fails.** At the 9th order my limit lies %.2f to %.2f above the published curve, and not less than 0.6. It reaches 4 at $d=%.2f$. I had the direction turned round: a looser limit lies higher, so it gets to 4 earlier and not later. It never lies below the curve. *Added after:* at the 21st order it lies %.3f to %.3f above it and reaches 4 at $d=%.3f$, where the published curve does at %.3f. As fixed beforehand, I lean on the published curve." % (min(r9.values()), max(r9.values()), at9, min(up.values()), max(up.values()), high["crosses 4 at d"], high["the published curve crosses 4 at d"])
one = chk["one plain wave, here and published"]; gap1 = max(abs(v[k][0] - v[k][1]) for v in one.values() for k in v); assert gap1 < .01 and max(chk["loads that do not feel each other: what is left over in the three equations"].values()) < 1e-12
for k, d in (("OW1", "1.1"), ("OW5", "1.5")): D[k + "P"], D[k + "M"] = ("%.2f and %.2f" % tuple(one[d][o][j] for o in ("sixth order", "eighteenth order")) for j in (1, 0))
for k, d in (("B2", "1.2"), ("B4", "1.4"), ("B5", "1.5")): D[k + "P"], D[k + "M"] = "%.3f" % high[d]["published"], "%.3f" % high[d]["order 21"]
D.update(NONE="%.1f" % cost[F]["near"]["nothing set at all"], NONEP="%.2f" % cost[F]["near"]["nothing set at all"], NONEM="%.2f" % (20 * (high["crosses 4 at d"] - 1)), NVAR="198", SEC1="%.3f for one wave and %.3f for the bias" % (gap1, max(up.values())))
pw = [v["power from 8 to 16 contacts, mean over shells"] for v in pairs.values()]; dB = [v["fade, dB a decade"] for v in pairs.values()]; last = list(pairs.values())[-1]; amp = max(abs(y / last["r^6 C in a smooth vacuum"] - 1) for q, y in last["r^6 C by shell"].items() if float(q) > 12)
assert all(inside(5.7, y, 6.3) for y in pw); Q[1115] = "**Holds.** The power is %.2f and %.2f on two grids, so $d=%.2f$ and %.1f dB a decade." % (pw[0], pw[1], pw[1] / 2, dB[1]); D.update(POW="%.2f" % pw[1], AMP="%.1f" % (100 * amp))

# ---- the price
least = lambda w: [cost[w][e]["least fade, dB a decade"] for e in END]; total = lambda w: [cost[w][e]["in all, dB"] for e in END]; F_, P_ = least(F), least(P)
assert all(inside(8., y, 8.6) for y in F_) and inside(77, total(F)[1], 84) and all(inside(8.8, y, 9.4) for y in P_) and inside(140, total(P)[1], 152) and inside(10.1, cost[F]["near"]["nothing set at all"], 10.5)
Q[1116] = "**Holds.** It is %s dB a decade (far end, near end) and %.1f dB in all to 1,067 GeV; at the Planck length %s and %.1f. With nothing set at all it is %.2f." % (to(*F_, "%.2f"), total(F)[1], to(*P_, "%.2f"), total(P)[1], cost[F]["near"]["nothing set at all"])
D.update(LEASTF=to(*F_), LEASTP=to(*P_), ALLF=to(*total(F), "%.0f"), ALLP=to(*total(P), "%.0f"), F5=to(*least(T)), STRICT="%.1f to %.1f" % tuple(cost[F][e]["by the letter of a factor of 2.7"] for e in END), MINE="%.1f to %.1f" % tuple(cost[F][e]["with my own curve"] for e in END))
name = {T: r"$5\times10^{-28}$ m", F: r"$3.5\times10^{-29}$ m", P: "Planck length"}
D["COST"] = "\n".join("| %s | %s | %s | %s | %s | %.1f |" % (name[w], *(", ".join("%.*f" % (n, cost[w][e][k]) for e in END) for k, n in (("decades", 1), ("least fade, dB a decade", 1), ("in all, dB", 0), ("1 in 1,000 with the 1 in 19 multiplied in", 1))), cost[w]["near"]["nothing set at all"]) for w in (T, F, P))

# ---- who can pay
fit = lambda w, k: {q for q, v in who[w].items() if v["fits, " + k]}; s = lambda w, q: who[w][q]["short by, dB"]
assert fit(F, "plain") == {"electron", "up", "down"} and fit(F, "most generous") == {"electron", "up", "down", "strange", "muon", "charm"} and fit(P, "plain") == set() == fit(P, "most generous") and 0 < s(P, "electron") < 5 and 0 < s(P, "up") < 5
Q[1117] = "**Holds,** at the Planck length by a hair: there the electron misses by %.1f dB and the up quark by %.1f. In the plain case at $3.5\\times10^{-29}$ m a contact of %s dB would do for the electron. In the most generous one the bottom quark misses by %.1f dB and the tau by %.1f." % (s(P, "electron"), s(P, "up"), minus(who[F]["electron"]["start needed, dB: plain case"], "%.0f"), s(F, "bottom"), s(F, "tau"))
label = {"up": "up quark", "down": "down quark", "strange": "strange quark", "charm": "charm quark", "bottom": "bottom quark", "top": "top quark"}; mark = lambda y, m: ("**%s**" if y <= m else "%s") % minus(y, "%.0f")
D["WHO"] = "\n".join("| %s | %s | %s | %s | %s | %s |" % (label.get(q, q), minus(g["grips at 1,000 GeV, dB"][q]), mark(who[F][q]["start needed, dB: plain case"], 0), mark(who[F][q]["start needed, dB: most generous"], 22), mark(who[P][q]["start needed, dB: plain case"], 0), mark(who[P][q]["start needed, dB: most generous"], 21.984)) for q in who[F]) + "\n\n*Bold: fits.*"
fade = "fade if it started at the voxel with strength one, dB a decade"; el, ep = who[F]["electron"], who[P]["electron"]; assert el["digits the bias then has to be set to"] == 0
other = c["who fits, with the known forces worked another way"]; sh, pl = "short by, dB, most generous case: table, own, without the top quark's sea", "start needed, dB, plain case: table, own, without the top quark's sea"
assert all((v[k][0] > 0) == (v[k][1] > 0) for w in other for v in other[w].values() for k in (sh, pl)); moved = max(abs(v[k][0] - v[k][1]) for w in other for v in other[w].values() for k in (sh, pl)); bare = other[P]["electron"][sh][2]; assert bare < 0
D.update(EFADE="%.1f" % el[fade], EFADEP="%.1f" % ep[fade], EDIGP="%.0f" % ep["digits the bias then has to be set to"], MISSP="%.1f" % s(P, "electron"), FITP="%.1f" % -bare, SEC2="%.1f" % moved)
top = g["highest start of the top quark's grip"][F]; a, b = top["plain, GeV"], top["most generous, GeV"]; assert a < 3e3 and b > 2e7 and top["times below the voxel's level"][1] > 1e5
Q[1118] = "**Holds but for one clause.** From the strongest contact it has to start under %s TeV, and not under 20,000. From a plain one it is %.1f TeV. The first is %s times below the voxel's level." % (sig(b / 1e3, 3), a / 1e3, p10(top["times below the voxel's level"][1]))
D.update(TOPP="%.1f" % (a / 1e3), TOPM=sig(b / 1e3, 3), TOPX=p10(top["times below the voxel's level"][1]))
assert who[T]["tau"]["fits, most generous"] and who[T]["bottom"]["fits, most generous"] and not who[T]["top"]["fits, most generous"]

# ---- pushes of known kinds
kn = g["a steady push of a known kind, 20 dB a decade: highest starts"][F]; e = kn["electron"]["times below the voxel's level"]; assert 80 <= e[1] and e[0] <= 2e4 and all(min(v["times below the voxel's level"]) > 1 for v in kn.values())
Q[1119] = "**Holds.** It has to start %s to %s times below." % (sig(e[1], 2), sig(e[0], 3)); D["EKN"] = "%s to %s" % (sig(e[1], 2), sig(e[0], 3)); D["KNOWN"] = "%.0f and %.0f dB, an older value on one coarse grid being %.0f" % tuple(20 * (2 - y) for y in (.291, .170, .925))
sl = g["the slack push of section 9KA"][F]; lo, hi = sl["a grip that starts at the voxel loses, dB"]; assert inside(325, lo, 385) and inside(325, hi, 385) and sl["electron: highest start, GeV"][1] < 1e8 and sl["strange: highest start, GeV"][1] < 1e7
Q[1120] = "**Holds.** It loses %.0f to %.0f dB. The electron's grip has to start below %s GeV, the strange quark's below %s. The excluded levels are published." % (lo, hi, p10(sl["electron: highest start, GeV"][1]), p10(sl["strange: highest start, GeV"][1]))
D.update(SLACK="%.0f to %.0f" % (lo, hi), ESL=p10(sl["electron: highest start, GeV"][1]), SSL=p10(sl["strange: highest start, GeV"][1]))
tp = {w: [cost[w][x]["a tipping point: trim 1 in"] for x in END] for w in (F, P)}; assert inside(350, tp[F][0], 650) and inside(350, tp[F][1], 650) and inside(1900, tp[P][0], 2800) and inside(1900, tp[P][1], 2800); st = c["trim at a tipping point, 1 in: in steps, 2 pi^2/L^3"][F]
Q[1121] = "**Holds.** 1 in %s to %s, and 1 in %s to %s at the Planck length." % (num(tp[F][0]), num(tp[F][1]), num(tp[P][0]), num(tp[P][1])); D.update(TIP="%s to %s" % (num(tp[F][0]), num(tp[F][1])), TIPP="%s to %s" % (num(tp[P][0]), num(tp[P][1])), TIPS="%s to %s" % (num(st["far"][0]), num(st["near"][0])))

# ---- what it asks of four ports
b = c["the loads' store"]; hop = [v["store moves by, hops"] for v in b[F].values()]; again = [v["to be set again to 1 part in, for loads no heavier than 1,067 and 13,408 GeV"][0] for v in b[F].values()]; againP = [v["to be set again to 1 part in, for loads no heavier than 1,067 and 13,408 GeV"][0] for v in b[P].values()]
assert all(inside(.05, y, .8) for y in hop) and all(1e8 <= y <= 1e10 for y in again); f4 = net["four ports, hbar c/a per g^2 C_F"]; cub = net["cubic net, per g^2 C_F"]["all"]; old = net["the same from section 9HG, another way (light, weight nought)"]; assert abs(cub / old - 1) < 1e-4
Q[1122] = "**Holds** where I lead, for loads no heavier than 1,067 GeV. The store moves by %.2f to %.2f of a hop and has to be set again to 1 part in %s to %s. *Added after:* at the Planck length to 1 part in %s." % (min(hop), max(hop), p10(min(again)), p10(max(again)), p10(min(againP), 0))
D.update(SHIFT="%.2f to %.2f" % (min(hop), max(hop)), SET="%s to %s" % (p10(min(again)), p10(max(again))), PER="%.3f" % net["four ports, hops per g^2 C_F"], P1="%.3f" % (f4["trembling turns"] / .75), P2="%.3f" % (f4["a wave handed on and taken back"] / .75), P3="%.3f" % (f4["the steady part"] / .75), CUB="%.6f" % cub, CUBOLD="%.6f" % old)
ln = g["loads on the known lines"][F]; l, w_ = ln["loads take of light's line"], ln["loads take of the weak push's line"]; assert all(inside(4, y, 5) for y in l) and all(inside(2, y, 3) for y in w_)
Q[1123] = "**Holds.** They take %s of %.0f and %s of %.0f." % (to(*l), ln["light's line, 1/strength at the voxel"], to(*w_), ln["weak push's line"]); D.update(LL=to(*l), LINE="%.0f" % ln["light's line, 1/strength at the voxel"], LW=to(*w_), WLINE="%.0f" % ln["weak push's line"])
la = g["lanes that hold whole lines, mixed any way"][F]; two, three, seven = (la[n]["latches, GeV: first order, second order"] for n in ("2", "3", "7")); E = cost[F]["voxel's level, GeV"]
assert all(inside(50, y, 1000) for y in two) and all(inside(1e7, y, 1e9) for y in three) and E / seven[0] < 10 and E / la["6"]["latches, GeV: first order, second order"][0] > 10
Q[1124] = "**Holds.** Two lanes latch at %s GeV in first order and at %s in second, three at %s and %s GeV, seven at %.0f and %.0f times below the voxel's level. The last step is by head: what sits in one lane of such a push is locked in (*standard*)." % (sig(two[0], 2), sig(two[1], 2), p10(three[0]), p10(three[1]), E / seven[0], E / seven[1])
D.update(N2="%s to %s" % (sig(two[0], 2), sig(two[1], 2)), N3=r"$%.1f$ to $%.1f\times10^{8}$" % (three[0] / 1e8, three[1] / 1e8))
Q[1125] = "**Holds,** for grips that go through the bias's pairs, at $3.5\\times10^{-29}$ m and at the Planck length. At $5\\times10^{-28}$ m the tau and the bottom quark just fit with the strongest contact, the top quark does not. The digits: %.0f down to the push's level, %.0f down to the bias." % (2 * cost[F]["near"]["decades"], 2 * math.log10(E / 174.1))
st3 = c["a state of three loads would need the dimension (both halves alike; from strength one, near end, to strength 4 pi on each half, far end)"][F]; D.update(D3T="%.2f" % st3["top"][0], D3TM="%.2f" % st3["top"][1], D3E="%.2f" % st3["electron"][0], D3EM="%.2f" % st3["electron"][1])
bi = lambda w: pull["a push that feeds itself, " + w]["for a coat of its own at 1,067 GeV"]["trim, 1 in"]; D.update(ALF="%.3f" % audit["strength g^2/4pi at the voxel, usual counting, two kinds of load, 1,067 GeV"][F], T1="%.0f" % bi(F), T1P="%.0f" % bi(P), T2="%.0f" % audit["1 in, both together"][F], T2P="%.0f" % audit["1 in, both together"][P])

# ---- the energy ledger
e = load("ledger"); v = e["per voxel, GeV"][F]; m = e["measured of the vacuum as a whole"]; assert v["the bowl"] < 0 < v["noise's share that hangs on the bias, at 174 GeV"] and 19.5 < math.log10(v["that share over the bowl"]) < 21
D.update(EBOWL=p10(v["the bowl"]), EBOWLJ=p10(-e["the bowl"]["J/m^3"]), EPAIR=p10(v["pairs of a push that feeds itself"]), ENOISE=p10(v["noise's share that hangs on the bias, at 174 GeV"]), ERATIO=p10(v["that share over the bowl"]), EREST=p10(m["J/m^3"]),
         EDB="%.0f" % m["digits the bowl is larger"], EDP="%.0f" % m["digits the pairs are larger"], EDN="%.0f" % v["half quanta of one plain wave, digits over what is measured of the whole"])

# ---- fill
text = open(os.path.join(root, first)).read(); quoted = dict(re.findall(r'^- \(Q(\d+)\): "(.*)"$', text, re.M)); assert len(quoted) == 12 == len(Q)
D["LINES"] = "\n".join('- Frozen (Q%d): "%s" %s' % (n, quoted[str(n)], Q[n]) for n in sorted(Q)); t = open(os.path.join(HERE, "fa_note_template.txt")).read()
for k, v in D.items(): assert "{{%s}}" % k in t, k; t = t.replace("{{%s}}" % k, v)
left = re.findall(r"{{\w+}}", t); assert not left, left; open(out, "w").write(t); print("written", out, len(t.split()), "words")
