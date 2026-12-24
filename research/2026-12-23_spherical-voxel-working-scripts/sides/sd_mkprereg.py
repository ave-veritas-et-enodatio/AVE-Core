"""Writes the test note of the step on what tells a voxel from a gap. Every source line is looked up in the file it is quoted from.
Usage: sd_mkprereg.py <out note> <template> <repository root> <clock>"""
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
    (one("2026-12-24_a-steady-one-sided-push*_result.md"), "nothing in the medium yet tells a voxel from a gap, and without that there is no one-sided push."),
    (one("2026-12-24_round-voxels-joined*_result.md"), "shifting by half the repeat trades voxels for gaps and turns every level into its opposite"),
    (one("2026-12-24_what-holds-the-balance*_result.md"), "The mismatches that hardware can make are tied together by the count, and of 390,625 patterns tried none has fewer than four electrons."),
    (one("2026-12-24_the-voxel-as-a-black-box*_result.md"), "Its weight is how far the open and the short miss each other."),
    (one("2026-12-24_four-alike-ports*_result.md"), "It is the standard way to put one electron on a net, and it works on other nets too."),
    (one("2026-12-24_would-light-notice*_result.md"), "A uniform angle drops out of light's equations"),
    (one("2026-12-24_on-the-matched-surface-light-stays-free*_result.md"), "the surface is a sheet capacitor, and the space on both sides is the inductor."),
    ("manuscript/ave-kb/common/ave-analytical-toolkit-index.md", "Γ = -1 perfect short"),
]

text = open(template, encoding="utf-8").read()
text = text.replace("<<SOURCES>>", "\n".join('- `%s`:%d: "%s"' % (f, find(f, e), e) for f, e in SOURCES))
text = text.replace("<<CLOCK>>", clock)
assert "<<" not in text
fixed = [line for line in text.split("\n") if re.match(r'^- (Q\d+): "(.*)"\s*$', line)]
assert [re.match(r"^- (Q\d+)", line).group(1) for line in fixed] == ["Q%d" % n for n in range(510, 519)]
assert all(line.count('"') == 2 for line in fixed)
open(out, "w", encoding="utf-8").write(text.rstrip("\n") + "\n")
print("written", len(text.split("\n")), "lines;", len(fixed), "fixed lines")
