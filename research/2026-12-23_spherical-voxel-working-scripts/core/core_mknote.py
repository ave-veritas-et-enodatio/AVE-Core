"""Fills the result note of the step on a voxel's core. Usage: core_mknote.py <prereg> <template> <out> <prereg commit> <repo root> <json folder>"""
import sys, json, os, re
prereg, tpl, outp, pcommit, root, jdir = sys.argv[1:7]
T = json.load(open(os.path.join(jdir, "core_tests.json"))); X = json.load(open(os.path.join(jdir, "core_extra.json")))
def find(f, exc):
    L = open(os.path.join(root, f), encoding="utf-8").read().split("\n"); h = [i + 1 for i, l in enumerate(L) if exc in l]; assert h, (f, exc); return h[0]
def sci(x, d=1):
    m, e = ("%.*e" % (d, x)).split("e"); return "$%s\\times10^{%d}$" % (m, int(e))
V = {"A1": "**Holds.** Only $n = 1$ passes (3.1). Bookkeeping.", "A2": "**Holds.** Identity (3.2).",
     "A3": "**Holds.** Worst departure from the formula %.1f per cent (3.3)." % (100 * T["A3"]["worst"]),
     "A4": "**Holds.** %.2e and %.2e (3.4). Bookkeeping." % (T["A4"]["p_matter"], T["A4"]["p_radiation"]),
     "H1": "**Holds.** Largest sum %.1e." % max(v["worst"] for v in T["H1"]["nets"].values()),
     "H2": "**Holds.** Worst misfit %.1e over %d motions on five nets (4.1)." % (max(v["worst_residual"] for v in T["H2"]["nets"].values()), sum(v["modes"] for v in T["H2"]["nets"].values())),
     "H3": "**Holds.** Largest difference %.1e." % max(v["worst_difference"] for v in T["H3"]["nets"].values()),
     "H4": "**Holds** on all four nets. Ratios between %.3f and %.3f; one sign; reversal exact to %.0e (4.2)." % (min(v["ratio_min"] for v in T["H4"]["nets"].values()), max(v["ratio_max"] for v in T["H4"]["nets"].values()), max(v["reversal"] for v in T["H4"]["nets"].values())),
     "H5": "**Holds.** Ratios %.4f and %.4f; with $K = 0$ the split is below %.0e (4.2)." % (T["H5"]["rows"][0]["ratio"], T["H5"]["rows"][1]["ratio"], max(x["D10_K0"] for x in T["H5"]["rows"])),
     "R1": "Reported in 3.3, 3.5 and 4.3.",
     "S1": "**The exchange can carry the level but only moves the input**: one reading passes A1 and one core is at rest at every size, and the strength of each is put in. **The hand is total and hidden from every frequency while the spheres slide freely, and fades with wavelength once they grip**: H2, H3 and H4 hold."}
for k in ("A1", "A2", "A3", "A4", "H1", "H2", "H3", "H4", "H5"): assert T[k]["holds"], k
fro = []
for l in open(os.path.join(root, prereg), encoding="utf-8"):
    m = re.match(r'^- ([A-Z]\d+): "(.*)"\s*$', l)
    if m: fro.append('- Frozen (%s): "%s"\n  %s' % (m.group(1), m.group(2), V[m.group(1)]))
assert len(fro) == 11
a1 = []
for x in T["A1"]["rows"]:
    name = x["reading"][0].upper() + x["reading"][1:]
    a1.append("| %s | %d | %s | %s |" % (name, x["n"], ("no weight" if x["light"] is None else ("%.4f" % abs(x["light"])).rstrip("0").rstrip(".")), "**passes**" if x["passes"] else "fails"))
a3 = ["| %g | %.2f | %.2f | %d | %.4f |" % (x["k0"], x["L"], x["R"], x["n"], x["ratio"]) for x in T["A3"]["rows"]]
NAMES = dict(fcc="Face-centred", bcc="Body-centred", sc="Simple cubic", diamond="Diamond", srs="srs")
h2 = ["| %s | %d | %d | %d | %d | %.0e |" % (NAMES[n], T["H1"]["nets"][n]["contacts"], v["modes"], v["low_root"], v["high_root"], v["worst_residual"]) for n, v in T["H2"]["nets"].items()]
h4 = ["| %s | %.5f, %.5f | %.3f to %.3f | opposite to $K$ | %.2f to %.2f |" % (NAMES[n], v["s10_max"], v["s10_min"], v["ratio_min"], v["ratio_max"], X["H4_coeff"][n]["lo"], X["H4_coeff"][n]["hi"]) for n, v in T["H4"]["nets"].items()]
h5 = ["| [%s] | %.5f | %.5f | %.4f | %.2f | %.0e |" % (x["dir"], x["D05"], x["D10"], x["ratio"], X["H5_coeff"][x["dir"]], x["D10_K0"]) for x in T["H5"]["rows"]]
r1e = ["| [%s] | %+.5f | %+.5f | %+.6f |" % (x["dir"], x["K1"], x["K0"], x["K-1"]) for x in T["R1e"] if x["net"] == "srs"]
for a, b in zip([x for x in T["R1e"] if x["net"] == "srs"], [x for x in T["R1e"] if x["net"] == "srs_mirror"]):
    assert abs(a["K1"] + b["K-1"]) < 1e-12 and abs(a["K0"] + b["K0"]) < 1e-12 and abs(a["K-1"] + b["K1"]) < 1e-12
R = "research/"
DL = R + "2026-12-23_a-law-for-the-contacts-delay-only-a-fixed-force-on-each-contact-with-a-fixed-action-gives-the-measured-slowing_result.md"
LV = R + "2026-12-23_what-sets-the-level-not-the-whole-net-an-open-net-cannot-rest-at-the-law-the-bending-needs-and-growth-is-new-spheres_result.md"
SP = R + "2026-12-23_why-the-spacing-closes-near-a-mass-a-net-of-fixed-pulls-does-not-hold-its-shape-and-one-over-distance-is-gausss-law_result.md"
SA = R + "2026-12-22_contact-pattern-medium-one-angle-on-each-sphere_result.md"
PP = R + "2026-12-23_the-push-pull-wave-carries-a-turn-of-one-sense-on-the-loose-net-and-it-fades-once-gripped_result.md"
V9 = R + "2026-12-23_volume-9-on-transducers-memristors-ports-and-network-equations-a-review_note.md"
RV = R + "2026-12-23_settling-the-far-boundary-and-four-circuit-basics-a-review-of-todays-steps-what-stands-and-what-is-redone_note.md"
PN = R + "2026-12-21_spherical-voxel-derivation-program_note.md"
groups = [
 [(DL, "| 3 | Wave on each sphere's surface | an action; a speed | -1 | 1 | -1 | 0 | 1 | 0 |"), (None, "| 7 | Fixed pressure, fixed action | an action; a pressure | 3 | -3 | 0.333 | 0 | 1 | 0.667 |")],
 [(LV, "link's own. It is an input, a force, and it is the same input as gravity's strength."), (None, "| The level is the whole net's uniform mode, set by total energy over total count | Not the pull's level (A4, B1). The spacing, yes, and it cannot be seen |")],
 [(SP, "**One over distance is Gauss's law.** A variable whose energy opposes only differences")],
 [(SA, "Frozen (S2): \"S2 light with the angles in step: about the state in which every sphere's angle is at rest in step with its neighbours, the two waves of light keep zero rest frequency\"")],
 [(PP, "depends on the direction of travel. It is no longer one sense for all directions.")],
 [(V9, "1. **The transducer in Volume 9 is a dictionary, and Volume 9 says so.** One constant,")],
 [(RV, "to meet. Case A already says something of that kind: a regular net with one scale is")],
 [(PN, "- 15:18Z: \"I'd imagine what sets the size is the saturation point for the stored energy,")],
 [(SP, "is handed at the first order in grain over wavelength, with the same figures as the")],
 [("manuscript/ave-kb/common/form-deriving-value-importing.md", "| **K = 2G** (ν_vac = 2/7) | **GR-IMPORTED** (echo for the value) |")],
]
src = []
for n, g in enumerate(groups, 1):
    src.append("Sources %d:" % n); src.append(""); last = None
    for f, exc in g:
        if f is None: f = last; src.append('- same file :%d: "%s"' % (find(f, exc), exc))
        else: src.append('- `%s`:%d: "%s"' % (f, find(f, exc), exc))
        last = f
    src.append("")
rd = {x["R"]: x for x in T["R1d"]["rows"]}; cav = T["A2"]["cavity"]; prs = T["A2"]["pressure"]
rep = {"<<PREREG>>": prereg, "<<PCOMMIT>>": pcommit, "<<FROZEN>>": "\n".join(fro), "<<A1ROWS>>": "\n".join(a1), "<<A3ROWS>>": "\n".join(a3),
       "<<H2ROWS>>": "\n".join(h2), "<<H4ROWS>>": "\n".join(h4), "<<H5ROWS>>": "\n".join(h5), "<<R1EROWS>>": "\n".join(r1e), "<<SOURCES>>": "\n".join(src).rstrip(),
       "<<R6>>": "%.2f per cent" % (100 * rd[6.0]["ratio"]), "<<R12>>": "%.1f parts in a million" % (1e6 * rd[12.0]["ratio"]),
       "<<K0B>>": sci(X["k0_over_B_bound"], 0), "<<FADE>>": "a factor of " + sci(1 / X["fade_at_weak_range"], 1),
       "<<CAVS>>": "%.4f" % cav["stiff"], "<<CAVE>>": "%.4f" % cav["expect"], "<<PRS>>": "%.4f" % prs["stiff"], "<<PRE>>": "%.4f" % prs["expect"],
       "<<A3W>>": "%.1f" % (100 * T["A3"]["worst"]), "<<K0C>>": "%.3f" % T["R1d"]["k0"], "<<LC>>": "%.2f" % T["R1d"]["L"],
       "<<RANGE>>": sci(X["range_in_grains"], 1), "<<PM>>": sci(T["A4"]["p_matter"], 1), "<<PR>>": sci(T["A4"]["p_radiation"], 1),
       "<<LEVEL>>": sci(T["R1a"]["level"], 2), "<<AOVER>>": "%.2f\\times10^{-35}" % (T["R1a"]["a_over_sqrtN"] * 1e35),
       "<<QE>>": sci(X["Q_electron"], 1), "<<QL>>": sci(X["Q_light"], 1), "<<ROOTLO>>": "%.4f" % T["H2"]["roots"][0], "<<ROOTHI>>": "%.4f" % T["H2"]["roots"][1],
       "<<SLOW>>": "%.3f" % X["slow_push_ratio"], "<<H3W>>": "%.0e" % max(v["worst_difference"] for v in T["H3"]["nets"].values())}
S = open(tpl, encoding="utf-8").read()
for k, v in rep.items():
    assert k in S, k; S = S.replace(k, v)
assert "<<" not in S, S[S.index("<<"):S.index("<<") + 40]
open(os.path.join(root, outp), "w", encoding="utf-8").write(S); print("written", outp, len(S.split("\n")), "lines")
