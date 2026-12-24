"""Fills the result note of the step on a standing wave with ports that answer to it, from the saved outputs in this folder.
Usage: ripple_mknote.py <folder of outputs> <repository root> <clock> <prereg> <commit> <out>"""
import sys, re, os, json, glob
F, root, clock, prereg, commit, out = sys.argv[1:7]; J = lambda n: json.load(open(os.path.join(F, n + ".json"))); w8, fit, D, ex, rest, W, ps = J("want_8"), J("size_fit"), J("derived"), J("extra_18"), J("waves_rest"), J("waves_read"), J("port_signs")
def find(f, exc):
    q = open(os.path.join(root, f), encoding="utf-8").read().split("\n"); h = [i + 1 for i, l in enumerate(q) if exc in l.replace("**", "")]; assert h, (f, exc); return h[0]
def one(p): r_ = glob.glob(os.path.join(root, "research", p)); assert len(r_) == 1, (p, r_); return os.path.relpath(r_[0], root)
th = D["thresholds"]; nx = 1 / max([v[0] for v in w8["own_flow"]["next_periods"]]); assert not w8["levels"]["kind"]["clean"] and w8["own_flow"]["kind"]["clean"] and w8["charge_minus"]["kind"]["clean"] and not w8["charge_plus"]["kind"]["clean"] and w8["least_answer_anywhere"] > -1e-12
lead = nx / th["own_flow"] - 1; lv = ex["best_level_gain_over_clean"] - 1; assert .12 < lead < .14 and .026 < lv < .028 and ps["all_sixteen_once"] and ps["narrowed_ports_on_its_four_neighbors"] == [1, 1, 1, 1]
c = fit["fits"]["from 0.05, 6 terms"][0]; assert abs(c[2] / .0253 - 1) < .05; m1, m2 = [v["mismatch"] for v in fit["dial"].values()]; assert 1e-31 < m1 < 1e-28
sci = lambda x: (lambda a, b: "$%s\\times10^{%d}$" % (a, int(b)))(*("%.1e" % x).split("e")); s = D["strength_wave_over_twice"]; low = [r for r in W if r["m"] == .0125][0]; assert min(s.values()) > .98; mg = D["magnet_shift"]["two_labels"]["strength"]; assert mg > 1e-4
lt = {k: abs(v["sum"]) for k, v in rest["light"].items()}; assert max(lt["12"], lt["16"], lt["20"]) < 1e-9; fu, fd = D["law_falls_by"]["worst_up"], D["law_falls_by"]["worst_down"]; pw = D["push_too_weak_by"]; assert min(pw.values()) > 50
V = dict(Q90="**Fails.** Six other patterns gain %.1f per cent more, and they do not give a clean rest rate." % (100 * lv), Q91="**Fails in its last part.** The rest holds: narrowing with its own flow never does it; the other three do. The first pattern is clean for a port that opens with its own flow and for one that narrows with charge, and not for one that opens with charge.",
         Q92="**Holds.** %.4f." % c[2], Q93="**Holds.** %s at the coarsest grain, and %s at a grain 14 times smaller." % (sci(m1), sci(m2)),
         Q94="**Holds when carried to the electron's rate,** %.3f and %.3f of twice (the ripple's own pattern, and all contacts answering). At the smallest rate worked, 0.0125 hop, it is still %.0f and %.0f per cent low: it closes in only as one over the logarithm, far slower than the line suggests. Pull %.2f for one label, %.2f for two." % (s["own_pattern"], s["all_contacts"], 100 * (1 - low["strength_one_pattern"]), 100 * (1 - low["strength_all"]), D["pull"]["one_label"], D["pull"]["two_labels"]),
         Q95="**Holds,** %s; and one stiffness is not enough (section 6)." % sci(mg), Q96="**Holds** (*bookkeeping*). Below $10^{-12}$ from 12 points a side.", Q97="**Misses by a hair.** For one sign of charge it falls by %.2f and %.2f a halving, not 2; for the other by %.2f and %.2f. That the ripple stands still is bookkeeping." % (*fu[:2], *fd[:2]),
         Q98="**Holds.** %.0f and %.0f times too weak." % (pw["same_voxel"], pw["next_voxel"]))
fz = []
for l in open(os.path.join(root, prereg), encoding="utf-8").read().split("\n"):
    m = re.match(r'^- ([A-Z]\d+): "(.*)"\s*$', l)
    if m: fz.append('- Frozen (%s): "%s" %s' % (m.group(1), m.group(2), V[m.group(1)]))
assert len(fz) == 9
A = one("2026-12-24_can-the-contact-angles-alone*_result.md"); C7 = "manuscript/vol_9_vacuum_datasheet/chapters/07_saturation_characteristics.tex"; Z = one("2026-12-24_nothing-in-the-medium-sets-the-voxels-size*_result.md")
g_ = [(A, "The ripple does not form by itself unless a contact's strength costs less than 0.256 $x^2$ hops to change by $x$."), (C7, "$\\to 0$       & Inductor shorts (Meissner analog)"), (C7, "$\\to \\infty$  & Capacitance absorbs energy")]; S = "\n".join('- `%s`:%d: "%s"' % (f, find(f, e), e) for f, e in g_)
tn = [v[1] for v in D["direction_wave_over_rest_rate"].values()]; T = open(os.path.join(F, "ripple_note_template.txt"), encoding="utf-8").read()
for x, y in dict(CLOCK=clock, PREREG=prereg, COMMIT=commit, FROZEN="\n".join(fz), OWN="%.2f" % th["own_flow"], NEXT="%.2f" % nx, WIDE="%.2f" % th["charge_widens"], NARROW="%.1f" % th["charge_narrows"], COEF="%.4f" % c[2], DIAL=sci(m1), DIALF=sci(m2), STRENGTH="%.2f" % (min(D["strength_wave_keV"]) / 1000) + " to %.2f" % (max(D["strength_wave_keV"]) / 1000), MAG=sci(mg), TURN="%.0f to %.0f" % (min(tn), max(tn)), LAWA=sci(D["law_at_the_electron"]["worst_down"]), PUSH1="%.0f" % pw["same_voxel"], PUSH2="%.0f" % pw["next_voxel"], SOURCES=S).items(): T = T.replace("<<%s>>" % x, y)
assert "<<" not in T, T[T.index("<<"):][:40]; open(out, "w", encoding="utf-8").write(T + "\n"); print("written", len(T.split("\n")), "lines")
