"""Writes the test note of the step on a phase in the link.
Usage: phase_mkprereg.py <out note> <template> <repository root> <clock>"""
import os, sys
root = sys.argv[3]
def find(f, exc):
    L = open(os.path.join(root, f), encoding="utf-8").read().split("\n"); h = [i + 1 for i, l in enumerate(L) if exc in l]; assert len(h) >= 1, (f, exc); return h[0]
R = "research/"
LR = R + "2026-12-23_linking-the-two-hands-a-ripple-gives-a-rest-rate-on-simple-cubic-and-diamond-and-holds-the-two-copies-equal-on-our-two-nets-only-an-uneven-link-does_result.md"
HR = R + "2026-12-23_both-hands-at-one-level-found-on-simple-cubic-diamond-and-face-centred-with-half-a-turn-through-their-rings-not-on-our-net-whose-hand-sets-the-two-hands-apart_result.md"
LP = R + "2026-12-23_linking-the-two-hands-on-simple-cubic-diamond-and-our-own-two-nets-what-counts-as-a-link-and-as-a-rest-rate-and-the-tests_prereg.md"
groups = [
 [(LR, "**SIMPLE CUBIC: LINK FOUND AND THE COPIES ARE HELD EQUAL. DIAMOND: LINK FOUND AND THE"),
  (None, "**The four clean links** (*added after*, as a description). The level alternating between"),
  (None, "**The copies** (J2, J3). The largest miss of an anticommutator from a multiple of the"),
  (None, "**Clean links exist** (J4b, open beforehand). Each family alone holds four. The clean"),
  (None, "30. **The second copy weighs the same under every real link. A count against those nets,")],
 [(HR, "H3 simple cubic with half a turn through every square (expected to hold; known beforehand, can hardly fail)")],
 [(LP, "- **D5. Three parts of $W$**, each found by projection in the space of matrices of that"),
  (None, "- **D7. The copies differ** if $m_1\\ne m_2$. For a family of clean links this is")],
]
src = []
for n, g in enumerate(groups, 1):
    src.append("Sources %d:" % n); src.append(""); last = None
    for f, exc in g:
        q = exc.strip().replace("**", "").replace('"', '\\"')
        if f is None: f = last; src.append('- same file :%d: "%s"' % (find(f, exc), q))
        else: src.append('- `%s`:%d: "%s"' % (f, find(f, exc), q))
        last = f
    src.append("")
T = open(sys.argv[2], encoding="utf-8").read()
assert "<<SOURCES>>" in T; T = T.replace("<<SOURCES>>", "\n".join(src).rstrip()).replace("<<CLOCK>>", sys.argv[4]); assert "<<" not in T
import re
fixed = [l for l in T.split("\n") if re.match(r'^- ([A-Z]\d+): "(.*)"\s*$', l)]
assert len(fixed) == 12, len(fixed)
for l in fixed: assert l.count('"') == 2, l[:40]
open(sys.argv[1], "w", encoding="utf-8").write(T); print("written", len(T.split("\n")), "lines;", len(fixed), "fixed lines")
