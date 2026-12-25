"""Fills the test note's template with the clock and with quotes from the branch, each with the line where it stands now.
Usage: tr_mkprereg.py <template> <repo> <clock> <out>"""
import sys
from pathlib import Path

template, repo, clock, out = sys.argv[1:5]
LIVE = "research/2026-12-23_spherical-voxel-effort_WHERE-IT-STANDS.md"
QUOTES = [
    (LIVE, "**An uneven foam must not stand still,** if the half unit hangs on the four voxels of a corner."),
    (LIVE, "**Fog takes a pattern that lasts.**"),
    (LIVE, "*So light alone leaves a liquid, and with all the known waves none is found.*"),
    (LIVE, "The strewing has to be summed over, or a given foam would jolt and heat whatever crosses it."),
    ("research/2026-12-25_a-lines-end-beside-its-partner-lines-end-has-half-a-unit-and-excludes-its-like-from-one-count-and-our-rule-for-lines-follows-but-that-vacuum-costs-too-much-and-an-uneven-foam-must-not-stand-still_result.md",
     "Too quick is bad as well: patterns that come and go by chance within a few beats shake matter hard (*by head,* not worked)."),
]
rows = []
for f, q in QUOTES:
    at = [i + 1 for i, line in enumerate((Path(repo) / f).read_text(encoding="utf-8").split("\n")) if q in line]
    assert len(at) == 1, (f, q, at)
    rows.append('- `%s`:%d: "%s"' % (f, at[0], q.replace("**", "").replace("*", "")))
text = Path(template).read_text(encoding="utf-8").replace("<<CLOCK>>", clock).replace("<<QUOTES>>", "\n".join(rows))
assert "<<" not in text and "\u2014" not in text and "\u2013" not in text
for i in range(1824, 1831):
    assert text.count('\n- Q%d: "' % i) == 1
Path(out).write_text(text, encoding="utf-8")
print(len(text), "characters")
