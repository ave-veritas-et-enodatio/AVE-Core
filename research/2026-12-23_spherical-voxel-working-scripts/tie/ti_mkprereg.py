"""Writes the test note of the step on whether a bend can still turn the electron's halves into each other once the weak force is let in.
Every source line is looked up in the file it is quoted from.

Usage: ti_mkprereg.py <out note> <template> <repository root> <clock>"""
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


GRIP = one("2026-12-25_the-weak-push-takes-hold-of-a-label*_result.md")
COAT = one("2026-12-24_one-smooth-surface-does-not-carry*_result.md")
PARTNER = one("2026-12-24_with-a-partner-voxel-and-gap*_result.md")
SOURCES = [
    (GRIP, "It joins the left half to its own twin, and it would make both heavy."),
    (GRIP, "So a coat needs two kinds of strand, one with the label and one without, each with its twins deeper in."),
    (GRIP, "That a node hides the twins and leaves the left half alone in three dimensions."),
    (one("2026-12-25_an-electron-is-two-weightless-waves*_result.md"), "A miss at the ports, a bend of the boundary or its shaking has no place for that."),
    (one("2026-12-25_one-boundary-can-have-two-slightly-different-sides*_result.md"), "The level of what does it is 174 GeV"),
    (one("2026-12-24_on-the-matched-surface-light-stays-free*_result.md"), "The electron's weight has a plain meaning here: the mean bend of the surface."),
    (PARTNER, "So the two hands are the two ways of a pair, and the electron's weight is the leak between them."),
    (PARTNER, "The down quark has to feel it 2.73 times as strongly as the electron does."),
    (one("2026-12-25_an-electrons-charge-is-a-voltage*_result.md"), "made by the ends among themselves it would hold all kinds alike, and an electron would weigh what a top quark weighs."),
    (COAT, "would evenly coat every single voxel and port out there, right? So it would be continuous."),
    (COAT, "Raise or lower every store by 2 per cent and the hand moves by three sheets"),
]

text = open(template, encoding="utf-8").read()
text = text.replace("<<SOURCES>>", "\n".join('- `%s`:%d: "%s"' % (f, find(f, e), e) for f, e in SOURCES))
text = text.replace("<<CLOCK>>", clock)
assert "<<" not in text and "—" not in text and "→" not in text
fixed = [line for line in text.split("\n") if re.match(r'^- (Q\d+): "(.*)"\s*$', line)]
assert [re.match(r"^- (Q\d+)", line).group(1) for line in fixed] == ["Q%d" % n for n in range(560, 569)]
assert all(line.count('"') == 2 for line in fixed)
open(out, "w", encoding="utf-8").write(text.rstrip("\n") + "\n")
print("written", len(text.split("\n")), "lines;", len(fixed), "fixed lines")
