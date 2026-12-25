"""Fills a note's template: the clock, the sources, and any @@NAME@@ whose figure is worked out by fp_figures.py. Every quoted line is looked up in the file it is quoted from.
Usage: fp_fill.py <repository root> <template> <out note> <clock> [<test note> <its commit>]"""
import glob, os, re, sys

root, template, out, clock = sys.argv[1:5]
rest = sys.argv[5:]
LIVING = "research/2026-12-23_spherical-voxel-effort_WHERE-IT-STANDS.md"
LINES = ["Q%d" % q for q in range(772, 779)]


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
    (note("2026-12-25_can-the-boundary-between-voxel-and-gap-carry-thirds*_prereg.md"), "If it’s perfectly collimated flux because that’s all that can fit…"),
    (LIVING, "3 ports map to 1? Like Kirchhoff current law"),
    (LIVING, "From having all four ports blocked, and that is from four neighbors"),
    (LIVING, "Why four?"),
    (LIVING, "Five and seven would do as well."),
    (note("2026-12-25_the-weak-push-takes-hold-of-a-label*_result.md"), "Label and spin can only add to nought among an even number of waves."),
    (note("2026-12-25_the-weak-push-takes-hold-of-a-label*_result.md"), "Then a small term may join the electron's left half to the proton's and take both away."),
    (note("2026-12-25_several-lines-on-every-contact*_result.md"), "1/137 asks for at least 41 lanes on a contact of the cubic net, 50 on the four-port net and 64 on the three-port net"),
    (note("2026-12-25_an-electrons-charge-is-a-voltage*_result.md"), "The start is the strength where the strengths meet, 1/38.6 at"),
]
if rest:
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import fp_figures
    values.update(fp_figures.values(root))
    values.update({"TEST NOTE": os.path.relpath(rest[0], root), "TEST COMMIT": rest[1]})
    listed += fp_figures.more_sources(note)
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
