"""Writes the test note of the step on the steady push. Every source line is looked up in the file it is quoted from.
Usage: pr_mkprereg.py <out note> <template> <repository root> <clock>"""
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


MATCHED = one("2026-12-24_on-the-matched-surface-light-stays-free*_result.md")
LEVEL = one("2026-12-23_what-sets-the-level-not-the-whole-net*_result.md")
KB = "manuscript/ave-kb/"
SOURCES = [
    (MATCHED, "On a soap film the bend is the pressure difference between the two sides over twice the tension."),
    (MATCHED, "So equal pressure alone would not do."),
    (MATCHED, "Why the sides are almost alike and not quite is open."),
    (one("2026-12-24_nothing-in-the-matched-surface-ties*_result.md"), "the same rule asks for voxels closer than $8\\times10^{-32}$ m"),
    (one("2026-12-24_nothing-in-the-medium-sets-the-voxels-size*_result.md"), "a long wave is scattered out of its line at sigma^2 k^4/(2 pi n) in each unit of length"),
    (LEVEL, "growth has to be new spheres"),
    (LEVEL, "the change would be 3.26e-11 or 3.53e-11 a year"),
    (KB + "common/form-deriving-value-importing.md", "dark energy = a real DC offset (the latent heat of substrate crystallization; a genuine medium pressure)"),
    (KB + "vol3/cosmology/ch04-generative-cosmology/lattice-genesis-hubble-tension.md", "metric expansion is modelled as the discrete, real-time crystallisation of new"),
    (KB + "vol2/particle-physics/ch01-topological-matter/hollow-vortex-binding.md", "closed by the surface tension of the void↔vacuum boundary."),
]

text = open(template, encoding="utf-8").read()
text = text.replace("<<SOURCES>>", "\n".join('- `%s`:%d: "%s"' % (f, find(f, e), e) for f, e in SOURCES))
text = text.replace("<<CLOCK>>", clock)
assert "<<" not in text
fixed = [line for line in text.split("\n") if re.match(r'^- (Q\d+): "(.*)"\s*$', line)]
assert [re.match(r"^- (Q\d+)", line).group(1) for line in fixed] == ["Q%d" % n for n in range(500, 510)]
assert all(line.count('"') == 2 for line in fixed)
open(out, "w", encoding="utf-8").write(text.rstrip("\n") + "\n")
print("written", len(text.split("\n")), "lines;", len(fixed), "fixed lines")
