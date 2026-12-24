"""Writes the test note of the step on rows of turning voxels. Every source line is looked up in the file it is quoted from.
Usage: rw_mkprereg.py <out note> <template> <repository root> <clock>"""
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
LIVING = "research/2026-12-23_spherical-voxel-effort_WHERE-IT-STANDS.md"
SOURCES = [
    (LINK, "It is a second yes or no: whether running time backward twice counts minus for an end."),
    (LINK, "The ends in that state do not exclude."),
    (one("2026-12-24_spin-one-half-and-exclusion-as-black-boxes-half*_result.md"), "A contact passes a wave with half a unit of turning about its own axis, either way round."),
    (LIVING, "May the half unit of turning at a contact be named as an input, as Planck's constant is?"),
    (LIVING, "Is a charge turned with the voxel it sits on as it hops?"),
    (one("2026-12-23_the-cage-with-rolling-contact*_result.md"), "with centres held and twist gripped at every contact, neither cage has a free turning motion"),
]

text = open(template, encoding="utf-8").read()
text = text.replace("<<SOURCES>>", "\n".join('- `%s`:%d: "%s"' % (f, find(f, e), e) for f, e in SOURCES))
text = text.replace("<<CLOCK>>", clock)
assert "<<" not in text
fixed = [line for line in text.split("\n") if re.match(r'^- (Q\d+): "(.*)"\s*$', line)]
assert [re.match(r"^- (Q\d+)", line).group(1) for line in fixed] == ["Q%d" % n for n in range(414, 422)]
assert all(line.count('"') == 2 for line in fixed)
open(out, "w", encoding="utf-8").write(text.rstrip("\n") + "\n")
print("written", len(text.split("\n")), "lines;", len(fixed), "fixed lines")
