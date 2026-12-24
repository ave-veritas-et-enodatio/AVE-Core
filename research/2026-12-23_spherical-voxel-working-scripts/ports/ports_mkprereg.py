"""Writes the test note of the step on four ports against three ports and the inside.
Usage: ports_mkprereg.py <out note> <template> <repository root> <clock>"""
import os, sys, re, glob
root = sys.argv[3]
def find(f, exc):
    L = open(os.path.join(root, f), encoding="utf-8").read().split("\n"); h = [i + 1 for i, l in enumerate(L) if exc in l]; assert h, (f, exc); return h[0]
def one(p): r = glob.glob(os.path.join(root, "research", p)); assert len(r) == 1, (p, r); return os.path.relpath(r[0], root)
V = "manuscript/vol_9_vacuum_datasheet/chapters/"; K = "manuscript/ave-kb/common/"
g1 = [(V + "03_pin_port_configuration.tex", "four nearest-neighbour bond amplitudes decompose under the tetrahedral group"), (V + "03_pin_port_configuration.tex", "Each cell connects to its four K4 nearest neighbours through four"),
      (V + "01_general_description.tex", "3-fold ($z=3$) chiral srs (Sunada-K4 / Laves) nea"), ("manuscript/common_equations/eq_axiom_1.tex", "3-fold ($z=3$) chiral srs (Sunada-K4 / Laves) nearest-neighbor connectivity"),
      (K + "port-register.md", "**Cosserat micro-rotation / wryness** (couple-stress; the $(2,3)$ winding)"), (K + "vocabulary-register.md", "three propagating coupling channels + one gapped Cosserat couple-stress"),
      (V + "03a_device_circuit_models.tex", "self-traps at $V_{yield}$"), (V + "03a_device_circuit_models.tex", "sits sub-saturated at $A=\\sqrt{\\alpha}\\approx0.085$ inside that cage"),
      (V + "03a_device_circuit_models.tex", "``The fourth channel is unwalled'' holds on the"), (V + "03_pin_port_configuration.tex", "There is no $\\omega \\to V$ source channel in the substrate")]
g2 = [(one("2026-12-24_a-twist-at-every-contact*_result.md"), "| ours (srs) | 10 | 109.47° | as it was | not worked | not worked |"), (one("2026-12-22_contact-pattern-medium-ring-signs*_result.md"), "- **The list.** Thirty-two patterns, as counted by pencil, of six kinds. Each is a fixed")]
src = []
for h, g in (("Volume 9 and the corpus:", g1), ("Carried from the branch:", g2)): src += [h, ""] + ['- `%s`:%d: "%s"' % (f, find(f, e), e.replace("**", "")) for f, e in g] + [""]
T = open(sys.argv[2], encoding="utf-8").read().replace("<<SOURCES>>", "\n".join(src).rstrip()).replace("<<CLOCK>>", sys.argv[4]); assert "<<" not in T
fixed = [l for l in T.split("\n") if re.match(r'^- ([A-Z]\d+): "(.*)"\s*$', l)]
assert len(fixed) == 7 and all(l.count('"') == 2 for l in fixed), len(fixed)
open(sys.argv[1], "w", encoding="utf-8").write(T + "\n"); print("written", len(T.split("\n")), "lines;", len(fixed), "fixed lines")
