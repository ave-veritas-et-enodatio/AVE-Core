"""Writes the test note of the step on the left-over halves. Every source line is looked up in the file it is quoted from.
Usage: lo_mkprereg.py <out note> <template> <repository root> <clock>"""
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


HALF = one("2026-12-25_half-a-unit-can-come-from-whole-ones*_result.md")
LIVING = "research/2026-12-23_spherical-voxel-effort_WHERE-IT-STANDS.md"
SOURCES = [
    (HALF, "The half that is left over, because it can bring the picture down. How do the contacts join these halves, and what is their lowest state?"),
    (HALF, "Four places to stand are two halves times two halves. The click turns one of the two halves and leaves the other alone."),
    (HALF, "The exact click does not touch it, so nothing holds it, and every voxel could store heat in it."),
    (HALF, "The electron takes one half of that along when it goes on, and the voxel keeps the other."),
    (LIVING, "leaves an idle half over as well, which nothing touches."),
    (LIVING, "electron”. What does standard physics say that we aren’t looking at through a physical vacuum lens?"),
]

text = open(template, encoding="utf-8").read()
text = text.replace("<<SOURCES>>", "\n".join('- `%s`:%d: "%s"' % (f, find(f, e), e) for f, e in SOURCES)).replace("<<CLOCK>>", clock)
assert "<<" not in text and "—" not in text
fixed = [line for line in text.split("\n") if re.match(r'^- (Q\d+): "(.*)"\s*$', line)]
assert [re.match(r"^- (Q\d+)", line).group(1) for line in fixed] == ["Q%d" % n for n in range(488, 496)]
assert all(line.count('"') == 2 for line in fixed)
open(out, "w", encoding="utf-8").write(text.rstrip("\n") + "\n")
print("written", len(text.split("\n")), "lines;", len(fixed), "fixed lines")
