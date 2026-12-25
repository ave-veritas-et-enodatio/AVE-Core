"""Fills a note's template: the clock, the sources, and any @@NAME@@ whose figure is worked out by ca_figures.py. Every quoted line is looked up in the file it is quoted from.
Usage: ca_fill.py <repository root> <template> <out note> <clock> [<test note> <its commit>]"""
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
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import ca_figures; values.update(ca_figures.values(root)); values.update({"TEST NOTE": os.path.relpath(rest[0], root), "TEST COMMIT": rest[1]})
listed = [(LIVING, "a third has to sit at the end of a line"), (LIVING, "four ports can be joined in pairs in just three ways, all alike"), (LIVING, "One odd makes sense, 3"), (note("2026-12-24_four-alike-ports-balanced-against*_result.md"), "| the sea's added electric answer | 0.005388 | 0.006727 | 0.007977 | 0.009159 | 0.010296 |"), (note("2026-12-25_several-lines-on-every-contact*_result.md"), "They shift the cost of a line's end by 0.033 in voxels and 0.039 in gaps, where 0.5 is allowed."), ("research/2026-08-24_theta-route3-balanced-polyphase_result.md", "N is not selected by charge integrality.")]
if rest: listed += ca_figures.more_sources(note)
values["SOURCES"] = "\n".join(quote(*x) for x in listed)
for name, value in values.items(): text = text.replace("@@" + name + "@@", str(value))
assert "@@" not in text, re.findall(r"@@[^@]*@@", text)
fixed = dict(re.findall(r'^- (?:Frozen \()?(Q\d+)\)?: "([^"]*)"', text, re.M)); assert sorted(fixed) == ["Q%d" % q for q in range(718, 727)], sorted(fixed)
if rest:                                                                                          # the lines have to stand in the result word for word as they were fixed
    before = dict(re.findall(r'^- (Q\d+): "([^"]*)"', open(rest[0], encoding="utf-8").read(), re.M)); assert before == fixed
open(out, "w", encoding="utf-8").write(text.rstrip("\n") + "\n"); print("written", out, len(text.split("\n")), "lines")
