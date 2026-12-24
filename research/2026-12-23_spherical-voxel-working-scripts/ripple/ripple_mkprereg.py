"""Writes the test note of the step on the (2,3) as a standing wave with narrowed ports.
Usage: ripple_mkprereg.py <out note> <template> <repository root> <clock>"""
import os, sys, re, glob
root = sys.argv[3]
def find(f, exc):
    L = open(os.path.join(root, f), encoding="utf-8").read().split("\n"); h = [i + 1 for i, l in enumerate(L) if exc in l.replace("**", "")]; assert h, (f, exc); return h[0]
def one(p): r = glob.glob(os.path.join(root, "research", p)); assert len(r) == 1, (p, r); return os.path.relpath(r[0], root)
A = one("2026-12-24_can-the-contact-angles-alone*_result.md"); K = one("2026-12-24_the-2-3-in-the-link*_result.md")
g = [(A, "The ripple does not form by itself unless a contact's strength costs less than 0.256 $x^2$ hops to change by $x$."), (K, "It is the net's own symmetry and not a dial.")]
s = ["Carried from the branch:", ""] + ['- `%s`:%d: "%s"' % (f, find(f, e), e) for f, e in g]
T = open(sys.argv[2], encoding="utf-8").read().replace("<<SOURCES>>", "\n".join(s).rstrip()).replace("<<CLOCK>>", sys.argv[4]); assert "<<" not in T
fixed = [l for l in T.split("\n") if re.match(r'^- ([A-Z]\d+): "(.*)"\s*$', l)]
assert len(fixed) == 9 and all(l.count('"') == 2 for l in fixed), len(fixed)
open(sys.argv[1], "w", encoding="utf-8").write(T + "\n"); print("written", len(T.split("\n")), "lines;", len(fixed), "fixed lines")
