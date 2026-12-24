"""Writes the test note of the step on a locked center, its four neighbors, trapped turns and a constant pressure.
Usage: center_mkprereg.py <out note> <template> <repository root> <clock>"""
import os, sys, re, glob
root = sys.argv[3]
def find(f, exc):
    L = open(os.path.join(root, f), encoding="utf-8").read().split("\n"); h = [i + 1 for i, l in enumerate(L) if exc in l.replace("**", "")]; assert h, (f, exc); return h[0]
def one(p): r = glob.glob(os.path.join(root, "research", p)); assert len(r) == 1, (p, r); return os.path.relpath(r[0], root)
N = one("2026-12-24_one-port-locked-to-one-neighbor-holds*_result.md"); T_ = one("2026-12-24_circulating-current*_result.md"); S_ = one("2026-12-23_the-pattern-as-a-spinning-superconducting-ring-magnetic*_result.md")
g = [(N, "| Does it hold a charge? | no | yes, one level inside the gap, room for two |"), (T_, "Four whole numbers that add to nought. The cost goes as the sum of their squares, for four alike"), (S_, "5. The charge is not in the winding. A closed winding has no net charge.")]
s = ["Carried from the branch:", ""] + ['- `%s`:%d: "%s"' % (f, find(f, e), e) for f, e in g]
T = open(sys.argv[2], encoding="utf-8").read().replace("<<SOURCES>>", "\n".join(s).rstrip()).replace("<<CLOCK>>", sys.argv[4]); assert "<<" not in T
fixed = [l for l in T.split("\n") if re.match(r'^- ([A-Z]\d+): "(.*)"\s*$', l)]
assert len(fixed) == 9 and all(l.count('"') == 2 for l in fixed), len(fixed)
open(sys.argv[1], "w", encoding="utf-8").write(T + "\n"); print("written", len(T.split("\n")), "lines;", len(fixed), "fixed lines")
