"""Writes the test note of the step on linking.
Usage: ln_mkprereg.py <out note> <template> <repository root> <clock>"""
import os, sys, re, glob
root = sys.argv[3]
def find(f, exc):
    L = open(os.path.join(root, f), encoding="utf-8").read().split("\n"); h = [i + 1 for i, l in enumerate(L) if exc in l.replace("**", "")]; assert h, (f, exc); return h[0]
def one(p): r = glob.glob(os.path.join(root, "research", p)); assert len(r) == 1, (p, r); return os.path.relpath(r[0], root)
box, film, sign = one("2026-12-24_spin-one-half-and-exclusion-as-black-boxes-half*_result.md"), one("2026-12-24_on-the-matched-surface-light-stays-free*_result.md"), one("2026-12-22_contact-pattern-medium-the-sign-that-gives-exclusion_result.md")
g = [(box, "A contact passes a wave with half a unit of turning about its own axis, either way round."), (box, "Two hops through different ports of one voxel count opposite by their order."), (box, "At the ports neither sign brings the other."), (box, "one turn leaves the ties twisted and two do not"), (film, "Exclusion, the two-part wave and the sea are put in."), (sign, "It gives exclusion."), ("research/2026-12-23_spherical-voxel-effort_WHERE-IT-STANDS.md", "May light's magnetic part pass through voxels and gaps, while its electric part rides the surface?")]
T = open(sys.argv[2], encoding="utf-8").read().replace("<<SOURCES>>", "\n".join('- `%s`:%d: "%s"' % (f, find(f, e), e) for f, e in g)).replace("<<CLOCK>>", sys.argv[4]); assert "<<" not in T
fixed = [l for l in T.split("\n") if re.match(r'^- ([A-Z]\d+): "(.*)"\s*$', l)]
assert len(fixed) == 14 and all(l.count('"') == 2 for l in fixed), len(fixed)
open(sys.argv[1], "w", encoding="utf-8").write(T.rstrip("\n") + "\n"); print("written", len(T.split("\n")), "lines;", len(fixed), "fixed lines")
