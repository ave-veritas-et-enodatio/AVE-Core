"""Writes the test note of the step on what could hold voxel and gap at one energy. Every source line is looked up in the file it is quoted from.
Usage: bo_mkprereg.py <out note> <template> <repository root> <clock>"""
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
    (one("2026-12-24_one-electron-on-the-voxels-surface*_result.md"), "what holds two states of one medium so nearly at one energy. In the words of cavitation, what keeps the medium on its boiling line."),
    (one("2026-12-24_one-electron-on-the-voxels-surface*_result.md"), "It would have to hold the *share*, and not only the push."),
    (one("2026-12-24_one-electron-on-the-voxels-surface*_result.md"), "Such events are rare as an exponential of one over the strength of charge."),
    (one("2026-12-24_a-steady-one-sided-push*_result.md"), "sits on a hilltop, and it runs away. A stiff surface turns the hilltop into a valley."),
    (one("2026-12-24_a-steady-one-sided-push*_result.md"), "But every new voxel would have to be born with the same trim."),
    (one("2026-12-24_what-holds-the-balance*_result.md"), "a gauge that reads nought at the balance, and the load on a voxel gives no such mark."),
    (one("2026-12-24_what-holds-the-balance*_result.md"), "By 0.310, 0.314 and 0.315 a wave, so about 29 waves."),
    (one("2026-12-22_what-law-gives-the-big-ratio_result.md"), "one contact, which changes nothing, and its exponent is 193.54."),
]

text = open(template, encoding="utf-8").read()
text = text.replace("<<SOURCES>>", "\n".join('- `%s`:%d: "%s"' % (f, find(f, e), e) for f, e in SOURCES))
text = text.replace("<<CLOCK>>", clock)
assert "<<" not in text
fixed = [line for line in text.split("\n") if re.match(r'^- (Q\d+): "(.*)"\s*$', line)]
assert [re.match(r"^- (Q\d+)", line).group(1) for line in fixed] == ["Q%d" % n for n in range(519, 527)]
assert all(line.count('"') == 2 for line in fixed)
open(out, "w", encoding="utf-8").write(text.rstrip("\n") + "\n")
print("written", len(text.split("\n")), "lines;", len(fixed), "fixed lines")
