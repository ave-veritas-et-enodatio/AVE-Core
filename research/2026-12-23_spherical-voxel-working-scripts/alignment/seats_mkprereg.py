"""Writes the test note of the step on fixed ports and seats.
Usage: seats_mkprereg.py <out note> <template> <repository root> <clock>"""
import os, sys, re, glob
root = sys.argv[3]
def find(f, exc):
    L = open(os.path.join(root, f), encoding="utf-8").read().split("\n"); h = [i + 1 for i, l in enumerate(L) if exc in l]; assert h, (f, exc); return h[0]
def one(p): r = glob.glob(os.path.join(root, "research", p)); assert len(r) == 1, (p, r); return os.path.relpath(r[0], root)
A = one("2026-12-24_the-three-extra-waves-do-not*_result.md"); P = "manuscript/ave-kb/vol2/particle-physics/ch01-topological-matter/"
g1 = [(P + "finkelstein-misner-spin-half-derivation.md", "the rotation group of the K4 tetrahedral lattice is $T = A_4$, order 12")]
g2 = [(A, "- *So ports fit.* If a voxel touches only at four places fixed on it"), (A, "- *With ports the twist comes in steps.* Each voxel has twelve ways to sit and nothing between."), (A, "need be only $4\\times10^{-26}$ of $K$ at the coarsest grain.")]
s = []
for h, g in (("The corpus:", g1), ("Carried from the branch:", g2)): s += [h, ""] + ['- `%s`:%d: "%s"' % (f, find(f, e), e) for f, e in g] + [""]
T = open(sys.argv[2], encoding="utf-8").read().replace("<<SOURCES>>", "\n".join(s).rstrip()).replace("<<CLOCK>>", sys.argv[4]); assert "<<" not in T
fixed = [l for l in T.split("\n") if re.match(r'^- ([A-Z]\d+): "(.*)"\s*$', l)]
assert len(fixed) == 5 and all(l.count('"') == 2 for l in fixed), len(fixed)
open(sys.argv[1], "w", encoding="utf-8").write(T + "\n"); print("written", len(T.split("\n")), "lines;", len(fixed), "fixed lines")
