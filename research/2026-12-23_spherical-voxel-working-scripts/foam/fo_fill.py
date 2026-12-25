"""Fills the result note's template: the clock, the sources, and any @@NAME@@ whose figure is worked out by fo_figures.py. Every quoted line is looked up in the file it is quoted from.
Usage: fo_fill.py <repository root> <template> <out note> <clock> <test note>"""
import os
import re
import sys

import fo_figures

root, template, out, clock, test = sys.argv[1:6]
LIVING = "research/2026-12-23_spherical-voxel-effort_WHERE-IT-STANDS.md"
LINES = ["Q%d" % q for q in range(1500, 1513)]


def quote(path, excerpt):
    """A source line: file, number of the first line that holds the excerpt, and the excerpt. Bold marks are left out."""
    lines = open(os.path.join(root, path), encoding="utf-8").read().replace("**", "").split("\n")
    hits = [i + 1 for i, line in enumerate(lines) if excerpt in line]
    assert hits, (path, excerpt)
    return '- `%s`:%d: "%s"' % (path, hits[0], excerpt)


SOURCES = [
    (LIVING, "What is put in. The three itself: the count works for any number of strands."),
    (LIVING, "They are the same four ports as in section 9HA,"),
    (LIVING, "120 degrees apart, and screening each other: yes, but in no direction in space."),
    (LIVING, "families, no more than ports times lanes. With three or four lanes that leaves exactly four strands, the electron and three partners, and so thirds."),
    (LIVING, "The voxel's four ports are not the four strands,"),
    (LIVING, r"$3.5\times10^{-29}$ m on the four-port net."),
]
text = open(template, encoding="utf-8").read()
values = {"CLOCK": clock, "TEST NOTE": os.path.relpath(test, root), "SOURCES": "\n".join(quote(*x) for x in SOURCES)}
values.update(fo_figures.values(root))
before = dict(re.findall(r'^- (Q\d+): "([^"]*)"', open(test, encoding="utf-8").read(), re.M))
values.update({q: '- Frozen (%s): "%s"' % (q, line) for q, line in before.items()})
for name, value in values.items():
    text = text.replace("@@" + name + "@@", str(value))
assert "@@" not in text, re.findall(r"@@[^@]*@@", text)
fixed = dict(re.findall(r'^- Frozen \((Q\d+)\): "([^"]*)"', text, re.M))
assert sorted(fixed) == sorted(LINES) and fixed == before     # word for word as they were fixed
open(out, "w", encoding="utf-8").write(text.rstrip("\n") + "\n")
print("written", out, len(text.split("\n")), "lines")
