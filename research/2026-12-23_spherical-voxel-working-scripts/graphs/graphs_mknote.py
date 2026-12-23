"""Fill the graph-review note from its template, the saved count and the cited files.
Usage: python3 graphs_mknote.py <template> <graph_facts.json> <repo root> <out.md> <clock, e.g. 22:45Z>"""
import sys, json, re
TPL, FACTS, ROOT, OUT, CLOCK = sys.argv[1:6]
R = "research/"
CITES = [
 ("K1", "manuscript/common_equations/eq_axiom_1.tex", "3-fold ($z=3$) chiral srs (Sunada-K4 / Laves) nearest-neighbor connectivity"),
 ("K2", "manuscript/ave-kb/common/vocabulary-register.md", "- **term:** K4 (the"),
 ("K3", "manuscript/ave-kb/common/vocabulary-register.md", "(b) the **engine"),
 ("K4", "manuscript/ave-kb/common/vocabulary-register.md", "(c) the **rotation GROUP"),
 ("K5", "src/ave/core/k4_tlm.py", "Structure: Diamond Lattice (bipartite FCC)."),
 ("K6", "manuscript/ave-kb/vol4/future-geometries/ch13-future-geometries/k4-tlm-simulator.md", "communicates with exactly $4$ adjacent neighbors"),
 ("K26", "manuscript/ave-kb/vol4/future-geometries/ch13-future-geometries/k4-tlm-simulator.md", "the inherent 3D chirality of the vacuum is preserved structurally rather than injected mathematically"),
 ("K7", "manuscript/ave-kb/vol4/future-geometries/ch13-future-geometries/k4-tlm-simulator.md", "**CONNECT:** Each reflected pulse transfers to the exact opposing port vector of the neighboring node."),
 ("K27", "research/2026-06-11_genesis-v9-chiral-lattice_design.md", "therefore simultaneously carries both readings."),
 ("K8", "_orchestration/2026-06-07_lattice-net-resolution.md", "**Resolution: z=4 diamond.** It is the net the framework actually computes on."),
 ("K9", "_orchestration/2026-06-07_lattice-net-resolution.md", "Spin is 3-phase (Cosserat); lattice is 4-bond (diamond) — two different structures, not in conflict."),
 ("K10", "_orchestration/2026-06-07_lattice-net-resolution.md", "The cold lattice is achiral; chirality is **excited**"),
 ("K11", "_orchestration/2026-06-07_lattice-net-resolution.md", "(4 vertices, degree-3) vs 4-*coordination*"),
 ("K12", "research/2026-06-12_lattice-d1-adjudication-memo.md", "Treat bare srs as **discrete instrument** for structural chirality"),
 ("K13", "_orchestration/2026-07-03_srs-migration-policy.md", "engine's production carrier**. The historical achiral **diamond z=4**"),
 ("K24", "manuscript/ave-kb/common/engine-capability-map.md", "connects only same-parity nodes → two non-communicating sublattices, an"),
 ("K25", "manuscript/ave-kb/common/engine-capability-map.md", "continuum FDTD; the reference /"),
 ("K14", "manuscript/ave-kb/common/trampoline-framework.md", "This is the substrate's intrinsic matter / antimatter distinction at the lattice level."),
 ("K15", "manuscript/ave-kb/common/trampoline-framework.md", "A/B sublattices are the two interleaved weaves of opposite handedness"),
 ("K16", "manuscript/ave-kb/common/trampoline-framework.md", "every node has 4 nearest neighbors arranged at the corners of a regular tetrahedron"),
 ("K17", "manuscript/ave-kb/vol2/particle-physics/ch01-topological-matter/l3-electron-soliton-synthesis.md", "oscillating between two adjacent A-B sublattice neighbors"),
 ("K18", "manuscript/ave-kb/vol2/particle-physics/ch01-topological-matter/l3-electron-soliton-synthesis.md", "The substrate has two interpenetrating sublattices A and B; every dynamical object alternates between them per oscillation cycle."),
 ("K19", "manuscript/ave-kb/vol2/particle-physics/ch01-topological-matter/l3-electron-soliton-synthesis.md", "$\\hbar\\omega_m = 2 m_e c^2 = 1.022$ MeV"),
 ("K20", "src/ave/core/chiral_lattice.py", "generalises the canonical bipartite connect to the (also bipartite) valence-3 srs net."),
 ("K21", "src/ave/topological/srs_dec.py", "2-cochains  scalars on oriented faces (n_faces)"),
 ("K22", "manuscript/ave-kb/vol1/axioms-and-lattice/ch2-macroscopic-moduli/dielectric-snap-limit.md", "---not a simple nearest-neighbor graph"),
 ("K23", "manuscript/ave-kb/common/the-abandoned-interior.md", "symmetry of the lattice averages directional anisotropy away at long wavelength"),
 ("B1", R + "2026-12-21_contact-pattern-medium-wave-and-charge-count_result.md", "one cell per sphere, each bounded by three rings. The cells form the same net in mirror"),
 ("B2", R + "2026-12-21_contact-pattern-medium-wave-and-charge-count_result.md", "described on the net of cells, where the ring sums sit on the joins and the rates sit on the"),
 ("B4", R + "2026-12-22_contact-pattern-medium-whole-turns-and-h_result.md", "2. **The count in the cells is RULED OUT as the electron's charge.** At a strength of 1/137"),
 ("B6", "research/2026-12-23_which-nets-let-the-spheres-sizes-vary-six-contacts-or-fewer-can-follow-one-over-distance-every-net-carries-an-even-gradient-and-light-still-bends-by-half_result.md", "6. **On every net but the twelve-contact one, the spheres fall into two colours.** One"),
 ("B5", R + "2026-12-23_the-patterns-own-wave-and-its-rest-rate-a-spring-to-ground-or-a-link-between-two-partners-the-medium-lacks-the-partner-and-the-rate-is-put-in_result.md", "them is the energy to make a pair, 1.022 MeV."),
 ("B3", R + "2026-12-23_both-hands-at-one-level-found-on-simple-cubic-diamond-and-face-centred-with-half-a-turn-through-their-rings-not-on-our-net-whose-hand-sets-the-two-hands-apart_result.md", "- **The two mirror forms in one cell.** Both hands at one level and one wave vector, at"),
]
def find(f, ex):
    hits = [i + 1 for i, l in enumerate(open(ROOT + "/" + f, encoding="utf-8").read().split("\n")) if ex in l]
    assert len(hits) == 1, (f, ex, hits)
    return hits[0]
num = {}; lines = []; last = None
for i, (tag, f, ex) in enumerate(CITES, 1):
    num[tag] = i
    n = find(f, ex)
    head = "same file" if f == last else "`%s`" % f
    lines.append('%d. Sources %d.\n- %s:%d: "%s"' % (i, i, head, n, ex.replace("**", "")))
    last = f
# plain numbered list: number then the checked line on its own row
src = "\n".join(l.split("\n")[1] + "   (Sources %d)" % (k + 1) for k, l in enumerate(lines))
d = json.load(open(FACTS))
near = d["pair: nearest places of the other net, by sphere"]
assert all(x["how_many"] == 2 for x in near)
seps = d["pair: first four separations between the nets"]
tol = max(d["each mirror-net contact's middle against the nearest ten-ring's middle: largest distance"],
          d["each of our contacts' middles against the nearest mirror-net ten-ring's middle: largest distance"])
assert d["ten-rings of our net in one repeating cell"] == d["contacts of the mirror net in one repeating cell"] == d["distinct ten-rings matched"] == d["distinct mirror-net ten-rings matched"]
assert d["two colours possible on blocks of 1, 2, 4 cells a side: srs"] == [False, True, True]
assert d["two colours possible on blocks of 1, 2, 4 cells a side: face-centred"] == [False, False, False]
for nm_ in ("diamond", "simple cubic", "body-centred"):
    assert d["two colours possible on blocks of 1, 2, 4 cells a side: " + nm_][1:] == [True, True]
assert d["other contacts sharing a sphere with one contact (our net)"] == [4]
assert all(abs(a - 1.0) < 1e-9 for x in near for a in x["along_the_axis_square_to_its_three_contacts"])
t = open(TPL, encoding="utf-8").read()
t = t.replace("[[CLOCK]]", CLOCK).replace("[[N_RINGS]]", str(d["distinct ten-rings matched"]))
t = t.replace("[[MID_TOL]]", "$10^{%d}$" % int(__import__("math").ceil(__import__("math").log10(tol))))
t = t.replace("[[D1]]", "%.4f" % seps[0]).replace("[[D2]]", "%.4f" % seps[1])
t = t.replace("[[SOURCES]]", src)
t = re.sub(r"\[\[([KB]\d+)\]\]", lambda m: str(num[m.group(1)]), t)
assert "[[" not in t, re.findall(r"\[\[[^\]]*\]\]", t)
open(OUT, "w", encoding="utf-8").write(t)
print("wrote", OUT, len(t.split("\n")), "lines;", len(CITES), "sources")
