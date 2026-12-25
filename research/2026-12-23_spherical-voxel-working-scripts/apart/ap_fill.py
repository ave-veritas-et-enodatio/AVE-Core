"""Fills a note's template: the clock, the sources, and any @@NAME@@ whose figure is worked out by ap_figures.py. Every quoted line is looked up in the file it is quoted from.
Usage: ap_fill.py <repository root> <template> <out note> <clock> [<test note> <its commit>]"""
import glob, os, re, sys

root, template, out, clock = sys.argv[1:5]
rest = sys.argv[5:]
LIVING = "research/2026-12-23_spherical-voxel-effort_WHERE-IT-STANDS.md"
LINES = ["Q%d" % q for q in range(754, 763)]


def note(pattern):
    """The one file on the branch that the pattern names."""
    hits = glob.glob(os.path.join(root, "research", pattern))
    assert len(hits) == 1, (pattern, hits)
    return os.path.relpath(hits[0], root)


def quote(path, excerpt):
    """A source line: file, number of the first line that holds the excerpt, and the excerpt. Bold marks are left out."""
    lines = open(os.path.join(root, path), encoding="utf-8").read().replace("**", "").split("\n")
    hits = [i + 1 for i, line in enumerate(lines) if excerpt in line]
    assert hits, (path, excerpt)
    return '- `%s`:%d: "%s"' % (path, hits[0], excerpt)


text = open(template, encoding="utf-8").read()
values = {"CLOCK": clock}
listed = [
    (LIVING, "What does standard physics say that we aren’t looking at through a physical vacuum lens?"),
    (LIVING, "The strands alone give light 22 of its 115."),
    (note("2026-12-25_line-ends-without-a-twist*_result.md"), "a twist on the wire that the vacuum has grounded, one whole step below ground."),
    (note("2026-12-25_an-electron-is-two-weightless-waves*_result.md"), "The left half carries weak charge and the right half carries none."),
    (note("2026-12-25_an-electrons-charge-is-a-voltage*_result.md"), "Can you do circuit analysis on this?"),
]
if rest:
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import ap_figures
    values.update(ap_figures.values(root))
    values.update({"TEST NOTE": os.path.relpath(rest[0], root), "TEST COMMIT": rest[1]})
    listed += ap_figures.more_sources(note)
values["SOURCES"] = "\n".join(quote(*x) for x in listed)
for name, value in values.items():
    text = text.replace("@@" + name + "@@", str(value))
assert "@@" not in text, re.findall(r"@@[^@]*@@", text)
fixed = dict(re.findall(r'^- (?:Frozen \()?(Q\d+)\)?: "([^"]*)"', text, re.M))
assert sorted(fixed) == LINES, sorted(fixed)
if rest:                                                    # the lines have to stand in the result word for word as they were fixed
    before = dict(re.findall(r'^- (Q\d+): "([^"]*)"', open(rest[0], encoding="utf-8").read(), re.M))
    assert before == fixed
open(out, "w", encoding="utf-8").write(text.rstrip("\n") + "\n")
print("written", out, len(text.split("\n")), "lines")
