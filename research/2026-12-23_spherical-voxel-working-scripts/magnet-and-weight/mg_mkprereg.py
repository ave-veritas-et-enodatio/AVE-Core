"""Fills the test note's template with the clock and with quotes from the branch, each with the line where it stands now.
Usage: mg_mkprereg.py <template> <repo> <clock> <out>"""
import sys
from pathlib import Path

template, repo, clock, out = sys.argv[1:5]


def one(pattern):
    found = list((Path(repo) / "research").glob(pattern))
    assert len(found) == 1, (pattern, found)
    return str(found[0].relative_to(repo))


LIGHT = one("2026-12-26_a-lines-end-with-two-wires-is-turned-by-half-a-turn-*_result.md")
WIRES = one("2026-12-26_a-line-with-two-alike-wires-gives-an-end-half-a-unit-*_result.md")
LOOSE = one("2026-12-26_on-loose-wires-with-a-gyrator-*_result.md")
QUOTES = [
    (LIGHT, "Whether they meet exactly in a foam without end is open."),
    (LIGHT, "Ends that push each other, foams that move, and how light grips such an electron."),
    (WIRES, "The levels at uneven corners differ also for both states alike, and no film image helps against that (section 9UB has it for a light electron)."),
    (LOOSE, "Both halves sit at the same places, in both wires alike, and hold as many ends as missing opposite ends."),
]
rows = []
for f, q in QUOTES:
    text = (Path(repo) / f).read_text(encoding="utf-8").split("\n")
    at = [i + 1 for i, line in enumerate(text) if q in line]
    assert len(at) == 1, (f, q, at)
    rows.append('- `%s`:%d: "%s"' % (f, at[0], q.replace("**", "").replace("*", "").removeprefix("- ")))
text = Path(template).read_text(encoding="utf-8").replace("<<CLOCK>>", clock).replace("<<QUOTES>>", "\n".join(rows))
assert "<<" not in text and "\u2014" not in text and "\u2013" not in text
for i in range(1846, 1854):
    assert text.count('\n- Q%d: "' % i) == 1
Path(out).write_text(text, encoding="utf-8")
print(len(text), "characters")
