"""Fills the test note's template with the clock and with quotes from the branch, each with the line where it stands now.
Usage: tw_mkprereg.py <template> <repo> <clock> <out>"""
import sys
from pathlib import Path

template, repo, clock, out = sys.argv[1:5]
LIVE = "research/2026-12-23_spherical-voxel-effort_WHERE-IT-STANDS.md"
ENDS = "research/2026-12-25_a-lines-end-beside-its-partner-lines-end-has-half-a-unit-and-excludes-its-like-from-one-count-and-our-rule-for-lines-follows-but-that-vacuum-costs-too-much-and-an-uneven-foam-must-not-stand-still_result.md"
STRIP = "research/2026-12-24_a-line-with-a-current-out-along-one-edge-and-back-along-the-other-gives-half-spin-exclusion-and-the-tie-to-motion-by-one-rule-if-the-strip-is-limp-and-its-wires-are-whole_result.md"
QUOTES = [
    (ENDS, "Then a film run backwards can forbid the split (*standard,* Kramers). Whether plain parts in a foam can do that is open."),
    (ENDS, "The mirror, and a film run backwards, turn a pair of like sign into one of unlike sign."),
    (ENDS, "Let the vacuum take in and give out bundles of $2p$ line ends and $2q$ partner ends, $p$ and $q$ without a common factor."),
    (STRIP, "- **The reason is short.** Running time backward swaps the two currents."),
    (STRIP, "- **Still put in by hand:** the minus itself, and that a line is a pair of currents."),
    (LIVE, "**An uneven foam must not stand still,** if the half unit hangs on the four voxels of a corner."),
]
rows = []
for f, q in QUOTES:
    at = [i + 1 for i, line in enumerate((Path(repo) / f).read_text(encoding="utf-8").split("\n")) if q in line]
    assert len(at) == 1, (f, q, at)
    rows.append('- `%s`:%d: "%s"' % (f, at[0], q.replace("**", "").replace("*", "").removeprefix("- ")))
text = Path(template).read_text(encoding="utf-8").replace("<<CLOCK>>", clock).replace("<<QUOTES>>", "\n".join(rows))
assert "<<" not in text and "\u2014" not in text and "\u2013" not in text
for i in range(1831, 1838):
    assert text.count('\n- Q%d: "' % i) == 1
Path(out).write_text(text, encoding="utf-8")
print(len(text), "characters")
