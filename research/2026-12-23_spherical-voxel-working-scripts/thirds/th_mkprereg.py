"""Writes the test note of the step on thirds. Every source line is looked up in the file it is quoted from.
Usage: th_mkprereg.py <out note> <template> <repository root> <clock>"""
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


BARYON = "manuscript/ave-kb/vol2/particle-physics/ch02-baryon-sector/"
SOURCES = [
    (BARYON + "topological-fractionalization.md", "The denominator VALUE $3$ is FED IN"),
    ("research/2026-06-23_witten-angular-momentum-charge_result.md", "The denominator equals `N` for every `N`"),
    ("manuscript/vol_2_subatomic/chapters/02_baryon_sector.tex", "no two individual loops are linked directly, but the three together form an inseparable resonant triad"),
    (BARYON + "proton-identification.md", "+1 integer topological twist trapped at Borromean cage center"),
    (BARYON + "neutron-identification.md", "topologically threaded through its central structural void"),
    ("_orchestration/docket-entries/2026-08-23-route1-minimum-flip-ruling.md", "would the loop occupying 2 ports not be the"),
    ("_orchestration/docket-entries/2026-08-23-route1-minimum-flip-ruling.md", "The N-minimum question returns to OPEN in that sharpened form."),
    ("research/2026-08-24_theta-route3-balanced-polyphase_result.md", "N=3 is the unique N that is both"),
    ("research/2026-07-08_electron-pi1-spinhalf_result.md", "knot's embedding in ambient space"),
    ("research/2026-12-23_spherical-voxel-effort_WHERE-IT-STANDS.md", "His three to one is right."),
    (one("2026-12-24_with-a-partner-voxel-and-gap*_result.md"), "those that count even in every knot of field are the 16 whose three numbers are all even or all odd"),
]

text = open(template, encoding="utf-8").read()
text = text.replace("<<SOURCES>>", "\n".join('- `%s`:%d: "%s"' % (f, find(f, e), e) for f, e in SOURCES))
text = text.replace("<<CLOCK>>", clock)
assert "<<" not in text
fixed = [line for line in text.split("\n") if re.match(r'^- (Q\d+): "(.*)"\s*$', line)]
assert [re.match(r"^- (Q\d+)", line).group(1) for line in fixed] == ["Q%d" % n for n in range(700, 712)]
assert all(line.count('"') == 2 for line in fixed)
open(out, "w", encoding="utf-8").write(text.rstrip("\n") + "\n")
print("written", len(text.split("\n")), "lines;", len(fixed), "fixed lines")
