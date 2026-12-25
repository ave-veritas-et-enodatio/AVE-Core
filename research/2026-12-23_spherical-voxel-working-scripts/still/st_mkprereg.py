"""Writes the test note of the step on the hard-to-shake boundary. Every source line is looked up in the file it is quoted from.
Usage: st_mkprereg.py <out note> <template> <repository root> <clock>"""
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


LAST = one("2026-12-25_the-boundarys-own-shaking*_result.md")
MOVE = one("2026-12-23_do-the-spheres-move*_note.md")
SOURCES = [
    (LAST, "If the net holds the voxels and not the gaps, the shaking pushes the voxels to swell a little, all the time."),
    (LAST, "The electron falls behind by 1 to 2 times its own weight in units of"),
    (LAST, "So stiff a boundary has a yield point."),
    (LAST, "Something has to forbid that and still let the two sides move differently."),
    (MOVE, "Do the spheres move? Question mark."),
    (MOVE, "A. The centres never move."),
    (MOVE, "C. It depends on how heavy the centres are."),
    (one("2026-12-24_nothing-in-the-matched-surface-ties*_result.md"), "light of 1.1 PeV arriving at all allows about $4\\times10^{-19}$"),
    (one("2026-12-24_with-a-partner-voxel-and-gap*_result.md"), "One bend is not enough."),
]

text = open(template, encoding="utf-8").read()
text = text.replace("<<SOURCES>>", "\n".join('- `%s`:%d: "%s"' % (f, find(f, e), e) for f, e in SOURCES))
text = text.replace("<<CLOCK>>", clock)
assert "<<" not in text
fixed = [line for line in text.split("\n") if re.match(r'^- (Q\d+): "(.*)"\s*$', line)]
assert [re.match(r"^- (Q\d+)", line).group(1) for line in fixed] == ["Q%d" % n for n in range(544, 550)]
assert all(line.count('"') == 2 for line in fixed)
open(out, "w", encoding="utf-8").write(text.rstrip("\n") + "\n")
print("written", len(text.split("\n")), "lines;", len(fixed), "fixed lines")
