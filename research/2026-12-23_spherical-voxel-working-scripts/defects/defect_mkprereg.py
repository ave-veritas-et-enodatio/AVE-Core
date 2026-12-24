"""Writes the test note of the step on defects in a four-port net.
Usage: defect_mkprereg.py <out note> <template> <repository root> <clock>"""
import os, sys, re, glob
root = sys.argv[3]
def find(f, exc):
    L = open(os.path.join(root, f), encoding="utf-8").read().split("\n"); h = [i + 1 for i, l in enumerate(L) if exc in l.replace("**", "")]; assert h, (f, exc); return h[0]
def one(p): r = glob.glob(os.path.join(root, "research", p)); assert len(r) == 1, (p, r); return os.path.relpath(r[0], root)
g = [("manuscript/ave-kb/common/axiom-register.md", r"the Burgers vector is $\ell_{node}$"), ("manuscript/ave-kb/vol2/appendices/app-b-paradoxes/peierls-nabarro-paradox.md", "This paradox assumes the vacuum substrate is a cold, rigid, periodic crystal."), (one("2026-12-21_vacuum-voxel-hardware-requirements_note.md"), "which winding numbers exist depends on what each cell's state looks like"), (one("2026-12-22_contact-pattern-medium-whole-turns-and-h_result.md"), "The count on the spheres is ADMITTED."), (one("2026-12-24_the-voxel-as-a-black-box*_result.md"), "Then there is exactly one electron, alike in every direction, whatever is inside."), (one("2026-12-24_an-odd-port-forming*_result.md"), "What survives of the idea is in the signal and not in the port.")]
T = open(sys.argv[2], encoding="utf-8").read().replace("<<SOURCES>>", "\n".join('- `%s`:%d: "%s"' % (f, find(f, e), e) for f, e in g)).replace("<<CLOCK>>", sys.argv[4]); assert "<<" not in T
fixed = [l for l in T.split("\n") if re.match(r'^- ([A-Z]\d+): "(.*)"\s*$', l)]
assert len(fixed) == 7 and all(l.count('"') == 2 for l in fixed), len(fixed)
open(sys.argv[1], "w", encoding="utf-8").write(T + "\n"); print("written", len(T.split("\n")), "lines;", len(fixed), "fixed lines")
