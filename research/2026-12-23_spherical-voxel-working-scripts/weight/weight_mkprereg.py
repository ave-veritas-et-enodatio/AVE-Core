"""Writes the test note of the step on the weight of a one-voxel lock.
Usage: weight_mkprereg.py <out note> <template> <repository root> <clock>"""
import os, sys, re, glob
root = sys.argv[3]
def find(f, exc):
    L = open(os.path.join(root, f), encoding="utf-8").read().split("\n"); h = [i + 1 for i, l in enumerate(L) if exc in l.replace("**", "")]; assert h, (f, exc); return h[0]
def one(p): r = glob.glob(os.path.join(root, "research", p)); assert len(r) == 1, (p, r); return os.path.relpath(r[0], root)
C = one("2026-12-24_a-locked-center-with*_result.md"); D = one("2026-12-24_circulating-current*_result.md"); N = "research/2026-12-21_voxel-pitch-node-locked-matter-kill-tests_note.md"
L = one("2026-12-23_linking-the-two-hands*_result.md"); V = one("2026-12-24_nothing-in-the-medium-sets*_result.md")
g = [(C, "| three | 1.30 | $8.7\\times10^{14}$ | yes, always |"), (D, "a single unit costs 0.224"), (N, "| LEP electrons exist | de Broglie wavelength at least two pitches |"), (V, "at first order in")]
s = ["Carried from the branch:", ""] + ['- `%s`:%d: "%s"' % (f, find(f, e), e) for f, e in g]
T = open(sys.argv[2], encoding="utf-8").read().replace("<<SOURCES>>", "\n".join(s).rstrip()).replace("<<CLOCK>>", sys.argv[4]); assert "<<" not in T
fixed = [l for l in T.split("\n") if re.match(r'^- ([A-Z]\d+): "(.*)"\s*$', l)]
assert len(fixed) == 9 and all(l.count('"') == 2 for l in fixed), len(fixed)
open(sys.argv[1], "w", encoding="utf-8").write(T + "\n"); print("written", len(T.split("\n")), "lines;", len(fixed), "fixed lines")
