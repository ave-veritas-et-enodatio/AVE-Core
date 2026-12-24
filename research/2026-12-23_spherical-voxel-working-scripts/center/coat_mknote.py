"""Fills the result note of the step on one superconducting coat with a break in it, from the saved output in this folder.
Usage: coat_mknote.py <folder of outputs> <repository root> <clock> <prereg> <commit> <out>"""
import sys, re, os, json, glob
F, root, clock, prereg, commit, out = sys.argv[1:7]; r = json.load(open(os.path.join(F, "coat.json")))
def find(f, exc):
    q = open(os.path.join(root, f), encoding="utf-8").read().split("\n"); h = [i + 1 for i, l in enumerate(q) if exc in l.replace("**", "")]; assert h, (f, exc); return h[0]
def one(p): r_ = glob.glob(os.path.join(root, "research", p)); assert len(r_) == 1, (p, r_); return os.path.relpath(r_[0], root)
def sci(v, n=1): m, e = (("%." + str(n) + "e") % abs(v)).split("e"); return "$%s\\times10^{%d}$" % (m, int(e))
c = r["closed_loops"]; s = r["in_step_everywhere"]; w = list(r["ring_of_loose_ports_current_for_unit_push"].values())
assert r["net"]["unbroken"] == 0 and r["one_voxel"] == [0, 0] and all(set(v["trapped_counts"]) == {"0"} for v in c.values()) and r["outline_of_four_rings"]["trapped"] == 1 and w[0] > 9 * w[1] > 80 * w[2] and s["strength_that_meets_1e_18_eV"] < 1e-70
V = dict(Q69="**Holds.**", Q70="**Fails.** No loop of six does, and no loop of twelve or fewer does either. One of fourteen does.", Q71="**Holds** (textbook).", Q72="**Holds.** The first half is carried from the step with one angle on each voxel; the strength is %s." % sci(s["strength_that_meets_1e_18_eV"]))
fz = []
for l in open(os.path.join(root, prereg), encoding="utf-8").read().split("\n"):
    m = re.match(r'^- ([A-Z]\d+): "(.*)"\s*$', l)
    if m: fz.append('- Frozen (%s): "%s" %s' % (m.group(1), m.group(2), V[m.group(1)]))
assert len(fz) == 4
A = "research/2026-12-22_contact-pattern-medium-one-angle-on-each-sphere_result.md"; C_ = one("2026-12-24_a-locked-center-with*_result.md"); E = "research/2026-12-22_electrical-review-of-the-contact-pattern-medium_note.md"
g = [(E, "| a sphere with its angle | an island with a phase | | exact |"), (E, "Light is free and Coulomb's law holds. So the vacuum is not in step."), (C_, "Turns shut a port (Q60, Q61). Give a contact a rim, and let the phase turn by a different whole number on its two sides.")]
S = "\n".join('- `%s`:%d: "%s"' % (f, find(f, e), e) for f, e in g)
T = open(os.path.join(F, "coat_note_template.txt"), encoding="utf-8").read()
for x, y in dict(CLOCK=clock, PREREG=prereg, COMMIT=commit, FROZEN="\n".join(fz), VOX=str(r["net"]["voxels"]), RINGS=str(r["net"]["six_rings"]), SHAPES=", ".join("%d of %s" % (v["shapes"], n) for n, v in c.items()) + " voxels", RATE=sci(s["rest_energy_eV_at_full_strength"]), J=sci(s["strength_that_meets_1e_18_eV"]), SOURCES=S).items(): T = T.replace("<<%s>>" % x, y)
assert "<<" not in T, T[T.index("<<"):][:40]; open(out, "w", encoding="utf-8").write(T + "\n"); print("written", len(T.split("\n")), "lines")
