"""Writes the test note of the step on new voxels that start in every gap and push. Every source line is looked up in the file it is quoted from.
Usage: fr_mkprereg.py <out note> <template> <repository root> <clock>"""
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


END = one("2026-12-25_an-end-that-reaches-into-voxel-and-gap*_result.md")
MINUS = one("2026-12-25_where-lines-break-by-themselves*_result.md")
PUSH = one("2026-12-24_a-steady-one-sided-push*_result.md")
HOLD = one("2026-12-24_a-pot-at-the-boil*_result.md")
FLOW = one("2026-12-25_a-vacuum-that-flows*_result.md")
LIVING = "research/2026-12-23_spherical-voxel-effort_WHERE-IT-STANDS.md"
SOURCES = [
    (LIVING, "that pressure of another one starting to form could always be there."),
    (LIVING, "around the expansion of the universe. And if the way that the new voxels are being permutated throughout the material could"),
    (LIVING, "the vacuum. What if they don't, and it's just the boundary conditions that differ?"),
    (LIVING, "What makes an end of a line cost less than nothing on one side of the surface?"),
    (END, "What new voxels could do is tip the cost."),
    (END, "three more waves come only where an end costs −2.6"),
    (MINUS, "The breaking is put in."),
    (PUSH, "Nothing tells a voxel from a gap."),
    (PUSH, "A voxel that keeps trying to form *in a gap* pushes on one side"),
    (HOLD, "every new voxel has to arrive with its own gap"),
    (FLOW, "It resists no flow anywhere"),
]

text = open(template, encoding="utf-8").read()
text = text.replace("<<SOURCES>>", "\n".join('- `%s`:%d: "%s"' % (f, find(f, e), e) for f, e in SOURCES))
text = text.replace("<<CLOCK>>", clock)
assert "<<" not in text
fixed = [line for line in text.split("\n") if re.match(r'^- (Q\d+): "(.*)"\s*$', line)]
assert [re.match(r"^- (Q\d+)", line).group(1) for line in fixed] == ["Q%d" % n for n in range(445, 453)]
assert all(line.count('"') == 2 for line in fixed)
open(out, "w", encoding="utf-8").write(text.rstrip("\n") + "\n")
print("written", len(text.split("\n")), "lines;", len(fixed), "fixed lines")
