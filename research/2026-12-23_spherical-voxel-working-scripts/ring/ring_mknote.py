"""Fill the result note. Usage: ring_mknote.py <prereg> <template> <out> <prereg commit> <repo root> <ring_tests.json> <ring_extra.json>"""
import sys, re, json, os
pre, tpl, outp, commit, root, j1, j2 = sys.argv[1:8]
o = json.load(open(j1)); x = json.load(open(j2))
def find(f, exc):
    L = open(os.path.join(root, f), encoding="utf-8").read().split("\n"); h = [i + 1 for i, l in enumerate(L) if exc in l]; assert h, (f, exc); return h[0]
fro = []
for l in open(pre, encoding="utf-8").read().split("\n"):
    m = re.match(r'^- ([A-Z]\d+): "(.*)"\s*$', l)
    if m: fro.append('- Frozen (%s): "%s"' % (m.group(1), m.group(2)))
assert len(fro) == 11, len(fro)
def sci(v, n=2):
    s = ("%." + str(n) + "e") % v; m, e = s.split("e"); return "$%s\\times10^{%d}$" % (m, int(e))
def comma(v): return "{:,.0f}".format(v)
g1, g2, g3, g4, g5, g6, g7, g8, g9, r1 = (o[k] for k in ("G1", "G2", "G3", "G4", "G5", "G6", "G7", "G8", "G9", "R1"))
Rs = g3["Rs_in_lambda_bar"]; Rm = g3["Rs_metres"]; ol = g3["over_limit"]; pl = r1["b_pull_levels"]; w = g7["pierced_voxel_weight_in_electrons"]
rows = []
for r in x["mirror_ball_of_radius_lambda_bar"]:
    rows.append("| %s keV | %s | %.3f | %s |" % (("%g" % r["keV"]), ("%.4f" % r["mirror_over_thomson"]) if r["mirror_over_thomson"] < 1 else ("%.3g" % r["mirror_over_thomson"]),
                                               r["measured_law_over_thomson"], ("%.4f" % r["mirror_over_measured_law"]) if r["mirror_over_measured_law"] < 1 else ("%.3g" % r["mirror_over_measured_law"])))
R = "research/"
WR = R + "2026-12-23_what-holds-a-wide-pattern-open-nothing-in-the-medium-as-it-stands-the-pattern-is-a-small-signal-only-a-kept-action-braces-it-and-the-weight-fixes-one-number_result.md"
groups = [
 [(WR, "the width is R* = (1 + 1/q) xi lambda-bar for every law of pull"), (None, "published upper limit on the electron's size is $2.8\\times10^{-19}$ m (Bourilkov"),
  (None, "and u_fs = n_r kappa pi^2/2, the energy density of the medium with every ring at half a turn"), (None, "one grain it would weigh $2.82\\times10^{12}$ electrons. That is the branch's known difficulty")],
 [(R + "2026-12-22_contact-pattern-medium-whole-turns-and-h_result.md", "strengths multiply to one quarter. That is Dirac's relation between a unit of electric")],
 [(R + "2026-12-23_equations-of-motion-inputs-and-map-to-known-physics_note.md", "\\kappa = \\frac{\\hbar c}{16\\sqrt2\\,\\pi\\alpha\\,d}")],
 [(R + "2026-12-22_contact-pattern-medium-one-angle-on-each-sphere_result.md", "every $J$ above zero. This state is a superconductor, and it is the first thing on")],
 [(R + "2026-12-23_coupling-between-rings-toroids-and-the-short-circuit_note.md", "wave sees and not what light sees. A short-circuit ball of the electron's length would")],
 [(R + "2026-12-22_grain-sized-locks-and-the-missing-second-length_note.md", "1. **The answer holds.** Every lock built on this branch is one grain wide, and it is a")],
 [("manuscript/ave-kb/vol2/particle-physics/ch01-topological-matter/electron-identification.md", "a persistent supercurrent held **topologically**")],
 [("manuscript/ave-kb/vol2/particle-physics/ch01-topological-matter/substrate-perspective-electron.md", "2026-07-14 (missing London leg")],
 [(R + "2026-12-23_an-outside-report-on-equations-of-motion-compared-with-the-branch-where-it-agrees-what-it-adds-and-what-measurement-already-decides_note.md", "collider measurement by about 130 million in field strength if it holds for light of")],
 [("manuscript/ave-kb/vol4/claim-quality.md", "is below the QED Schwinger limit by factor $\\sqrt{\\alpha}$.")],
 [(pre, "- G3: "), (None, "- S1: ")],
]
src = []
for n, g in enumerate(groups, 1):
    src.append("Sources %d:" % n); src.append(""); last = None
    for f, exc in g:
        q = exc.strip().replace("**", "").replace('"', '\\"')
        if f is None: f = last; src.append('- same file :%d: "%s"' % (find(f, exc), q))
        else: src.append('- `%s`:%d: "%s"' % (f, find(f, exc), q))
        last = f
    src.append("")
S = {
 "PRE": pre, "PRECOMMIT": commit, "FROZEN": "\n".join(fro), "SOURCES": "\n".join(src).rstrip(), "MIRROR_ROWS": "\n".join(rows),
 "act": "%.3f" % g1["sqrt_kappa_rho_over_hbar"], "RK": "{:,.3f}".format(g1["h_over_e2"]), "Z": "%.3f" % g1["Z"], "PhiE": sci(g1["h_over_e"], 4),
 "oneover2a": "%.1f" % (g1["h_over_e2"] / g1["Z"]), "expo": "%.9f" % g2["exponent"], "xstat": "%.3f" % g2["stationary_a_over_R"], "xstat32": "%.3f" % g2["stationary_for_3_2"],
 "g3miss": "%.2e" % abs(g3["ratio_first_to_third"] / g3["one_over_4alpha2"] - 1), "g3fix": "%.0e" % abs(x["G3_ratio_minus_1_with_hbar_from_h"]), "hberr": "%.1e" % abs(x["hbar_typed_over_exact_minus_1"]),
 "Rs_he": comma(Rs["h/e"]), "Rs_h2e": comma(Rs["h/2e"]), "Rs_el": "%.2f" % Rs["electric"], "Rs_he_m": sci(Rm["h/e"]), "Rs_h2e_m": sci(Rm["h/2e"]), "Rs_el_m": sci(Rm["electric"]),
 "Rs_he_nm": "%.1f" % (Rm["h/e"] * 2e9), "ol_he": sci(ol["h/e"], 1), "ol_h2e": sci(ol["h/2e"], 1), "ol_el": sci(ol["electric"], 1), "ratio": "{:,.1f}".format(g3["one_over_4alpha2"]),
 "m_he": "%.0f" % g4["h/e"]["least_moment"], "m_h2e": "%.1f" % g4["h/2e"]["least_moment"], "mx_he": comma(g4["h/e"]["greatest_moment"]), "mx_h2e": comma(g4["h/2e"]["greatest_moment"]),
 "l1": "%.3f" % g5["lightest"]["q=1"], "l2": "%.3f" % g5["lightest"]["q=2"], "l3": "%.3f" % g5["lightest"]["q=3"], "l4": "%.3f" % g5["lightest"]["wall"], "big": "%.1f" % g5["largest_ratio_up_to_10"],
 "need_wall": comma(g5["product_needed_for_muon"]["wall"]),
 "s_he": sci(g6["spin_over_flux"]["h/e"], 1), "s_h2e": sci(g6["spin_over_flux"]["h/2e"], 1), "el_over_spin": "%.1f" % (g6["xi_flux"]["electric"] / g6["xi_spin"]),
 "w_he": sci(w["h/e"], 1), "w_h2e": sci(w["h/2e"], 1), "w_el": sci(w["electric"], 1),
 "ES": sci(g8["E_S"], 3), "uS": sci(g8["u_S"]), "amp": sci(g8["amplitude"]), "grain1": "%.3f" % g8["grain_for_one_in_lambda_bar"], "Ey": sci(g8["corpus_yield_field"]), "ampy": sci(g8["corpus_yield_amplitude"]),
 "pair": sci(g8["pair_over_grain_energy"]), "grainE": sci(g8["grain_energy_in_electrons"], 1),
 "mirror": comma(g9["short_wave_ratio"]), "Eeq": "%.1f" % g9["energy_equal_keV"], "E100": "%.1f" % g9["energy_hundredth_keV"],
 "kn_small": "%.3f" % x["kn_small_x_check"], "kn1": "%.3f" % x["kn_at_511_keV"], "rest": sci(x["rest_rate_per_s"]),
 "T_he": sci(pl["h/e"]["T_newton"], 1), "T_h2e": sci(pl["h/2e"]["T_newton"], 1), "T_el": "%.4f" % pl["electric"]["T_newton"], "b_el": sci(pl["electric"]["b_J_per_m2"]), "B_el": sci(pl["electric"]["B_pascal"]),
 "wd1": "%.2f" % pl["electric"]["widths_lambda_bar"][0], "wd2": "%.2f" % pl["electric"]["widths_lambda_bar"][1], "wd3": "%.2f" % pl["electric"]["widths_lambda_bar"][2],
 "ra_he": sci(r1["a_mirror_over_thomson"]["h/e"], 1), "ra_h2e": sci(r1["a_mirror_over_thomson"]["h/2e"], 1), "ra_el": comma(r1["a_mirror_over_thomson"]["electric"]),
 "wall": "%.6f" % r1["c_wall_thickness_over_lambda_bar"], "half": "%.3f" % r1["d_moment_of_one_charge_with_hbar_over_2"],
 "bohr": "%.0e" % max(abs(x["bohr_magneton_over_e_c_lambda_half_minus_1"]), 1e-15), "wk_grain": "%.3f" % x["weisskopf_share_at_grain"], "wk_planck": "%.3f" % x["weisskopf_share_at_planck"],
 "el_mirror": "%.1f" % x["electric_ring_as_mirror_equal_keV"], "supp": sci(x["suppression_at_corpus_yield_field"], 1),
}
T = open(tpl, encoding="utf-8").read()
for k, v in S.items():
    assert ("<<%s>>" % k) in T, k; T = T.replace("<<%s>>" % k, v)
left = re.findall(r"<<[A-Za-z0-9_]+>>", T); assert not left, left
open(outp, "w", encoding="utf-8").write(T); print("written", len(T.split("\n")), "lines")
