"""writes the test note of the step on trapping light.
Usage: tr_mkprereg.py <out note> <template> <repository root> <clock>"""
import os, sys, re, glob
root = sys.argv[3]
def find(f, exc):
    L = open(os.path.join(root, f), encoding="utf-8").read().split("\n"); h = [i + 1 for i, l in enumerate(L) if exc in l.replace("**", "")]; assert h, (f, exc); return h[0]
def one(p): r = glob.glob(os.path.join(root, "research", p)); assert len(r) == 1, (p, r); return os.path.relpath(r[0], root)
g = [(one("2026-12-24_nothing-in-the-matched-surface-ties*_result.md"), "That light can hold itself in place on this surface, at any size."), (one("2026-12-23_what-could-hold-a-pattern-of-the-electrons-size_result.md"), "a pattern weighing about one electron needs a level"), (one("2026-12-23_a-trapped-wave-on-the-inner-voxels-surface*_result.md"), "with the amount of wave kept, the least energy over the size gives weights"), ("research/2026-12-21_spherical-voxel-rulings-and-open-questions_note.md", "Waves slow under strain: yes.")]
T = open(sys.argv[2], encoding="utf-8").read().replace("<<SOURCES>>", "\n".join('- `%s`:%d: "%s"' % (f, find(f, e), e) for f, e in g)).replace("<<CLOCK>>", sys.argv[4]); assert "<<" not in T
fixed = [l for l in T.split("\n") if re.match(r'^- ([A-Z]\d+): "(.*)"\s*$', l)]
assert len(fixed) == 6 and all(l.count('"') == 2 for l in fixed), len(fixed)
open(sys.argv[1], "w", encoding="utf-8").write(T + "\n"); print("written", len(T.split("\n")), "lines;", len(fixed), "fixed lines")
