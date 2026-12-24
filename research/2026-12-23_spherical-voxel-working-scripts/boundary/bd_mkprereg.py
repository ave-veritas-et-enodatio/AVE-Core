"""writes the test note of the step on what the boundary alone can say.
Usage: bd_mkprereg.py <out note> <template> <repository root> <clock> <geometry.json>"""
import os, sys, re, glob, json
root = sys.argv[3]
def find(f, exc):
    L = open(os.path.join(root, f), encoding="utf-8").read().split("\n"); h = [i + 1 for i, l in enumerate(L) if exc in l.replace("**", "")]; assert h, (f, exc); return h[0]
def one(p): r = glob.glob(os.path.join(root, "research", p)); assert len(r) == 1, (p, r); return os.path.relpath(r[0], root)
g = [(one("2026-12-24_on-the-matched-surface-light-stays-free*_result.md"), "Light's magnetic part has to pass through voxels and gaps."), (one("2026-12-24_todays-main-results-stand*_result.md"), "So the weight does not need an even bend."), (one("2026-12-24_one-electron-on-the-voxels*_result.md"), "needs a wall whose two sides send it back half a turn apart")]
G = json.load(open(sys.argv[5])); rows = "\n".join("| %s | %.2f | %.2f | %.3f | %.2f | %.2f |" % (r["kind"], r["share"], r["turning"], r["mean_bend"] + 0.0, r["low"], r["high"]) for r in G).replace("-0.000", "0.000")
T = open(sys.argv[2], encoding="utf-8").read().replace("<<SOURCES>>", "\n".join('- `%s`:%d: "%s"' % (f, find(f, e), e) for f, e in g)).replace("<<CLOCK>>", sys.argv[4]).replace("<<GEOMETRY>>", rows); assert "<<" not in T
fixed = [l for l in T.split("\n") if re.match(r'^- ([A-Z]\d+): "(.*)"\s*$', l)]
assert len(fixed) == 6 and all(l.count('"') == 2 for l in fixed), len(fixed)
open(sys.argv[1], "w", encoding="utf-8").write(T.rstrip("\n") + "\n"); print("written", len(T.split("\n")), "lines;", len(fixed), "fixed lines")
