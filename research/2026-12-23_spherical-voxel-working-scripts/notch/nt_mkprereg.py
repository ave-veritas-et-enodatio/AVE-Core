"""Writes the test note of the step on voxels that turn one notch each time a charge crosses a contact. Every source line is looked up in the file it is quoted from.
Usage: nt_mkprereg.py <out note> <template> <repository root> <clock>"""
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


SEATS = one("2026-12-24_with-four-fixed-ports-the-voxels-lock-in-step*_result.md")
BOXES = one("2026-12-24_spin-one-half-and-exclusion-as-black-boxes-half-a-unit*_result.md")
TWIST = one("2026-12-24_half-spin-and-exclusion-both-come-from-one-yes-or-no-rule*_result.md")
MINUS = one("2026-12-25_where-lines-break-by-themselves*_result.md")
SPHERE = "research/2026-12-22_contact-pattern-medium-a-spin-on-each-sphere_result.md"
LIVING = "research/2026-12-23_spherical-voxel-effort_WHERE-IT-STANDS.md"
SOURCES = [
    (LIVING, "make the minus by itself (question 120)."),
    (LIVING, "Two hops through two of its ports, made in one order and then in the other,"),
    (LIVING, "Fixed ports are the working model from here."),
    (LIVING, "around the expansion of the universe. And if the way that the new voxels are being permutated throughout the material could"),
    (BOXES, "Two hops through different ports of one voxel count opposite by their order."),
    (SEATS, "About a contact they allow no turn, a third one way and a third the other way, all at the same cost."),
    (SEATS, "All voxels lock in step."),
    (SPHERE, "spin's three axes, gives exactly the sign rule"),
    (TWIST, "Where every step of growth gains energy, the lowest state has no minus in it at all."),
    (MINUS, "It says that one which counts plus has no light in it."),
]

text = open(template, encoding="utf-8").read()
text = text.replace("<<SOURCES>>", "\n".join('- `%s`:%d: "%s"' % (f, find(f, e), e) for f, e in SOURCES))
text = text.replace("<<CLOCK>>", clock)
assert "<<" not in text
fixed = [line for line in text.split("\n") if re.match(r'^- (Q\d+): "(.*)"\s*$', line)]
assert [re.match(r"^- (Q\d+)", line).group(1) for line in fixed] == ["Q%d" % n for n in range(453, 462)]
assert all(line.count('"') == 2 for line in fixed)
open(out, "w", encoding="utf-8").write(text.rstrip("\n") + "\n")
print("written", len(text.split("\n")), "lines;", len(fixed), "fixed lines")
