"""Writes the test note of the step on a line as a two-wire pair. Every source line is looked up in the file it is quoted from.
Usage: tw_mkprereg.py <out note> <template> <repository root> <clock>"""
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


LINK = one("2026-12-24_half-spin-and-exclusion-both-come-from-one*_result.md")
ROWS = one("2026-12-24_a-row-of-touching-voxels-that-turn-in-whole-units*_result.md")
LIVING = "research/2026-12-23_spherical-voxel-effort_WHERE-IT-STANDS.md"
SOURCES = [
    (LINK, "Thicken a line within the surface and it is a ribbon."),
    (LINK, "It is a second yes or no: whether running time backward twice counts minus for an end."),
    (LINK, "One sign serves for both only if a line is nothing but a strip"),
    (ROWS, "Running time backward swaps the two edges. That is the strip turned over, half a twist."),
    (ROWS, "a strip that lies flat on the surface cannot turn over without leaving it."),
    (LIVING, "What ties an electron's spin to its motion?"),
    (LIVING, "Anything common mode vs differential mode we could apply here?"),
    (LIVING, "Trading voxels for gaps turns every level into its opposite"),
    (LIVING, "May a voxel's surface have a thickness, so that a wave can sit at a depth in it?"),
]

text = open(template, encoding="utf-8").read()
text = text.replace("<<SOURCES>>", "\n".join('- `%s`:%d: "%s"' % (f, find(f, e), e) for f, e in SOURCES))
text = text.replace("<<CLOCK>>", clock)
assert "<<" not in text
fixed = [line for line in text.split("\n") if re.match(r'^- (Q\d+): "(.*)"\s*$', line)]
assert [re.match(r"^- (Q\d+)", line).group(1) for line in fixed] == ["Q%d" % n for n in range(422, 429)]
assert all(line.count('"') == 2 for line in fixed)
open(out, "w", encoding="utf-8").write(text.rstrip("\n") + "\n")
print("written", len(text.split("\n")), "lines;", len(fixed), "fixed lines")
