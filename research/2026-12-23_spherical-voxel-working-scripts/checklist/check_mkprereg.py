"""Writes the test note of the step that puts the ripple in and checks the list of behaviors on one medium.
Usage: check_mkprereg.py <out note> <template> <repository root> <clock>"""
import os, sys, re, glob
root = sys.argv[3]
def find(f, exc):
    L = open(os.path.join(root, f), encoding="utf-8").read().split("\n"); h = [i + 1 for i, l in enumerate(L) if exc in l.replace("**", "")]; assert h, (f, exc); return h[0]
def one(p): r = glob.glob(os.path.join(root, "research", p)); assert len(r) == 1, (p, r); return os.path.relpath(r[0], root)
g = [(one("2026-12-23_linking-the-two-hands*_result.md"), "So on these nets the second copy is a second electron"), (one("2026-12-24_a-twist-at-every-contact-makes*_result.md"), "It doubles the copies, from two to four."), (one("2026-12-24_nothing-in-the-medium-sets*_result.md"), "A hop of three contacts at 1/12 of the direct hop cancels it in every direction."), (one("2026-12-24_a-standing-wave-can-make*_result.md"), "The rest rate, in hops, is exactly the root of the sum of the squares of the four.")]
T = open(sys.argv[2], encoding="utf-8").read().replace("<<SOURCES>>", "\n".join('- `%s`:%d: "%s"' % (f, find(f, e), e) for f, e in g)).replace("<<CLOCK>>", sys.argv[4]); assert "<<" not in T
fixed = [l for l in T.split("\n") if re.match(r'^- ([A-Z]\d+): "(.*)"\s*$', l)]
assert len(fixed) == 9 and all(l.count('"') == 2 for l in fixed), len(fixed)
open(sys.argv[1], "w", encoding="utf-8").write(T + "\n"); print("written", len(T.split("\n")), "lines;", len(fixed), "fixed lines")
