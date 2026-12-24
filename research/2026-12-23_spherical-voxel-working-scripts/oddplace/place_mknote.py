"""Fills the result note of the step on an odd port forming in one place, from the saved outputs in this folder.
Usage: place_mknote.py <folder of outputs> <repository root> <clock> <prereg> <commit> <out>"""
import sys, re, os, json, glob, math
F, root, clock, prereg, commit, out = sys.argv[1:7]; J = lambda n: json.load(open(os.path.join(F, n + ".json"))); SW = ("1.0", "1.5", "3.0"); ch, wv, jo, st = J("charge"), J("wave"), J("join"), J("store_place"); ho, co = {s: J("hold_" + s) for s in SW}, {s: J("cost_" + s) for s in SW}
def find(f, exc):
    q = open(os.path.join(root, f), encoding="utf-8").read().split("\n"); h = [i + 1 for i, l in enumerate(q) if exc in l.replace("**", "")]; assert h, (f, exc); return h[0]
def one(p): r_ = glob.glob(os.path.join(root, "research", p)); assert len(r_) == 1, (p, r_); return os.path.relpath(r_[0], root)
def sci(x, n=1): a, b = (f"%.{n}e" % x).split("e"); return "$%s\\times10^{%d}$" % (a, int(b))
R0 = jo["rest_energy_in_hops"]; assert max(v["farthest_from_two_units"] for v in ch.values()) < 1e-12                                                    # Q133
none = [not any(row["strengths_at_level_over_leftover"].values()) for s in SW for w in ("0", "all") for row in ho[s][w]]; assert len(none) == 24 and all(none) and all(ho[s]["four_ports_alike"] < 1e-7 for s in SW)   # Q134, Q138
q2 = [abs(v) for s in SW for v in co[s]["0"]["after_the_steady_pull_over_square"].values()]; assert min(q2) > 1e-3; odd = math.sqrt(R0 / min(abs(co[s]["0"]["after_the_steady_pull_over_square"]["1.01"]) for s in SW)); assert odd < 1e-5   # Q135
pt = {round(x["level"], 3): x for x in jo["patterns"] if x["found"]}; lv = sorted(pt); a, b = [(x, y) for x, y in zip(lv, lv[1:]) if pt[x]["total"] < 1 <= pt[y]["total"]][0]; t = (1 - pt[a]["total"]) / (pt[b]["total"] - pt[a]["total"]); hold = pt[a]["pull"] ** (1 - t) * pt[b]["pull"] ** t; least = min(pt.values(), key=lambda x: x["pull"])
kmax = jo["stiffness_ceiling_hops_a_voxel"] * jo["least_pull_that_holds"] / hold; ps = jo["positronium_lowest_level_moves_by_MHz"] * hold / jo["least_pull_that_holds"]; sea = list(jo["seas_own_part_hops_a_voxel"].values()); assert kmax < 1e-30 and min(map(abs, sea)) > 1e-3 and ps / 3.2 > 1e3   # Q136, Q137
for v in wv.values(): z = [x for y in v["current_over_momentum_along_port"] for x in y]; assert max(z) / min(z) - 1 < 1e-5 and all(abs(x - 1) < 1e-9 for y in v["brought_in_at_rest_by_each_port"] for x in y)   # Q139
win = [st[s]["window_width_over_leftover"]["0.05"] for s in SW]; hv = [st[s]["store_change_that_holds_a_level"] for s in SW]; sc = [st[s]["sea_change"] for s in SW]
V = dict(Q133="**Holds** (*bookkeeping*), to $10^{-14}$, in twelve blocks of 54 voxels with every port at random.", Q134="**Holds,** by its last words: not at all. No strength holds a charge, in any of 24 cases.", Q135="**Holds.** Between %.2f and %.2f in size, and of the sign that favors an odd port." % (min(q2), max(q2)),
         Q136="**Holds.** Under %s hop a voxel, against a sea's part of %.2f to %.2f." % (sci(kmax), min(map(abs, sea)), max(map(abs, sea))), Q137="**Holds.** By %s MHz, some %s times." % (sci(ps), sci(ps / 3.2, 0)), Q138="**Holds** (*bookkeeping*).", Q139="**Holds** (*bookkeeping*).")
fz = []
for l in open(os.path.join(root, prereg), encoding="utf-8").read().split("\n"):
    m = re.match(r'^- ([A-Z]\d+): "(.*)"\s*$', l)
    if m: fz.append('- Frozen (%s): "%s" %s' % (m.group(1), m.group(2), V[m.group(1)]))
assert len(fz) == 7
g_ = [(one("2026-12-24_four-alike-ports*_result.md"), "Nothing holds the balance."), (one("2026-12-24_a-lock-of-one-voxel*_result.md"), "A lock of one voxel is closed as a candidate for the electron"), (one("2026-12-24_with-the-ripple-put-in-one*_result.md"), "The medium holds four electrons, alike in every way, where nature has one.")]
S = "\n".join('- `%s`:%d: "%s"' % (f, find(f, e), e) for f, e in g_); T = open(os.path.join(F, "place_note_template.txt"), encoding="utf-8").read(); C = [co[s]["0"] for s in SW]; b15 = co["1.5"]["block_of_128_voxels"]
R = dict(CLOCK=clock, PREREG=prereg, COMMIT=commit, FROZEN="\n".join(fz), SOURCES=S, HOPE=sci(1 / R0, 0), KMAX=sci(kmax), PSMHZ=sci(ps), PSEV="%.2f" % (ps * 4.135667696e-9), NEG="-17", BL="%.2f" % b15["steady_pull"], BC="%.2f" % b15["change_at_3"], GL="%.2f" % C[1]["steady_pull"], GC="%.2f" % C[1]["sea_change"]["3.0"], KP1="%.1f" % (-2 * C[0]["after_the_steady_pull_over_square"]["1.01"]), KP3="%.1f" % (-2 * C[2]["after_the_steady_pull_over_square"]["1.01"]), ODD="$10^{%d}$" % -math.ceil(math.log10(odd)), W1="%.0f" % win[0], W3="%.1f" % win[2], FINE=sci(abs(hv[1]) / (win[1] * R0), 0), C1="%.1f" % max(sc), C3="%.1f" % min(sc), PMIN="%.0f" % least["pull"], PHOLD="%.0f" % hold, SEA="%.2f to %.2f" % (max(sea), min(sea)))
assert abs(least["level"] - .936) < .02
for i in range(3): R.update({"L%d" % (i + 1): "%.2f" % C[i]["steady_pull"], "S%d" % (i + 1): "%.2f" % C[i]["sea_change"]["0.0"], "D%d" % (i + 1): "%.2f" % -C[i]["sea_change"]["2.0"], "N%d" % (i + 1): "%.2f" % C[i]["after_the_steady_pull_over_square"]["1.01"], "T%d" % (i + 1): "%.2f" % C[i]["after_the_steady_pull_over_square"]["10.0"], "V%d" % (i + 1): "%.1f" % hv[i]})
for i, l in enumerate((.95, .85, .8, .7, .5)): R.update({"P%d" % (i + 1): "%.0f" % pt[l]["pull"], "Q%d" % (i + 1): "%.3f" % pt[l]["total"], "X%d" % (i + 1): "%.1f" % pt[l]["rms_width"]})
for x, y in R.items(): T = T.replace("<<%s>>" % x, y)
assert "<<" not in T, T[T.index("<<"):][:40]; open(out, "w", encoding="utf-8").write(T + "\n"); print("written", len(T.split("\n")), "lines")
