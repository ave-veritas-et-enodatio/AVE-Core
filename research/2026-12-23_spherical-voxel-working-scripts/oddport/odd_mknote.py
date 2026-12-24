"""Fills the result note of the step on one odd port to a voxel, from the saved outputs in this folder.
Usage: odd_mknote.py <folder of outputs> <repository root> <clock> <prereg> <commit> <out>"""
import sys, re, os, json, glob, math
F, root, clock, prereg, commit, out = sys.argv[1:7]; J = lambda n: json.load(open(os.path.join(F, n + ".json"))); ow, pt, pm = J("oneway"), J("patterns"), J("patterns_more"); sh = {s: J("shared_" + s)["table"] for s in ("0.1", "0.3", "1.0")}
fine = [J("light_" + n) for n in ("0.4_24", "0.2_32", "0.1_40", "0.05_48")]; rough = [J("light_" + n) for n in ("0.4_16", "0.2_24", "0.1_32", "0.05_40")]; KEY = "two_polarizations_across_the_axis_speeds_apart"
def find(f, exc):
    q = open(os.path.join(root, f), encoding="utf-8").read().split("\n"); h = [i + 1 for i, l in enumerate(q) if exc in l.replace("**", "")]; assert h, (f, exc); return h[0]
def one(p): r_ = glob.glob(os.path.join(root, "research", p)); assert len(r_) == 1, (p, r_); return os.path.relpath(r_[0], root)
def sci(x, n=1): a, b = (f"%.{n}e" % x).split("e"); return "$%s\\times10^{%d}$" % (a, int(b))
ST = [("steered 0.7500, odd port %s" % p, R) for p, R in (("3.2", .2), ("3.1", .1), ("3.05", .05))]; el = [ow["off_balance"][k]["electron"] for k, _ in ST]
for k, R in ST:                                                                   # Q116 to Q119: the frozen marks, checked again here
    for w in ("electron", "positron"):
        d = ow["off_balance"][k][w]; assert abs(d["rest_energy"] - R) < 1e-12 and all(abs(d[q] - 1) < 2 * R for q in ("tie_along", "tie_across", "half_g_field_along", "half_g_field_across")) and all(abs(d[q] - el[[a for a, _ in ST].index(k)][q]) < 1e-9 for q in ("tie_along", "tie_across", "half_g_field_along", "half_g_field_across"))
for q in ("tie_along", "tie_across", "half_g_field_along", "half_g_field_across"): v = [abs(d[q] - 1) for d in el]; assert v[0] > v[1] > v[2]
for c in ow["count"].values(): assert max(map(abs, c["levels_at_the_place"])) < 1e-13 and c["farthest_of_them_from_the_place"] < 1e-6 and all(x > 1 for x in c["other_resting_places"])
assert abs(ow["steered_hop_for_one_speed"] - .75) < 1e-12; apart = [d[KEY] for d in fine]; assert all(abs(a[KEY] - b[KEY]) < .01 * b[KEY] for a, b in zip(rough, fine)) and min(apart) > 1e-6 and max(max(map(abs, d["free_light_check"])) for d in fine[1:]) < 4.5e-7
assert all(abs(d["magnetic_across"] - d["magnetic_across_second_way"]) < 1e-5 * d["magnetic_across"] for d in fine[1:])
sm = [d for d in pt["cubic_turns_only"] if d["voxels_in_its_repeat"] == 8][0]; assert sm["turns_kept"] == 24 and not sm["center"] and pm["smallest_pattern_ways_kept_that_are_mirrors"] == 0 and sm["times_found"] == 8 and pt["with_a_center"] == [] and pm["doubled_repeat"]["cubic_with_a_center"] == 0 and pm["doubled_repeat"]["patterns"] == 272 and pm["cube_of_three"]["patterns"] == 0
last = {}
for s, t in sh.items():
    for x in t: assert max(abs(abs(v) - (x["odd"] - 1)) for v in x["middle"]["next"]) < 1e-5 and max(abs(abs(v) - math.sqrt(x["odd"] ** 2 + 3)) for v in x["corner"]["next"][:2]) < 1e-5
    last[s] = max(x["odd"] for x in t if x["least_gap"] < 1e-6)
assert last == {"0.1": 1.625, "0.3": 2.625, "1.0": 5.5}; hand = sorted(abs(v) for v in [x for x in sh["0.3"] if x["odd"] == 3.0][0]["middle"]["slopes_next"])
growth = [b - a for k in ("share_added_to_light_electric", "share_added_to_light_magnetic") for a, b in zip(fine[2][k], fine[3][k])]; al = 1 / 137.035999; scr = 2 * al / (3 * math.pi) * math.log(2); assert all(abs(g / .0011 - 1) < .2 for g in growth)
lam = 3.8615927e-13; gr = 5e-28; half = al / (2 * math.pi); g_half = half * lam / 4; assert 1 / (2 * math.pi * al) / 4 > 1
V = dict(Q116="**Holds.** All 80 searches at 0.1 and at 0.3, and 52 of 80 at 1, end at the one place; the other 28 rest where the gap is 2 or 4.", Q117="**Holds.** The rest energy is the distance itself, to twelve places.", Q118="**Holds.** At three quarters exactly, of either sign. Measured, the electron's speed is even to about $10^{-20}$, so the match would have to be that good.",
         Q119="**Holds.**", Q120="**Holds.** %s apart at a distance of 0.05 from the balance, and levelling off near $1.6\\times10^{-3}$." % sci(apart[3]), Q121="**Holds.** All 24 turns, no mirror, 4 places for each of the two forms.",
         Q122="**Holds,** and for an exact reason: see section 4.", Q123="**Fails.** None was found among 32,768 candidates, nor in a second way.", Q124="**Not met.** There is no such pattern to test it on.")
fz = []
for l in open(os.path.join(root, prereg), encoding="utf-8").read().split("\n"):
    m = re.match(r'^- ([A-Z]\d+): "(.*)"\s*$', l)
    if m: fz.append('- Frozen (%s): "%s" %s' % (m.group(1), m.group(2), V[m.group(1)]))
assert len(fz) == 9
g_ = [(one("2026-12-24_with-the-ripple-put-in-one*_result.md"), "The medium holds four electrons, alike in every way, where nature has one."), (one("2026-12-24_with-the-ripple-put-in-one*_result.md"), "Turn one port of each voxel up past three times the others and the material changes kind."), (prereg, "what is special at 3 is that the ports alone sum to nought.")]
S = "\n".join('- `%s`:%d: "%s"' % (f, find(f, e), e) for f, e in g_); T = open(os.path.join(F, "odd_note_template.txt"), encoding="utf-8").read()
R = dict(CLOCK=clock, PREREG=prereg, COMMIT=commit, FROZEN="\n".join(fz), SOURCES=S, APART=sci(apart[3]), MIS=sci(4 * gr / lam), INV="%.0f" % (1 / (2 * math.pi * al)), HALF="%.5f" % half, GRAIN=sci(g_half), OVER=sci(g_half / gr, 0), ACR="%.4f" % (ow["speed_across"][2][0]), SCR="%.5f" % scr, HAND="%.2f to %.2f" % (hand[0], hand[-1]))
for i in range(3): R.update({"A%d" % (i + 1): "%.4f" % el[i]["tie_along"], "C%d" % (i + 1): "%.4f" % el[i]["tie_across"], "G%d" % (i + 1): "%.4f" % el[i]["half_g_field_along"], "H%d" % (i + 1): "%.4f" % el[i]["half_g_field_across"]})
for i, d in enumerate(fine): e, m = d["share_added_to_light_electric"], d["share_added_to_light_magnetic"]; R.update({"E%d" % (i + 1): "%.4f" % e[0], "F%d" % (i + 1): "%.4f" % e[1], "M%d" % (i + 1): "%.4f" % m[0], "N%d" % (i + 1): "%.4f" % m[1], "S%d" % (i + 1): "%.5f" % d[KEY]})
for x, y in R.items(): T = T.replace("<<%s>>" % x, y)
assert "<<" not in T, T[T.index("<<"):][:40]; open(out, "w", encoding="utf-8").write(T + "\n"); print("written", len(T.split("\n")), "lines")
