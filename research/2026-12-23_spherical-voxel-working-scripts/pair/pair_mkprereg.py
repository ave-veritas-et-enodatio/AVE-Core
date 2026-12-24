"""Writes the test note of the step on one port locked to one neighbor.
Usage: pair_mkprereg.py <out note> <template> <repository root> <clock>"""
import os, sys, re, glob
root = sys.argv[3]
def find(f, exc):
    L = open(os.path.join(root, f), encoding="utf-8").read().split("\n"); h = [i + 1 for i, l in enumerate(L) if exc in l]; assert h, (f, exc); return h[0]
def one(p): r = glob.glob(os.path.join(root, "research", p)); assert len(r) == 1, (p, r); return os.path.relpath(r[0], root)
A = one("2026-12-24_with-four-fixed-ports*_result.md"); O = one("2026-12-24_our-net-is-the-four-port-net*_result.md"); P = "manuscript/ave-kb/vol2/particle-physics/ch01-topological-matter/pair-production-axiom-derivation.md"
g1 = [(P, "with the bond between them carrying the $(2,3)$ phase-space LC oscillation at Compton frequency."), (P, "lives **on the bond**, not at either node."), (P, "The flux tube is the bond between two saturated nodes. Its walls are the $A^2 = 1$ envelopes of the two nodes")]
g2 = [(A, "**A port shut in one place has not been tried:** so far ports were shut on every voxel at once.")]
s = []
for h, g in (("The corpus:", g1), ("Carried from the branch:", g2)): s += [h, ""] + ['- `%s`:%d: "%s"' % (f, find(f, e), e.replace("**", "")) for f, e in g] + [""]
T = open(sys.argv[2], encoding="utf-8").read().replace("<<SOURCES>>", "\n".join(s).rstrip()).replace("<<CLOCK>>", sys.argv[4]); assert "<<" not in T
fixed = [l for l in T.split("\n") if re.match(r'^- ([A-Z]\d+): "(.*)"\s*$', l)]
assert len(fixed) == 6 and all(l.count('"') == 2 for l in fixed), len(fixed)
open(sys.argv[1], "w", encoding="utf-8").write(T + "\n"); print("written", len(T.split("\n")), "lines;", len(fixed), "fixed lines")
