"""Fills the result note of the step on the weight of a one-voxel lock, from the saved outputs in this folder.
Usage: weight_mknote.py <folder of outputs> <repository root> <clock> <prereg> <commit> <out>"""
import sys, re, os, json, glob
F, root, clock, prereg, commit, out = sys.argv[1:7]; J = lambda n: json.load(open(os.path.join(F, "weight_%s.json" % n))); s, b, c = J("sums"), J("block"), J("cone"); L = {n: J("line_%d" % n) for n in (1, 2, 3)}
def find(f, exc):
    q = open(os.path.join(root, f), encoding="utf-8").read().split("\n"); h = [i + 1 for i, l in enumerate(q) if exc in l.replace("**", "")]; assert h, (f, exc); return h[0]
def one(p): r_ = glob.glob(os.path.join(root, "research", p)); assert len(r_) == 1, (p, r_); return os.path.relpath(r_[0], root)
cases = [v for k, v in b.items() if k.startswith(("plain", "with"))]; assert len(cases) == 8 and min(v["least"] for v in cases) > -3e-12 and min(b["added_random_backgrounds_least"]) > -1e-11
assert s["pay"]["share"] < .01 and min(s["lock"]) > 8e14 and min(s["lump"]["inertia_in_electrons_at_one_hop"]) > 6e14 and 1.1 < min(s["grain"]["in_electron_lengths"]) and max(s["grain"]["in_electron_lengths"]) < 1.3 and s["turns"]["ratio"] == 6.5 and s["turns"]["sets_with_2_and_3_shut_on_three_places"] == 0
el = [x["electron"] for v in c.values() for x in v["inertia_over_rest_energy"]]; po = {k: [x["positron"] for x in v["inertia_over_rest_energy"]] for k, v in c.items()}; assert max(abs(x - 1) for x in el) < .05 and min(po["0.1"]) > 1.05 and max(po["0.05"]) < 1.05
assert all(v["two_parts"]["per_line"] == 2 * n and .08 < v["third_part_level"]["the_4n_least"][0] and v["third_part_level"]["the_4n_least"][1] < .12 for n, v in L.items())
V = dict(Q73="**Holds** (*bookkeeping*).", Q74="**Holds.** 0.79 per cent, nearly all of it the lone charge's field.", Q75="**Holds** (arithmetic, and an argument).", Q76="**Holds.** $6.7\\times10^{14}$.", Q77="**Holds**, as an argument.", Q78="**Holds.** 1.13 to 1.22; $7.2$ to $7.9\\times10^{4}$; $8.7$ to $9.4\\times10^{14}$.",
         Q79="**Holds for the electron; fails for the positron at the largest rate**, by 5.8 per cent where 5 was allowed.", Q80="**Holds.** 26 against 4.", Q81="**Holds.** The farthest from a tenth is 0.113, for three turns.")
fz = []
for l in open(os.path.join(root, prereg), encoding="utf-8").read().split("\n"):
    m = re.match(r'^- ([A-Z]\d+): "(.*)"\s*$', l)
    if m: fz.append('- Frozen (%s): "%s" %s' % (m.group(1), m.group(2), V[m.group(1)]))
assert len(fz) == 9
cone = "\n".join("| %s | %.4f | %.4f |" % (k, v["inertia_over_rest_energy"][0]["electron"], v["inertia_over_rest_energy"][0]["positron"]) for k, v in c.items())
lines = "\n".join("| %d | %d | %.4f | %.4f to %.4f |" % (n, v["two_parts"]["per_line"], max(abs(x) for x in v["two_parts"]["levels_over_edge"] if abs(x) < .1), *v["third_part_level"]["the_4n_least"]) for n, v in L.items())
C_ = one("2026-12-24_a-locked-center-with*_result.md"); D_ = one("2026-12-24_circulating-current*_result.md"); N = "research/2026-12-21_voxel-pitch-node-locked-matter-kill-tests_note.md"; Z = one("2026-12-24_nothing-in-the-medium-sets*_result.md")
g = [(C_, "| three | 1.30 | $8.7\\times10^{14}$ | yes, always |"), (D_, "a single unit costs 0.224"), (N, "| LEP electrons exist | de Broglie wavelength at least two pitches |"), (Z, "light near 1 PeV makes ordinary showers in our air (added after)")]
g = [(f, e) for f, e in g if any(e in l.replace("**", "") for l in open(os.path.join(root, f), encoding="utf-8").read().split("\n"))] ; assert len(g) >= 3
S = "\n".join('- `%s`:%d: "%s"' % (f, find(f, e), e) for f, e in g)
T = open(os.path.join(F, "weight_note_template.txt"), encoding="utf-8").read()
for x, y in dict(CLOCK=clock, PREREG=prereg, COMMIT=commit, FROZEN="\n".join(fz), CONE=cone, LINES=lines, SOURCES=S).items(): T = T.replace("<<%s>>" % x, y)
assert "<<" not in T, T[T.index("<<"):][:40]; open(out, "w", encoding="utf-8").write(T + "\n"); print("written", len(T.split("\n")), "lines")
