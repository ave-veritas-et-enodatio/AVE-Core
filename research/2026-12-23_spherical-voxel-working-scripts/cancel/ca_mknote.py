"""Fills the result note on partners with the opposite noise from the saved numbers in out/, and stops if a verdict does not follow from them.
Usage: ca_mknote.py <repository root> <clock> <test note> <its commit> <out>"""
import json, math, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__)); root, clock, first, commit, out = sys.argv[1:6]
load = lambda n, d="": json.load(open(os.path.join(HERE, d, "out", n + ".json"))); F, P, H = "3.5e-29 m", "Planck length", "100 TeV"
small, bias, coil, cap, cin, dig, drift, paper, chk = (load(n) for n in ("small", "net_bias", "net_coil", "net_capacitor", "net_coil_in", "digits", "drift", "paper", "check"))


def p10(x, d=1):
    e = math.floor(math.log10(abs(x))); m = "%.*f" % (d, x / 10 ** e)
    if float(m) >= 10: e += 1; m = "%.*f" % (d, x / 10 ** e)
    return "$10^{%d}$" % e if float(m) == 1 and d == 0 else r"$%s\times10^{%d}$" % (m, e)


def inside(a, *x): return all(a[0] <= y <= a[1] for y in x)
def to(x, f="%.0f"): a, b = f % min(x), f % max(x); return a if a == b else a + " to " + b
def span(x, d=1): return p10(min(x), d) + " to " + p10(max(x), d)
def n2(x): return "{:,.0f}".format(float("%.2g" % x))                                              # two figures, with commas


D, Q = {"CLOCK": clock, "FIRST": first, "COMMIT": commit, "DIR": "research/2026-12-23_spherical-voxel-working-scripts/cancel"}, {}
# ---- two voxels
C = small["cases"]; low = [abs(c["least level"]) for c in C]; bare = [c["least level without partners"] for c in C]; miss = [c["worst miss of a pair, lowest three, share"] for c in C]; ratio = {c["hop of the one kind over that of the other"] for c in C}
strong = [c for c in C if c["push over store in the lowest state"] >= 1]; assert strong and max(low) < 1e-4 and inside((1, 10), *bare) and max(miss) < 1e-3 and ratio == {.5, 1., 2.} and {c["hop of the one kind over that of the other"] for c in strong} == ratio
D.update(BARELO="%.1f" % min(bare), BAREHI="%.1f" % max(bare)); D["SMALL"] = "\n".join("| %.1f | %g | %s | %.2f | %s |" % (c["push over store in the lowest state"], c["hop of the one kind over that of the other"], p10(c["least level"], 0), c["least level without partners"], p10(c["worst miss of a pair, lowest three, share"], 0)) for c in C if c["push"] in (2., 6.))
Q[1142] = "**Holds.** At most %s of a voxel's unit, at a push up to %.2f times the store. Without partners %.1f to %.1f units." % (p10(max(low)), max(c["push over store in the lowest state"] for c in C), min(bare), max(bare))
Q[1143] = "**Holds.** The pairs agree to %s at the worst, for all three ratios and at every push." % p10(max(miss))

# ---- four ports
b = list(bias.values()); hop, grip, pair = [abs(v["comes back per share d: hop off"]) for v in b], [v["grip off"] for v in b], max([v["both over the one, largest"] for v in b] + [u["both over the one"] for v in b for u in v["with section 9KA's grip"].values()]); la = dig["a partner that only looks alike"]
m = {k: [u[w] for u in la[k].values() for w in ("digits, hop off", "digits, grip off")] for k in (F, P)}; push = {k: [u["push over setting"] for u in la[k].values()] for k in (F, P)}; spr = [v["a plain wave with springs on the contacts only takes away this share of the push"] for v in b]
assert pair < 1e-10 and inside((.7, 1.3), *hop) and inside((1.5, 2.1), *grip) and inside((19.5, 21.5), *m[F]) and inside((32.5, 34.5), *m[P])
D.update(PAIR="1 part in " + p10(1 / pair, 0), HOP="%.1f" % hop[0], GRIP="%.1f" % grip[0], PUSHF=span(push[F], 0), PUSHP=span(push[P], 0), MATCHF=to(m[F]), MATCHP=to(m[P]), SPRINGS="%.0f to %.0f per cent" % (100 * min(spr), 100 * max(spr)))
Q[1144] = "**Holds.** What is left is %s of the one wave's, which is rounding. %.2f and %.2f times $d$ come back. The digits are %s, and %s at the Planck length." % (p10(pair, 0), hop[0], grip[0], to(m[F], "%.1f"), to(m[P], "%.1f"))
c = [u["both over the one"] for v in coil.values() for u in v]; assert max(c) < 1e-10; D["COIL"] = p10(max(c), 0); Q[1145] = "**Holds.** %s at most, for random patterns of three strengths. *With a remark:* this is a rule that leaves light's own coil out. One that takes it in relieves the coil on balance (section 4)." % p10(max(c), 0)
nep = [u["for each neper"]["both"] for k, v in cap.items() if k.startswith("ratio") for u in v.values()]; fall = {k: cap["light's top speed falls by, per cent, from the voxel's level to 1 TeV, " + k]["by the net"] for k in (F, P)}; assert inside((.023, .028), *nep) and inside((2, 3.5), *fall[F]) and inside((3.5, 5.5), *fall[P])
inn = [v["for each neper"] for k, v in cin.items() if k.startswith("ratio")]; assert all(abs(x / cin["by the long waves alone, for each neper"] - 1) < .01 for x in inn)
D.update(CAP="%.4f" % (sum(nep) / len(nep)), SLOWF=to(fall[F], "%.1f"), SLOWP=to(fall[P], "%.1f"), COILIN="%.4f" % (sum(inn) / 2)); Q[1146] = "**Holds.** %s for each neper, the smooth vacuum's number. %s per cent, and %s at the Planck length." % (to(nep, "%.4f"), to(fall[F], "%.1f"), to(fall[P], "%.1f"))
Q[1147] = "**Holds,** by Q1145. *Arithmetic.*"

# ---- halves, Z, drift
s = paper["share of movement in a part of the rule done twice"]; one, two = s["one set, 20,000 mixes at random, least and most"], s["two sets, a mix that carries none"]; assert inside((1 - 1e-9, 1 + 1e-9), *one) and max(two) < 1e-12
Q[1148] = "**Holds.** The share is 1 for 20,000 mixes at random, and nought for some mixes of two sets. That two sets give both halves one label is standard. *Arithmetic.*"
left = {k: [v for w, v in drift[k].items() if "nepers" not in w and "digits" not in w] for k in (F, P)}; sv = [x for k in (F, P) for x in drift[k]["digits saved, from and to"]]; assert inside((.05, .8), *left[F]) and inside((.01, .7), *left[P]) and max(sv) < 2
D.update(LEFTF=to(left[F], "%.2f"), LEFTP=to(left[P], "%.2f"), SAVED=to(sv, "%.1f")); Q[1149] = "**Holds.** To %s and %s, so %s of a digit is saved." % (to(left[F], "%.2f"), to(left[P], "%.2f"), to(sv, "%.1f"))
z = paper["Z into electron pairs"]; assert inside((8, 11), z["times as often"]) and z["off by, in uncertainties"] > 1000; D.update(ZTIMES="%.1f" % z["times as often"], ZMEV="%.0f" % z["MeV"]); Q[1150] = "**Holds.** %.1f times, {:,.0f} uncertainties off. *Arithmetic.*".format(round(z["off by, in uncertainties"], -2)) % z["times as often"]

# ---- what comes back
w = dig["what colliders leave"]; top = {k: w[k]["top quark's partners at 1.3 TeV"] for k in (H, F, P)}; glu = {k: w[k]["gluon's partner at 2.4 TeV"] for k in (H, F, P)}; most = [max(top[k], glu[k]) for k in top]; assert inside((30, 1500), *most) and inside((1.5, 3.2), *[math.log10(x) for x in most])
M = dig["plain form: partners' weight, GeV"]; pm = M["as measured"]; pf = dig["plain form: what comes back"]["partners at %.3g GeV" % pm]; pfs = {k: pf[k]["in steps"] for k in (H, F, P)}; mix = {k: v for k, v in dig["strongest mixing: what comes back"]["partners at 1700 GeV"].items()}; ms = {k: mix[k]["in steps"] for k in mix}
assert inside((1e4, 6e4), *M.values()) and inside((2e3, 3e5), *pfs.values()) and min(pfs.values()) > 1000 and ms[H] < 1000 and 1000 < ms[F] < 3000 and ms[P] > 3000 and mix[P]["closed formula"] < 3000
row = lambda d: " | ".join(n2(d[k]) for k in (H, F, P)); lift = [x / 1e3 for k in (H, F, P) for x in w[k]["it gives the top quark's partners, GeV"]]
D.update(T13=row(top), G24=row(glu), PF=row(pfs), MIX=row(ms), TOPLO=n2(top[H]), TOPHI=n2(top[P]), PLAIN="%.0f" % (pm / 1e3), PLAINR=to([x / 1e3 for x in M.values()]), PLAINLO=n2(pfs[H]), PLAINHI=n2(pfs[P]), DIGC=to([math.log10(x) for x in most], "%.1f"), LIFT=to(lift, "%.1f"), MIXF="%.1f" % (ms[F] / 1e3), MIXP="%.1f" % (ms[P] / 1e3), MIXPN=n2(ms[P]), MIXPC=n2(mix[P]["closed formula"]))
Q[1140] = "**Holds.** %s times by the growth in steps, with the largest count for each; %s digits." % (to(most), to([math.log10(x) for x in most], "%.1f"))
Q[1141] = "**Holds but for its last clause at the Planck length.** %s TeV, and %s to %s times the setting for the measured weights. The strongest mixing leaves %s, %s and %s: it meets the mark if the rule ends at 100 TeV, misses by %.1f at $3.5\\times10^{-29}$ m and by %.1f at the Planck length." % (to([x / 1e3 for x in M.values()]), n2(pfs[H]), n2(pfs[P]), n2(ms[H]), n2(ms[F]), n2(ms[P]), ms[F] / 1e3, ms[P] / 1e3)
back = lambda k: [math.log10(x) for x in (top[H], top[k], pfs[H], pfs[k])]; all_ = {k: math.log10(push[k][0]) for k in (F, P)}; pays = [all_[F] - math.log10(x) for x in (top[H], top[F], pfs[F])]; assert inside((16, 19.5), *pays); D.update(PAYLO="%.0f" % min(pays), PAYHI="%.0f" % max(pays), WAYF=to(back(F)), WAYP=to(back(P)), HANDF="%.0f" % (all_[F] - .5), HANDP="%.0f" % all_[P])

# ---- ledger, magnet
L = paper["ledger"]; dg = L["digits over the measured level, weight to the fourth"]; one_ = L["one plain wave on four ports"]; assert inside((97, 98), dg[F]) and inside((122.5, 123.5), dg[P]) and inside((58.5, 63.4), dg["1.3 TeV"], dg["10 TeV"])
eps = {k: [2 * x / 100 / (1 + 2 * x / 100) * 100 for x in fall[k]] for k in fall}; st = L["store of the broken rule, J/m3"]
D.update(D35="%.0f" % math.floor(dg[F]), DPL="%.0f" % dg[P], DLO="%.0f" % dg["1.3 TeV"], DHI="%.0f" % dg["10 TeV"], SOFTF="%.0f" % one_[F]["left if its partner is heavier by 1.3 TeV and nothing makes up for it, digits"], SOFTP="%.0f" % one_[P]["left if its partner is heavier by 1.3 TeV and nothing makes up for it, digits"],
         BOWL=p10(-L["bowl of the bias, J/m3"]), REST=p10(L["measured level"]["J/m3"], 2), STLO=p10(st["1.3 TeV"], 0), STHI=p10(st["10 TeV"], 0), EPSF=to(eps[F], "%.0f"), EPSP=to(eps[P], "%.0f"))
Q[1151] = "**Holds,** with a remark: only if the partners' weights balance among themselves. From %.0f to %.0f and %.0f; from %.0f to the same. If they do not balance, %s and %s digits are left. *Arithmetic.*" % (math.floor(dg[F]), dg["1.3 TeV"], dg["10 TeV"], dg[P], D["SOFTF"], D["SOFTP"])
g = paper["electron's magnet, share of itself"]; a1, a50, tb = g["partners at 700 GeV, ratio of the two biases 1"], g["partners at 700 GeV, ratio of the two biases 50"], g["ratio at which 700 GeV gives 1e-14"]; assert a1 < 1e-14 < a50 < 1.3e-13 / 4
D.update(MAGLO=p10(a1, 0), MAGHI=p10(a50, 0), TB="%.0f" % tb); Q[1152] = "**Holds up to a ratio of the two biases of %.0f, fails in its number beyond.** From %s at a ratio of 1 to %s at 50." % (tb, p10(a1, 0), p10(a50, 0))
Q[1153] = "**Holds.** It pays %s to %s of the 20 digits at $3.5\\times10^{-29}$ m." % (D["PAYLO"], D["PAYHI"])

# ---- second ways
pt = chk["small net on points of space: mean energy of exp(-W), and how far it is from a level"]; gr = [abs(v[0] / v[1] - 1) for v in chk["push of one wave on the bias, per voxel, over h^2, by grid"].values()]; cp = chk["capacitor for each neper and unit charge, over e^2: two cuts, smooth vacuum"]; sh = chk["short stretch, 1.3 to 3 TeV: what comes back, steps and formula"]; sg_ = chk["short stretch, gluon's partner, 2.4 to 5 TeV"]
shorts = [abs(x[0] / x[1] - 1) for x in list(sh.values()) + [sg_]]; over = max(w[k]["gluon's, closed formula"] / glu[k] for k in glu); gut = chk["with partners from 1.3 TeV: the first two strengths meet at, GeV; one over the strength; the third there"]; dr = [abs(v[0] / v[1] - 1) for k, v in chk.items() if k.startswith("mismatch left")]; assert max(dr) < 1e-3
D.update(SEC1=p10(max(abs(v[0]) for v in pt.values()), 0), SEC2="1 part in " + p10(1 / max(gr), 0), SEC3="1 part in {:,.0f}".format(float("%.1g" % (1 / max(abs(x / cp[2] - 1) for x in cp[:2])))), SEC4="%.0f" % math.ceil(100 * max(shorts)), SEC5="%.0f" % over, GUT=p10(gut[0], 0), GUTA="%.0f" % gut[1])

# ---- fill
text = open(os.path.join(root, first)).read(); quoted = dict(re.findall(r'^- \(Q(\d+)\): "(.*)"$', text, re.M)); assert len(quoted) == 14 == len(Q), (len(quoted), len(Q))
clean = sum(v.startswith("**Holds.**") or v.startswith("**Holds,**") for v in Q.values()); assert clean == 12; D["COUNT"] = "Of the fourteen lines twelve hold, two of them with a remark. One fails in its last clause at the Planck length, and one in its number for some makes."
D["LINES"] = "\n".join('- Frozen (Q%d): "%s" %s' % (n, quoted[str(n)], Q[n]) for n in sorted(Q)); t = open(os.path.join(HERE, "ca_note_template.txt")).read()
for k, v in D.items(): assert "{{%s}}" % k in t, k; t = t.replace("{{%s}}" % k, v)
left_ = re.findall(r"{{\w+}}", t); assert not left_, left_; open(out, "w").write(t); print("written", out, len(t.split()), "words")
