"""Writes the test note of the step on what holds the balance.
Usage: hold_mkprereg.py <out note> <template> <repository root> <clock>"""
import os, sys, re, glob
root = sys.argv[3]
def find(f, exc):
    L = open(os.path.join(root, f), encoding="utf-8").read().split("\n"); h = [i + 1 for i, l in enumerate(L) if exc in l.replace("**", "")]; assert h, (f, exc); return h[0]
def one(p): r = glob.glob(os.path.join(root, "research", p)); assert len(r) == 1, (p, r); return os.path.relpath(r[0], root)
g = [(one("2026-12-24_four-alike-ports*_result.md"), "Nothing holds the balance."), (one("2026-12-24_the-voxel-as-a-black-box*_result.md"), "So whatever holds the balance is in the nonlinear part"), (one("2026-12-24_defects-in-a-four-port-net*_result.md"), "A port turned the wrong way is the right kind of defect."), (one("2026-12-24_is-it-the-surface-that-fills*_result.md"), "One opening alone does not latch."), ("manuscript/ave-kb/common/substrate-hysteresis-index.md", "= dissipated energy per cycle")]
T = open(sys.argv[2], encoding="utf-8").read().replace("<<SOURCES>>", "\n".join('- `%s`:%d: "%s"' % (f, find(f, e), e) for f, e in g)).replace("<<CLOCK>>", sys.argv[4]); assert "<<" not in T
fixed = [l for l in T.split("\n") if re.match(r'^- ([A-Z]\d+): "(.*)"\s*$', l)]
assert len(fixed) == 9 and all(l.count('"') == 2 for l in fixed), len(fixed)
open(sys.argv[1], "w", encoding="utf-8").write(T + "\n"); print("written", len(T.split("\n")), "lines;", len(fixed), "fixed lines")
