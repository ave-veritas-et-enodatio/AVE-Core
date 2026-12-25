"""Fills a note's template: the clock, the sources, and any @@NAME@@ whose figure is worked out by fl_figures.py. Every quoted line is looked up in the file it is quoted from.
Usage: fl_fill.py <repository root> <template> <out note> <clock> [<test note> <its commit>]"""
import glob, os, re, sys

root, template, out, clock = sys.argv[1:5]; rest = sys.argv[5:]


def note(pattern):
    """The one file on the branch that the pattern names."""
    hits = glob.glob(os.path.join(root, "research", pattern)); assert len(hits) == 1, (pattern, hits); return os.path.relpath(hits[0], root)


def quote(path, excerpt):
    """A source line: file, number of the first line that holds the excerpt, and the excerpt. Bold marks are left out."""
    lines = open(os.path.join(root, path), encoding="utf-8").read().replace("**", "").split("\n"); hits = [i + 1 for i, line in enumerate(lines) if excerpt in line]; assert hits, (path, excerpt); return '- `%s`:%d: "%s"' % (path, hits[0], excerpt)


text = open(template, encoding="utf-8").read(); LIVING = "research/2026-12-23_spherical-voxel-effort_WHERE-IT-STANDS.md"; LAST = note("2026-12-25_whole-units-give-exact-thirds*_result.md")
values = {"CLOCK": clock}
if rest:
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import fl_figures; values.update(fl_figures.values(root)); values.update({"TEST NOTE": os.path.relpath(rest[0], root), "TEST COMMIT": rest[1]})
listed = [(LAST, "Does it keep its thirds when nothing outside it is in order?"), (LAST, "If either fails the picture is out, because a proton knows no direction and the pion exists."), (LAST, "On a flat layer with edges along the rows no patch has just one corner of each kind."), (LIVING, "I meant that photons on such ride the surface of the voxels"), (LIVING, "With like contacts a net with no order is fog"), (note("2026-12-25_data-sheet-of-the-working-medium*_note.md"), "| The electron's weight, in $v/R$ | $5.5\\times10^{-16}$ |"), (note("2026-12-25_do-light-and-the-one-light-electron-survive*_prereg.md"), "coming to rest does not clear the fog")]
if rest: listed += fl_figures.more_sources(note)
values["SOURCES"] = "\n".join(quote(*x) for x in listed)
for name, value in values.items(): text = text.replace("@@" + name + "@@", str(value))
assert "@@" not in text, re.findall(r"@@[^@]*@@", text)
fixed = dict(re.findall(r'^- (?:Frozen \()?(Q\d+)\)?: "([^"]*)"', text, re.M)); assert sorted(fixed) == ["Q%d" % q for q in range(712, 718)], sorted(fixed)
if rest:                                                                                          # the lines have to stand in the result word for word as they were fixed
    before = dict(re.findall(r'^- (Q\d+): "([^"]*)"', open(rest[0], encoding="utf-8").read(), re.M)); assert before == fixed
open(out, "w", encoding="utf-8").write(text.rstrip("\n") + "\n"); print("written", out, len(text.split("\n")), "lines")
