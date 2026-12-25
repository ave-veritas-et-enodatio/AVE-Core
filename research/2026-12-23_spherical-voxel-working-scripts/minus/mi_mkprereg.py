"""Writes the test note of the step on whether free light needs the minus. Every source line is looked up in the file it is quoted from.
Usage: mi_mkprereg.py <out note> <template> <repository root> <clock>"""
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


END = one("2026-12-25_an-end-that-reaches-into-voxel-and-gap*_result.md")
RULE = one("2026-12-24_half-spin-and-exclusion-both-come-from-one-yes-or-no-rule*_result.md")
COAT = one("2026-12-24_one-superconducting-coat-is-the-surface*_result.md")
ANGLE = one("2026-12-22_contact-pattern-medium-one-angle-on-each-sphere_result.md")
SIGN = one("2026-12-22_contact-pattern-medium-the-sign-that-gives-exclusion_result.md")
REVIEW = one("2026-12-22_electrical-review-of-the-contact-pattern-medium_note.md")
LIVING = "research/2026-12-23_spherical-voxel-effort_WHERE-IT-STANDS.md"
SOURCES = [
    (END, "On the cheap side lines break by themselves,"),
    (RULE, "Light does not notice the rule."),
    (RULE, "Where there are charges they do differ, and the plain one lies lower"),
    (ANGLE, "This state is a superconductor, and it is the first thing on"),
    (SIGN, "all take one state, so the in-step state of the one-angle step, as found there, would not"),
    (REVIEW, "Light is free and Coulomb's law holds. So the vacuum is not in step."),
    (COAT, "So empty space is loose across"),
    (LIVING, "What do you think? A consistent cavitation"),
    (LIVING, "continuous. And for a soliton to form, it would have to be a discontinuity in that. Something has"),
]

text = open(template, encoding="utf-8").read()
text = text.replace("<<SOURCES>>", "\n".join('- `%s`:%d: "%s"' % (f, find(f, e), e) for f, e in SOURCES))
text = text.replace("<<CLOCK>>", clock)
assert "<<" not in text
fixed = [line for line in text.split("\n") if re.match(r'^- (Q\d+): "(.*)"\s*$', line)]
assert [re.match(r"^- (Q\d+)", line).group(1) for line in fixed] == ["Q%d" % n for n in range(437, 445)]
assert all(line.count('"') == 2 for line in fixed)
open(out, "w", encoding="utf-8").write(text.rstrip("\n") + "\n")
print("written", len(text.split("\n")), "lines;", len(fixed), "fixed lines")
