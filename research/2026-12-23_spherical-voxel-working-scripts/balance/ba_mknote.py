"""Fills the result note on a balance that holds itself from the saved numbers in out/, and stops if a verdict does not follow from them.
Usage: ba_mknote.py <repository root> <clock> <test note> <its commit> <out>"""
import json, math, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__)); root, clock, first, commit, out = sys.argv[1:6]
load = lambda n, d="": json.load(open(os.path.join(HERE, d, "out", n + ".json"))); F, P = "3.5e-29 m", "Planck length"
net, lots, dig, ice, off, wall, boil, stop, drop, chk, led = (load(n) for n in ("phases_net", "phases_lots", "phases_digits", "levels_ice", "levels_off", "levels_wall", "levels_boil", "levels_stop", "drop", "check", "ledger"))


def p10(x, d=1):
    e = math.floor(math.log10(abs(x))); m = "%.*f" % (d, x / 10 ** e)
    if float(m) >= 10: e += 1; m = "%.*f" % (d, x / 10 ** e)
    return "$10^{%d}$" % e if float(m) == 1 and d == 0 else r"$%s\times10^{%d}$" % (m, e)


def inside(a, *x): return all(a[0] <= y <= a[1] for y in x)
def to(x, f="%.0f"): a, b = f % min(x), f % max(x); return a if a == b else a + " to " + b
def span(x, d=1): return p10(min(x), d) + " to " + p10(max(x), d)


D, Q = {"CLOCK": clock, "FIRST": first, "COMMIT": commit, "DIR": "research/2026-12-23_spherical-voxel-working-scripts/balance"}, {}
# ---- the small net
w = lots["whole search, strengths up to 3"]; w10, w50, w90 = w["window over what trembles: 10, 50 and 90 of 100"]; pw = lots["integral"]["power of x from 0.1 to 0.001"]; low = w["lower phase has its bias off, share"]; others = [lots["whole search, strengths up to " + k]["lower phase has its bias off, share"] for k in ("1", "10")]
assert inside((.3, 10), w10, w90) and inside((1.9, 2.1), pw) and low > .9 and all(round(100 * y) == 99 for y in others + [low])
Q[1126] = "**Fails in one clause.** The window: %.2f to %.1f times what trembles for 80 of 100 makes. The power: %.2f from $x=0.1$ to $0.001$. But the lower phase has its bias off in %.0f of 100, more often than I had said." % (w10, w90, pw, 100 * low)
D.update(RC="%.2f" % net["amount that trembles at the switch-on point, one wave"], W10="%.1f" % w10, W90="%.0f" % w90, OFF="%.0f" % (100 * low), POW="%.2f" % pw, STEAM=p10(net["steam over ice at 0 degrees, density over density"], 0))
hand = {k: math.log10(load("ledger", "../fade")["per voxel, GeV"][k]["that share over the bowl"] / 2) for k in (F, P)}; D.update(HANDF="%.0f" % hand[F], HANDP="%.0f" % hand[P])
rows = [("boiling: bias on and off equally deep", "on and off", "on and off"), ("ice water, second vacuum at $10^4$ GeV",) + ("second vacuum at 1.0e+4 GeV",) * 2, ("ice water, second vacuum at $10^7$ GeV",) + ("second vacuum at 1.0e+7 GeV",) * 2, ("ice water, second vacuum at the voxel's own level", "second vacuum at 5.64e+12 GeV", "second vacuum at 1.22e+19 GeV"), ("three vacua, the third there",) + ("three vacua, the third at the voxel's level",) * 2]
bal = {k: dig[k]["balances"] for k in (F, P)}; alld = {k: [v["digits in all"] for v in bal[k].values()] for k in (F, P)}; fac = [v["window times trim over the bias squared"] for k in (F, P) for v in bal[k].values()]; strict = [v["the same if the bias may move by a factor of 2.7"] for k in (F, P) for v in bal[k].values()]
assert inside((19, 22), *alld[F]) and inside((32, 35), *alld[P]) and inside((1 / 30, 30), *fac) and max(strict) > 30; hand_all = {k: alld[k] + [hand[k]] for k in alld}
whole = lambda v: max(0, v["digits, window"]) + v["digits, trim"]
D["DIGITS"] = "\n".join("| %s | %.0f | %.0f | **%.0f** | **%.0f** |" % (t, max(0, bal[F][a]["digits, window"]), bal[F][a]["digits, trim"], whole(bal[F][a]), whole(bal[P][b])) for t, a, b in rows); D.update(DIGF=to(hand_all[F]), DIGP=to(hand_all[P]))
Q[1127] = "**Holds.** The digits come to %s and %s, and the product to %.2f to %.1f times the bias over the voxel's level, squared. *With a remark:* that counts a strength as section 9KA does. If the bias may move by 2.7, as section 9KB has it, it is up to %.0f for ice water, and so over 30." % (to(alld[F], "%.1f"), to(alld[P], "%.1f"), min(fac), max(fac), max(strict))
c = list(net["curvature of the least energy in the store's setting, one wave and voxel, by the wave's own weight"].values()); g = [abs(y) for y in net["its growth for each neper"].values()]; assert all(y < 0 for y in c) and inside((.0090, .0105), *g, abs(net["the same by the long waves alone, room/(16 pi^2)"])); D["CURV"] = "%.4f" % abs(net["the same by the long waves alone, room/(16 pi^2)"])
Q[1128] = "**Holds.** It is %s for each neper on the net and tends to %s." % (to(g, "%.4f"), D["CURV"])

# ---- ice water
r, at, miss = ice["ripple for two vacua equally deep, GeV"], ice["second vacuum, power of ten in GeV, and in Planck lengths"], ice["miss in uncertainties, own and published"]; err = ice["uncertainty, GeV"]; wide = ice["uncertainty with another 0.5 GeV on what the top quark's weight means"]
assert inside((128, 130), r["own"], r["published formula"]) and inside((3, 4.5), *r["over the measured one"]) and inside((.8, 1.1), err) and inside((17.9, 18.7), at[0]) and inside((2, 16), at[1])
missw = [y / wide for y in r["over the measured one"]]; D.update(EQ="%.1f" % r["own"], EQB="%.1f" % r["published formula"], AT=p10(10 ** at[0]), ATL="%.1f" % at[1], MISS=to(miss, "%.1f"), MISSW=to(missw, "%.1f"), MISSS=to(miss + missw, "%.1f"))
Q[1129] = "**Holds.** %.1f GeV by my own growth, %.1f by the published formula, %s over the measured one, against %.1f. The second vacuum lies at $10^{%.1f}$ GeV, %.1f Planck lengths." % (r["own"], r["published formula"], to(r["over the measured one"], "%.1f"), err, at[0], at[1])
s = ice["second vacuum at the voxel's own level: top quark, ripple"]; line = ice["the same with the published straight-line start"]; want = chk["lowest level of the second vacuum within three uncertainties of the top quark, the strong push's share counted in"]
assert inside((150, 160), s[F][0], line[F][0]) and inside((92, 108), s[F][1], line[F][1]) and inside((172.5, 176.5), s[P][0]) and inside((128, 135), s[P][1]) and 172.57 - max(s[F][0], line[F][0]) > 12 and want["as a length, m"] < 1e-33
D.update(T35="%.0f" % s[F][0], R35="%.0f" % s[F][1], TP="%.0f" % s[P][0], RP="%.0f" % s[P][1], TOFF="%.0f" % (172.57 - s[F][0]), WANT=p10(want["as a length, m"]), WANTL="%.0f" % want["in Planck lengths"])
Q[1130] = "**Holds.** %.1f and %.1f GeV at $3.5\\times10^{-29}$ m, %.1f and %.1f at the Planck length. The top quark is off by %.0f GeV. The second vacuum may lie at %s m or closer, %.0f Planck lengths." % (*s[F], *s[P], 172.57 - s[F][0], p10(want["as a length, m"]), want["in Planck lengths"])
u = ice["what the self-push at the second vacuum may be at most"]; assert inside((1e-22, 1e-20), u["at 5.6e12 GeV"]) and inside((1e-35, 1e-31), u["at 1e18 GeV"], u["at Planck's level"]); D.update(UPF=p10(u["at 5.6e12 GeV"]), UPP=p10(u["at Planck's level"]))
Q[1131] = "**Holds.** To %s, and to between %s and %s." % (p10(u["at 5.6e12 GeV"]), p10(u["at Planck's level"]), p10(u["at 1e18 GeV"]))
o = {k: off[k]["store's setting on the off side, GeV: wall, sixth power"] for k in (F, P)}; assert inside((1e10, 1e12), *o[F]) and inside((3e16, 3e18), *o[P]) and off[F]["self-push at the voxel's level"] < 0; D.update(OFFF=span(o[F]), OFFP=span(o[P]))
Q[1132] = "**Holds.** By %s GeV, and by %s GeV at the Planck length." % (span(o[F]), span(o[P]))
wf, wp, wt = (wall[k] for k in ("second vacuum at the level of voxels 3.5e-29 m", "second vacuum at the level of voxels Planck length", "second vacuum where the measured top quark puts it, voxels a Planck length")); th = [q["thickness, 10 to 90 of 100, in voxels"] for q in (wf, wp)]; over = [q["powers of ten over 1 MeV"] for q in (wf, wp, wt)]
assert inside((500, 5000), *th) and wt["thickness, 10 to 90 of 100, in voxels"] > 5000 and inside((14, 21), *over); D.update(WF=p10(wf["cube root of the tension, GeV"]), WP=p10(wp["cube root of the tension, GeV"]), WOVER=to(over), THICK="{:,.0f} to {:,.0f}".format(round(th[0], -2), round(th[1], -2)), THICKW="{:,.0f}".format(round(wt["thickness, 10 to 90 of 100, in voxels"], -2)), SUNS=p10(led["one square meter of wall at 3.5e-29 m, in suns"]))
Q[1133] = "**Holds but for one case.** A second vacuum at the voxel's own level has a wall %s voxels thick. Where today's top quark puts it, with voxels a Planck length apart, it is %s. The tension is %s powers of ten over the limit." % (D["THICK"], D["THICKW"], to(over, "%.1f"))

# ---- boiling, three vacua
k = boil["known waves alone: top quark under, ripple under, GeV"]; gr = boil["kinds of unknown plain wave"]; at_ = [v["past 4 pi at, GeV"] for v in gr.values()]; un = [v["powers of ten under the level at 3.5e-29 m"] for v in gr.values()]; one = gr["1"]["past 4 pi at, GeV"]
assert inside((78, 79), k[0]) and k[1] < 7 and min(un) > 4 and max(at_) < 1e8 and one < 1e3 and min(v["past 4 pi at, GeV"] for n, v in gr.items() if n != "1") > 1e3; D.update(BT="%.1f" % k[0], BR="%.0f" % math.ceil(k[1]), GL="%.1f and %.0f" % (min(at_) / 1e3, max(at_) / 1e3), ONE="%.0f" % one)
Q[1134] = "**Holds but for its lower edge.** %.1f GeV and %.1f GeV with the known waves. With unknown ones the push is past all bounds at %.0f GeV for one kind, from the start, and at 1,300 to 9,100 GeV for 2 to 1,000 kinds. That is %.0f to %.0f powers of ten below." % (k[0], k[1], one, min(un), max(un)); assert round(min(at_[1:]), -2) == 1300 and round(max(at_), -2) == 9100
sh = boil["twelve top quarks"]["short by a factor of"]; assert inside((4, 9), sh[1]) and inside((4, 9), sh[0]); D["SHORT"] = to(sh); Q[1135] = "**Holds.** %.1f times by my own estimate, 5.2 to 8.0 by the published ones." % sh[1]; assert abs(.43 / .0539112 - 8.0) < .03

# ---- the drop
q = {x: list(drop[x]["laws"].values()) for x in (F, P)}; ans = {x: [v["spacing answers by"] for v in q[x]] for x in q}; free = {x: [v["digits over the measured level"] for v in q[x]] + [drop[x]["a whole quantum's worth, 1/room in own units, digits over the measured level"]] for x in q}; left = max(v["pull left over, share of the bowl"] for x in q for v in q[x]); left_ = {x: drop[x]["stretched by the growth of space, hbar H0^2/(c d^2) over the measured level: plain, over the room"] for x in q}
assert inside((1e-44, 1e-42), *ans[F]) and inside((1e-69, 1e-67), *ans[P]) and left < 1e-60 and round(drop["bowl over measured, digits"]) == 55 and inside((96, 99), *free[F]) and inside((121, 124), *free[P]) and all(v["free number: height, own units hbar c over the spacing to the fourth"] < 0 for x in q for v in q[x])
Q[1136] = "**Holds.** The spacing answers by %s and by %s, by the law for a voxel's energy, and nothing is left of the pull. With a free number the height is %s and %s digits over the measured level." % (span(ans[F]), span(ans[P]), to(free[F]), to(free[P]))
chi = chk["surveys: worse than a steady level by, chi squared"]["growth rate squared"]; assert inside((3e-13, 1e-11), *left_[F]) and inside((2, 50), *left_[P]) and chi > 1000
Q[1137] = "**Holds,** as an order of magnitude: %s of the measured level, and %s times it. A level that falls so is worse than a steady one by {:,.0f} in chi squared, with the fit of section 9UA." .format(chi) % (span(left_[F]), to(left_[P]))
D.update(DF=span(ans[F], 0), DP=span(ans[P], 0), FREEF=to(free[F]), FREEP=to(free[P]), HF=span(left_[F]), HP=to(left_[P]), CHI="{:,.0f}".format(chi), STR="%.0f" % led[F]["drop stretched by one hundredth: pull over the measured level, digits"], NEPF="%.0f" % led[F]["steam: nepers for the bias squared, for the vacuum's level"][1], NEPP="%.0f" % led[P]["steam: nepers for the bias squared, for the vacuum's level"][1])

# ---- what stops by itself
sl = stop["slide braked by the growth of space, highest start, GeV: (M_Planck^3 B^4)^(1/7) with the bumps B at 174 and 246 GeV"][1]; dr = stop["driven by the growth of space, stops at (H0 level^2)^(1/3), GeV"]; assert sl < 3e9 and stop["powers of ten under the voxel's level"][F] > 3 and inside((2e-6, 6e-6), dr[F]) and inside((.04, .09), dr[P])
D.update(SLIDE=p10(sl), KEV="%.1f" % (dr[F] * 1e6), MEV="%.0f" % (dr[P] * 1e3)); Q[1138] = "**Holds.** %s GeV, %.1f powers of ten under. %.1f keV and %.0f MeV." % (p10(sl), stop["powers of ten under the voxel's level"][F], dr[F] * 1e6, dr[P] * 1e3)
Q[1139] = "**Holds,** for the five kinds looked at and in the forms looked at."

# ---- ledger, second ways
D.update(BOWL=p10(drop["bowl, J/m^3"]), REST=p10(drop["measured level, J/m^3"]), EDB="%.0f" % drop["bowl over measured, digits"], LAT=p10(led[F]["to turn a cubic meter of our vacuum into the second one, out of the store's setting, J"]), WALLJ=p10(led[F]["one square meter of wall, J"]), SPR="{:,.0f} to {:,.0f}".format(*(round(y, -1 if y < 1e3 else -2) for y in (lambda z: (z[0], z[-1]))(led[F]["drop: stored in the spacing when the bias comes on, J/m^3"]))))
sc = [abs(y - 1) for y in chk["trembles, cost: scattered points over the grid's"]]; ws = [abs(y - 1) for y in lots["whole search over integral"].values()]; assert max(abs(y - 1) for y in lots["lot over integral"].values()) < .01 and max(abs(y - 1) for v in chk["second vacuum at the voxel's level, top quark and ripple"].values() for y in v["over the way up"]) < 1e-9
v = chk["second vacuum at the voxel's level, top quark and ripple"]; od = [a - b for x in (F, P) for a, b in zip(v[x]["two steps deep, coming down"], v[x]["one step deep"])]; dbl = chk["self-push at the second vacuum doubled, quartered: our bias moves by a factor of"]
D.update(SEC1="1 part in {:,.0f}".format(10 ** math.floor(-math.log10(max(sc)))), SEC2="%.0f" % math.ceil(100 * max(ws)), SEC3="%.2f" % dbl[0], SEC4="%.0f" % math.ceil(100 * max(abs(y["closed form over the sum, cube roots"] - 1) for y in chk["tension"].values())), ONEDEEP="%.0f to %.0f" % (min(od), max(od)))

# ---- fill
text = open(os.path.join(root, first)).read(); quoted = dict(re.findall(r'^- \(Q(\d+)\): "(.*)"$', text, re.M)); assert len(quoted) == 14 == len(Q)
clean = sum(v.startswith("**Holds.**") or v.startswith("**Holds,**") for v in Q.values()); part = 14 - clean; assert (clean, part) == (11, 3)
D["COUNT"] = "Of the fourteen lines eleven hold, one of them with a remark, and three fail in one clause."
D["LINES"] = "\n".join('- Frozen (Q%d): "%s" %s' % (n, quoted[str(n)], Q[n]) for n in sorted(Q)); t = open(os.path.join(HERE, "ba_note_template.txt")).read()
for k, v in D.items(): assert "{{%s}}" % k in t, k; t = t.replace("{{%s}}" % k, v)
left = re.findall(r"{{\w+}}", t); assert not left, left; open(out, "w").write(t); print("written", out, len(t.split()), "words")
