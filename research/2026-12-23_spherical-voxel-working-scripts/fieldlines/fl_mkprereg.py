"""Fills the places of the test note: the clock, and the quotes from the living document with their line numbers.
Usage: fl_mkprereg.py <repository root> <clock> <out>"""
import os, sys

root, clock, out = sys.argv[1:4]
HERE = os.path.dirname(os.path.abspath(__file__))
LIVE = "research/2026-12-23_spherical-voxel-effort_WHERE-IT-STANDS.md"
quotes = ["- **Against it.** The pointer, its click-stop and the grip are put in, and what makes them is not known.",
          "- **Yes, for the voxel.** Half a unit of turning need not be put in.",
          "one rule gives both: *one full twist in a line counts minus.*",
          "- **Light does not notice.** An empty medium has the same levels with the rule and without it.",
          "The latch is the whole number of lines that leave a closed surface round the electron. No move inside changes it",
          "1/137 means that the number of lines on any contact jitters by about three",
          "If light's line is nothing but its loads, a contact holds no lines",
          "What does standard physics say that we aren’t looking at through a physical vacuum lens?"]
lines = open(os.path.join(root, LIVE), encoding="utf-8").read().split("\n")
rows = ['- `%s`:%d: "%s"' % (LIVE, next(i + 1 for i, l in enumerate(lines) if q in l), q.lstrip("- ")) for q in quotes]
t = open(os.path.join(HERE, "fl_prereg_template.txt"), encoding="utf-8").read()
t = t.replace("<<CLOCK>>", clock).replace("<<QUOTES>>", "\n".join(rows))
assert "<<" not in t and "\u2014" not in t
open(out, "w", encoding="utf-8").write(t)
