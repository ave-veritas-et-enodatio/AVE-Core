"""Fills the two result notes' templates: the clock, the sources, and any @@NAME@@ whose figure is worked out by od_figures.py. Every quoted line is looked up in the file it is quoted from.
Usage: od_fill.py <side or tools> <repository root> <out note> <clock> <test note>"""
import os
import re
import sys

import od_figures

which, root, out, clock, test = sys.argv[1:6]
HERE = os.path.dirname(os.path.abspath(__file__))
LIVING = "research/2026-12-23_spherical-voxel-effort_WHERE-IT-STANDS.md"
LINES = {"side": ["Q%d" % q for q in range(1513, 1525) if q != 1517], "tools": ["Q%d" % q for q in range(1525, 1530)]}[which]


def quote(path, excerpt):
    """A source line: file, number of the first line that holds the excerpt, and the excerpt. Bold marks are left out."""
    lines = open(os.path.join(root, path), encoding="utf-8").read().replace("**", "").split("\n")
    hits = [i + 1 for i, line in enumerate(lines) if excerpt in line]
    assert hits, (path, excerpt)
    return '- `%s`:%d: "%s"' % (path, hits[0], excerpt)


SOURCES = {"side": [
    (LIVING, "Nothing here holds the thirds in."),
    (LIVING, "It pulls against one potential to a voxel,"),
    (LIVING, "Our four ports are then the four seams at a corner."),
    (LIVING, r"$3.5\times10^{-29}$ m on the four-port net."),
    (LIVING, "if voxels flow, their walls have no pull of their own"),
    (LIVING, "Light sits in the walls."),
], "tools": [
    (LIVING, "An electron is then an end with its three sides alike, and a quark has one side odd,"),
    (LIVING, "A field that turns about the seam reaches its three voxels a third of a cycle apart, as the magnet in a generator does."),
    (LIVING, "120 degrees apart, and screening each other: yes, but in no direction in space."),
]}[which]
text = open(os.path.join(HERE, "od_note_%s.txt" % which), encoding="utf-8").read()
values = {"CLOCK": clock, "TEST NOTE": os.path.relpath(test, root), "SOURCES": "\n".join(quote(*x) for x in SOURCES)}
values.update(getattr(od_figures, which)(root))
before = dict(re.findall(r'^- (Q\d+)(?: \([^)]*\))?: "([^"]*)"', open(test, encoding="utf-8").read(), re.M))
values.update({q: '- Frozen (%s): "%s"' % (q, line) for q, line in before.items()})
for name, value in values.items():
    text = text.replace("@@" + name + "@@", str(value))
assert "@@" not in text, re.findall(r"@@[^@]*@@", text)
fixed = dict(re.findall(r'^- Frozen \((Q\d+)\): "([^"]*)"', text, re.M))
assert sorted(fixed) == sorted(LINES) and fixed == before     # word for word as they were fixed
open(out, "w", encoding="utf-8").write(text.rstrip("\n") + "\n")
print("written", out, len(text.split("\n")), "lines")
