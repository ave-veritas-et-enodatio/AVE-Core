"""Writes the test note of the step on the (2,3) as a knotted line.
Usage: knot_mkprereg.py <out note> <template> <repository root> <clock>"""
import os, sys, re, glob
root = sys.argv[3]
def find(f, exc):
    L = open(os.path.join(root, f), encoding="utf-8").read().split("\n"); h = [i + 1 for i, l in enumerate(L) if exc in l.replace("**", "")]; assert h, (f, exc); return h[0]
def one(p): r = glob.glob(os.path.join(root, "research", p)); assert len(r) == 1, (p, r); return os.path.relpath(r[0], root)
W = one("2026-12-24_a-lock-of-one-voxel*_result.md"); U = "manuscript/ave-kb/vol2/particle-physics/ch01-topological-matter/torus-knot-uniqueness.md"; B = "research/2026-07-08_electron-lock-barrier_result.md"; I = "manuscript/ave-kb/CLAUDE.md"
g = [(W, "So a line in this link is not a knot that cannot be undone."), (U, "is **uniquely the SMALLEST and SIMPLEST non-trivial torus knot**.".replace("**", "")), (U, "| Hopf invariant (self-linking) | $Q_H = p \\cdot q$ |"), (B, "There is NO energy barrier against unwinding."), (I, "refer to phase-space winding portraits on the bond-pair LC tank (Clifford torus)")]
s = ["Carried from the branch and from the older work:", ""] + ['- `%s`:%d: "%s"' % (f, find(f, e), e) for f, e in g]
T = open(sys.argv[2], encoding="utf-8").read().replace("<<SOURCES>>", "\n".join(s).rstrip()).replace("<<CLOCK>>", sys.argv[4]); assert "<<" not in T
fixed = [l for l in T.split("\n") if re.match(r'^- ([A-Z]\d+): "(.*)"\s*$', l)]
assert len(fixed) == 8 and all(l.count('"') == 2 for l in fixed), len(fixed)
open(sys.argv[1], "w", encoding="utf-8").write(T + "\n"); print("written", len(T.split("\n")), "lines;", len(fixed), "fixed lines")
