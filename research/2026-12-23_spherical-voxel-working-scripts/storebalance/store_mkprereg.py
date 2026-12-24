"""Writes the test note of the step that balances four alike ports against the voxel's own store.
Usage: store_mkprereg.py <out note> <template> <repository root> <clock>"""
import os, sys, re, glob
root = sys.argv[3]
def find(f, exc):
    L = open(os.path.join(root, f), encoding="utf-8").read().split("\n"); h = [i + 1 for i, l in enumerate(L) if exc in l.replace("**", "")]; assert h, (f, exc); return h[0]
def one(p): r = glob.glob(os.path.join(root, "research", p)); assert len(r) == 1, (p, r); return os.path.relpath(r[0], root)
g = [(one("2026-12-24_one-odd-port-to-a-voxel*_result.md"), "The plain way to an even balance is to set all four ports, alike, against something that has no direction."), (one("2026-12-24_one-odd-port-to-a-voxel*_result.md"), "It shows what the count asks for: the balance has to sit at the one place in the repeat that no direction can claim."), (one("2026-12-24_with-the-ripple-put-in-one*_result.md"), "So the electron is always the slower."), (one("2026-12-24_nothing-in-the-medium-sets*_result.md"), "Second-order term, either sign")]
T = open(sys.argv[2], encoding="utf-8").read().replace("<<SOURCES>>", "\n".join('- `%s`:%d: "%s"' % (f, find(f, e), e) for f, e in g)).replace("<<CLOCK>>", sys.argv[4]); assert "<<" not in T
fixed = [l for l in T.split("\n") if re.match(r'^- ([A-Z]\d+): "(.*)"\s*$', l)]
assert len(fixed) == 8 and all(l.count('"') == 2 for l in fixed), len(fixed)
open(sys.argv[1], "w", encoding="utf-8").write(T + "\n"); print("written", len(T.split("\n")), "lines;", len(fixed), "fixed lines")
