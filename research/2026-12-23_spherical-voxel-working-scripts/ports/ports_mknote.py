"""Fills the result note of the step on four ports against three and the inside, from the saved outputs in this folder.
Usage: ports_mknote.py <folder of outputs> <repository root> <clock> <prereg> <commit> <out>"""
import sys, re, os, json, glob
F, root, clock, prereg, commit, out = sys.argv[1:7]; J = lambda n: json.load(open(os.path.join(F, n)))
def find(f, exc):
    q = open(os.path.join(root, f), encoding="utf-8").read().split("\n"); h = [i + 1 for i, l in enumerate(q) if exc in l]; assert h, (f, exc); return h[0]
def one(p): r = glob.glob(os.path.join(root, "research", p)); assert len(r) == 1, (p, r); return os.path.relpath(r[0], root)
def sci(v, n=1): m, e = (("%." + str(n) + "e") % abs(v)).split("e"); return "$%s\\times10^{%d}$" % (m, int(e))
t = J("ports_tests.json"); P = J("ports_pierced.json"); S = [J("shut_s%d.json" % i) for i in (0, 1)]; D = J("dial_dial.json"); C = J("dial_curve.json"); W = J("dial_where.json")["where"]; X = J("ports_extra.json"); Y = J("ports_same.json")
M = [J(os.path.basename(p)) for p in sorted(glob.glob(os.path.join(F, "meet_*.json")))]
q14 = t["Q14"]; assert q14["levels_past_1e_8"] == 1 and q14["holds_without_dividing"] and t["Q15"]["holds"] and t["Q16"]["holds"] and t["Q17"]["holds"]
assert P["block of 256"] == dict(first_choice=True, swaps_of_one_row_of_spheres_given=16, swaps=16, none_pierced=False, all_pierced=False)
own = [m for m in M if m["name"].startswith("own")]; pier = [m for m in M if m["name"].startswith("pierced")]; assert len(own) == 10 and not any(m["found"] or m["undecided"] for m in own)
fp = {(m["name"], n) for m in pier for n in m["found"]}; assert fp == {("pierced choice 0000", 16)}, fp
cov = {}
for m in pier: cov.setdefault(m["name"], set()).update(int(k) for k in m["per_filling"])
assert cov["pierced choice 0001"] == cov["pierced choice 0011"] == set(range(1, 48)) and set(range(1, 21)) <= cov["pierced choice 0000"] and len(X["classes"]) == 3, cov
found = [e for s in S for e in s["examples"]]; assert sum(s["ours_found"] for s in S) == len(found) == 16 and sum(e["half_block"] == 4 for e in found) == 2 and sum(e["half_block"] == 8 for e in found) == 14
assert S[0]["ours_shells"] == [3, 6, 12, 24, 35, 48, 69, 86] and S[0]["ours_ten_rings_at_a_sphere"] == 15 and W["how_many_give_diamond"] == 2
rw = [r for r in D["Q20"]["rows"] if r["choice"] == 0]; assert not D["Q20"]["holds"] and max(r["least_gap"] for r in D["Q20"]["rows"] + C["curve"]) < 1e-12
rows = [(r["x"], r["least_gap"], r["top_of_filled_less_bottom_of_empty"]) for r in rw] + [(r["x"], r["least_gap"], -r["whole_gap"]) for r in C["curve"] if r["x"] in (0.15, 0.5, 1.0)]
dial = ["| %g | %s | %s | %s |" % (x, "none", "0" if abs(o) < 1e-9 else "%.4f" % o, "" if x == 0 else "%.3f" % (o / x)) for x, g, o in rows]
assert max(X["signs against twist, largest difference of levels"].values()) < 1e-12; h = X["hand of what is left"]; assert [(a["right"], a["left"]) for a in h] == [(48, 24), (24, 48)]
assert [(r["matches"], r["first"]["turned_or_mirrored"]) for r in Y["match"]] == [(48, -1), (48, 1)]
a, b = [r for r in Y["meetings"] if r["x"] == 0.02]; assert a["turning"] * b["turning"] < -1 and a["alone"] and b["alone"]; ha, hb = 2 + a["level"], 2 + b["level"]
link = 2.59e-15; slope = rows[1][2] / rows[1][0]; opn = link / slope
r17 = t["Q17"]["rings"][0]
V = dict(
 Q14="**Missed as written, at one level of %s, by rounding:** %s against the $10^{-8}$ allowed. The statement holds. Compared without dividing by a small number, every level agrees to %s (*added after*, section 7)." % (format(q14["levels_checked"], ","), sci(q14["largest_miss"]["one part"]), sci(max(q14["largest_miss_without_dividing"].values()))),
 Q15="**Holds** (algebra). The product of the three turns differs from one by at most %s in %d random draws. On diamond hop signs do it, and so does a twist of 120 degrees." % (sci(t["Q15"]["product_of_the_three_ring_turns_less_one"]), t["Q15"]["draws"]),
 Q16="**Holds; its second half was open.** The three rings of all 32 cells add up to their two parting spheres, which are a sphere and its own copy one repeat away. A choice exists, with hop signs that repeat with 32 spheres.",
 Q17="**Holds** (bookkeeping). At %.4f degrees and every 36 on from there, the same for all six kinds of ring." % r17["closes_at"][0],
 Q18="**Holds as written, by a gap in my own condition; the finding is no** (section 5). One pierced choice passes at one filling, with flat levels counted as a hand. No other pierced choice and none of the ten twists passes.",
 Q19="**Holds; it was open.** Two choices on the cube of eight spheres, mirror images of each other.",
 Q20="**Fails; it was open.** No gap opens at any $x$ from 0.01 to 1. The filled levels reach above the empty ones by %.2f $x$ hops." % slope)
fz = []
for l in open(prereg, encoding="utf-8").read().split("\n"):
    m = re.match(r'^- ([A-Z]\d+): "(.*)"\s*$', l)
    if m: fz.append('- Frozen (%s): "%s" %s' % (m.group(1), m.group(2), V[m.group(1)]))
assert len(fz) == 7
v = "manuscript/vol_9_vacuum_datasheet/chapters/"; k = "manuscript/ave-kb/common/"
src = {"Volume 9 and the corpus:": [(v + "03_pin_port_configuration.tex", "The K4 node's four nearest-neighbour bond amplitudes decompose under the tetrahedral group"), (v + "03_pin_port_configuration.tex", "Each cell connects to its four K4 nearest neighbours through four"),
        (v + "01_general_description.tex", "3-fold ($z=3$) chiral srs (Sunada-K4 / Laves) nea"), ("manuscript/common_equations/eq_axiom_1.tex", "3-fold ($z=3$) chiral srs (Sunada-K4 / Laves) nearest-neighbor connectivity"),
        (v + "03a_device_circuit_models.tex", "self-traps at $V_{yield}$"), (v + "03a_device_circuit_models.tex", "sits sub-saturated at $A=\\sqrt{\\alpha}\\approx0.085$ inside that cage"), (v + "03a_device_circuit_models.tex", "``The fourth channel is unwalled'' holds on the"),
        (k + "port-register.md", "**Cosserat micro-rotation / wryness** (couple-stress; the $(2,3)$ winding)"), (v + "03_pin_port_configuration.tex", "There is no $\\omega \\to V$ source channel in the substrate")],
       "Carried from the branch:": [(one("2026-12-24_a-twist-at-every-contact*_result.md"), "| ours (srs) | 10 | 109.47° | as it was | not worked | not worked |"), (one("2026-12-24_would-light-notice*_result.md"), "| phase a clean link puts on a hop, electron, at $d=5\\times10^{-28}$ m | $2.59\\times10^{-15}$ |"),
        (one("2026-12-23_both-hands-at-one-level-a-search*_prereg.md"), "point where $2m\\ge4$ levels meet the turning number is smaller in size than $m$."), (one("2026-12-21_spherical-voxel-derivation-program_note.md"), "Is the chirality just the direction the first voxel chose as energy started moving through it to the surface?")]}
sl = []
for a, g in src.items(): sl += [a, ""] + ['- `%s`:%d: "%s"' % (f, find(f, e), e.replace("**", "")) for f, e in g] + [""]
T = open(os.path.join(F, "ports_note_template.txt"), encoding="utf-8").read()
for a, b in dict(CLOCK=clock, PREREG=prereg, COMMIT=commit, FROZEN="\n".join(fz), DIAL="\n".join(dial), HA="%.4f" % ha, HB="%.4f" % hb, LINK=sci(link, 2), OPEN=sci(opn, 0), STEP="%.3f" % W["step_length"], GAPD="%.2f" % (W["step_length"] - 1), Q14B=sci(max(q14["largest_miss_without_dividing"].values()), 0),
                 NCH=format(sum(s["choices_with_no_ring_under_ten"] for s in S), ","), NBL=str(sum(s["blocks"] for s in S)), NOUR="16", SOURCES="\n".join(sl).rstrip()).items(): T = T.replace("<<%s>>" % a, b)
assert "<<" not in T, T[T.index("<<"):][:40]; open(out, "w", encoding="utf-8").write(T + "\n"); print("written", len(T.split("\n")), "lines; hands apart by", slope, "x; open to", opn)
