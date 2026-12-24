"""Writes the test note of the step on the trembling boundary. Every source line is looked up in the file it is quoted from.
Usage: tm_mkprereg.py <out note> <template> <repository root> <clock>"""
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


SOURCES = [
    (one("2026-12-24_with-a-partner-voxel-and-gap*_result.md"), "But Planck's constant is hardware here, so a boundary with any give has to tremble."),
    (one("2026-12-24_with-a-partner-voxel-and-gap*_result.md"), "Anything lopsided rectifies AC into DC."),
    (one("2026-12-24_a-steady-one-sided-push*_result.md"), "the state in which voxel and gap are alike sits on a hilltop"),
    (one("2026-12-24_a-steady-one-sided-push*_result.md"), "The medium cannot simply choose a side"),
    (one("2026-12-24_a-steady-one-sided-push*_result.md"), "The surface answers an electron's pull within about one voxel."),
    (one("2026-12-24_a-steady-one-sided-push*_result.md"), "Nothing here says what would make the surface stiff."),
    (one("2026-12-24_on-the-matched-surface-light-stays-free*_result.md"), "Its electric part lives on the surface and its magnetic part threads voxels and gaps alike."),
]

text = open(template, encoding="utf-8").read()
text = text.replace("<<SOURCES>>", "\n".join('- `%s`:%d: "%s"' % (f, find(f, e), e) for f, e in SOURCES))
text = text.replace("<<CLOCK>>", clock)
assert "<<" not in text
fixed = [line for line in text.split("\n") if re.match(r'^- (Q\d+): "(.*)"\s*$', line)]
assert [re.match(r"^- (Q\d+)", line).group(1) for line in fixed] == ["Q%d" % n for n in range(537, 544)]
assert all(line.count('"') == 2 for line in fixed)
open(out, "w", encoding="utf-8").write(text.rstrip("\n") + "\n")
print("written", len(text.split("\n")), "lines;", len(fixed), "fixed lines")
