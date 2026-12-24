"""Writes the test note of the step on an odd port forming in one place.
Usage: place_mkprereg.py <out note> <template> <repository root> <clock>"""
import os, sys, re, glob
root = sys.argv[3]
def find(f, exc):
    L = open(os.path.join(root, f), encoding="utf-8").read().split("\n"); h = [i + 1 for i, l in enumerate(L) if exc in l.replace("**", "")]; assert h, (f, exc); return h[0]
def one(p): r = glob.glob(os.path.join(root, "research", p)); assert len(r) == 1, (p, r); return os.path.relpath(r[0], root)
g = [(one("2026-12-24_four-alike-ports*_result.md"), "This medium is the even one that idea needs, so it is taken next"), (one("2026-12-24_one-odd-port-to-a-voxel*_result.md"), "The price is an axis in space."), (one("2026-12-24_with-the-ripple-put-in-one*_result.md"), "The medium holds four electrons, alike in every way, where nature has one."), (one("2026-12-24_a-lock-of-one-voxel*_result.md"), "A lock of one voxel is closed as a candidate for the electron")]
T = open(sys.argv[2], encoding="utf-8").read().replace("<<SOURCES>>", "\n".join('- `%s`:%d: "%s"' % (f, find(f, e), e) for f, e in g)).replace("<<CLOCK>>", sys.argv[4]); assert "<<" not in T
fixed = [l for l in T.split("\n") if re.match(r'^- ([A-Z]\d+): "(.*)"\s*$', l)]
assert len(fixed) == 7 and all(l.count('"') == 2 for l in fixed), len(fixed)
open(sys.argv[1], "w", encoding="utf-8").write(T + "\n"); print("written", len(T.split("\n")), "lines;", len(fixed), "fixed lines")
