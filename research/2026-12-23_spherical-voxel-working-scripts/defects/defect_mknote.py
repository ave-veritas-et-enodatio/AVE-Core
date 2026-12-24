"""Fills the result note of the step on defects in a four-port net, from the saved outputs in this folder.
Usage: defect_mknote.py <folder of outputs> <repository root> <clock> <prereg> <commit> <out>"""
import sys, re, os, json, glob
F, root, clock, prereg, commit, out = sys.argv[1:7]; J = lambda n: json.load(open(os.path.join(F, n + ".json"))); sl, fo, fa, br, co, ne, st, wh = [J(n) for n in ("slips", "force", "far", "breach", "cost", "nets", "strain", "whirl")]
def find(f, exc):
    q = open(os.path.join(root, f), encoding="utf-8").read().split("\n"); h = [i + 1 for i, l in enumerate(q) if exc in l.replace("**", "")]; assert h, (f, exc); return h[0]
def one(p): r_ = glob.glob(os.path.join(root, "research", p)); assert len(r_) == 1, (p, r_); return os.path.relpath(r_[0], root)
def sci(x, n=1): a, b = (f"%.{n}e" % x).split("e"); return "$%s\\times10^{%d}$" % (a, int(b))
assert abs(sl["four-port net"][0] - 1.633) < 1e-3 and sl["four-port net"][1] == 12 and abs(sl["three-port net"][0] - 2.449) < 1e-3 and sl["three-port net"][1] == 8                       # Q148
slow = min(x for v in fo["falls by"].values() for x in v); two = [x for v in fo["breaches fall by"].values() for x in v]; assert slow < 7 and min(fo["falls by"]["110"] + fo["falls by"]["111"]) > 7 and max(abs(x / 2 - 1) for x in two) < .05   # Q149
assert br["ports flowing in, at the two faulty voxels"] == [[1, 3]] and br["trials that closed again"] == 300 and br["three ports, least imbalance"] == 1 and br["ways of 16 in order"] == 6                    # Q150
flt = [v[k] for v in (co["4.1"], co["3.9"]) for k in ("hexagonal less cubic, a voxel", "one twin sheet, a voxel in it")]; assert max(flt) < 0 and min(flt) > -1e-3 and .001 < co["breach, hops"] < .05 and co["breach, electrons at 5e-28 m"] > 1e11   # Q151
full = [ne["cubic stacking"], ne["hexagonal stacking"], ne["simple cubic"], ne["three-port net"], ne["two opposite screw slips"]] + ne["random stackings"]; assert len(full) == 15 and all(x[0] == 4 for x in full) and ne["one voxel missing"][0] == 2   # Q152
s1, s15, s3 = [st["swap " + s]["over alpha"] for s in ("1.0", "1.5", "3.0")]; assert s1 > 10 and s15 > 10 and 1 < s3 < 10                                                                    # Q153
assert wh["independent loops"] == 129 and wh["of them sums of six-rings"] == 126 and wh["breaches made by any"] == 0                                                                        # Q154
V = dict(Q148="**Holds.**", Q149="**Fails in its first half,** along one direction: by %.1f there at the least. The second half holds: %.2f to %.2f." % (slow, min(two), max(two)), Q150="**Holds.** Three hundred ports turned, %d steps walked." % br["steps"],
         Q151="**Holds.** The fault costs less than nothing: %s to %s hop. The breach's field is %.4f hop, or %s electrons." % (sci(min(flt)), sci(max(flt)), co["breach, hops"], sci(co["breach, electrons at 5e-28 m"])), Q152="**Holds.** Four on all fifteen, two with a voxel missing.",
         Q153="**Fails as a general line:** %.0f and %.0f times at swaps of 1 and 1.5, but %.0f at 3." % (s1, s15, s3), Q154="**Holds.** Of 129 independent loops, 126 are sums of six-rings, and the other three go right round the block.")
fz = []
for l in open(os.path.join(root, prereg), encoding="utf-8").read().split("\n"):
    m = re.match(r'^- ([A-Z]\d+): "(.*)"\s*$', l)
    if m: fz.append('- Frozen (%s): "%s" %s' % (m.group(1), m.group(2), V[m.group(1)]))
assert len(fz) == 7
g_ = [("manuscript/ave-kb/common/axiom-register.md", r"the Burgers vector is $\ell_{node}$"), (one("2026-12-22_contact-pattern-medium-whole-turns-and-h_result.md"), "The count on the spheres is ADMITTED."), (one("2026-12-24_the-voxel-as-a-black-box*_result.md"), "Then there is exactly one electron, alike in every direction, whatever is inside."), (one("2026-12-24_four-alike-ports*_result.md"), "It was built to do this"), (one("2026-12-24_an-odd-port-forming*_result.md"), "It does not hold a charge either.")]
S = "\n".join('- `%s`:%d: "%s"' % (f, find(f, e), e) for f, e in g_); T = open(os.path.join(F, "defect_note_template.txt"), encoding="utf-8").read(); e3 = fa["energy times distance cubed, far away"]
R = dict(CLOCK=clock, PREREG=prereg, COMMIT=commit, FROZEN="\n".join(fz), SOURCES=S, BREACH=sci(co["breach, electrons at 5e-28 m"], 0), SLOW="%.1f" % slow, FAR="%.3f, %.3f and %.3f" % (e3["100"], e3["110"], e3["111"]), S1="%.0f" % s1, S15="%.0f" % s15, S3="%.0f" % s3, FAULT=sci(co["4.1"]["hexagonal less cubic, a voxel"]), BHOP="%.3f" % co["breach, hops"], WHIRL="%.2f" % co["least whirl, hbar c over d"], STEPS="{:,}".format(br["steps"]), APART="%.0f" % br["farthest apart"])
for x, y in R.items(): T = T.replace("<<%s>>" % x, y)
assert "<<" not in T, T[T.index("<<"):][:40]; open(out, "w", encoding="utf-8").write(T + "\n"); print("written", len(T.split("\n")), "lines")
