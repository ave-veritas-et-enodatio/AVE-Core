"""Writes the test note of the step on what the vacuum's coat is made of. Every source line is looked up in the file it is quoted from.

Usage: st_mkprereg.py HH:MMZ"""
import glob, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
OUT = "research/2026-12-25_what-is-the-vacuums-coat-made-of-pairs-turning-voxels-a-plain-wave-with-four-numbers-or-a-slide-of-something-stiffer-and-how-far-does-its-level-lie-under-the-noise-of-one-voxel-definitions-and-tests_prereg.md"
QUOTES = [("2026-12-25_when-the-vacuums-coat-ripples*_result.md", "So the coat turns a particle's left half into its right half, and something else holds the two apart."),
          ("2026-12-25_voxels-can-make-the-vacuums-coat*_result.md", "The faint coat lies at 174 GeV, and what keeps it so low is as open as before."),
          ("2026-12-25_line-ends-without-a-twist*_result.md", "If one stuff on two alike hands is both supplies, then the Higgs field's own push vanishes where the ground sets in."),
          ("2026-12-25_half-of-an-electrons-charge*_result.md", "The other half is not its own. It lies around it, in the coat that fills the vacuum."),
          ("2026-12-25_the-electrons-two-halves-can-sit*_result.md", "for voxels as small as the Planck length the carriers may weigh up to"),
          ("2026-12-25_a-layer-between-voxel-and-gap*_result.md", "Its level of 174 GeV is itself 2 billion times below the voxel's own"),
          ("2026-12-23_spherical-voxel-effort_WHERE-IT-STANDS.md", "would evenly coat every single voxel and port out there, right?")]


def one(pattern):
    hits = glob.glob(os.path.join(ROOT, "research", pattern))
    assert len(hits) == 1, (pattern, hits)
    return hits[0]


def lines(quotes):
    out = []
    for pattern, words in quotes:
        path = one(pattern)
        hit = [i + 1 for i, l in enumerate(open(path, encoding="utf-8").read().split("\n")) if words in l.replace("**", "").replace("*", "")]
        assert hit, (pattern, words)
        out.append('- `%s`:%d: "%s"' % (os.path.relpath(path, ROOT), hit[0], words))
    return "\n".join(out)


if __name__ == "__main__":
    t = open(os.path.join(HERE, "st_prereg_template.txt"), encoding="utf-8").read().replace("<<CLOCK>>", sys.argv[1]).replace("<<SOURCES>>", lines(QUOTES))
    assert "<<" not in t and "—" not in t and "→" not in t
    fixed = re.findall(r'^- (Q\d+): "[^"]*"$', t, re.M)
    assert fixed == ["Q%d" % n for n in range(850, 860)], fixed
    open(os.path.join(ROOT, OUT), "w", encoding="utf-8").write(t.rstrip("\n") + "\n")
    print(len(t.split("\n")), "lines", OUT, len(os.path.basename(OUT)))
