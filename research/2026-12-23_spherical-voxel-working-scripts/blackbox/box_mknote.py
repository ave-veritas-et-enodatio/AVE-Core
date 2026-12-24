"""Fills the result note of the step on the voxel as a black box, from the saved outputs in this folder.
Usage: box_mknote.py <folder of outputs> <repository root> <clock> <prereg> <commit> <out>"""
import sys, re, os, json, glob, math
F, root, clock, prereg, commit, out = sys.argv[1:7]; J = lambda n: json.load(open(os.path.join(F, n + ".json"))); sy, pa, co, ins, ma, ho, lo, af = [J(n) for n in ("symmetry", "pairs", "count", "inside", "magnet", "hold", "load", "after")]
def find(f, exc):
    q = open(os.path.join(root, f), encoding="utf-8").read().split("\n"); h = [i + 1 for i, l in enumerate(q) if exc in l.replace("**", "")]; assert h, (f, exc); return h[0]
def one(p): r_ = glob.glob(os.path.join(root, "research", p)); assert len(r_) == 1, (p, r_); return os.path.relpath(r_[0], root)
def sci(x, n=1): a, b = (f"%.{n}e" % x).split("e"); return "$%s\\times10^{%d}$" % (a, int(b))
assert sy["mirror"]["two-part"] == 3 and sy["handed"]["two-part"] == 4 and sy["sizes one number"] == [1, 3]                                         # Q140
el = [k for k, v in pa.items() if v["electron"]]; assert el == ["common open, half short", "common short, half open"] and len(pa) == 12              # Q141
assert co["solutions in step"] == [4] and co["least elsewhere over distance"] > 1e-3                                                               # Q142
sp = max(abs(x / (4 / 3) - 1) for r in ins["speed"].values() for x in r[-1][1:]); assert ins["levels from the port curves, worst error"] < 1e-9 and sp < 1e-3   # Q143
fall = ins["falls by"]; assert max(fall) < 3                                                                                                       # Q144 fails
small = [r for r in ma["rows"] if r[0] == .002]; assert all(abs(r[6] - 1) < .05 for r in small) and len({r[3] for r in small if r[3] > 0}) == 5 and ma["mark at 5e-28 m"] < 1.3e-13 / 10 and abs(ma["recipe, by its own matrix"] - ma["recipe, by its ports"]) < 1e-9   # Q145
assert ho["port matrices alike in every direction"] == 2 and ho["least misfit, energy flow kept"] > .999 and all(abs(x - 1) < 1e-9 for x in ho["recipe at the middle of its gap, energy flow turned round"])   # Q146 fails by its letter
df = [abs(r[1] - r[2]) for r in lo["rows"]] + [abs(lo[k][0] - lo[k][1]) for k in lo if k.startswith("recipe")]; assert min(df) > .1 and lo["share of 3.2 MHz"] < 1e-20   # Q147
assert min(af["falls by"]) > 3.9
for b, k, up, dn, pr in af["fast"]: assert abs(up - pr) < .01 and abs(dn + pr) < .01 or abs(b) == 1 and abs(up - dn) < 1e-6 and abs(up) < .01
hc, d = 1.973269804e-7, 1e-32; E = 2.3e15; tol = (510998.95 / E) ** 2 / 2 / (E * d / hc) * 3
V = dict(Q140="**Holds** (*bookkeeping*).", Q141="**Holds.** Two of twelve.", Q142="**Holds.** Four solutions in step in all 200, with $b$ between %.0f and %.0f; elsewhere the misfit is never under %.4f times the distance from that place." % (co["b from"], co["b to"], co["least elsewhere over distance"]),
         Q143="**Holds.** Levels to $10^{-14}$; speeds within %s." % sci(sp), Q144="**Fails.** It falls by %.2f to %.2f at each halving, so by half and not by a third or less." % (min(fall), max(fall)), Q145="**Holds,** within %.1f per cent, and the mark at $5\\times10^{-28}$ m is under the measurement by a factor of %.0f." % (100 * max(abs(r[6] - 1) for r in small), 1.3e-13 / ma["mark at 5e-28 m"]),
         Q146="**Fails by its letter:** there are two families and not one, and a lossless box obeys the second at one frequency. For the first the line stands.", Q147="**Holds.** By %s of it, and by %.1f to %.1f units a voxel." % (sci(lo["share of 3.2 MHz"]), min(df), max(df)))
fz = []
for l in open(os.path.join(root, prereg), encoding="utf-8").read().split("\n"):
    m = re.match(r'^- ([A-Z]\d+): "(.*)"\s*$', l)
    if m: fz.append('- Frozen (%s): "%s" %s' % (m.group(1), m.group(2), V[m.group(1)]))
assert len(fz) == 8
g_ = [(one("2026-12-24_four-alike-ports*_result.md"), "It was built to do this"), (one("2026-12-24_an-odd-port-forming*_result.md"), "Still open, and now the main debt: what holds the balance."), ("manuscript/ave-kb/common/translation-tables/translation-circuit.md", "Network theorems (Thévenin / Norton, 2-port)")]
S = "\n".join('- `%s`:%d: "%s"' % (f, find(f, e), e) for f, e in g_); T = open(os.path.join(F, "box_note_template.txt"), encoding="utf-8").read()
R = dict(CLOCK=clock, PREREG=prereg, COMMIT=commit, FROZEN="\n".join(fz), SOURCES=S, FALL="%.2f to %.2f" % (min(fall), max(fall)), CAL=sci(af["calibrated"][-1][-1]), NPAIR="twelve", SPD=sci(sp), MARK=sci(ma["mark at 5e-28 m"]), BTOL=sci(tol, 0), PSEV=sci(lo["positronium, eV"], 0), PSSH=sci(lo["share of 3.2 MHz"], 0), TUNE=sci(2 * ma["mark at 5e-28 m"] / 6, 0), LMIN="%.1f" % min(df), LMAX="%.1f" % max(df))
for x, y in R.items(): T = T.replace("<<%s>>" % x, y)
assert "<<" not in T, T[T.index("<<"):][:40]; open(out, "w", encoding="utf-8").write(T + "\n"); print("written", len(T.split("\n")), "lines")
