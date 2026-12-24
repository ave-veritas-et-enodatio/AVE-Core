"""Fills the result note of the step on spin one-half and exclusion as black boxes, from the saved outputs in this folder.
Usage: spin_mknote.py <folder of outputs> <repository root> <clock> <prereg> <commit> <out>"""
import sys, re, os, json, glob
F, root, clock, prereg, commit, out = sys.argv[1:7]; J = lambda n: json.load(open(os.path.join(F, n + ".json"))); tu, pa, li, sw, se, sp, ze = [J(n) for n in ("turn", "parts", "light", "swap", "sea", "speeds", "zero")]
def find(f, exc):
    q = open(os.path.join(root, f), encoding="utf-8").read().split("\n"); h = [i + 1 for i, l in enumerate(q) if exc in l.replace("**", "")]; assert h, (f, exc); return h[0]
def one(p): r_ = glob.glob(os.path.join(root, "research", p)); assert len(r_) == 1, (p, r_); return os.path.relpath(r_[0], root)
assert [tu[k] for k in ("none", "one unit", "half a unit", "half a unit, other way")] == [1, 1, -1, -1]                                     # Q155
ones = {k: pa[k + ", one way round"]["speeds by direction"]["0-1"] for k in ("half a unit", "one and a half")}; assert all(pa[k + ", one way round"]["sizes"] == [2, 2] for k in ones)
uneven = [max(r[0] for r in v) / min(r[0] for r in v) - 1 for v in ones.values()]; third = [x for r in pa["both ways round"]["speeds by direction"] for x in r]; assert min(uneven) > .05 and max(abs(3 * x - 1) for x in third) < 1e-6   # Q156
tw = li["three with other three"]; assert all(abs(r[0] - .5) < 1e-6 and abs(r[1] - .5) < 1e-6 and r[2] < 1e-6 for r in tw) and li["lengthwise share of the moving waves"] < 1e-9   # Q157
mov = [[abs(x) for x in r if abs(x) > .1] for r in sp["light"]]; el = [[abs(x) for x in r] for r in sp["electron"]]; assert all(len(r) == 4 and max(abs(x - .5) for x in r) < 1e-3 for r in mov) and all(len(r) == 4 and max(abs(x - 1 / 3) for x in r) < 1e-3 for r in el)   # Q158
assert len(sw) == 4 and all(v["swap gives"] == v["two orders differ by"] == [int(k.split()[-1])] for k, v in sw.items()) and {(v["swap gives"][0], v["full turn gives"]) for v in sw.values()} == {(1, 1), (1, -1), (-1, 1), (-1, -1)}   # Q159
assert se["falls by, a unit"] > 3                                                                                                            # Q160
V = dict(Q155="**Holds.** Bookkeeping, as said.", Q156="**Holds.** The faster wave's speed differs by %.0f and %.0f per cent between directions, and along a contact the slower one stands still. With both ways round it is 1/3 every way." % tuple(100 * x for x in uneven), Q157="**Holds.** One half every way, crosswise to rounding.", Q158="**Holds.** One half and one third.", Q159="**Holds.** All four combinations, on 50 random settings of the star each.", Q160="**Holds.** By %.2f hops a unit." % se["falls by, a unit"])
fz = []
for l in open(os.path.join(root, prereg), encoding="utf-8").read().split("\n"):
    m = re.match(r'^- ([A-Z]\d+): "(.*)"\s*$', l)
    if m: fz.append('- Frozen (%s): "%s" %s' % (m.group(1), m.group(2), V[m.group(1)]))
assert len(fz) == 6
g_ = [(one("2026-12-22_contact-pattern-medium-the-sign-that-gives-exclusion_result.md"), "are made in, exactly when their contacts share a sphere."), (one("2026-12-22_contact-pattern-medium-spin-one-half-two-places_result.md"), "A pair with no net pole has no half unit."), (one("2026-12-24_the-voxel-as-a-black-box*_result.md"), "Then there is exactly one electron, alike in every direction, whatever is inside."), (one("2026-12-24_defects-in-a-four-port-net*_result.md"), "A whirl carries no charge, and nothing in the net protects it.")]
S = "\n".join('- `%s`:%d: "%s"' % (f, find(f, e), e) for f, e in g_); h = [x for r in ones["half a unit"] for x in r]; z = [x for v in ze.values() for r in v for x in r]; assert min(h) < 1e-6 and min(z) < 1e-6
R = dict(CLOCK=clock, PREREG=prereg, COMMIT=commit, FROZEN="\n".join(fz), SOURCES=S, FALLS="%.1f" % se["falls by, a unit"], ONE="uneven: from 0 to %.2f" % max(h), ZLO="0", ZHI="%.2f of a line's" % max(z)); T = open(os.path.join(F, "spin_note_template.txt"), encoding="utf-8").read()
for x, y in R.items(): T = T.replace("<<%s>>" % x, y)
assert "<<" not in T, T[T.index("<<"):][:40]; open(out, "w", encoding="utf-8").write(T.rstrip("\n") + "\n"); print("written", len(T.split("\n")), "lines")
