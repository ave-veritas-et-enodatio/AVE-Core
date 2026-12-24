"""Writes the test note of the step on spin one-half and exclusion as black boxes.
Usage: spin_mkprereg.py <out note> <template> <repository root> <clock>"""
import os, sys, re, glob
root = sys.argv[3]
def find(f, exc):
    L = open(os.path.join(root, f), encoding="utf-8").read().split("\n"); h = [i + 1 for i, l in enumerate(L) if exc in l.replace("**", "")]; assert h, (f, exc); return h[0]
def one(p): r = glob.glob(os.path.join(root, "research", p)); assert len(r) == 1, (p, r); return os.path.relpath(r[0], root)
g = [(one("2026-12-22_contact-pattern-medium-the-sign-that-gives-exclusion_result.md"), "are made in, exactly when their contacts share a sphere."), (one("2026-12-22_contact-pattern-medium-spin-one-half-two-places_result.md"), "A pair with no net pole has no half unit."), (one("2026-12-24_the-voxel-as-a-black-box*_result.md"), "each port passes a wave of two parts"), (one("2026-12-24_defects-in-a-four-port-net*_result.md"), "A whirl carries no charge, and nothing in the net protects it.")]
T = open(sys.argv[2], encoding="utf-8").read().replace("<<SOURCES>>", "\n".join('- `%s`:%d: "%s"' % (f, find(f, e), e) for f, e in g)).replace("<<CLOCK>>", sys.argv[4]); assert "<<" not in T
fixed = [l for l in T.split("\n") if re.match(r'^- ([A-Z]\d+): "(.*)"\s*$', l)]
assert len(fixed) == 6 and all(l.count('"') == 2 for l in fixed), len(fixed)
open(sys.argv[1], "w", encoding="utf-8").write(T + "\n"); print("written", len(T.split("\n")), "lines;", len(fixed), "fixed lines")
