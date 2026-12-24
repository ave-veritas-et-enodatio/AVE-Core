"""writes the test note of the step on the recheck.
Usage: rc_mkprereg.py <out note> <template> <repository root> <clock>"""
import os, sys, re, glob
root = sys.argv[3]
def find(f, exc):
    L = open(os.path.join(root, f), encoding="utf-8").read().split("\n"); h = [i + 1 for i, l in enumerate(L) if exc in l.replace("**", "")]; assert h, (f, exc); return h[0]
def one(p): r = glob.glob(os.path.join(root, "research", p)); assert len(r) == 1, (p, r); return os.path.relpath(r[0], root)
g = [(one("2026-12-24_on-the-matched-surface-light-stays-free*_result.md"), "The electron's top speed is two thirds of the surface speed."), (one("2026-12-24_on-the-matched-surface-light-stays-free*_result.md"), "and no place in the repeat further than 0.4 from the middle has a level below 0.1"), (one("2026-12-24_on-the-matched-surface-two-photons*_result.md"), "| along a cube axis | -0.015 | 0.087 |"), (one("2026-12-24_light-cannot-hold-itself*_result.md"), "| 10 | 174 |"), (one("2026-12-24_a-medium-that-pushes*_result.md"), "| 20 | 1.986 | 0.284 | 7.000 |")]
T = open(sys.argv[2], encoding="utf-8").read().replace("<<SOURCES>>", "\n".join('- `%s`:%d: "%s"' % (f, find(f, e), e) for f, e in g)).replace("<<CLOCK>>", sys.argv[4]); assert "<<" not in T
fixed = [l for l in T.split("\n") if re.match(r'^- ([A-Z]\d+): "(.*)"\s*$', l)]
assert len(fixed) == 6 and all(l.count('"') == 2 for l in fixed), len(fixed)
open(sys.argv[1], "w", encoding="utf-8").write(T + "\n"); print("written", len(T.split("\n")), "lines;", len(fixed), "fixed lines")
