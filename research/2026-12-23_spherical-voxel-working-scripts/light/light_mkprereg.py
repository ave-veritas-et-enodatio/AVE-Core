"""Writes the test note of the step on whether light would notice the circulation.
Usage: light_mkprereg.py <out note> <template> <repository root> <clock>"""
import os, sys, re
root = sys.argv[3]
def find(f, exc):
    L = open(os.path.join(root, f), encoding="utf-8").read().split("\n"); h = [i + 1 for i, l in enumerate(L) if exc in l]; assert len(h) >= 1, (f, exc); return h[0]
R = "research/"
PR = R + "2026-12-23_a-phase-in-the-link-a-phase-with-a-real-link-parts-the-two-copies-on-simple-cubic-and-diamond-by-a-rule-of-sum-and-difference-the-phase-must-sit-off-the-contacts-and-the-ratio-is-a-dial_result.md"
SA = R + "2026-12-22_contact-pattern-medium-one-angle-on-each-sphere_result.md"
HR = R + "2026-12-23_both-hands-at-one-level-found-on-simple-cubic-diamond-and-face-centred-with-half-a-turn-through-their-rings-not-on-our-net-whose-hand-sets-the-two-hands-apart_result.md"
groups = [
 [(PR, "2. **The rule is sum and difference.** For a real part of size $|A|$ and a part with a"),
  (None, "5. **The phase must sit off the contacts.** A phase on the contacts themselves has no"),
  (None, "So on diamond the gap between the fourth and fifth levels is closed over a narrow band")],
 [(SA, "$-\\tfrac12J\\,(e^{ib} + e^{-ib})$, and $e^{ib_{ij}}$ raises $n_i$ by one, lowers $n_j$ by one,")],
 [(HR, "| (a) hop that makes the cone's speed light's, in $\\hbar c/d$ | 0.5000 | 0.8660 | 0.3536 |")],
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
fixed = [l for l in T.split("\n") if re.match(r'^- ([A-Z]\d+): "(.*)"\s*$', l)]
assert len(fixed) == 7, len(fixed)
for l in fixed: assert l.count('"') == 2, l[:40]
open(sys.argv[1], "w", encoding="utf-8").write(T); print("written", len(T.split("\n")), "lines;", len(fixed), "fixed lines")
