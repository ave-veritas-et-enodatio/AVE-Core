"""Fills the comparison note from the stored figures. Usage: report_mknote.py <template> <out> <repo root> <json> <commits behind>"""
import sys, json, os
tpl, outp, root, jpath, behind = sys.argv[1:6]
J = json.load(open(jpath)); s = J["sizes"]
def find(f, exc):
    L = open(os.path.join(root, f), encoding="utf-8").read().split("\n"); h = [i + 1 for i, l in enumerate(L) if exc in l]; assert h, (f, exc); return h[0]
R = "research/"
cites = [
 [(R + "2026-12-21_contact-pattern-medium-wave-and-charge-count_result.md", "medium carries exactly two waves at every wavelength and nothing else. Both are sideways,")],
 [(R + "2026-12-23_how-the-spheres-couple-to-what-light-travels-on-light-sees-a-delay-and-an-impedance-and-spacing-alone-gives-half_result.md", "**But it is half.** It gives half the slowing that is measured near a mass, no slowing of")],
 [(R + "2026-12-23_a-law-for-the-contacts-delay-only-a-fixed-force-on-each-contact-with-a-fixed-action-gives-the-measured-slowing_result.md", "what is measured. Only a kept force makes it go as the spacing itself, and only that"),
  (None, "| 2 | Pressed elastic balls | ball mass and size; the ball's own stiffness | -47.5 | 0 |"),
  (R + "2026-12-23_a-law-for-the-contacts-delay-what-the-number-on-a-contact-could-be-and-what-each-reading-keeps-fixed_prereg.md", "| 4 | A field in the gaps, summed along the contact (his")],
 [(R + "2026-12-23_why-the-spacing-closes-near-a-mass-a-net-of-fixed-pulls-does-not-hold-its-shape-and-one-over-distance-is-gausss-law_result.md", "**One over distance is Gauss's law.** A variable whose energy opposes only differences")],
 [(R + "2026-12-23_settling-the-far-boundary-and-four-circuit-basics-a-review-of-todays-steps-what-stands-and-what-is-redone_note.md", "to meet. Case A already says something of that kind: a regular net with one scale is")],
 [(R + "2026-12-22_grain-sized-locks-and-the-missing-second-length_note.md", "allow, and its length is at least $7.7\\times10^{14}$ grains."),
  (R + "2026-12-23_stock-take-after-ten-steps-on-the-contact-pattern-medium_note.md", "Everything found in it is one grain wide and weighs at the grain's own level, $\\hbar c/d$.")],
 [(R + "2026-12-23_what-sets-the-level-not-the-whole-net-an-open-net-cannot-rest-at-the-law-the-bending-needs-and-growth-is-new-spheres_result.md", "link's own. It is an input, a force, and it is the same input as gravity's strength.")],
 [(R + "2026-12-21_derivation-02-first-nonlinearity_result.md", "With $b = 7a$ and $a > 0$ this is the target: both waves slow, 7 to 4, in both kinds of")],
 [(R + "2026-12-21_boundary-backreaction-and-whole-turns_note.md", "- *Standard.* Derrick's argument (1964): a field whose energy is only slope energy plus")],
 [("manuscript/ave-kb/vol4/falsification/ch12-falsifiable-predictions/vacuum-birefringence-e4.md", "This is **negative**, **$E^2$-leading**, and **exactly $2\\times$ the scalar single-arm (isotropic) shift**")],
 [(R + "2026-12-23_feynman-diagrams-on-the-net-what-each-part-is-in-circuit-terms-and-what-the-branch-has-of-each_note.md", "- **A use for later.** Once a pattern with a line of its own exists, the first loop is a")],
 [(R + "2026-12-22_contact-pattern-medium-the-sign-that-gives-exclusion_result.md", "**This step changes an assumption.** A sign is put on the hop and on the ring term together")],
 [(R + "2026-12-23_spherical-voxel-effort_WHERE-IT-STANDS.md", "- Not started: what, if anything, feels the push-pull wave's turn; shear and gravity's")],
]
src = []
for n, group in enumerate(cites, 1):
    src.append("Sources %d:" % n); src.append("")
    last = None
    for f, exc in group:
        if f is None: f = last; src.append('- same file :%d: "%s"' % (find(f, exc), exc))
        else: src.append('- `%s`:%d: "%s"' % (f, find(f, exc), exc))
        last = f
    src.append("")
def rat(a, b):
    a, b = abs(round(a, 2)), abs(round(b, 2)); hi, lo = max(a, b), min(a, b)
    if hi < 1e-3: return "none"
    if lo < 1e-3: return "one wave only"
    r = hi / lo
    for p, q in ((1, 1), (2, 1), (3, 1), (7, 4)):
        if abs(r - p / q) < 2e-3: return "%d to %d" % (p, q)
    return "%.3f to 1" % r
rows = []
for r in J["split"]["rows"]:
    m, e = r["magnet"], r["electric"]
    sp = rat(m["along"], m["across"]) if rat(m["along"], m["across"]) != "none" else rat(e["along"], e["across"]) + ", and nothing in a magnet"
    name = r["law"][0].upper() + r["law"][1:]
    rows.append("| %s | %.3f, %.3f | %.3f, %.3f | %s |" % (name, m["along"], m["across"], e["along"], e["across"], sp))
def sci(x, d=2):
    m, e = ("%.*e" % (d, x)).split("e"); return "$%s\\times10^{%d}$" % (m, int(e))
def big(x):
    return "%d million" % (10 * round(x / 1e7))
T = open(tpl, encoding="utf-8").read()
rep = {"<<BEHIND>>": behind, "<<COL_OVER>>": big(s["collider_over_bion"]), "<<SPLIT_ROWS>>": "\n".join(rows),
       "<<YIELD_ES>>": "%.3f" % s["corpus_yield_in_ES"], "<<R0_FM>>": "%.2f" % (s["r0"] * 1e15), "<<B_BION>>": sci(s["b_bion"], 3),
       "<<B_BION_ES>>": "%.1f" % s["b_bion_in_ES"], "<<B_EH>>": sci(s["b_EH"], 2), "<<B_EH_ES>>": "%.1f" % s["b_EH_in_ES"],
       "<<B_COL>>": sci(s["b_collider"], 1), "<<ATOM_OVER>>": "%.0f" % s["atoms_over_bion"], "<<PVLAS_X>>": "%.0f" % s["pvlas_err_over_qed"],
       "<<SCALE_MEV>>": "%.0f to %.0f" % (s["scale_EH_MeV"], s["scale_bion_MeV"]), "<<E_GRAIN>>": sci(s["E_grain"], 1), "<<SOURCES>>": "\n".join(src).rstrip()}
for k, v in rep.items():
    assert k in T, k; T = T.replace(k, v)
assert "<<" not in T, T[T.index("<<"):T.index("<<") + 40]
open(outp, "w", encoding="utf-8").write(T)
print("written", outp, len(T.split("\n")), "lines")
