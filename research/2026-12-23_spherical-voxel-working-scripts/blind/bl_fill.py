"""Fills a note's template: the clock, the sources, and any @@NAME@@ whose figure is worked out by bl_figures.py. Every quoted line is looked up in the file it is quoted from.
Usage: bl_fill.py <repository root> <template> <out note> <clock> [<test note> <its commit>]"""
import glob, os, re, sys

root, template, out, clock = sys.argv[1:5]
rest = sys.argv[5:]
LIVING = "research/2026-12-23_spherical-voxel-effort_WHERE-IT-STANDS.md"
LINES = ["Q%d" % q for q in range(888, 896)]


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
GL = note("2026-12-25_a-hydrogen-atom-lasts-because-lines-end-only-twelve-at-a-time-*_result.md")
listed = [
    (GL, "What is not shown is why a voxel would let go of twelve and never of four."),
    (GL, "a node that treats all twelve kinds alike, as the weak push does."),
    (GL, "That cheapest change is one set too many or too few,"),
    (LIVING, "Does a voxel let go of lines only when every place on it is taken?"),
    (LIVING, "The loose end of one line, and so is a quark. A contact has four strands. An end on one of three"),
    (LIVING, "leaves a single lowest state that no turn of spin, label or strands changes, and any change costs 2.81 node strengths or more."),
    (LIVING, "A lead, not worked.** On the same net, published work on real materials has a charge whose spin steers".replace("**", "")),
    (LIVING, r"than $2.1\times10^{-29}$ m on our net and $3.5\times10^{-29}$ m on the four-port net."),
]
if rest:
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import bl_figures
    values.update(bl_figures.values(root))
    values.update({"TEST NOTE": os.path.relpath(rest[0], root), "TEST COMMIT": rest[1]})
    before = dict(re.findall(r'^- (Q\d+): "([^"]*)"', open(rest[0], encoding="utf-8").read(), re.M))
    values.update({q: '- Frozen (%s): "%s"' % (q, line) for q, line in before.items()})
    listed += bl_figures.more_sources(note)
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
