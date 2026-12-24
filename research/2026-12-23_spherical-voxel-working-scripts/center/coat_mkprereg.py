"""Writes the test note of the step on one superconducting coat with a break in it.
Usage: coat_mkprereg.py <out note> <template> <repository root> <clock>"""
import os, sys, re, glob
root = sys.argv[3]
def find(f, exc):
    L = open(os.path.join(root, f), encoding="utf-8").read().split("\n"); h = [i + 1 for i, l in enumerate(L) if exc in l.replace("**", "")]; assert h, (f, exc); return h[0]
E = "research/2026-12-22_electrical-review-of-the-contact-pattern-medium_note.md"
g = [(E, "| spread state / in-step state | insulating / superconducting state of the array"), (E, "Light is free and Coulomb's law holds. So the vacuum is not in step."), (E, "| $\\sqrt{J/\\rho}$ | plasma frequency: light's rest frequency in the in-step state")]
s = ["Carried from the branch:", ""] + ['- `%s`:%d: "%s"' % (f, find(f, e), e) for f, e in g]
T = open(sys.argv[2], encoding="utf-8").read().replace("<<SOURCES>>", "\n".join(s).rstrip()).replace("<<CLOCK>>", sys.argv[4]); assert "<<" not in T
fixed = [l for l in T.split("\n") if re.match(r'^- ([A-Z]\d+): "(.*)"\s*$', l)]
assert len(fixed) == 4 and all(l.count('"') == 2 for l in fixed), len(fixed)
open(sys.argv[1], "w", encoding="utf-8").write(T + "\n"); print("written", len(T.split("\n")), "lines;", len(fixed), "fixed lines")
