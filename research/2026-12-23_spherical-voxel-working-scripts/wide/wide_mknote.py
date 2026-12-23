"""Fill the result note from the stored outputs. Usage:
wide_mknote.py <prereg> <template> <out> <prereg commit> <repo root> <wide_tests.json> <wide_extra.json>"""
import json, os, re, sys
from math import floor, log10
prereg, template, outp, commit, root, tj, ej = sys.argv[1:8]
o = json.load(open(tj)); x = json.load(open(ej))
def sci(v, n=2):
    e = floor(log10(abs(v))); m = v / 10**e
    if round(m, n) >= 10: m /= 10; e += 1
    return "$%.*f\\times10^{%d}$" % (n, m, e)
def fx(v, n): return "%.*f" % (n, v)
def com(v): return "{:,}".format(int(v))
fro = []
for l in open(prereg, encoding="utf-8").read().split("\n"):
    m = re.match(r'^- ([A-Z]\d+): "(.*)"\s*$', l)
    if m: fro.append('- Frozen (%s): "%s"' % (m.group(1), m.group(2)))
assert len(fro) == 9
head = re.search(r"the headline reads (.*?); if W3", [f for f in fro if f.startswith("- Frozen (S1)")][0]).group(1)
assert o["all_hold"] and o["W3"]["holds"]
W3 = o["W3"]; W5 = o["W5"]["rows"]; W6 = o["W6"]["rows"]; W7 = o["W7"]; R1 = o["R1"]; H = x["hollow_at_first_root"]; NR = x["next_rung"]["rows"]
k6 = ["q = 1", "q = 2", "q = 3", "wall at a fixed place"]
lim = [NR[k]["limit_over_it"] for k in k6]
rep = {
 "PREREG": os.path.relpath(prereg, root), "PRECOMMIT": commit, "HEADLINE": head, "FROZEN": "\n".join(fro),
 "A0": sci(o["W2"]["A"]), "AP": sci(R1["a_amplitude_at_the_planck_length"]), "W2REL": sci(o["W2"]["relative_difference"], 1),
 "W1ERR": "%.0e" % o["W1"]["worst_error"] if o["W1"]["worst_error"] > 0 else "zero to the last digit carried",
 "UW": sci(o["W2"]["u_w_J_per_m3"]), "UFS": sci(o["W2"]["u_fs_J_per_m3"]),
 "EW": sci(R1["a_added_field_of_the_pattern_V_per_m"]), "EG": sci(R1["a_added_field_of_one_charge_at_one_grain_V_per_m"]), "EWG": sci(R1["a_added_ratio_of_the_two"], 1),
 "AL": fx(x["amplitude_if_grain_equals_lambda_bar"], 3), "D1": fx(R1["a_that_grain_over_lambda_bar"], 2),
 "SHARE": "%.2f per cent" % (100 * R1["b_share_outside_own_length"]), "FIELDW": sci(R1["b_weight_of_the_field_in_to_one_grain_in_electrons"]),
 "BMIN": fx(W3["least_beta"], 4), "BMAX": fx(W3["greatest_beta"], 4), "BAGREE": sci(W3["worst_relative_change_between_k"], 1),
 "BSPLIT": sci(W3["greatest_difference_of_beta_between_the_two_waves_at_kd_0.01"], 1), "BDEV": sci(x["beta_closed_form"]["worst_difference_over_21_directions"], 1),
 "BCORR": sci(x["lattice_correction_at_the_electrons_width"]["greatest"], 1),
 "W4CHK": sci(o["W4"]["closed_forms_worst_relative_error"], 1),
 "T1": fx(o["W4"]["T_N_at_xi_1"], 4), "B1": sci(o["W4"]["b_J_per_m2_at_xi_1"]), "P1": sci(o["W4"]["B_Pa_at_xi_1"]),
 "TX": fx(H["T_N"], 4), "BX": sci(H["b_J_per_m2"]), "PX": sci(H["B_Pa"]), "XI": fx(H["xi"], 4), "XI2": fx(R1["d_first_root_of_j1"], 4), "XIR": fx(H["second_root_over_first"], 3),
 "TG": sci(R1["c_T_over_gravitys_level"], 1), "XIY": fx(R1["c_xi_at_which_B_equals_it"], 3),
 "W5A": fx(W5["1"]["width_fm"], 3), "W5B": fx(W5["2"]["width_fm"], 3), "W5C": fx(W5["3"]["width_fm"], 3),
 "W5RA": com(round(W5["1"]["times_the_published_limit"])), "W5RB": com(round(W5["2"]["times_the_published_limit"])), "W5RC": com(round(W5["3"]["times_the_published_limit"])),
 "W6A": com(W6[k6[0]]["whole_numbers_between_1_and_n"]), "W6B": com(W6[k6[1]]["whole_numbers_between_1_and_n"]), "W6C": com(W6[k6[2]]["whole_numbers_between_1_and_n"]), "W6D": com(W6[k6[3]]["whole_numbers_between_1_and_n"]),
 "N1": "{:,.1f}".format(W6[k6[0]]["n_needed"]), "N2": "{:,.1f}".format(W6[k6[1]]["n_needed"]), "N3": "{:,.1f}".format(W6[k6[2]]["n_needed"]), "N4": "{:,.1f}".format(W6[k6[3]]["n_needed"]),
 "F1": fx(W6[k6[0]]["distance_to_nearest_whole_number"], 2), "F2": fx(W6[k6[1]]["distance_to_nearest_whole_number"], 2), "F3": fx(W6[k6[2]]["distance_to_nearest_whole_number"], 2), "F4": fx(W6[k6[3]]["distance_to_nearest_whole_number"], 2),
 "R2A": fx(NR[k6[0]]["second_rung_MeV"], 2), "R2B": fx(NR[k6[1]]["second_rung_MeV"], 2), "R2C": fx(NR[k6[2]]["second_rung_MeV"], 2), "R2D": fx(NR[k6[3]]["second_rung_MeV"], 2),
 "RL1": "%.1f million" % (min(lim) / 1e6), "RL2": "%.1f million" % (max(lim) / 1e6),
 "DMEV": fx(W7["Delta_MeV"], 2), "RNAT": sci(W7["natural_rate_per_s"]), "RMU": sci(W7["muon_decay_rate_per_s"]), "RLIM": sci(W7["limit_on_the_rate_per_s"], 1), "W7RATIO": sci(W7["ratio"], 1),
 "RREST": sci(R1["e_rest_rate_per_s"]), "ESHARE": sci(R1["e_share"], 1),
}
def find(f, exc):
    L = open(os.path.join(root, f), encoding="utf-8").read().split("\n"); h = [i + 1 for i, l in enumerate(L) if exc in l]; assert h, (f, exc); return h[0]
R = "research/"
PRE = os.path.relpath(prereg, root)
HO = R + "2026-12-23_what-could-hold-a-pattern-of-the-electrons-size_result.md"
GL = R + "2026-12-22_grain-sized-locks-and-the-missing-second-length_note.md"
BB = R + "2026-12-21_boundary-backreaction-and-whole-turns_note.md"
OR = R + "2026-12-23_an-outside-report-on-equations-of-motion-compared-with-the-branch-where-it-agrees-what-it-adds-and-what-measurement-already-decides_note.md"
EQ = R + "2026-12-23_equations-of-motion-inputs-and-map-to-known-physics_note.md"
FW = R + "2026-12-23_flywheel-saturation-network-equations-and-mapping-to-known-physics_note.md"
CR = R + "2026-12-23_a-voxel-with-a-core-the-exchange-carries-the-level-only-as-an-input-the-voxel-can-have-no-size-of-its-own-and-a-hand-in-the-contact-is-hidden-or-fades_result.md"
SA = R + "2026-12-22_contact-pattern-medium-one-angle-on-each-sphere_result.md"
groups = [
 [(PRE, '- W3: "W3 the lattice\'s own correction (a real test; not worked beforehand)')],
 [(HO, "**Rule S1: NOT FOUND.** No candidate has all four of: a finite energy, a size fixed by the"), (None, "3. **So the measured level has to be a rate, or come with one.** A store that gives way"), (None, "   electron as the resonance of a tuning fork, is this statement: the calibration is a")],
 [(GL, "1. **The answer holds.** Every lock built on this branch is one grain wide, and it is a"), (None, "with $\\lambda = \\hbar/m_ec$ (Weisskopf 1939). At $d = 5\\times10^{-28}$ m that is 0.119: the")],
 [(BB, "- *Standard.* Derrick's argument (1964): a field whose energy is only slope energy plus")],
 [(OR, "b. **A wide pattern held by slope energy alone always shrinks.** *Report*, standard")],
 [(EQ, "$$g^2 = \\frac{\\hbar}{\\sqrt{\\kappa\\rho}} = 4\\pi\\alpha, \\qquad \\kappa = \\frac{\\hbar c}{16\\sqrt2\\,\\pi\\alpha\\,d}"), (None, "straight-line spring up to half a turn. There it meets the next whole number, and $j$")],
 [(FW, "   That is one relation between weight and size. It fixes neither.")],
 [(CR, "  $5.73\\times10^{-35}\\times\\sqrt N$ m, which is $\\sqrt{4\\pi N}$ Planck lengths. Reach, not a test.")],
 [(SA, "   - *Angles in step.* Light gets a rest frequency $\\sqrt{J/\\rho}$, at every wave vector, for")],
]
src = []
for n, g in enumerate(groups, 1):
    src.append("Sources %d:" % n); src.append(""); last = None
    for f, exc in g:
        q = exc.strip().replace('"', '\\"')
        if f is None: f = last; src.append('- same file :%d: "%s"' % (find(f, exc), q))
        else: src.append('- `%s`:%d: "%s"' % (f, find(f, exc), q))
        last = f
    src.append("")
rep["SOURCES"] = "\n".join(src).rstrip()
T = open(template, encoding="utf-8").read()
for k, v in rep.items(): T = T.replace("<<%s>>" % k, v)
left = re.findall(r"<<[A-Z0-9]+>>", T); assert not left, left
body = T.split("## Sources")[0]
assert "$$" not in body, [l for l in body.split("\n") if "$$" in l][:3]
open(outp, "w", encoding="utf-8").write(T); print("written", len(T.split("\n")), "lines"); print(head)
