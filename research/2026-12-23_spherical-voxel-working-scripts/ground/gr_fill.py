"""Fills a note's template: the clock, the sources, and any @@NAME@@ whose figure is worked out by gr_figures.py. Every quoted line is looked up in the file it is quoted from.
Usage: gr_fill.py <repository root> <template> <out note> <clock> [<test note> <its commit>]"""
import glob, os, re, sys

root, template, out, clock = sys.argv[1:5]; rest = sys.argv[5:]


def note(pattern):
    """The one file on the branch that the pattern names."""
    hits = glob.glob(os.path.join(root, "research", pattern)); assert len(hits) == 1, (pattern, hits); return os.path.relpath(hits[0], root)


def quote(path, excerpt):
    """A source line: file, number of the first line that holds the excerpt, and the excerpt. Bold marks are left out."""
    lines = open(os.path.join(root, path), encoding="utf-8").read().replace("**", "").split("\n"); hits = [i + 1 for i, line in enumerate(lines) if excerpt in line]; assert hits, (path, excerpt); return '- `%s`:%d: "%s"' % (path, hits[0], excerpt)


text = open(template, encoding="utf-8").read(); LIVING = "research/2026-12-23_spherical-voxel-effort_WHERE-IT-STANDS.md"
values = {"CLOCK": clock}
if rest:
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import gr_figures; values.update(gr_figures.values(root)); values.update({"TEST NOTE": os.path.relpath(rest[0], root), "TEST COMMIT": rest[1]})
listed = [(LIVING, "continuous. And for a soliton to form, it would have to be a discontinuity in that. Something has"), (LIVING, "that light stays free. In step across the ports everywhere it would be one superconductor and"), (LIVING, "Can you do circuit analysis on this?"), (note("2026-12-25_where-lines-break-by-themselves*_result.md"), "With the minus, light would stop only if two like ends on one grain pulled together with a strength of 7.3 and 9.7."), (note("2026-12-25_an-electron-and-a-quark-can-be-the-same-thing*_result.md"), "$+0.375$ on one strand, $-0.625$ on different strands in the odd combination.")]
if rest: listed += gr_figures.more_sources(note)
values["SOURCES"] = "\n".join(quote(*x) for x in listed)
for name, value in values.items(): text = text.replace("@@" + name + "@@", str(value))
assert "@@" not in text, re.findall(r"@@[^@]*@@", text)
fixed = dict(re.findall(r'^- (?:Frozen \()?(Q\d+)\)?: "([^"]*)"', text, re.M)); assert sorted(fixed) == ["Q%d" % q for q in range(737, 745)], sorted(fixed)
if rest:                                                                                          # the lines have to stand in the result word for word as they were fixed
    before = dict(re.findall(r'^- (Q\d+): "([^"]*)"', open(rest[0], encoding="utf-8").read(), re.M)); assert before == fixed
open(out, "w", encoding="utf-8").write(text.rstrip("\n") + "\n"); print("written", out, len(text.split("\n")), "lines")
