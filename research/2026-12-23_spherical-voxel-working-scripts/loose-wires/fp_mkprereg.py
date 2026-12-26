"""Fills the test note's template with the clock and with quotes from the branch, each with the line where it stands now.
Usage: fp_mkprereg.py <template> <repo> <clock> <out>"""
import sys
from pathlib import Path

template, repo, clock, out = sys.argv[1:5]


def one(pattern):
    found = list((Path(repo) / "research").glob(pattern))
    assert len(found) == 1, (pattern, found)
    return str(found[0].relative_to(repo))


ENDS = one("2026-12-25_a-lines-end-beside-its-partner-lines-end-has-half-a-unit-*_result.md")
WIRES = one("2026-12-26_a-line-with-two-alike-wires-gives-an-end-half-a-unit-*_result.md")
WALLS = one("2026-12-26_carried-across-a-foams-walls-*_prereg.md")
STRANDS = one("2026-12-25_an-electron-and-a-quark-can-be-the-same-thing-*_result.md")
QUOTES = [
    (WIRES, "With one wire such an end never excludes."),
    (WIRES, "In section 9CN's terms the strands' push would have to be three to four times as strong as it is."),
    (ENDS, "With a gyrator of one unit at each corner a pair of double ends costs no more than a pair of partner ends."),
    (ENDS, "A gyrator of one whole unit passes $I = gV$ with $g = e^2/h$, that is 25,813 ohm, or one charge for each turn."),
    (STRANDS, "Left to that alone the filling spreads evenly over all four, and no strand is odd."),
    (WALLS, "The two halves of the light electron are then the end in the two wires, and its two spins are the two leans."),
]
rows = []
for f, q in QUOTES:
    text = (Path(repo) / f).read_text(encoding="utf-8").split("\n")
    at = [i + 1 for i, line in enumerate(text) if q in line]
    assert len(at) == 1, (f, q, at)
    rows.append('- `%s`:%d: "%s"' % (f, at[0], q.replace("**", "").replace("*", "").removeprefix("- ")))
text = Path(template).read_text(encoding="utf-8").replace("<<CLOCK>>", clock).replace("<<QUOTES>>", "\n".join(rows))
assert "<<" not in text and "\u2014" not in text and "\u2013" not in text
for i in range(1838, 1846):
    assert text.count('\n- Q%d: "' % i) == 1
Path(out).write_text(text, encoding="utf-8")
print(len(text), "characters")
