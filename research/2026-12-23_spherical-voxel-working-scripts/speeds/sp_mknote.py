"""Fills the result note of the step on the two speeds, from the saved outputs in this folder.
Usage: sp_mknote.py <folder of outputs> <repository root> <clock> <prereg> <commit> <out>"""
import sys, re, os, json, glob, math, numpy as np
F, root, clock, prereg, commit, out = sys.argv[1:7]; J = lambda n: json.load(open(os.path.join(F, n + ".json")))
def find(f, exc):
    q = open(os.path.join(root, f), encoding="utf-8").read().split("\n"); h = [i + 1 for i, l in enumerate(q) if exc in l.replace("**", "")]; assert h, (f, exc); return h[0]
def one(p): r_ = glob.glob(os.path.join(root, "research", p)); assert len(r_) == 1, (p, r_); return os.path.relpath(r_[0], root)
def sci(x, n=0): a, b = (f"%.{n}e" % x).split("e"); return "$%s\\times10^{%d}$" % (a, int(b))
P, S = J("paper"), J("sum"); thin = P["one material"]["thin"]["0.1"]; assert 5 < thin < 7                                                                        # Q208
sh = {k: float(np.mean(J("shape_" + v)["ratio"])) for k, v in dict(a="four_0.5_14", b="four_0.45_20", c="four_0.4_20", d="four_0.35_20", t="three_0_14").items()}; xt = [float(np.mean(J("shape_four_%s_20" % s)["ratio"])) for s in ("0.3", "0.27")]; assert all(1.1 < x < 1.4 for x in list(sh.values()) + xt)   # Q209
p = P["pulls"]; assert abs(p["electron_slope"] / p["expected_electron"] - 1) < .01 and abs(p["light_slope"] / p["expected_light"] - 1) < .01                          # Q210
dr = {(r["start"], r["kinds"]): r["left"] for r in P["drag, measured charge"]}; big = {r["strength_at_voxel"]: r["shrinks_by"] for r in P["drag, strong at the voxel"]}; assert dr[(1.5, 1)] > .5 and big[100.] > 1e6   # Q211: first half holds, second fails
A, B = S["four"], S["three"]; g = [x for r in (A, B) for y in r["growth"] for x in y]; assert 6 < A["inverse_strength_electric"] < 10
last = A["growth"][-1]; okg = all(abs(x - 1) < .1 for x in last); dA, dB = 1 - A["light_over_electron"], 1 - B["light_over_electron"]; assert min(dA, dB) > 1e-4                                                 # Q212, Q213
bt = P["one beat"]["rows"]; assert max(abs(x - 1) for r in bt for x in r["electron"] + r["light"]) < 1e-6 and abs(max(abs(x) for r in bt for x in r["next_order"]) - .19245) < 1e-3                            # Q214
rl = J("roll_14_27")["rows"]; be = []
for d in ([1, 0, 0], [1, 1, 0], [1, 1, 1]):
    r = [x for x in rl if x["direction"] == d and x["kR"] < .5]
    for i in (0, 1): c = np.polyfit([x["kR"] ** 2 for x in r], [x["speeds"][i] for x in r], 1); be.append(-c[0] / c[1])
beta = float(np.mean(be)); assert all(.01 < x < .5 for x in be); R = .5 * (8 / (3 * math.sqrt(3))) ** (1 / 3) * 5e-28; tiny = beta * (R / 3.8615926796e-13) ** 2; assert tiny < 1e-27                             # Q215
kc = 2.31e15 / 1.973269804e-7; dmax = math.sqrt(2.45e-20 / beta) / kc / (R / 5e-28); assert 7e-32 < dmax < 8.5e-32; step = 2.45e-20 * math.sqrt(3) / .19245 / kc; assert 1e-41 < step < 2.5e-41
print("beta", be, "tiny", tiny, "dmax", dmax, "step", step, "growth", A["growth"], B["growth"], "okg", okg, "diff", dA, dB)
assert abs(dA - dB) / max(dA, dB) < .2
V = dict(Q208="**Holds,** and could hardly fail. %.1f times for the skin a tenth of a radius thick." % thin,
  Q209="**Holds.** %.3f, %.3f, %.3f and %.3f on the four-port films in that order, and %.3f on the three-port one." % (sh["a"], sh["b"], sh["c"], sh["d"], sh["t"]),
  Q210="**Holds.** Both to a part in ten thousand. Zero pull at equal speeds.",
  Q211="**Fails in its second half.** The first half holds: %.0f per cent of the difference is left. The second is wrong: this rule has no ceiling, and a strength of 100 at the voxel already gives %s." % (100 * dr[(1.5, 1)], sci(big[100.])),
  Q212=("**Holds.**" if okg else "**Holds for the charge; the growth is not settled to 10 per cent.**") + " The sea gives 1/%.1f. Between the two longest waves worked, the stores grow at %.2f and %.2f of the expected step." % (A["inverse_strength_electric"], last[0], last[1]),
  Q213="**Holds in what matters; the last clause is not shown.** Light is slower than the electron's top speed by %.2f per cent on the four-port film and by %.2f per cent on the three-port one. The sums cannot tell those two apart." % (100 * dA, 100 * dB),
  Q214="**Holds,** and could hardly fail. Equal to $10^{-9}$; the next order is 0.192 at most, along the body diagonal, with opposite signs.",
  Q215="**Holds.** Between %.3f and %.3f of the square, and %s for the pattern." % (min(be), max(be), sci(tiny)))
fz = []
for x in open(os.path.join(root, prereg), encoding="utf-8").read().split("\n"):
    q = re.match(r'^- ([A-Z]\d+): "(.*)"\s*$', x)
    if q: fz.append('- Frozen (%s): "%s" %s' % (q.group(1), q.group(2), V[q.group(1)]))
assert len(fz) == 8
g_ = [(one("2026-12-24_on-the-matched-surface-light-stays-free*_result.md"), "Setting them equal is a number put in by hand, and it is measured to parts in $10^{20}$"), (one("2026-12-24_spin-one-half-and-exclusion-as-black-boxes*_result.md"), "The two speeds differ by a factor of 1.5 on like lines."), ("research/2026-12-23_spherical-voxel-working-scripts/speeds/sp_mag.py", "A lengthwise field is then exactly no field, and gives nought: the check.")]
X = open(os.path.join(F, "sp_note_template.txt"), encoding="utf-8").read(); pc = lambda d: "%.1f" % (100 * d)
Rr = dict(CLOCK=clock, PREREG=prereg, COMMIT=commit, FROZEN="\n".join(fz), SOURCES="\n".join('- `%s`:%d: "%s"' % (a_, find(a_, x), x) for a_, x in g_), PCT4=pc(dA), PCT3=pc(dB), KINDS="%.0f" % A["kinds_needed"], THIN="%.1f" % thin, LEFT1="%.0f" % (100 * dr[(1.5, 1)]), LEFT8="%.0f" % (100 * dr[(1.5, 8)]), LEFT16="%.0f" % (100 * dr[(1.5, 16)]), TAKEN="%.0f" % (100 - 100 * dr[(1.5, 1)]), Y4="%.1f" % A["inverse_strength_electric"], TINY=sci(tiny), BETA="%.3f to %.3f" % (min(be), max(be)), YE4="%.2f" % A["inverse_strength_electric"], YE3="%.2f" % B["inverse_strength_electric"], YB4="%.2f" % A["inverse_strength_magnetic"], YB3="%.2f" % B["inverse_strength_magnetic"], C4="%.4f" % A["light_over_electron"], C3="%.4f" % B["light_over_electron"], V4="%.2f" % A["at_the_voxel"], V3="%.2f" % B["at_the_voxel"], K4="%.0f" % A["kinds_needed"], K3="%.0f" % B["kinds_needed"], LEN="%.3f" % max(A["lengthwise"], B["lengthwise"]), SHORT="%.0f" % (100 * (1 - last[1])))
for x, y in Rr.items(): X = X.replace("<<%s>>" % x, y)
assert "<<" not in X, X[X.index("<<"):][:40]; open(out, "w", encoding="utf-8").write(X.rstrip("\n") + "\n"); print("written", len(X.split("\n")), "lines")
