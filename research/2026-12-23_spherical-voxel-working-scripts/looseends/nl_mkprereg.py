"""Fills the places of the test note: the clock, and the quotes from the living document with their line numbers.
Usage: nl_mkprereg.py <repository root> <clock> <out>"""
import os, sys

root, clock, out = sys.argv[1:4]
HERE = os.path.dirname(os.path.abspath(__file__))
LIVE = "research/2026-12-23_spherical-voxel-effort_WHERE-IT-STANDS.md"
quotes = ["- **It cannot be the whole answer in nature.**",
          "- **Half a unit of spin for every quark and lepton.** The pairs leave one thing over that nothing can undo: whether the number of ends is odd or even.",
          "- **Why voxels have to let go of lines at all.** If they never did, the number of line ends would have a light of its own, and tests on falling bodies leave no room for one (*published*).",
          "Let some loads cross without turning anything. They run in step, and the vacuum is filled with",
          "With 5, 6, 7 or 9 charges on the five",
          "But odd rings, which a foam has and our net has not, then count a quarter of a turn, left or right, unless each crossing counts one itself."]
lines = open(os.path.join(root, LIVE), encoding="utf-8").read().split("\n")
rows = ['- `%s`:%d: "%s"' % (LIVE, next(i + 1 for i, l in enumerate(lines) if q in l), q[2:] if q.startswith("- ") else q) for q in quotes]
t = open(os.path.join(HERE, "nl_prereg_template.txt"), encoding="utf-8").read()
t = t.replace("<<CLOCK>>", clock).replace("<<QUOTES>>", "\n".join(rows))
assert "<<" not in t and "\u2014" not in t and "\u2013" not in t
open(out, "w", encoding="utf-8").write(t)
