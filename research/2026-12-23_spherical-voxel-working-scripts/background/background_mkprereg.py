"""Writes the test note of the step on what holds the background.
Usage: background_mkprereg.py <out note> <template> <repository root> <clock>"""
import os, sys, re
root = sys.argv[3]
def find(f, exc):
    L = open(os.path.join(root, f), encoding="utf-8").read().split("\n"); h = [i + 1 for i, l in enumerate(L) if exc in l]; assert len(h) >= 1, (f, exc); return h[0]
R = "research/"
HR = R + "2026-12-23_both-hands-at-one-level-found-on-simple-cubic-diamond-and-face-centred-with-half-a-turn-through-their-rings-not-on-our-net-whose-hand-sets-the-two-hands-apart_result.md"
PR = R + "2026-12-23_a-phase-in-the-link-a-phase-with-a-real-link-parts-the-two-copies-on-simple-cubic-and-diamond-by-a-rule-of-sum-and-difference-the-phase-must-sit-off-the-contacts-and-the-ratio-is-a-dial_result.md"
g = [(HR, "| (a) hop that makes the cone's speed light's, in $\\hbar c/d$ | 0.5000 | 0.8660 | 0.3536 |"), (HR, "| (b) units to a sphere in the filled sea, one-state unit | 1/2 | 1/4 or 3/4 | 1/2 |"),
     (PR, "5. **The phase must sit off the contacts.** A phase on the contacts themselves has no")]
src = ["Carried from the branch:", ""] + ['- `%s`:%d: "%s"' % (f, find(f, e), e.replace("**", "")) for f, e in g]
T = open(sys.argv[2], encoding="utf-8").read().replace("<<SOURCES>>", "\n".join(src)).replace("<<CLOCK>>", sys.argv[4]); assert "<<" not in T
fixed = [l for l in T.split("\n") if re.match(r'^- ([A-Z]\d+): "(.*)"\s*$', l)]
assert len(fixed) == 6 and all(l.count('"') == 2 for l in fixed)
open(sys.argv[1], "w", encoding="utf-8").write(T); print("written", len(T.split("\n")), "lines;", len(fixed), "fixed lines")
