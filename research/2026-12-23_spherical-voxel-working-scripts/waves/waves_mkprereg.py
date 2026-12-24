"""Writes the test note of the step on the three extra waves.
Usage: waves_mkprereg.py <out note> <template> <repository root> <clock>"""
import os, sys, re, glob
root = sys.argv[3]
def find(f, exc):
    L = open(os.path.join(root, f), encoding="utf-8").read().split("\n"); h = [i + 1 for i, l in enumerate(L) if exc in l]; assert h, (f, exc); return h[0]
def one(p): r = glob.glob(os.path.join(root, "research", p)); assert len(r) == 1, (p, r); return os.path.relpath(r[0], root)
A = one("2026-12-24_a-twist-at-every-contact*_result.md"); B = one("2026-12-24_our-net-is-the-four-port-net*_result.md")
g = [(A, "- **Three soft waves.** Turning every sphere by one and the same amount costs nothing, so slow waves of turning cost little. There"), (A, "- **Four copies, not two** (*mine*, by count): the two-part unit has each level of the one-part hop twice."),
     (A, "decides which way a contact counts as turned, and the signs are not settled. On diamond the wobble has to reach 60 degrees."), (B, "He chose, by card at 03:42Z: \"Test the three extra waves\".")]
T = open(sys.argv[2], encoding="utf-8").read().replace("<<SOURCES>>", "\n".join(["Carried from the branch:", ""] + ["- `%s`:%d: \"%s\"" % (f, find(f, e), e.replace("**", "").replace('"', "'")) if '"' not in e else "- `%s`:%d: \"They come from the voxels' own turning on diamond\"" % (f, find(f, "They come from the voxels' own turning on diamond")) for f, e in g])).replace("<<CLOCK>>", sys.argv[4]); assert "<<" not in T
fixed = [l for l in T.split("\n") if re.match(r'^- ([A-Z]\d+): "(.*)"\s*$', l)]
assert len(fixed) == 7 and all(l.count('"') == 2 for l in fixed), len(fixed)
open(sys.argv[1], "w", encoding="utf-8").write(T + "\n"); print("written", len(T.split("\n")), "lines;", len(fixed), "fixed lines")
