"""Fills a note's template: the clock, the sources, and any @@NAME@@ whose figure is worked out by ne_figures.py. Every quoted line is looked up in the file it is quoted from.
Usage: ne_fill.py <repository root> <template> <out note> <clock> [<test note> <its commit>]"""
import glob, os, re, sys

root, template, out, clock = sys.argv[1:5]
rest = sys.argv[5:]
LIVING = "research/2026-12-23_spherical-voxel-effort_WHERE-IT-STANDS.md"
LINES = ["Q%d" % q for q in range(792, 800)]


def note(pattern):
    """The one file on the branch that the pattern names."""
    hits = glob.glob(os.path.join(root, "research", pattern))
    assert len(hits) == 1, (pattern, hits)
    return os.path.relpath(hits[0], root)


def quote(path, excerpt):
    """A source line: file, number of the first line that holds the excerpt, and the excerpt. Bold marks are left out."""
    lines = open(os.path.join(root, path), encoding="utf-8").read().replace("**", "").split("\n")
    hits = [i + 1 for i, line in enumerate(lines) if excerpt in line]
    assert hits, (path, excerpt)
    return '- `%s`:%d: "%s"' % (path, hits[0], excerpt)


text = open(template, encoding="utf-8").read()
values = {"CLOCK": clock}
CHAPTER = "manuscript/vol_2_subatomic/chapters/02_baryon_sector.tex"
NEUTRON = "manuscript/ave-kb/vol2/particle-physics/ch02-baryon-sector/neutron-identification.md"
listed = [
    (CHAPTER, r"an electron ($0_{1}$ Unknot) topologically linked ($\cup$) within its central structural void"),
    (NEUTRON, "in AVE the electron *already exists*, threaded into the proton's void"),
    (NEUTRON, r"composite spin = $\frac{1}{2}_p + \frac{1}{2}_e$ angular-momentum-coupled to net ½"),
    (NEUTRON, r"geometrically combined per Borromean configuration"),
    (NEUTRON, r"The neutron's small but nonzero $\langle r^2 \rangle$ is naturally explained by the threaded-electron composite"),
    (LIVING, "with a whole charge and half a unit of spin each can have the charge +1 and never 0"),
    (LIVING, "With four strands to a contact every particle of matter is the loose end of one line: a quark on one of three, a lepton on the fourth."),
    (LIVING, "whether the number of ends is odd or even"),
]
if rest:
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import ne_figures
    values.update(ne_figures.values(root))
    values.update({"TEST NOTE": os.path.relpath(rest[0], root), "TEST COMMIT": rest[1]})
    before = dict(re.findall(r'^- (Q\d+): "([^"]*)"', open(rest[0], encoding="utf-8").read(), re.M))
    values.update({q: '- Frozen (%s): "%s"' % (q, line) for q, line in before.items()})
    listed += ne_figures.more_sources(note)
values["SOURCES"] = "\n".join(quote(*x) for x in listed)
for name, value in values.items():
    text = text.replace("@@" + name + "@@", str(value))
assert "@@" not in text, re.findall(r"@@[^@]*@@", text)
fixed = dict(re.findall(r'^- (?:Frozen \()?(Q\d+)\)?: "([^"]*)"', text, re.M))
assert sorted(fixed) == LINES, sorted(fixed)
if rest:                                                    # the lines have to stand in the result word for word as they were fixed
    assert before == fixed
open(out, "w", encoding="utf-8").write(text.rstrip("\n") + "\n")
print("written", out, len(text.split("\n")), "lines")
