"""Writes the test note of the step on two electrons at once. Every line quoted from the branch or from the books is looked up in its file.

Usage: tw_mkprereg.py HH:MMZ"""
import glob, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
OUT = "research/2026-12-25_two-electrons-at-once-why-all-are-alike-what-links-two-that-were-together-and-what-a-vacuums-parts-can-then-be-definitions-and-tests_prereg.md"
THREAD = "manuscript/ave-kb/vol1/dynamics/ch3-quantum-signal-dynamics/phase-locked-topological-thread.md"
QUOTES = [("research/2026-12-21_vacuum-voxel-hardware-requirements_note.md", "No electrical or mechanical hardware is known that does it."),
          ("research/2026-12-22_electron-bulk-and-local-definitions-problem-and-solution-space_note.md", "if the medium is classical it is not local; if it is local it carries the quantum rule"),
          ("research/2026-12-25_a-voxel-with-four-fixed-ports*_result.md", "A charge that goes in by one port and out by another turns the voxel by half a turn."),
          ("research/2026-12-25_one-kind-of-voxel*_result.md", "At any moment about a third of its voxels hold one or three charges in place of two"),
          ("manuscript/frontmatter/00_foreword.tex", "nonlocal deterministic hidden-variable theory"),
          (THREAD, "- Propagation speed: $v = c$"),
          (THREAD, "$\\;E_1 = \\hbar\\pi c / d$"),
          (THREAD, "the gear-train constraint sets particle B to state")]


def one(pattern):
    hits = glob.glob(os.path.join(ROOT, pattern))
    assert len(hits) == 1, (pattern, hits)
    return hits[0]


def lines(quotes):
    out = []
    for pattern, words in quotes:
        path = one(pattern)
        hit = [i + 1 for i, l in enumerate(open(path, encoding="utf-8").read().split("\n")) if words in l.replace("**", "").replace("*", "")]
        assert hit, (pattern, words)
        out.append('- `%s`:%d: "%s"' % (os.path.relpath(path, ROOT), hit[0], words.lstrip("- ").replace("\\;", "")))
    return "\n".join(out)


if __name__ == "__main__":
    t = open(os.path.join(HERE, "tw_prereg_template.txt"), encoding="utf-8").read().replace("<<CLOCK>>", sys.argv[1]).replace("<<SOURCES>>", lines(QUOTES))
    assert "<<" not in t and "—" not in t and "→" not in t
    fixed = re.findall(r'^- (Q\d+): "[^"]*"$', t, re.M)
    assert fixed == ["Q%d" % n for n in range(870, 880)], fixed
    open(os.path.join(ROOT, OUT), "w", encoding="utf-8").write(t.rstrip("\n") + "\n")
    print(len(t.split("\n")), "lines", OUT, len(os.path.basename(OUT)))
