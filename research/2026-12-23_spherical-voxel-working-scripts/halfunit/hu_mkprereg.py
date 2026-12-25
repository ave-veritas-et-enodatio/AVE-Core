"""Writes the test note of the step on where half a unit comes from. Every source line is looked up in the file it is quoted from.
Usage: hu_mkprereg.py <out note> <template> <repository root> <clock>"""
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
ONE = one("2026-12-25_one-kind-of-voxel-with-four-fixed-ports*_result.md")
ITSELF = one("2026-12-25_on-this-voxel-exclusion-comes-by-itself*_result.md")
ROWS = one("2026-12-24_a-row-of-touching-voxels*_result.md")
LIVING = "research/2026-12-23_spherical-voxel-effort_WHERE-IT-STANDS.md"
JUNCTION = "src/ave/core/k4_tlm.py"
SOURCES = [
    (ITSELF, "Where half a unit of turning comes from, on the voxel or on the charge."),
    (NOTCH, "nothing says why a crossing should turn a voxel, or why a voxel has half a unit."),
    (NOTCH, "A charge that goes in by one port and out by another turns the voxel by half a turn."),
    (ONE, "At 120 degrees a whole unit does no better than no turn at all."),
    (ONE, "The two half units together have one left that nothing takes hold of. Something would have to hold it, or it would store heat in every voxel."),
    (ROWS, "Take a line of touching voxels, each with one whole unit of turning. It has half a unit at each end, and nobody put a half in."),
    (LIVING, "electron”. What does standard physics say that we aren’t looking at through a physical vacuum lens?"),
]
ENGINE = [(JUNCTION, "Build the 4x4 unitary scattering matrix for a true K4/Diamond junction."), (JUNCTION, "S_ij = 0.5 - delta_ij")]

text = open(template, encoding="utf-8").read()
for key, sources in (("<<SOURCES>>", SOURCES), ("<<ENGINE>>", ENGINE)):
    text = text.replace(key, "\n".join('- `%s`:%d: "%s"' % (f, find(f, e), e) for f, e in sources))
text = text.replace("<<CLOCK>>", clock)
assert "<<" not in text and "—" not in text
fixed = [line for line in text.split("\n") if re.match(r'^- (Q\d+): "(.*)"\s*$', line)]
assert [re.match(r"^- (Q\d+)", line).group(1) for line in fixed] == ["Q%d" % n for n in range(479, 488)]
assert all(line.count('"') == 2 for line in fixed)
open(out, "w", encoding="utf-8").write(text.rstrip("\n") + "\n")
print("written", len(text.split("\n")), "lines;", len(fixed), "fixed lines")
