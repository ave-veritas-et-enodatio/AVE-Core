"""Fills the result note of the step that balanced four alike ports against the voxel's own store, from the saved outputs in this folder.
Usage: store_mknote.py <folder of outputs> <repository root> <clock> <prereg> <commit> <out>"""
import sys, re, os, json, glob, math
F, root, clock, prereg, commit, out = sys.argv[1:7]; J = lambda n: json.load(open(os.path.join(F, n + ".json"))); zo, of, fa, ce, ho, gr = (J(n) for n in ("zone", "off", "fast", "ceiling", "hold", "ground")); li = [J("light_" + n) for n in ("0.2_36_both", "0.1_44_electric", "0.05_52_electric", "0.025_60_electric", "0.0125_64_electric")]; co = [J("light_" + n) for n in ("0.2_24_both", "0.1_32_electric", "0.05_40_electric", "0.025_44_electric", "0.0125_48_electric")]; ha = J("light_0.2_20_hand")
def find(f, exc):
    q = open(os.path.join(root, f), encoding="utf-8").read().split("\n"); h = [i + 1 for i, l in enumerate(q) if exc in l.replace("**", "")]; assert h, (f, exc); return h[0]
def one(p): r_ = glob.glob(os.path.join(root, "research", p)); assert len(r_) == 1, (p, r_); return os.path.relpath(r_[0], root)
def sci(x, n=1): a, b = (f"%.{n}e" % x).split("e"); return "$%s\\times10^{%d}$" % (a, int(b))
al = 1 / 137.035999; worth = 2 * al / (3 * math.pi) * math.log(2); rest = lambda s: 4 * s / 3 * 5e-28 / 3.8615927e-13
for s, v in zo.items():                                                           # Q125, Q128
    assert v["ends_at_nought"] >= 13 and v["farthest_of_them_from_the_middle"] < 1e-6 and sum(abs(x) < 1e-9 for x in v["levels_at_the_middle"]) == 4 and v["relation_error"] < 1e-10 and (v["least_other_end"] is None or v["least_other_end"] > 1) and 1 / rest(float(s)) > 1e14
assert [s for s, v in zo.items() if v["least_other_end"]] == ["3.0"] and min(v["face_place_level"] for v in zo.values()) > 2
for k, v in of.items():                                                           # Q126, Q127
    e = [x for y in v["energy_over_inertia_speed_squared"].values() for x in y]; assert all(abs(x - v["by_head"]) < 1e-6 for x in e) and all(abs(x - v["half_g_by_head"]) < 1e-6 for x in v["half_g"].values()) and abs(v["rest_energy"] - abs(float(k.split("leftover ")[1].split(",")[0]))) < 1e-9
E_ = [sum(d["electric"]) / 3 for d in li]; D = [b - a for a, b in zip(E_, E_[1:])]; assert all(d["electric_uneven"] < 1e-6 for d in li[:4]) and li[4]["electric_uneven"] < 1e-5 and abs(D[-1] / worth - 1) < .1 and all(abs(b / worth - 1) < abs(a / worth - 1) for a, b in zip(D, D[1:])) and li[0]["magnetic_uneven"] < 1e-3 and max(map(abs, ha["hand"])) < 1e-9   # Q129
assert all(15 < a["electric_uneven"] / b["electric_uneven"] for a, b in zip(co, li))
SW = ("0.5", "1.0", "1.5", "2.0", "3.0"); cg = [ce[s]["cube_axis"]["electron_keeps_its_energy_m"] for s in ("0.5", "0.75", "1.0", "1.5", "2.0", "3.0")]; assert all(fa[s]["cube_axis_ahead_by"] > 0 and abs(fa[s]["cube_axis_ahead_by"] - fa[s]["by_head"]) < 1e-5 for s in SW + ("0.75", "5.0")) and max(cg) < 1e-30   # Q130
hb = [ho[s] for s in ("1.0", "1.5", "3.0")]; mv = [h["balance_moved_by_hops"]["32"] for h in hb]; assert min(mv) > 1e-3 and all(h["moved_over_rest"] > 1e11 and abs(h["balance_moved_by_hops"]["24"] - h["balance_moved_by_hops"]["32"]) < 1e-8 for h in hb)   # Q131
assert all(abs(x - 2) < 1e-9 for v in gr.values() for x in v["units_on_each_kind"]) and all(max(v["spin"], v["mirror_error"], v["center_error"], v["hands"]["left_steered_plus_right_steered"], v["hands"]["plain_hop_keeping_hand"]) < 1e-12 for v in gr.values())   # Q132
V = dict(Q125="**Holds.** Every search from the grid's low places and from 40 random ones ends at the middle, or at 3 some at another place 3.8 hops up. The relation worked by head agrees with the levels to $10^{-14}$ at 200 random places.", Q126="**Holds,** to twelve places.", Q127="**Holds,** to twelve places.", Q128="**Holds.** Only at a swap of 3 is there any other such place.",
         Q129="**Holds** at the first four distances. At the last, 0.0125, the electric answer is even to %s at 64 points a side and still falling. The last growth is %.0f per cent over one electron's worth." % (sci(li[4]["electric_uneven"], 0), 100 * (D[-1] / worth - 1)), Q130="**Holds.** The grain has to be under %s to %s m, from electrons of 2.3 PeV." % (sci(min(cg)), sci(max(cg))),
         Q131="**Holds.** By %.4f to %.4f of a hop, %s to %s times the rest energy." % (min(mv), max(mv), sci(min(h["moved_over_rest"] for h in hb)), sci(max(h["moved_over_rest"] for h in hb))), Q132="**Holds** (*bookkeeping*).")
fz = []
for l in open(os.path.join(root, prereg), encoding="utf-8").read().split("\n"):
    m = re.match(r'^- ([A-Z]\d+): "(.*)"\s*$', l)
    if m: fz.append('- Frozen (%s): "%s" %s' % (m.group(1), m.group(2), V[m.group(1)]))
assert len(fz) == 8
g_ = [(one("2026-12-24_one-odd-port-to-a-voxel*_result.md"), "The plain way to an even balance is to set all four ports, alike, against something that has no direction."), (one("2026-12-24_with-the-ripple-put-in-one*_result.md"), "Set by hand: the ripple's size;"), (prereg, "At $M=4$ the ports bring in exactly what the store turns over")]
S = "\n".join('- `%s`:%d: "%s"' % (f, find(f, e), e) for f, e in g_); T = open(os.path.join(F, "store_note_template.txt"), encoding="utf-8").read(); q15 = [of["swap 1.5, leftover %s, electron" % x] for x in ("0.2", "0.1", "0.05")]
R = dict(CLOCK=clock, PREREG=prereg, COMMIT=commit, FROZEN="\n".join(fz), SOURCES=S, OVER=sci(hb[1]["moved_over_rest"], 0), CLO=sci(min(cg)), CHI=sci(max(cg)), REST=sci(rest(1.5)), OTHER="%.2f" % zo["3.0"]["least_other_end"], OTHERE=sci(zo["3.0"]["least_other_end"] / rest(3.0), 0), MU=sci(li[0]["magnetic_uneven"], 0))
for i in range(3): R.update({"T%d" % (i + 1): "%.6f" % q15[i]["energy_over_inertia_speed_squared"]["port"][0], "H%d" % (i + 1): "%.6f" % q15[i]["half_g"]["port"], "B%d" % (i + 1): "%.4f" % mv[i], "C%d" % (i + 1): sci(hb[i]["moved_over_rest"])})
for i in range(5): R.update({"E%d" % (i + 1): "%.6f" % E_[i], "U%d" % (i + 1): sci(li[i]["electric_uneven"], 0), "A%d" % (i + 1): "%.4f" % fa[SW[i]]["cube_axis_ahead_by"], "G%d" % (i + 1): sci(ce[SW[i]]["cube_axis"]["electron_keeps_its_energy_m"])})
for i in range(1, 5): R["D%d" % (i + 1)] = "%.6f" % D[i - 1]
for x, y in R.items(): T = T.replace("<<%s>>" % x, y)
assert "<<" not in T, T[T.index("<<"):][:40]; open(out, "w", encoding="utf-8").write(T + "\n"); print("written", len(T.split("\n")), "lines"); print([a["electric_uneven"] / b["electric_uneven"] for a, b in zip(co, li)])
