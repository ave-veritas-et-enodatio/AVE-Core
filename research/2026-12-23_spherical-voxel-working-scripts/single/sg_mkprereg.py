"""Writes the test note of the step on one light electron at the end of a two-wire line. Every source line is looked up in the file it is quoted from.
Usage: sg_mkprereg.py <out note> <template> <repository root> <clock>"""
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


WIRES = one("2026-12-24_a-line-with-a-current-out-along-one-edge*_result.md")
SIDES = one("2026-12-24_one-electron-on-the-voxels-surface-means*_result.md")
PARTNER = one("2026-12-24_with-a-partner-voxel-and-gap-can-be-exactly-alike*_result.md")
LIVING = "research/2026-12-23_spherical-voxel-effort_WHERE-IT-STANDS.md"
SOURCES = [
    (WIRES, "It has to be a current."),
    (WIRES, "an end that only walks on the surface has other light waves too"),
    (WIRES, "a hop that leaves the strip as it is cannot be there, and only the walking is left"),
    (SIDES, "needs a wall whose two sides send it back half a turn apart"),
    (SIDES, "the two-part wave with spin tied to motion, exclusion's sign, a half-full sea"),
    (PARTNER, "a second electron of the same weight would have shown in the electron's magnetism 85,000 times over"),
    (LIVING, "Because we don't know what's inside of the voxel."),
    (LIVING, "the vacuum. What if they don't, and it's just the boundary conditions that differ?"),
    (LIVING, "What leaves just one light wave to such an end?"),
    (LIVING, "photons on such ride the surface of the voxels"),
]

text = open(template, encoding="utf-8").read()
text = text.replace("<<SOURCES>>", "\n".join('- `%s`:%d: "%s"' % (f, find(f, e), e) for f, e in SOURCES))
text = text.replace("<<CLOCK>>", clock)
assert "<<" not in text
fixed = [line for line in text.split("\n") if re.match(r'^- (Q\d+): "(.*)"\s*$', line)]
assert [re.match(r"^- (Q\d+)", line).group(1) for line in fixed] == ["Q%d" % n for n in range(429, 437)]
assert all(line.count('"') == 2 for line in fixed)
open(out, "w", encoding="utf-8").write(text.rstrip("\n") + "\n")
print("written", len(text.split("\n")), "lines;", len(fixed), "fixed lines")
