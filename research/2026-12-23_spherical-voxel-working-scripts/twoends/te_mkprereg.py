"""Fills the places of the test note: the clock, and the quotes from the branch with their line numbers.
Usage: te_mkprereg.py <repository root> <clock> <out>"""
import os, sys

root, clock, out = sys.argv[1:4]
HERE = os.path.dirname(os.path.abspath(__file__))
LIVE = "research/2026-12-23_spherical-voxel-effort_WHERE-IT-STANDS.md"
LAST = "research/2026-12-25_the-line-that-neutrons-and-neutrinos-end-is-there-already-every-quark-electron-and-neutrino-is-one-loose-end-and-the-vacuum-may-let-go-of-lines-in-even-numbers-only_result.md"
quotes = [(LIVE, "*So no saving of energy picks the minus or the half unit.*"),
          (LIVE, "is why the strands' ring currents should carry the rule (question 144)."),
          (LIVE, "The condition:* two charges that change places on one and the same voxel have to count minus already."),
          (LIVE, "Coils, capacitors and gyrators alone, as what makes a charge whole | **No.** They pass any amount"),
          (LAST, "For light's own lines that is out, because an electron has no magnetic pole.")]
rows = []
for f, q in quotes:
    lines = open(os.path.join(root, f), encoding="utf-8").read().split("\n")
    rows.append('- `%s`:%d: "%s"' % (f, next(i + 1 for i, l in enumerate(lines) if q in l), q.strip("*").replace("*", "")))
t = open(os.path.join(HERE, "te_prereg_template.txt"), encoding="utf-8").read()
t = t.replace("<<CLOCK>>", clock).replace("<<QUOTES>>", "\n".join(rows))
assert "<<" not in t and "\u2014" not in t and "\u2013" not in t
open(out, "w", encoding="utf-8").write(t)
