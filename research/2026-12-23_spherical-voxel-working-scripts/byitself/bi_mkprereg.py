"""Writes the test note of the step on whether exclusion comes by itself. Every source line is looked up in the file it is quoted from.
Usage: bi_mkprereg.py <out note> <template> <repository root> <clock>"""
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


ONE = one("2026-12-25_one-kind-of-voxel-with-four-fixed-ports*_result.md")
NOTCH = one("2026-12-25_a-voxel-with-four-fixed-ports-and-half-a-unit-of-turning*_result.md")
LIVING = "research/2026-12-23_spherical-voxel-effort_WHERE-IT-STANDS.md"
SOURCES = [
    (ONE, "Where the swap is weak there is a full answer for the endless vacuum"),
    (ONE, "Open: would a vacuum of plain charges take up both rules at stronger swaps?"),
    (ONE, "That no two charges share a place is really put in."),
    (ONE, "Does it do so at the strengths used here as well, and does it take up the voxel's own rule?"),
    (NOTCH, "The notch is put in, and the medium would rather do without."),
    (LIVING, "electron”. What does standard physics say that we aren’t looking at through a physical vacuum lens?"),
    (LIVING, "around the expansion of the universe. And if the way that the new voxels are being permutated throughout the material could"),
]

text = open(template, encoding="utf-8").read()
text = text.replace("<<SOURCES>>", "\n".join('- `%s`:%d: "%s"' % (f, find(f, e), e) for f, e in SOURCES))
text = text.replace("<<CLOCK>>", clock)
assert "<<" not in text and "—" not in text
fixed = [line for line in text.split("\n") if re.match(r'^- (Q\d+): "(.*)"\s*$', line)]
assert [re.match(r"^- (Q\d+)", line).group(1) for line in fixed] == ["Q%d" % n for n in range(471, 479)]
assert all(line.count('"') == 2 for line in fixed)
open(out, "w", encoding="utf-8").write(text.rstrip("\n") + "\n")
print("written", len(text.split("\n")), "lines;", len(fixed), "fixed lines")
