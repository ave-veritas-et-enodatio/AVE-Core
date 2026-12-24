"""Writes the test note of the step on alignment and the (2,3).
Usage: align_mkprereg.py <out note> <template> <repository root> <clock>"""
import os, sys, re, glob
root = sys.argv[3]
def find(f, exc):
    L = open(os.path.join(root, f), encoding="utf-8").read().split("\n"); h = [i + 1 for i, l in enumerate(L) if exc in l]; assert h, (f, exc); return h[0]
def one(p): r = glob.glob(os.path.join(root, "research", p)); assert len(r) == 1, (p, r); return os.path.relpath(r[0], root)
A = one("2026-12-24_the-three-extra-waves-do-not*_result.md"); B = one("2026-12-23_what-holds-a-wide-pattern-open*_result.md"); C = one("2026-12-24_our-net-is-the-four-port-net*_result.md"); P = "manuscript/ave-kb/vol2/particle-physics/ch01-topological-matter/"; V = "manuscript/ave-kb/common/vocabulary-register.md"
g1 = [(V, "Clifford-torus **phasor coordinate space**"), (P + "finkelstein-misner-spin-half-derivation.md", "the rotation group of the K4 tetrahedral lattice is $T = A_4$, order 12"), (P + "finkelstein-misner-spin-half-derivation.md", "**SELECTION** — the ½ (spinor) branch over the integer (tensor) branch"), (P + "electron-identification.md", "$(2,3)$ Clifford-torus phase-space winding")]
g2 = [(A, "degrees, a third of the way to a flipped sign, $\\sqrt{KI}$ must be at least"), (B, "2. **A pattern with the electron's weight, spread over the electron's width, is a small"), (C, "So the fourth port points up or down")]
s = []
for h, g in (("The corpus:", g1), ("Carried from the branch:", g2)): s += [h, ""] + ['- `%s`:%d: "%s"' % (f, find(f, e), e.replace("**", "")) for f, e in g] + [""]
T = open(sys.argv[2], encoding="utf-8").read().replace("<<SOURCES>>", "\n".join(s).rstrip()).replace("<<CLOCK>>", sys.argv[4]); assert "<<" not in T
fixed = [l for l in T.split("\n") if re.match(r'^- ([A-Z]\d+): "(.*)"\s*$', l)]
assert len(fixed) == 7 and all(l.count('"') == 2 for l in fixed), len(fixed)
open(sys.argv[1], "w", encoding="utf-8").write(T + "\n"); print("written", len(T.split("\n")), "lines;", len(fixed), "fixed lines")
