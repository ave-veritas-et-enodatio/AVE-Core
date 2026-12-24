"""Writes the test note of the step on circulating current as the (2,3) lock.
Usage: turns_mkprereg.py <out note> <template> <repository root> <clock>"""
import os, sys, re, glob
root = sys.argv[3]
def find(f, exc):
    L = open(os.path.join(root, f), encoding="utf-8").read().split("\n"); h = [i + 1 for i, l in enumerate(L) if exc in l]; assert h, (f, exc); return h[0]
def one(p): r = glob.glob(os.path.join(root, "research", p)); assert len(r) == 1, (p, r); return os.path.relpath(r[0], root)
E = "research/2026-12-22_electrical-review-of-the-contact-pattern-medium_note.md"; S_ = one("2026-12-23_the-pattern-as-a-spinning-superconducting-ring-magnetic*_result.md"); T_ = "research/2026-12-22_ten-spheres-trapped-sphere-tetrahedron-and-23_note.md"
g = [(E, "| contact cost $J(1-\\cos b)$ | Josephson element across the contact, in parallel with its capacitor"), (E, "The carriers have charge $e$, so the flux unit is $h/e$ and not $h/2e$."), (S_, "4. **The (2,3) is not earned either.** Six lower windings would be lighter"), (S_, "5. **The charge is not in the winding.** A closed winding has no net charge.")]
s = ["Carried from the branch:", ""] + ['- `%s`:%d: "%s"' % (f, find(f, e), e.replace("**", "")) for f, e in g]
T = open(sys.argv[2], encoding="utf-8").read().replace("<<SOURCES>>", "\n".join(s).rstrip()).replace("<<CLOCK>>", sys.argv[4]); assert "<<" not in T
fixed = [l for l in T.split("\n") if re.match(r'^- ([A-Z]\d+): "(.*)"\s*$', l)]
assert len(fixed) == 6 and all(l.count('"') == 2 for l in fixed), len(fixed)
open(sys.argv[1], "w", encoding="utf-8").write(T + "\n"); print("written", len(T.split("\n")), "lines;", len(fixed), "fixed lines")
