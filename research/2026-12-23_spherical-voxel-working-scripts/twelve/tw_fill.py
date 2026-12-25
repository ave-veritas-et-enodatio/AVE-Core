"""Fills a note's template: the clock, the sources, and any @@NAME@@ whose figure is worked out by tw_figures.py. Every quoted line is looked up in the file it is quoted from.
Usage: tw_fill.py <repository root> <template> <out note> <clock> [<test note> <its commit>]"""
import glob, os, re, sys

root, template, out, clock = sys.argv[1:5]
rest = sys.argv[5:]
LIVING = "research/2026-12-23_spherical-voxel-effort_WHERE-IT-STANDS.md"
LINES = ["Q%d" % q for q in range(880, 888)]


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
GI = note("2026-12-25_if-a-port-takes-only-one-line-*_result.md")
DD = note("2026-12-24_with-a-partner-voxel-and-gap-can-be-exactly-alike-*_result.md")
listed = [
    (GI, "One round of the weak push ends one line of every strand at once (*standard*)."),
    (GI, "With $k$ lines to a port the bound is $4k$ strands."),
    (LIVING, "A node ends a proton with an electron. It has to be $10^8$ times weaker among the light waves"),
    (LIVING, "leaves a single lowest state that no turn of spin, label or strands changes, and any change costs 2.81 node strengths or more."),
    (LIVING, "May the vacuum have places where four strands end together, a quark strand from each of three and the electron's?"),
    (DD, r"a proton would live $4.7\times10^{18}$ years where it is known to live more than $2.4\times10^{34}$. So either they go only in threes, as known physics has it"),
    (LIVING, "a lone electron always sits beside an empty port:"),
]
if rest:
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import tw_figures
    values.update(tw_figures.values(root))
    values.update({"TEST NOTE": os.path.relpath(rest[0], root), "TEST COMMIT": rest[1]})
    before = dict(re.findall(r'^- (Q\d+): "([^"]*)"', open(rest[0], encoding="utf-8").read(), re.M))
    values.update({q: '- Frozen (%s): "%s"' % (q, line) for q, line in before.items()})
    listed += tw_figures.more_sources(note)
values["SOURCES"] = "\n".join(quote(*x) for x in listed)
for name, value in values.items():
    text = text.replace("@@" + name + "@@", str(value))
assert "@@" not in text, re.findall(r"@@[^@]*@@", text)
fixed = dict(re.findall(r'^- (?:Frozen \()?(Q\d+)\)?: "([^"]*)"', text, re.M))
assert sorted(fixed) == LINES, sorted(fixed)
if rest:                                                    # the lines have to stand in the result word for word as they were fixed
    assert before == fixed
open(out, "w", encoding="utf-8").write(text.rstrip("\n") + "\n")
print("written", out, len(text.split("\n")), "lines")
