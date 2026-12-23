"""Fills the result note of the step on a phase in the link from the saved output.
Usage: phase_mknote.py <prereg> <template> <out> <prereg commit> <repo root> <phase_tests.json> <clock>"""
import sys, re, os, json
prereg, template, outp, commit, root, fj, clock = sys.argv[1:8]
d = json.load(open(fj))
def find(f, exc):
    L = open(os.path.join(root, f), encoding="utf-8").read().split("\n"); h = [i + 1 for i, l in enumerate(L) if exc in l]; assert h, (f, exc); return h[0]
def sci(v, n=1):
    v = abs(v)
    if v == 0: return "nought"
    s = ("%." + str(n) + "e") % v; m, e = s.split("e"); return "$%s\\times10^{%d}$" % (m, int(e))
sc, dm, rb = d["simple cubic"], d["diamond"], d["R2b"]
par = lambda r: (max(r["N1"]["parity"][k]["largest_miss_from_even"] for k in ("L", "C", "S", "T")), max(r["N1"]["parity"][k]["largest_miss_from_odd"] for k in ("PC", "PS", "PT")))
# ---- the outcome this template is written for
assert sc["N0"]["holds"] and dm["N0"]["holds"] and sc["N1"]["a_holds"] and sc["N1"]["b_holds"] and dm["N1"]["a_holds"] and dm["N1"]["b_holds"]
assert (not sc["N2"]["holds"]) and dm["N2"]["holds"] and sc["N2"]["added_after"]["largest_action_over_strength"] < 1e-9
for r in (sc, dm):
    assert r["N1"]["rest_rate_space_even"] == 4 and r["N1"]["rest_rate_space_odd"] == 4 and r["N1"]["real_families_with_T"]["rest"] == 4 and r["N1"]["real_families_with_T"]["clean"] == 4
    assert r["N3"]["clean_links_with_a_phase"] == 4 and r["N3"]["families"]["PC"]["rest"] == 0 and r["N4"]["verdict"] == "PARTED AND ONE-SIDED" and r["N4"]["clean_links_with_a_phase_alone"]["equal"]
    assert r["N5"]["holds"] and r["N6"]["holds"] and r["N7"]["verdict"] == "THE LIGHTER COPY CAN BE MADE WEIGHTLESS" and r["R2c"]["clean_links_in_L_C_S_T"] == 4
assert sc["N8"]["verdict"] == "IT DOES NOT"
fam3 = lambda r: tuple(r["N3"]["families"][k]["clean"] for k in ("PC", "PS", "PT"))
assert fam3(sc) == (0, 3, 1) and fam3(dm) == (0, 4, 4)
n8rows = list(sc["N8"]["rows"].values()); n8c = max(x["contrast"] for rows in n8rows for x in rows)
n7dev = lambda r: max(abs(t["least_gap"] - t["first_order"]) for t in r["N7"]["table"])
verdict = dict(
 N0="**Holds** on both nets. Eight levels; the slopes to %s and %s; rest-rate space 8 and level space 8; four clean links in L, C and S, with a largest miss of %s and %s."
    % (sci(sc["N0"]["clifford_miss"]), sci(dm["N0"]["clifford_miss"]), sci(sc["N0"]["largest_miss_of_an_anticommutator"]), sci(dm["N0"]["largest_miss_of_an_anticommutator"])),
 N1="**Holds** on both nets. (a) %s and %s. (b) The real families act evenly to %s and %s; the families with a phase oddly to %s and %s. (c) Reported: the rest-rate space is 4 even and 4 odd on each net, as I expected; the level space is %d even and %d odd on each; with T let in the real families still reach 4 dimensions of rest rate and no more."
    % (sci(sc["N1"]["largest_imaginary_part_of_the_matrix_at_k0"]), sci(dm["N1"]["largest_imaginary_part_of_the_matrix_at_k0"]), sci(par(sc)[0]), sci(par(dm)[0]), sci(par(sc)[1]), sci(par(dm)[1]), sc["N1"]["level_space_even"], sc["N1"]["level_space_odd"]),
 N2="**Not met as written on simple cubic; holds on diamond (%s).** On simple cubic the quotient as fixed is one rounding error over another and comes out as %.1f; against the relabelling's strength its action is %s (§3)."
    % (sci(dm["N2"]["largest_action_of_a_relabelling_over_its_size"]), sc["N2"]["largest_action_of_a_relabelling_over_its_size"], sci(sc["N2"]["added_after"]["largest_action_over_strength"])),
 N3="**It was open: A CLEAN LINK WITH A PHASE EXISTS ON SIMPLE CUBIC.** Four independent ones: none on the contacts, three on the second separation, one on the third. No family with a phase has a part along X (table in §4).",
 N4="**It was open, and fell as I expected by head: PARTED AND ONE-SIDED.** Eight clean links; the largest miss of an anticommutator is %.3f; the largest contrast found is %.6f. The clean links with a phase taken alone hold the copies equal (miss %s)."
    % (sc["N4"]["all_clean_links"]["largest_miss_of_an_anticommutator"], sc["N4"]["all_clean_links"]["largest_contrast"], sci(sc["N4"]["clean_links_with_a_phase_alone"]["largest_miss_of_an_anticommutator"])),
 N5="**Holds** on both nets: to %s and %s, with a spread inside a four of %s and %s. The sines drawn ran from %.3f to %.6f on simple cubic and from %.3f to %.6f on diamond."
    % (sci(sc["N5"]["largest_miss_over_the_sum_of_squares"]), sci(dm["N5"]["largest_miss_over_the_sum_of_squares"]), sci(sc["N5"]["largest_spread_inside_a_four"]), sci(dm["N5"]["largest_spread_inside_a_four"]),
       sc["N5"]["sines_drawn_from"], sc["N5"]["sines_drawn_to"], dm["N5"]["sines_drawn_from"], dm["N5"]["sines_drawn_to"]),
 N6="**Holds** on both nets, with a pair at a right angle (sine 1 to rounding). Simple cubic: %s of 1e-3 at the meeting, %s away. Diamond: %s and %s."
    % (sci(sc["N6"]["miss_at_the_meeting_over_1e_3"]), sci(max(sc["N6"]["away"])), sci(dm["N6"]["miss_at_the_meeting_over_1e_3"]), sci(max(dm["N6"]["away"]))),
 N7="**It was open: THE LIGHTER COPY CAN BE MADE WEIGHTLESS on simple cubic.** At every listed x the least gap is the first-order value to %s; at x = 1 it is %s; the search finds %s. One listed setting is below 1e-7, so by the rule as fixed it is one setting and not a range."
    % (sci(n7dev(sc)), sci([t for t in sc["N7"]["table"] if t["x"] == 1.0][0]["least_gap"]), sci(sc["N7"]["least_gap_found_over_x"])),
 N8="**It was open: IT DOES NOT.** At every listed angle and on every axis the contrast is nought (%s at most) and there is no level part and no remainder. The rest-rate part falls as the cosine of the offset, and at 90 degrees the link has no action left (§4)."
    % (sci(n8c) if n8c > 0 else "nought"),
 N9="**Diamond, all open beforehand: A CLEAN LINK WITH A PHASE EXISTS** (four; none on the contacts; the second separation alone holds four and the third alone holds four). **PARTED AND ONE-SIDED** (largest miss %.3f, largest contrast %.6f; the links with a phase alone hold the copies equal, %s). N5 and N6 hold as given above. **THE LIGHTER COPY CAN BE MADE WEIGHTLESS**: the least gap is the first-order value to %s at the listed x and nought at x = 1; one listed setting is below 1e-7. A closer look, added after, finds a narrow band there (§5)."
    % (dm["N4"]["all_clean_links"]["largest_miss_of_an_anticommutator"], dm["N4"]["all_clean_links"]["largest_contrast"], sci(dm["N4"]["clean_links_with_a_phase_alone"]["largest_miss_of_an_anticommutator"]), sci(n7dev(dm))),
 R2="**Reported** in §4, §5 and §6. (c) The real family T adds no clean link on either net.",
 S2="**Simple cubic: A PHASE WITH A REAL LINK PARTS THE COPIES AND CAN LEAVE ONE WITH NO REST RATE. Diamond: A PHASE WITH A REAL LINK PARTS THE COPIES AND CAN LEAVE ONE WITH NO REST RATE.** The measured ratio is not derived.",
)
P = open(prereg, encoding="utf-8").read().split("\n"); frozen = []
for l in P:
    m = re.match(r'^- ([A-Z]\d+): "(.*)"\s*$', l)
    if m: frozen.append('- Frozen (%s): "%s" %s' % (m.group(1), m.group(2), verdict[m.group(1)]))
assert len(frozen) == 12
names = {"PC": "a phase on each contact", "PS": "a phase on each join of the second separation", "PT": "a phase on each join of the third separation", "PC, PS and PT together": "all three together"}
famrows = lambda r: "\n".join("| %s | %d | %d | %d | %d | %d |" % (names[k], v["numbers"], v["actions"], v["rest"], v["level"], v["clean"]) for k, v in r["N3"]["families"].items())
n7rows = lambda r: "\n".join("| %s | %s | %s |" % (("%g" % t["x"]), ("%.9f" % t["least_gap"]) if t["least_gap"] > 1e-12 else sci(t["least_gap"]), "%.9f" % t["first_order"]) for t in r["N7"]["table"])
closer = "\n".join("| %s | %s | %s |" % (("%+.0e" % t["x_minus_1"]) if t["x_minus_1"] else "0", sci(t["least_gap"], 2), sci(t["first_order"], 2)) for t in dm["N7_closer_added_after"]["rows"])
n8 = "\n".join("| %d | %.6f | %s | %s | %s |" % (x["phi"], x["rest"], sci(x["level"]), sci(x["remainder"]), sci(x["contrast"])) for x in n8rows[0])
for rows in n8rows[1:]: assert max(abs(a["rest"] - b["rest"]) for a, b in zip(rows, n8rows[0])) < 1e-9
ncl = lambda dd: sum(1 for v in dd.values() if isinstance(v, dict) and v.get("clean", True))
lev1 = sorted(dm["N7"]["levels_at_the_meeting_at_x_1"])[2:6]
cl_sc = [t for t in sc["N7_closer_added_after"]["rows"] if abs(abs(t["x_minus_1"]) - 1e-5) < 1e-12]
LR = "research/2026-12-23_linking-the-two-hands-a-ripple-gives-a-rest-rate-on-simple-cubic-and-diamond-and-holds-the-two-copies-equal-on-our-two-nets-only-an-uneven-link-does_result.md"
src = ["Sources 1:", "", '- `%s`:%d: "%s"' % (LR, find(LR, "The copies** (J2, J3). The largest miss of an anticommutator from a multiple of the"), "The copies (J2, J3). The largest miss of an anticommutator from a multiple of the"),
       '- same file :%d: "%s"' % (find(LR, "30. **The second copy weighs the same under every real link. A count against those nets,"), "30. The second copy weighs the same under every real link. A count against those nets,")]
rep = {
 "CLOCK": clock, "PREREG": prereg, "PRECOMMIT": commit, "FROZEN": "\n".join(frozen), "SOURCES": "\n".join(src),
 "SC_ALONE": sci(sc["N4"]["clean_links_with_a_phase_alone"]["largest_miss_of_an_anticommutator"]), "D_ALONE": sci(dm["N4"]["clean_links_with_a_phase_alone"]["largest_miss_of_an_anticommutator"]),
 "SC_N5": sci(sc["N5"]["largest_miss_over_the_sum_of_squares"]), "D_N5": sci(dm["N5"]["largest_miss_over_the_sum_of_squares"]),
 "SC_TB": "%.6f" % sc["pair"]["time_backwards_added_after"]["share_of_the_heavier_copy_carried_into_the_lighter"], "D_TB": "%.6f" % dm["pair"]["time_backwards_added_after"]["share_of_the_heavier_copy_carried_into_the_lighter"],
 "SC_PC_REST": sci(sc["N3"]["families"]["PC"]["largest_rest_part_of_one_element_over_its_size"]), "D_PC_REST": sci(dm["N3"]["families"]["PC"]["largest_rest_part_of_one_element_over_its_size"]),
 "R_SHORT": "%.4f" % rb["shortfall_from_equal_per_cent"], "R_ANG": "%.4f" % rb["angle_short_of_a_right_angle_degrees"], "R_RATIO": "%.9f" % rb["ratio_of_the_two_kinds_at_a_right_angle"], "R_SIN": "%.11f" % rb["sine_at_equal_sizes"],
 "SC_MSIZE": sci(sc["N2"]["added_after"]["size_of_the_whole_matrix_at_the_meeting"]), "SC_RSIZE": sci(sc["N2"]["added_after"]["least_size_at_the_meeting"]), "SC_N2Q": "%.1f" % sc["N2"]["largest_action_of_a_relabelling_over_its_size"],
 "SC_N2S": sci(sc["N2"]["added_after"]["largest_action_over_strength"]), "D_N2Q": sci(dm["N2"]["largest_action_of_a_relabelling_over_its_size"]),
 "SC_IMAG": sci(sc["N1"]["largest_imaginary_part_of_the_matrix_at_k0"]), "SC_TT": sci(sc["N1"]["twice_backwards_is_the_identity_miss"]), "SC_SLOPE": sci(sc["N1"]["slopes_odd_miss"]), "SC_XEVEN": sci(sc["N1"]["X_even_miss"]),
 "SC_LE": str(sc["N1"]["level_space_even"]), "SC_LO": str(sc["N1"]["level_space_odd"]), "SC_FAM": famrows(sc), "D_FAM": famrows(dm),
 "SC_NSECOND": str(ncl(sc["R2a"]["second"])), "SC_NTHIRD": str(ncl(sc["R2a"]["third"])), "SC_NAMED": str(sc["R2a"]["independent_plain_clean_patterns"]), "SC_SPAN": sci(sc["R2a"]["largest_part_of_a_clean_link_with_a_phase_outside_their_span"]),
 "SC_N4_MISS": "%.3f" % sc["N4"]["all_clean_links"]["largest_miss_of_an_anticommutator"], "SC_N4_CON": "%.6f" % sc["N4"]["all_clean_links"]["largest_contrast"],
 "SC_N6_AT": sci(sc["N6"]["miss_at_the_meeting_over_1e_3"]), "SC_N6_AWAY": sci(max(sc["N6"]["away"])), "SC_SA": "%.3f" % sc["pair"]["strength_of_the_real_link"], "SC_SB": "%.3f" % sc["pair"]["strength_of_the_link_with_a_phase"],
 "SC_N7": n7rows(sc), "SC_N7_MIN": sci(sc["N7"]["least_gap_found_over_x"]), "SC_N7_X": "%.9f" % sc["N7"]["at_x"], "SC_CL_1": sci(cl_sc[0]["least_gap"], 2), "SC_N8": n8,
 "SC_T_REST": sci(sc["R2c"]["real_third_neighbours_alone"]["largest_rest_part_of_one_element_over_its_size"]),
 "D_IMAG": sci(dm["N1"]["largest_imaginary_part_of_the_matrix_at_k0"]), "D_TT": sci(dm["N1"]["twice_backwards_is_the_identity_miss"]), "D_LE": str(dm["N1"]["level_space_even"]), "D_LO": str(dm["N1"]["level_space_odd"]),
 "D_NSECOND": str(len(dm["R2a"]["second"]["clean_plain_patterns"])), "D_NTHIRD": str(len(dm["R2a"]["third"]["clean_plain_patterns"])), "D_SPAN": sci(dm["R2a"]["part_of_the_clean_links_with_a_phase_outside_the_span_of_both"]),
 "D_N4_MISS": "%.3f" % dm["N4"]["all_clean_links"]["largest_miss_of_an_anticommutator"], "D_N4_CON": "%.6f" % dm["N4"]["all_clean_links"]["largest_contrast"],
 "D_N6_AT": sci(dm["N6"]["miss_at_the_meeting_over_1e_3"]), "D_N6_AWAY": sci(max(dm["N6"]["away"])), "D_SA": "%.3f" % dm["pair"]["strength_of_the_real_link"], "D_SB": "%.3f" % dm["pair"]["strength_of_the_link_with_a_phase"],
 "D_N7": n7rows(dm), "D_N7_MIN": sci(dm["N7"]["least_gap_found_over_x"]), "D_N7_X": "%.7f" % dm["N7"]["at_x"], "D_LEV_LO": sci(min(abs(x) for x in lev1), 2), "D_LEV_HI": sci(max(abs(x) for x in lev1), 2),
 "D_CLOSER": closer, "D_NODE": sci(dm["N7_closer_added_after"]["its_distance_from_k0"]),
}
assert dm["R2a"]["second"]["independent"] == 4 and dm["R2a"]["third"]["independent"] == 4 and sc["R2a"]["independent_plain_clean_patterns"] == 4 and ncl(sc["R2a"]["contacts"]) == 0
T = open(template, encoding="utf-8").read()
for k, v in rep.items():
    assert "<<%s>>" % k in T, k; T = T.replace("<<%s>>" % k, v)
assert "<<" not in T, re.findall(r"<<[A-Z0-9_]+>>", T)
open(outp, "w", encoding="utf-8").write(T); print("written", len(T.split("\n")), "lines")
