"""Writes the test note of the side test on a boundary with three ports: does it give the electron its left and its right half?
Every source line is looked up in the file it is quoted from.

Usage: th_mkprereg.py <out note> <template> <repository root> <clock>"""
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


NAMES = {"LAST": one("2026-12-25_a-layer-between-voxel-and-gap*_result.md"), "MATCHED": one("2026-12-24_on-the-matched-surface-light*_result.md"),
         "SIDES": one("2026-12-24_one-electron-on-the-voxels-surface*_result.md")}
SOURCES = [tuple(line.split("|", 1)) for line in open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "th_sources.txt"), encoding="utf-8").read().strip().split("\n")]

text = open(template, encoding="utf-8").read()
text = text.replace("<<SOURCES>>", "\n".join('- `%s`:%d: "%s"' % (NAMES[k], find(NAMES[k], e), e) for k, e in SOURCES))
text = text.replace("<<CLOCK>>", clock)
assert "<<" not in text and "—" not in text and "→" not in text
fixed = [line for line in text.split("\n") if re.match(r'^- (Q\d+): "(.*)"\s*$', line)]
assert [re.match(r"^- (Q\d+)", line).group(1) for line in fixed] == ["Q%d" % n for n in range(587, 596)]
assert all(line.count('"') == 2 for line in fixed)
open(out, "w", encoding="utf-8").write(text.rstrip("\n") + "\n")
print("written", len(text.split("\n")), "lines;", len(fixed), "fixed lines")
