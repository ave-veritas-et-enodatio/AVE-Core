"""writes the test note of the step on the two speeds.
Usage: sp_mkprereg.py <out note> <template> <repository root> <clock>"""
import os, sys, re, glob
root = sys.argv[3]
def find(f, exc):
    L = open(os.path.join(root, f), encoding="utf-8").read().split("\n"); h = [i + 1 for i, l in enumerate(L) if exc in l.replace("**", "")]; assert h, (f, exc); return h[0]
def one(p): r = glob.glob(os.path.join(root, "research", p)); assert len(r) == 1, (p, r); return os.path.relpath(r[0], root)
g = [(one("2026-12-24_on-the-matched-surface-light-stays-free*_result.md"), "Setting them equal is a number put in by hand, and it is measured to parts in $10^{20}$"), (one("2026-12-24_on-the-matched-surface-light-stays-free*_result.md"), "Its electric part lives on the surface and its magnetic part threads voxels and gaps alike."), (one("2026-12-24_spin-one-half-and-exclusion-as-black-boxes*_result.md"), "The two speeds differ by a factor of 1.5 on like lines."), (one("2026-12-24_nothing-in-the-medium-sets-the-voxels-size*_result.md"), "The skew is $0.2887\\,qd$ of")]
T = open(sys.argv[2], encoding="utf-8").read().replace("<<SOURCES>>", "\n".join('- `%s`:%d: "%s"' % (f, find(f, e), e) for f, e in g)).replace("<<CLOCK>>", sys.argv[4]); assert "<<" not in T
fixed = [l for l in T.split("\n") if re.match(r'^- ([A-Z]\d+): "(.*)"\s*$', l)]
assert len(fixed) == 8 and all(l.count('"') == 2 for l in fixed), len(fixed)
open(sys.argv[1], "w", encoding="utf-8").write(T + "\n"); print("written", len(T.split("\n")), "lines;", len(fixed), "fixed lines")
