"""Writes the test note of the step on a partner for the electron. Every source line is looked up in the file it is quoted from.
Usage: pa_mkprereg.py <out note> <template> <repository root> <clock>"""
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
    (one("2026-12-24_a-pot-at-the-boil*_result.md"), "With a partner voxel and gap could be exactly alike after all."),
    (one("2026-12-24_a-pot-at-the-boil*_result.md"), "This rule alone gives both waves the same weight, and the electron has no known partner of its own weight."),
    (one("2026-12-24_a-pot-at-the-boil*_result.md"), "a voxel that arrives with its own gap leaves the shares as they are, as a crystal does when it grows by one more cell."),
    (one("2026-12-24_one-electron-on-the-voxels-surface*_result.md"), "Electrons without weight then come in even numbers, never one."),
    (one("2026-12-24_the-boundary-alone-carries*_result.md"), "It follows the surface's mean bend, which topology does not fix."),
    (one("2026-12-24_what-holds-the-balance*_result.md"), "the balance is exact, but there are at least four electrons."),
]

text = open(template, encoding="utf-8").read()
text = text.replace("<<SOURCES>>", "\n".join('- `%s`:%d: "%s"' % (f, find(f, e), e) for f, e in SOURCES))
text = text.replace("<<CLOCK>>", clock)
assert "<<" not in text
fixed = [line for line in text.split("\n") if re.match(r'^- (Q\d+): "(.*)"\s*$', line)]
assert [re.match(r"^- (Q\d+)", line).group(1) for line in fixed] == ["Q%d" % n for n in range(527, 537)]
assert all(line.count('"') == 2 for line in fixed)
open(out, "w", encoding="utf-8").write(text.rstrip("\n") + "\n")
print("written", len(text.split("\n")), "lines;", len(fixed), "fixed lines")
