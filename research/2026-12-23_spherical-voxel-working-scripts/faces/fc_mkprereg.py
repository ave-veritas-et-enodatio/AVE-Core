"""Writes the test note of the step on why one boundary would have two slightly different sides. Every source line is looked up in the
file it is quoted from.

Usage: fc_mkprereg.py <out note> <template> <repository root> <clock>"""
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


LAST = one("2026-12-25_the-hard-to-shake-boundary-stands-on-paper*_result.md")
SHEET = one("2026-12-25_light-does-not-survive-on-a-voxel-surface*_result.md")
SOURCES = [
    (LAST, "Links and lump are put in, and nothing here says why a voxel should be heavier than a gap."),
    (LAST, "The electron's level is not just the average bend."),
    (LAST, "Swap full and empty, and the energy is the same. Yet the full side is heavier."),
    (LAST, "A consistent cavitation rate?"),
    (LAST, "that pressure of another one starting to form could always be there."),
    (SHEET, "The next order of the resistance to bending holds all three."),
    (one("2026-12-25_the-boundarys-own-shaking*_result.md"), "Between sides that are alike in every respect the shaking leaves no offset."),
    (one("2026-12-24_a-pot-at-the-boil-holds-the-push*_result.md"), "Boiling holds the push, not the weight."),
]

text = open(template, encoding="utf-8").read()
text = text.replace("<<SOURCES>>", "\n".join('- `%s`:%d: "%s"' % (f, find(f, e), e) for f, e in SOURCES))
text = text.replace("<<CLOCK>>", clock)
assert "<<" not in text
fixed = [line for line in text.split("\n") if re.match(r'^- (Q\d+): "(.*)"\s*$', line)]
assert [re.match(r"^- (Q\d+)", line).group(1) for line in fixed] == ["Q%d" % n for n in range(550, 558)]
assert all(line.count('"') == 2 for line in fixed)
open(out, "w", encoding="utf-8").write(text.rstrip("\n") + "\n")
print("written", len(text.split("\n")), "lines;", len(fixed), "fixed lines")
