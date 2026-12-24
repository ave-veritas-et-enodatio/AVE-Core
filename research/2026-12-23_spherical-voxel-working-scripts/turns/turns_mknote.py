"""Fills the result note of the step on circulating current as the (2,3) lock, from the saved outputs in this folder.
Usage: turns_mknote.py <folder of outputs> <repository root> <clock> <prereg> <commit> <svg path in the repository> <out>"""
import sys, re, os, json, glob
F, root, clock, prereg, commit, svg, out = sys.argv[1:8]; t = json.load(open(os.path.join(F, "turns.json"))); a = json.load(open(os.path.join(F, "turns_after.json")))
def find(f, exc):
    q = open(os.path.join(root, f), encoding="utf-8").read().split("\n"); h = [i + 1 for i, l in enumerate(q) if exc in l.replace("**", "")]; assert h, (f, exc); return h[0]
def one(p): r = glob.glob(os.path.join(root, "research", p)); assert len(r) == 1, (p, r); return os.path.relpath(r[0], root)
def sci(v, n=1): m, e = (("%." + str(n) + "e") % abs(v)).split("e"); return "$%s\\times10^{%d}$" % (m, int(e))
d, s, l, h, r, q, k, c = (t[x] for x in ("ports_diamond", "ports_srs", "links", "holes", "ring", "half", "dock", "circuit"))
assert d["loops_on_one_voxel"] == {"3": 6, "4": 6} and set(d["loops_over_several"]) == {"6"} and d["voxels_on_a_port"] == [2] and set(s["loops_over_several"]) == {"10"} and s["loops_on_one_voxel"] == {"3": 2}
assert l["sum_of_face_turns_max"] < 1e-12 and l["alike"]["most"] < 1e-12 and abs(l["opposite"]["most"] - l["opposite"]["least"]) < 1e-9 and l["family_spread"] < 1e-12 and abs(l["opposite"]["least_stiffness"][1]) < 1e-9
assert h["ratio"] == 7 and min(h["weight_of_1_m1_0_0_in_electrons"].values()) > 1e14 and r["number"] == 10 and r["below_for_every_ratio"] and abs(r["least_coupling_for_23"] - r["by_formula"]) < 1e-5
assert abs(q["levels"][0] + 3 ** .5) < 1e-12 and abs(q["levels"][1] + 3 ** .5) < 1e-12 and q["levels"][2] > -1e-9 and all(v["residue_after"] < 1e-9 and v["least_overlap_step"] > .9999 for v in q["picked"].values()) and q["split_by_even_ripple_0p1"] < 1e-12
assert all(v["least_of_nought"][0] > 0 and v["least_of_one"][0] > v["single"] for v in k["dock"].values()) and k["least_eigenvalue"] > 0 and abs(c["y_to_mesh_4"] - .25) < 1e-12
p = a["pitch"]; tw = p["120 degrees, 1 trips"]["turns_round_the_tube"]; qt = p["90 degrees, 2 trips"]["turns_round_the_tube"]; assert tw == [2.0, 2.0] and qt == [3.0, 3.0] and p["90 degrees, 1 trips"]["back_out_of_place_deg"] > 179.9
z = k["dock"]["0.0"]; w = h["weight_of_1_m1_0_0_in_electrons"]
V = dict(
 Q54="**Holds** (bookkeeping). Four-port net: %d voxels, %d ports, each port on two voxels; the first loops over several voxels have six. Our net: triangles, then ten." % (d["voxels"], d["ports"]),
 Q55="**Holds** (bookkeeping). 20,000 settings of the ports add to nought to %s; 400 searches for a least value all end at all alike, or, with opposite links, at one level." % sci(l["sum_of_face_turns_max"]),
 Q56="**Holds**, the weight only for a lossless skin.",
 Q57="**Holds** (bookkeeping), for two stores that share nothing. See section 5 for shared ones.",
 Q58="**Holds.** Levels to 1e-12; the current left after the offset is one sixth of a hop at every contact, one way or the other.",
 Q59="**Holds; its second half was open.** With a voxel's own cost at nought a single unit costs %.3f and the least other set that adds to one %.3f, in $e^2/C$; the least that adds to nought %.3f." % (z["single"], z["least_of_one"][0], z["least_of_nought"][0]))
fz = []
for x in open(os.path.join(root, prereg), encoding="utf-8").read().split("\n"):
    m = re.match(r'^- ([A-Z]\d+): "(.*)"\s*$', x)
    if m: fz.append('- Frozen (%s): "%s" %s' % (m.group(1), m.group(2), V[m.group(1)]))
assert len(fz) == 6
B = one("2026-12-24_a-twist-at-every-contact-makes*_result.md"); P = one("2026-12-24_with-four-fixed-ports*_result.md"); L = one("2026-12-24_one-port-locked-to-one-neighbor-holds*_result.md"); E = "research/2026-12-22_electrical-review-of-the-contact-pattern-medium_note.md"
g = [(E, "| contact cost $J(1-\\cos b)$ | Josephson element across the contact, in parallel with its capacitor"), (B, "| diamond | 6 | 120° | reversed | 44.5° to 191.3° |"), (P, "- A two and a three do come out. A whole turn made of equal steps is two half turns or three third turns"), (L, "| What conserves it? | nothing: it can be opened by degrees and no level crosses | nothing found |")]
S = "\n".join('- `%s`:%d: "%s"' % (f, find(f, e), e) for f, e in g)
T = open(os.path.join(F, "turns_note_template.txt"), encoding="utf-8").read()
for x, y in dict(CLOCK=clock, PREREG=prereg, COMMIT=commit, SVG=svg, FROZEN="\n".join(fz), CAP=sci(c["contact_capacitor_F"], 2), IND=sci(c["ring_inductor_H"], 2), MESH=sci(c["mesh_link_F"], 2), NECK=sci(c["neck_inductor_H"]["0.25"]), HOLE="%s to %s" % (sci(w["0.5"]), sci(w["0.1"])),
                 MOM=sci(q["moment_in_bohr_magnetons"]), K="%.4f" % r["by_formula"], P120="%d" % tw[0], P90="%d" % qt[0], SOURCES=S).items(): T = T.replace("<<%s>>" % x, y)
assert "<<" not in T, T[T.index("<<"):][:40]; open(out, "w", encoding="utf-8").write(T + "\n"); print("written", len(T.split("\n")), "lines")
