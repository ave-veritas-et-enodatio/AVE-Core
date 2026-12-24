"""writes the test note of the step on making a pair.
Usage: pr_mkprereg.py <out note> <template> <repository root> <clock>"""
import os, sys, re, glob
root = sys.argv[3]
def find(f, exc):
    L = open(os.path.join(root, f), encoding="utf-8").read().split("\n"); h = [i + 1 for i, l in enumerate(L) if exc in l.replace("**", "")]; assert h, (f, exc); return h[0]
def one(p): r = glob.glob(os.path.join(root, "research", p)); assert len(r) == 1, (p, r); return os.path.relpath(r[0], root)
film = one("2026-12-24_on-the-matched-surface-light-stays-free*_result.md"); ring = one("2026-12-23_the-pattern-as-a-spinning-superconducting-ring*_result.md"); size = one("2026-12-24_nothing-in-the-medium-sets-the-voxels-size*_result.md"); kb = "manuscript/ave-kb/"
g = [(film, "The electron's weight has a plain meaning here: the mean bend of the surface."), (film, "Setting them equal is a number put in by hand"), (ring, "Making a pair is a gap being crossed."), (size, "light of 3.3 PeV does not part into electron and positron"),
     (kb + "vol2/particle-physics/ch01-topological-matter/pair-production-axiom-derivation.md", "NOT Breit–Wheeler \"photons collide, pair pops from vacuum,\""), (kb + "vol2/particle-physics/ch01-topological-matter/pair-production-axiom-derivation.md", "both nodes saturated"),
     (kb + "vol4/falsification/ch12-falsifiable-predictions/autoresonant-dielectric-rupture.md", "to sweep the driving laser frequency downward"), (kb + "vol4/simulation/ch15-autoresonant-breakdown/theory.md", "the PLL natively slides its drive frequency upwards")]
T = open(sys.argv[2], encoding="utf-8").read().replace("<<SOURCES>>", "\n".join("- `%s`:%d: %s" % (f, find(f, e), e if '"' in e else '"%s"' % e) for f, e in g)).replace("<<CLOCK>>", sys.argv[4]); assert "<<" not in T
fixed = [l for l in T.split("\n") if re.match(r'^- ([A-Z]\d+): "(.*)"\s*$', l)]
assert len(fixed) == 10 and all(l.count('"') == 2 for l in fixed), len(fixed)
open(sys.argv[1], "w", encoding="utf-8").write(T.rstrip("\n") + "\n"); print("written", len(T.split("\n")), "lines;", len(fixed), "fixed lines")
