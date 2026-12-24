"""Writes the test note of the step on whether a loaded port opens or chokes, by Volume 9.
Usage: loaded_mkprereg.py <out note> <template> <repository root> <clock>"""
import os, sys, re, glob
root = sys.argv[3]
def find(f, exc):
    L = open(os.path.join(root, f), encoding="utf-8").read().split("\n"); h = [i + 1 for i, l in enumerate(L) if exc in l.replace("**", "")]; assert h, (f, exc); return h[0]
def one(p): r = glob.glob(os.path.join(root, "research", p)); assert len(r) == 1, (p, r); return os.path.relpath(r[0], root)
V9 = "manuscript/vol_9_vacuum_datasheet/chapters/"; K4 = "manuscript/ave-kb/vol4/circuit-theory/ch1-vacuum-circuit-analysis/"; R = one("2026-12-24_a-standing-wave-can-make*_result.md"); RU = one("2026-12-21_spherical-voxel*uling*_note.md")
g = [(V9 + "07_saturation_characteristics.tex", "Inductor shorts (Meissner analog)"), (V9 + "07_saturation_characteristics.tex", "Substrate-side $L_{eff} = L_0/S(A_0)$ on the magnetic branch"), (V9 + "10_magnetic_microrotational_characteristics.tex", "keyed on the circulating current $I$"), (V9 + "03a_device_circuit_models.tex", "the lumped series-$L$/shunt-$C$ section"), (V9 + "05_ac_electrical_characteristics.tex", "probe on the series-bond compliance ($Z_{bulk}$) reads the A1 tangent $C_0/S^3$"), (K4 + "vacuum-varactor-scatter-operator.md", "varactor map $Y_{bond}=Y_0/\\sqrt{S(A)}$ so that the assembled lattice operator"), (K4 + "relativistic-inductor.md", "I_{max} = \\xi_{topo}\\, c \\approx 124.4"), (RU, "Waves slow under strain: yes."), (R, "a rise of 1 per cent in what passes must open the port by 0.69 per cent")]
s = ["From the corpus and from the branch:", ""] + ['- `%s`:%d: "%s"' % (f, find(f, e), e) for f, e in g]
T = open(sys.argv[2], encoding="utf-8").read().replace("<<SOURCES>>", "\n".join(s).rstrip()).replace("<<CLOCK>>", sys.argv[4]); assert "<<" not in T
fixed = [l for l in T.split("\n") if re.match(r'^- ([A-Z]\d+): "(.*)"\s*$', l)]
assert len(fixed) == 8 and all(l.count('"') == 2 for l in fixed), len(fixed)
open(sys.argv[1], "w", encoding="utf-8").write(T + "\n"); print("written", len(T.split("\n")), "lines;", len(fixed), "fixed lines")
