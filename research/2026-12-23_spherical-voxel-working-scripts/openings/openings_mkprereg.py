"""Writes the test note of the step on openings that fill.
Usage: openings_mkprereg.py <out note> <template> <repository root> <clock>"""
import os, sys, re
root = sys.argv[3]
def find(f, exc):
    L = open(os.path.join(root, f), encoding="utf-8").read().split("\n"); h = [i + 1 for i, l in enumerate(L) if exc in l]; assert len(h) >= 1, (f, exc); return h[0]
V = "manuscript/vol_9_vacuum_datasheet/chapters/"
A = V + "03a_device_circuit_models.tex"; P3 = V + "03_pin_port_configuration.tex"
WT = "manuscript/ave-kb/common/wall-taxonomy.md"
R = "research/"
WH = R + "2026-12-22_contact-pattern-medium-whole-turns-and-h_result.md"
LK = R + "2026-12-21_contact-pattern-medium-lock-and-mass_result.md"
groups = [
 ("Sources 1, the three uses of one kernel and where the wall is put:", [
  ("manuscript/backmatter/06_spice_verification_manual.tex", "from 0 to 45~kV in 100~V steps, the derivative $dQ/dV$ yields"),
  (A, "since $Q = C_0 V/S(V)$, the AC-propagation capacitance is the $S^3$ form"),
  ("manuscript/ave-kb/vol4/falsification/ch12-falsifiable-predictions/dielectric-plateau-prediction.md", "falls faster ($1-\\tfrac32 A^2$ to leading order) and **crosses zero at $E/E_{yield}=1/\\sqrt2$**"),
  (P3, "at the topologically saturated core of any AVE-identified particle"),
  (A, "confinement cage"),
  (WT, "There can still be a gradient toward the wall vs the wall itself")]),
 ("Sources 2, carried from the branch:", [
  (WH, "**The cell count is ruled out as the electron's charge.**"),
  (LK, "| field on the unit's three rings | 0.33333 turn each")]),
 ("Sources 3, the corpus's own bias:", [
  ("manuscript/common_equations/eq_axiom_5.tex", "that pins the bound (A1 dilatation) sector's absolute state")]),
]
src = []
for head, g in groups:
    src.append(head); src.append("")
    for f, exc in g: src.append('- `%s`:%d: "%s"' % (f, find(f, exc), exc.strip().replace("**", "")))
    src.append("")
T = open(sys.argv[2], encoding="utf-8").read()
T = T.replace("<<SOURCES>>", "\n".join(src).rstrip()).replace("<<CLOCK>>", sys.argv[4]); assert "<<" not in T
fixed = [l for l in T.split("\n") if re.match(r'^- ([A-Z]\d+): "(.*)"\s*$', l)]
assert len(fixed) == 7, len(fixed)
for l in fixed: assert l.count('"') == 2, l[:40]
open(sys.argv[1], "w", encoding="utf-8").write(T); print("written", len(T.split("\n")), "lines;", len(fixed), "fixed lines")
