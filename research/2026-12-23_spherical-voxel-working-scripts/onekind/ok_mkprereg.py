"""Writes the test note of the step that puts everything on one kind of voxel. Every source line is looked up in the file it is quoted from.
Usage: ok_mkprereg.py <out note> <template> <repository root> <clock>"""
import glob, os, re, sys

out, template, root, clock = sys.argv[1:5]


def find(path, excerpt):
    """The number of the first line of a file that holds the excerpt, bold marks left out."""
    lines = open(os.path.join(root, path), encoding="utf-8").read().split("\n")
    hits = [i + 1 for i, line in enumerate(lines) if excerpt in line.replace("**", "")]
    assert hits, (path, excerpt)
    return hits[0]


def one(pattern):
    """The one note on the branch that the pattern names."""
    hits = glob.glob(os.path.join(root, "research", pattern))
    assert len(hits) == 1, (pattern, hits)
    return os.path.relpath(hits[0], root)


NOTCH = one("2026-12-25_a-voxel-with-four-fixed-ports-and-half-a-unit-of-turning*_result.md")
FOUR = one("2026-12-24_four-alike-ports-balanced-against-the-voxels-own-store-give-one-electron*_result.md")
BOX = one("2026-12-24_the-voxel-as-a-black-box-open-to-one-mode*_result.md")
MINUS = one("2026-12-25_where-lines-break-by-themselves*_result.md")
LIVING = "research/2026-12-23_spherical-voxel-effort_WHERE-IT-STANDS.md"
SOURCES = [
    (NOTCH, "Put the chain on one medium: does a four-port net of voxels that turn like this still leave one light electron, and only one?"),
    (NOTCH, "The notch is put in, and the medium would rather do without."),
    (FOUR, "One electron, and no special direction."),
    (FOUR, "What is put in is a voxel with two inside states of opposite kind"),
    (FOUR, "Nothing holds the balance."),
    (BOX, "Then there is exactly one electron, alike in every direction, whatever is inside."),
    (MINUS, "Without the minus light stops."),
    (LIVING, "Fixed ports are the working model from here."),
    (LIVING, "holds for lines without a label only (question 120)."),
]

text = open(template, encoding="utf-8").read()
text = text.replace("<<SOURCES>>", "\n".join('- `%s`:%d: "%s"' % (f, find(f, e), e) for f, e in SOURCES))
text = text.replace("<<CLOCK>>", clock)
assert "<<" not in text
fixed = [line for line in text.split("\n") if re.match(r'^- (Q\d+): "(.*)"\s*$', line)]
assert [re.match(r"^- (Q\d+)", line).group(1) for line in fixed] == ["Q%d" % n for n in range(462, 471)]
assert all(line.count('"') == 2 for line in fixed)
open(out, "w", encoding="utf-8").write(text.rstrip("\n") + "\n")
print("written", len(text.split("\n")), "lines;", len(fixed), "fixed lines")
