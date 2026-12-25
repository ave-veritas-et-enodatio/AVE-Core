"""Writes the test note of the step on how a particle's weight answers when the vacuum's coat ripples. Every source line is looked up in the file it is quoted from.

Usage: gn_mkprereg.py HH:MMZ"""
import glob, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
OUT = "research/2026-12-25_how-must-a-particles-weight-answer-when-the-vacuums-coat-ripples-and-which-of-our-ways-to-make-the-electrons-weight-pass-the-higgs-measurements-definitions-and-tests_prereg.md"
QUOTES = [("2026-12-25_a-layer-between-voxel-and-gap*_result.md", "The electron's weight is how much of the one leaks through to the other."),
          ("2026-12-25_a-layer-between-voxel-and-gap*_result.md", "One per cent on any one dial changes the weight by 8 to 22 per cent"),
          ("2026-12-25_a-layer-between-voxel-and-gap*_result.md", "What joins the halves in the middle of the layer is not said either."),
          ("2026-12-25_the-bend-by-itself*_result.md", "so 1 per cent of store changes it by a factor of 2.2"),
          ("2026-12-25_the-electrons-two-halves-can-sit*_result.md", "One per cent more store on both sides changes the weight 3.7-fold."),
          ("2026-12-25_an-electron-is-two-weightless-waves*_result.md", "The links to the Higgs field go by the weight"),
          ("2026-12-24_one-superconducting-coat-is-the-surface*_result.md", "Something has to break that surface of superconduction.")]


def one(pattern):
    hits = glob.glob(os.path.join(ROOT, "research", pattern))
    assert len(hits) == 1, (pattern, hits)
    return hits[0]


def lines(quotes):
    out = []
    for pattern, words in quotes:
        path = one(pattern)
        hit = [i + 1 for i, l in enumerate(open(path, encoding="utf-8").read().split("\n")) if words in l.replace("**", "")]
        assert hit, (pattern, words)
        out.append('- `%s`:%d: "%s"' % (os.path.relpath(path, ROOT), hit[0], words))
    return "\n".join(out)


if __name__ == "__main__":
    t = open(os.path.join(HERE, "gn_prereg_template.txt"), encoding="utf-8").read().replace("<<CLOCK>>", sys.argv[1]).replace("<<SOURCES>>", lines(QUOTES))
    assert "<<" not in t and "—" not in t and "→" not in t
    fixed = re.findall(r'^- (Q\d+): "[^"]*"$', t, re.M)
    assert fixed == ["Q%d" % n for n in range(843, 850)], fixed
    open(os.path.join(ROOT, OUT), "w", encoding="utf-8").write(t.rstrip("\n") + "\n")
    print(len(t.split("\n")), "lines", OUT, len(os.path.basename(OUT)))
