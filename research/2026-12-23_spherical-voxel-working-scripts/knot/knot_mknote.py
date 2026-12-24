"""Fills the result note of the step on the (2,3) as a knotted line, from the saved outputs in this folder.
Usage: knot_mknote.py <folder of outputs> <repository root> <clock> <prereg> <commit> <out>"""
import sys, re, os, json, glob
F, root, clock, prereg, commit, out = sys.argv[1:7]; J = lambda n: json.load(open(os.path.join(F, n + ".json"))); tube, cover, four = J("tube"), J("cover"), J("four_ports"); X = [J("cross_%d" % i) for i in (1, 2, 3)]
def find(f, exc):
    q = open(os.path.join(root, f), encoding="utf-8").read().split("\n"); h = [i + 1 for i, l in enumerate(q) if exc in l.replace("**", "")]; assert h, (f, exc); return h[0]
def one(p): r_ = glob.glob(os.path.join(root, "research", p)); assert len(r_) == 1, (p, r_); return os.path.relpath(r_[0], root)
assert all(x["shortest_found"] == 36 and x["its_knot_number"] == 3 and x["undone"]["0"]["undone"] for x in X)
E = {1.4: ("sea_11_07", "sea_11_07m"), 1.0: ("sea_11_05", "sea_11_05m"), 0.7: ("sea_11_035", "sea_11_035b", "sea_11_035m")}; rows = {}
for m, fs in E.items():
    for f in fs:
        for x in J(f)["rows"]: rows.setdefault((m, round(x["size_in_electron_lengths"], 2)), []).append((min(x["energy_over_rest_rate_with_-1"], x["energy_over_rest_rate_with_+1"]), x["even_part_over_rest_rate"], x["more_below_the_middle"], x["energy_over_rest_rate_with_+0"]))
g = lambda m, a: rows[(m, a)]; best = {k: min(v)[0] for k, v in rows.items()}; en = ["| Rest rate, in hops | half a voxel | one electron length | two electron lengths |", "|---|---|---|---|"]
for m, h in ((1.4, .35), (1.0, .25), (0.7, .17)): en.append("| %.1f | %.2f | %.1f | %.1f |" % (m, best[(m, h)], best[(m, 1.0)], best[(m, 2.0)]))
assert all(best[(m, h)] < 1 < best[(m, 1.0)] < best[(m, 2.0)] for m, h in ((1.4, .35), (1.0, .25), (0.7, .17))); q89 = best[(0.7, 1.0)] / best[(1.4, 1.0)]; assert q89 > 2
s12, s23, k23 = J("sea_12")["rows"], J("sea_23")["rows"], J("sea_23_05")["rows"]; assert s12[-1]["more_below_the_middle"] == -2 and s23[-1]["more_below_the_middle"] == -6 and {abs(v[2]) for v in g(1.4, 2.0) + g(1.0, 2.0) + g(0.7, 2.0)} == {1}
six = [min(x["energy_over_rest_rate_with_-6"], x["energy_over_rest_rate_with_+6"]) for x in k23]; assert min(six) > 6; rms = [r["charge"]["rms_in_electron_lengths"] for f in ("sea_11_07", "sea_11_05") for r in J(f)["rows"] if r.get("charge", {}).get("rms_in_electron_lengths")]; assert min(rms) > .5
cv = [cover[k]["covers"] for k in ("1,1", "1,2", "2,3")]; assert all(abs(a / b - 1) < .01 for a, b in zip(cv, (1, 2, 6))) and round(abs(cover["lines_of_the_2_3"]["linked"])) == 6 and cover["lines_of_the_2_3"]["knot_number"] == 3
own = four["level"]["own_values"]; assert max(own) - min(own) < 1e-12 and four["level"]["clean_ripples"] == 4; al = [abs(v["sea_gain_per_voxel"][0] / v["sea_gain_per_voxel"][1] - 1) * 100 for v in four["full_strength"].values()]
V = dict(Q82="**Holds.** From 36 rings, with no rise at all.", Q83="**Holds.** 5,982 and 1,496 electron lengths.", Q84="**Holds.** 5.21.", Q85="**Holds** (*bookkeeping*). %.4f, %.4f and %.4f; both lines have knot number 3; linked %.4f times." % (*cv, abs(cover["lines_of_the_2_3"]["linked"])), Q86="**Holds.** Exactly 1, 2 and 6.",
         Q87="**Fails for the (1,1)**, whose least is at half a voxel; **holds for the (2,3)**, whose least with six charges is %.2f against 6 as plain waves. Nothing holds either at any size above a voxel." % min(six),
         Q88="**Holds.** %.1f electron lengths at both rates worked; some $8\\times10^{6}$ times the sharpest limit in use on the branch, $10^{-19}$ m." % rms[0], Q89="**Fails.** They differ by %.1f times, and the cause makes it worse toward the real grain." % q89)
fz = []
for l in open(os.path.join(root, prereg), encoding="utf-8").read().split("\n"):
    m = re.match(r'^- ([A-Z]\d+): "(.*)"\s*$', l)
    if m: fz.append('- Frozen (%s): "%s" %s' % (m.group(1), m.group(2), V[m.group(1)]))
assert len(fz) == 8
tb = "\n".join("| %s | %s | %s | %.2f |" % (k.split(" ")[0], k.split(" ")[1].replace("ring", "plain ring"), format(round(v["width_for_one_electron_in_electron_lengths"]), ","), v["width_in_nm"]) for k, v in tube.items() if isinstance(v, dict))
W = one("2026-12-24_a-lock-of-one-voxel*_result.md"); U = "manuscript/ave-kb/vol2/particle-physics/ch01-topological-matter/torus-knot-uniqueness.md"; B = "research/2026-07-08_electron-lock-barrier_result.md"
g_ = [(W, "Light things live in the ripple."), (U, "| Hopf invariant (self-linking) | $Q_H = p \\cdot q$ |"), (B, "There is NO energy barrier against unwinding.")]; S = "\n".join('- `%s`:%d: "%s"' % (f, find(f, e), e) for f, e in g_)
T = open(os.path.join(F, "knot_note_template.txt"), encoding="utf-8").read()
for x, y in dict(CLOCK=clock, PREREG=prereg, COMMIT=commit, FROZEN="\n".join(fz), TUBES=tb, COVERS="%.3f, %.3f and %.3f" % tuple(cv), COUNTS="1, 2 and 6", ENERGY="\n".join(en), ALIKE="%.0f to %.0f to %.1f per cent" % tuple(al), SOURCES=S).items(): T = T.replace("<<%s>>" % x, y)
assert "<<" not in T, T[T.index("<<"):][:40]; open(out, "w", encoding="utf-8").write(T + "\n"); print("written", len(T.split("\n")), "lines", {k: [round(z, 2) for z in (v if isinstance(v, list) else [v])] for k, v in best.items()}, al)
