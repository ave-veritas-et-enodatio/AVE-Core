"""Writes the test note of the step on the electron in the vacuum's noise. Every source line is looked up in the file it is quoted from.

Usage: nz_mkprereg.py HH:MMZ"""
import glob, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
OUT = "research/2026-12-25_the-electron-in-the-vacuums-noise-what-jitters-and-what-is-exact-at-a-voxels-ports-what-its-own-field-weighs-why-its-magnet-is-a-little-too-strong-and-how-far-it-is-shaken-definitions-and-tests_prereg.md"
QUOTES = [("2026-12-24_on-the-matched-surface-light*_result.md", "The measured excess of g, about 0.1 per cent, comes from the push of light and is not worked here."),
          ("2026-12-24_with-a-partner-voxel*_result.md", "The charge's own steady field changes it only in proportion, by 8.5 per cent for the electron."),
          ("2026-12-24_four-alike-ports-balanced*_result.md", "The weight can be calibrated, but only against that pull, to a part in"),
          ("2026-12-25_equal-top-speeds*_result.md", "at 1/137 the number of lines on any contact jitters by about three either way, on all three nets."),
          ("2026-12-24_nothing-in-the-matched-surface*_result.md", "A grain with a rest frame leaves differences of about a per cent unless set")]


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
    t = open(os.path.join(HERE, "nz_prereg_template.txt"), encoding="utf-8").read().replace("<<CLOCK>>", sys.argv[1]).replace("<<SOURCES>>", lines(QUOTES))
    assert "<<" not in t and "—" not in t and "→" not in t
    fixed = re.findall(r'^- (Q\d+): "[^"]*"$', t, re.M)
    assert fixed == ["Q%d" % n for n in range(860, 870)], fixed
    open(os.path.join(ROOT, OUT), "w", encoding="utf-8").write(t.rstrip("\n") + "\n")
    print(len(t.split("\n")), "lines", OUT, len(os.path.basename(OUT)))
