"""Fills the result note of the step on the matched surface, from the saved outputs in this folder.
Usage: fm_mknote.py <folder of outputs> <repository root> <clock> <prereg> <commit> <out>"""
import sys, re, os, json, glob, math, numpy as np
F, root, clock, prereg, commit, out = sys.argv[1:7]; J = lambda n: json.load(open(os.path.join(F, n + ".json")))
def find(f, exc):
    q = open(os.path.join(root, f), encoding="utf-8").read().split("\n"); h = [i + 1 for i, l in enumerate(q) if exc in l.replace("**", "")]; assert h, (f, exc); return h[0]
def one(p): r_ = glob.glob(os.path.join(root, "research", p)); assert len(r_) == 1, (p, r_); return os.path.relpath(r_[0], root)
def sci(x, n=0): a, b = (f"%.{n}e" % x).split("e"); return "$%s\\times10^{%d}$" % (a, int(b))
def push(net, share, grid, m, of=4): v = [J("push_%s_%s_%d_%d_48_%d_%d" % (net, share, grid, m, p, of)) for p in range(of)]; a = np.concatenate([x["by place"] for x in v]); assert len(a) == m ** 3 // 2; return float(a.mean())
low = lambda q: min(q["rate"]); lv = {"50": J("level_four_0.5_45"), "48": J("level_four_0.48_20"), "45": J("level_four_0.45_28"), "40": J("level_four_0.40_28")}; e3, e8 = J("level_three_0_28"), J("level_eight_0_28")
for k, q in lv.items(): assert abs(low(q) - q["bend"]) < .003 and (k == "50" or abs(q["levels"][0] - q["bend"]) < .01), k                                      # Q199
for q in (e3, e8, lv["50"]): assert q["levels"][1] < .02 and q["levels"][2] > 1 and low(q) < 1e-3                                                              # Q200
Z = [J("zone_%s_6" % n) for n in ("four_0.5_14", "three_0_12", "eight_0_12")]; zl = min(min(z["least on them"][0], z["after a search"][0][0]) for z in Z); assert zl > .25 and abs(e8["share inside"] - .5) > .03
def lit(n): q = J("light_" + n); r = [w["rates"] for w in q["waves"]]; s = [x for w in q["waves"] for x in w["speeds over the formula"]]; return min(s), max(s), min(x[2] for x in r) / max(x[1] for x in r)
l4, l3, l8 = lit("four_0.5_18"), lit("three_0_14"), lit("eight_0_14"); chk = [lit("four_0.5_14"), lit("four_0.5_14_51")]; assert all(abs(x - 1) < .01 for l in [l4, l3, l8] + chk for x in l[:2]) and l4[2] > 5 and abs(chk[0][2] / chk[1][2] - 1) < 1e-3     # Q201
fd = J("field_four_0.5_28")["directions"]; sp = [d["speed of the free wave"] / math.sqrt(2 / 3) for d in fd]; co = [d["field times square, over two thirds, at 0.2"] for d in fd]; assert max(abs(x - 1) for x in sp) < .01 and min(d["next rate"] for d in fd) > 1 and max(abs(x - 1) for x in co) < .01   # Q202, Q203
p50, p48, p45, p8 = push("four", "0.5", 12, 6), push("four", "0.48", 12, 6), push("four", "0.45", 12, 8), push("eight", "0", 16, 6); p3 = J("push_three_0_14_3")["level added per unit of strength"]; st = lambda q: 4 * math.pi / 137.035999 * 4 / 9 * q["area over space, times radius"]
assert abs(p50) < 2e-5 and p8 > 10 * abs(p50) and 0 < p45 * st(lv["45"]) / low(lv["45"]) < .1 and push("eight", "0", 18, 4) > 4e-4 and push("eight", "0", 12, 8) > 2e-4   # Q204 to Q206
m45, m48 = J("magnet_four_0.45_20"), J("magnet_four_0.48_20"); I = lambda q: q["inertia over level by top speed squared"]; assert abs(I(m45) - 1) < .05 and abs(m45["g"] / 2 - 1) < .05 and abs(I(m48) - 1) < abs(I(m45) - 1) and abs(m48["g"] - 2) < abs(m45["g"] - 2)   # Q207
fall = math.log(abs(m45["g"] - 2) / abs(m48["g"] - 2)) / math.log(m45["level"] / m48["level"]); assert 1.8 < fall < 2.2
V = dict(Q199="**Holds.** The rate itself gives the bend to %.4f at worst and nought to %s. The squared rate, which the covering roughens, still gives %.3f at a half share on the finest covering, and falls in step with it." % (max(abs(low(q) - q["bend"]) for q in lv.values()), sci(low(lv["50"])), lv["50"]["levels"][0]),
  Q200="**Holds.** Below %.3f on both, with four levels there and the next above 1.6. The eight-port film has %.0f per cent of space inside. The least level elsewhere is %.2f." % (max(e3["levels"][0], e8["levels"][0]) + .0005, 100 * e8["share inside"], zl), Q201="**Holds.** Between %.3f and %.3f of the formula, and the third %.0f times as high." % l4, Q202="**Holds,** to %.1f per cent. The next wave is far above." % (100 * max(abs(x - 1) for x in sp) + .05), Q203="**Holds,** to %.1f per cent." % (100 * max(abs(x - 1) for x in co) + .05), Q204="**Holds.** Less than %s." % sci(max(abs(p50), 1e-6) * 1.2), Q205="**Holds.** It raises it by about %.0f per cent." % (100 * p45 * st(lv["45"]) / low(lv["45"])), Q206="**Holds,** by a factor above %d, so the two sides do have to be alike." % (10 * int(p8 / abs(p50) / 10)), Q207="**Holds.** Inertia to %.1f per cent and g = %.3f; %.2f per cent and %.4f on the other film." % (100 * abs(I(m45) - 1), m45["g"], 100 * abs(I(m48) - 1), m48["g"]))
fz = []
for x in open(os.path.join(root, prereg), encoding="utf-8").read().split("\n"):
    q = re.match(r'^- ([A-Z]\d+): "(.*)"\s*$', x)
    if q: fz.append('- Frozen (%s): "%s" %s' % (q.group(1), q.group(2), V[q.group(1)]))
assert len(fz) == 9
g_ = [(one("2026-12-24_round-voxels-joined-by-smooth-necks*_result.md"), "shifting by half the repeat trades voxels for gaps and turns every level into its opposite."), (one("2026-12-24_round-voxels-joined-by-smooth-necks*_result.md"), "Whether light is free on this surface, and what the charge's field does there."), ("research/2026-12-21_spherical-voxel-rulings-and-open-questions_note.md", "which can only exists on surfaces of voxels")]
X = open(os.path.join(F, "fm_note_template.txt"), encoding="utf-8").read(); two = lambda l: "%.3f to %.3f" % l[:2]
R = dict(CLOCK=clock, PREREG=prereg, COMMIT=commit, FROZEN="\n".join(fz), SOURCES="\n".join('- `%s`:%d: "%s"' % (a_, find(a_, x), x) for a_, x in g_), W3="%.0f" % l4[2], ZL="%.2f" % zl, LF4=two(l4), LF3=two(l3), LF8=two(l8), LN4="%.0f" % l4[2], LN3="%.0f" % l3[2], LN8="%.0f" % l8[2], P50="less than " + sci(1.2 * abs(p50)), P48="%.4f" % p48, P45="%.3f" % p45, P8="%.4f" % p8, P3="less than " + sci(max(1e-9, abs(p3))), S4="%.3f" % st(lv["45"]), R45="%.1f" % (100 * p45 * st(lv["45"]) / low(lv["45"])), A8=sci(p8 * st(e8)), I45="%.4f" % I(m45), I48="%.4f" % I(m48), G45="%.4f" % m45["g"], G48="%.4f" % m48["g"])
for k, q in lv.items(): R["B" + k] = "%.4f" % abs(q["bend"]); R["L" + k] = "%.4f" % low(q)
for x, y in R.items(): X = X.replace("<<%s>>" % x, y)
assert "<<" not in X, X[X.index("<<"):][:40]; open(out, "w", encoding="utf-8").write(X.rstrip("\n") + "\n"); print("written", len(X.split("\n")), "lines")
