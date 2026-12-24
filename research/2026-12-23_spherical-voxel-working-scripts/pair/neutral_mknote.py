"""Fills the result note of the step on one port locked to one neighbor at the electron's own level, from the saved outputs in this folder.
Usage: neutral_mknote.py <folder of outputs> <repository root> <clock> <prereg> <commit> <out>"""
import sys, re, os, json, glob
F, root, clock, prereg, commit, out = sys.argv[1:7]; J = lambda p: json.load(open(os.path.join(F, "neutral_%s.json" % p)))
def find(f, exc):
    q = open(os.path.join(root, f), encoding="utf-8").read().split("\n"); h = [i + 1 for i, l in enumerate(q) if exc in l]; assert h, (f, exc); return h[0]
def one(p): r = glob.glob(os.path.join(root, "research", p)); assert len(r) == 1, (p, r); return os.path.relpath(r[0], root)
def sci(v, n=1): m, e = (("%." + str(n) + "e") % abs(v)).split("e"); return "$%s\\times10^{%d}$" % (m, int(e))
t = {}; [t.update(J(p)) for p in ("level", "catch", "count", "light")]; af = {m: J("after_%s" % m) for m in ("0.1", "0.05", "0.025")}
k = t["Q47"]["by_rest_rate"]; q8 = t["Q48"]["by_rest_rate"]["0.1"]; h = t["Q50"]["hop_in_electron_weights"]; cp = t["Q50"]["cost_in_electron_weights"]; cl = [x * h for x in q8["lone"]["cost_in_hops"]]; b = t["Q52"]["rows"]
assert all(t["Q%d" % n]["holds"] for n in (46, 48, 50, 51, 53)) and not t["Q47"]["holds"] and not t["Q52"]["holds"] and all(v["shut_pair_caught"] == 0 and v["six_outer_caught"] == 0 and v["lone_voxel_caught"] == 64 for v in k.values())
assert all(a["by_ports_shut"][n]["with_a_level_inside"] == 0 for a in af.values() for n in ("1", "2")) and af["0.025"]["by_ports_shut"]["3"]["with_a_level_inside"] == 0 and all(a["by_ports_shut"]["4"]["with_a_level_inside"] == 4 for a in af.values())
V = dict(
 Q46="**Holds** (carried, worked again). The two-part unit's levels are these, each twice, to %s." % sci(t["Q46"]["two_part_levels_are_these_twice"]),
 Q47="**Fails, for the lone voxel.** The shut pair and the pair with six outer ports shut hold none at any rest rate. The lone voxel holds one at every place and every rest rate.",
 Q48="**Holds; it was open.** No change for any of the 32 contacts.",
 Q49="**Not tested as written.** In the range fixed nothing crosses at 0.05 and 0.025 hop.",
 Q50="**Holds.** Between %.2f and %.2f hop, %s to %s electrons." % (*t["Q50"]["cost_in_hops"], sci(cp[0]), sci(cp[1])),
 Q51="**Holds** (bookkeeping). Largest common part %s." % sci(max(v["largest_common_part"] for v in t["Q51"]["cases"].values())),
 Q52="**Fails; it was open.** Nearest levels between %.3f and %.2f $\\hbar c$ over the radius." % (min(r["nearest_times_radius_over_hbar_c"] for r in b), max(r["nearest_times_radius_over_hbar_c"] for r in b)),
 Q53="**Holds** (textbook). Energy in and out agree in all three cases.")
fz = []
for l in open(prereg, encoding="utf-8").read().split("\n"):
    m = re.match(r'^- ([A-Z]\d+): "(.*)"\s*$', l)
    if m: fz.append('- Frozen (%s): "%s" %s' % (m.group(1), m.group(2), V[m.group(1)]))
assert len(fz) == 8
pair = "No level comes near the gap: at the least, the shut contact is at %.2f of the strength it would need. Opening it from shut to open moves no level across, so the count stays and there is no\nwhole number to keep it. The cost to the sea is %.2f to %.2f hop, given back when it opens. The pair with its six outer ports shut costs about 2 hops and catches nothing either." % (max(v["mu_all"][1] for v in k.values()), *t["Q50"]["cost_in_hops"])
rows = ["| rest rate, in hops | where the level sits, in rest rates from mid-gap | its share on the four voxels round the locked one |", "|---|---|---|"] + ["| %s | %s | %.2f |" % (m, " or ".join("%+.2f" % x for x in a["by_ports_shut"]["4"]["places"]), a["level_of_a_lone_voxel"][0]["share_on_the_four_neighbours"]) for m, a in af.items()]
lone = "With all four ports of one voxel locked there is one level inside the gap in the net round it, at each of the four kinds of place tried and at each rest rate:\n\n" + "\n".join(rows) + "\n\nThe two signs are for voxels on the high and on the low side of the ripple. As the rest rate falls the level settles at half a rest rate from the middle, and more than a quarter of it stays on\nthe four neighbors. So the core is at the grain and only a thin tail reaches out as far as the electron is wide. The level has room for two, one of each spin. With the voxel locked and the level full the\nplace is neutral; with one taken out it carries one whole charge with spin one-half, of the electron's sign or the other according to whether the sea is taken three\nquarters full or a quarter full. Locking costs %.1f to %.1f hops, %s to %s electrons." % (*q8["lone"]["cost_in_hops"], sci(cl[0]), sci(cl[1]))
light = "On the open net, with one contact that passes nothing, and with one tied hard, %d, %d and %d waves were worked. None has any part common to a voxel's contacts, to %s." % (t["Q51"]["cases"]["open"]["waves"], t["Q51"]["cases"]["passes nothing"]["waves"], t["Q51"]["cases"]["tied hard"]["waves"], sci(max(v["largest_common_part"] for v in t["Q51"]["cases"].values())))
ball = "Every ball tried has levels close to the meeting, and the nearest one lives mostly in the outer diameter (%.0f to %.0f per cent of it, against %.0f to %.0f per cent\nof the voxels). A charge shut in would sit on the inside of the wall at almost no cost and would not push out. That is his ruling's picture, a pattern that lives on surfaces, and\nit takes away the simplest way of giving a closed lock a size." % (100 * min(r["share_in_the_outer_diameter"] for r in b), 100 * max(r["share_in_the_outer_diameter"] for r in b), 100 * min(r["share_of_voxels_there"] for r in b), 100 * max(r["share_of_voxels_there"] for r in b))
H = one("2026-12-23_both-hands*_result.md"); L = one("2026-12-23_linking-the-two-hands-a-ripple*_result.md"); A = one("2026-12-24_one-port-locked-to-one-neighbor-first-pass*_result.md")
g = [(H, "- **Diamond.** The cone's speed is $2/\\sqrt3 = 1.1547$."), (L, "level alternating between the two colours has no first-order action on the meeting space"), (A, "So the six lines are answered below for the level they were written for")]
S = "\n".join(['- `%s`:%d: "%s"' % (f, find(f, e), e.replace("**", "")) for f, e in g])
T = open(os.path.join(F, "neutral_note_template.txt"), encoding="utf-8").read()
for x, y in dict(CLOCK=clock, PREREG=prereg, COMMIT=commit, FROZEN="\n".join(fz), CP="%s to %s" % (sci(cp[0]), sci(cp[1])), CL="%s to %s" % (sci(cl[0]), sci(cl[1])), PAIR=pair, LONE=lone, LIGHT=light, CZ=sci(t["Q53"]["rate_times_CZ_at_the_electrons_rate"]), BALL=ball, SOURCES=S).items(): T = T.replace("<<%s>>" % x, y)
assert "<<" not in T, T[T.index("<<"):][:40]; open(out, "w", encoding="utf-8").write(T + "\n"); print("written", len(T.split("\n")), "lines")
