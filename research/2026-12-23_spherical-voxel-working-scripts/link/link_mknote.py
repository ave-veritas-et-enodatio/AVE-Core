"""Fills the result note of the step on linking the two hands from the saved output.
Usage: link_mknote.py <prereg> <template> <out> <prereg commit> <repo root> <link_tests.json> <clock>"""
import sys, re, os, json, math
prereg, template, outp, commit, root, fj, clock = sys.argv[1:8]
d = json.load(open(fj))
def find(f, exc):
    L = open(os.path.join(root, f), encoding="utf-8").read().split("\n"); h = [i + 1 for i, l in enumerate(L) if exc in l]; assert h, (f, exc); return h[0]
def sci(v, n=1):
    v = abs(v)
    if v == 0: return "nought"
    s = ("%." + str(n) + "e") % v; m, e = s.split("e"); return "$%s\\times10^{%d}$" % (m, int(e))
sc, dm, pr = d["simple cubic"], d["diamond"], d["our two nets"]
j9, j10, j11, ra = d["J9"], d["J10"], d["J11"], d["R1_arithmetic"]
s3 = math.sqrt(3)
# ---- the fixed lines, judged from the saved output
xdev = lambda r: max(abs(abs(x) - 1) for x in r["J0"]["X_eigenvalues"])
xcount = lambda r: (sum(1 for x in r["J0"]["X_eigenvalues"] if x > 0), sum(1 for x in r["J0"]["X_eigenvalues"] if x < 0))
j0 = (max(abs(x) for x in sc["J0"]["levels_at_k0"]) < 1e-10 and dm["J0"]["distance_from_the_named_place"] < 1e-4 and dm["J0"]["spread_of_the_meeting_levels"] < 1e-8
      and abs(dm["J0"]["meeting_level"] + 2) < 1e-6 and max(abs(x + 2) for x in dm["J0"]["levels_at_k0"][:8]) < 1e-6 and pr["J0"]["upper_four_miss_from_root3"] < 1e-12
      and max(sc["J0"]["clifford_miss"], dm["J0"]["clifford_miss"], pr["J0"]["clifford_miss"]) < 1e-7 and max(xdev(sc), xdev(dm), xdev(pr)) < 1e-7
      and xcount(sc) == (4, 4) and xcount(dm) == (4, 4) and xcount(pr) == (2, 2))
pt = sc["J1"]["patterns"]; tc = sc["two_colour_level"]
others = [k for k in pt if k not in ("000", "111")]
j1 = (pt["000"]["rest"] < 1e-10 and pt["000"]["remainder"] < 1e-10 and pt["000"]["level"] > 1 and tc["level"] < 1e-10 and tc["remainder"] < 1e-10 and tc["square_minus_unit"] < 1e-10
      and abs(tc["rates"][0] - 1) < 1e-10 and abs(tc["rates"][1] - 1) < 1e-10 and max(sc["J1"]["full_matrix_worst_miss"].values()) < 1e-12
      and len(others) == 6 and all(pt[k]["rest"] < 1e-10 and pt[k]["level"] < 1e-10 for k in others))
j2 = sc["J2"]["equal"] and sc["J2"]["clean"] >= 1
j3 = sc["J3"]["equal"]                               # the statement of J2 with second neighbours let in: it holds, against my expectation
j4a = dm["J4a_two_colour_action"] < 1e-10
j4b = dm["J4b"]["levels, contacts and second neighbours"]["found"]
j4c = dm["J4c_without_second_neighbours"]["equal"] and dm["J4c_with_second_neighbours"]["equal"]
J5 = pr["J5"]; j5 = J5["holds"]
J6 = pr["J6"]; j6 = J6["holds"]
J7 = pr["J7"]; j7 = J7["b_holds"] and J7["c_holds"] and J7["d"]["holds"]
j8 = sc["J8"]["holds"] and dm["J8"]["holds"] and pr["J8"]["holds"]
assert all((j0, j1, j2, j3, j4a, j4b, j4c, j5, j6, j7, j8, j9["holds"], j10["a_holds"], j10["b_holds"], j10["c_holds"], j11["holds"])), "the template is written for this outcome"
assert pr["joins"]["nearest"] == 8 and pr["joins"]["second"] == 48 and J6["clean_link"]["found"]
NFAR = pr["joins"]["second"]
cliff = max(sc["J0"]["clifford_miss"], dm["J0"]["clifford_miss"], pr["J0"]["clifford_miss"])
j7c = J7["c"]
verdict = dict(
 J0="**Holds.** (a) all eight within %s of nought; (b) the search ends %s from the named place, the lowest eight within %s of each other and %s of $-2$; (c) within %s; (d) to %s at worst; (e) to %s, with the counts as fixed."
    % (sci(max(abs(x) for x in sc["J0"]["levels_at_k0"])), sci(dm["J0"]["distance_from_the_named_place"]), sci(dm["J0"]["spread_of_the_meeting_levels"]), sci(max(abs(x + 2) for x in dm["J0"]["levels_at_k0"][:8])),
       sci(pr["J0"]["upper_four_miss_from_root3"]), sci(cliff), sci(max(xdev(sc), xdev(dm), xdev(pr)))),
 J1="**Holds.** The two-colour level: level part %s, remainder %s, square against the unit matrix %s; full matrix to %s. The other six: no rest-rate part and no level part (%s at most)."
    % (sci(tc["level"]), sci(tc["remainder"]), sci(tc["square_minus_unit"]), sci(max(sc["J1"]["full_matrix_worst_miss"].values())), sci(max(max(pt[k]["rest"], pt[k]["level"]) for k in others))),
 J2="**Holds; it was open.** %d independent clean links; the largest miss of an anticommutator is %s. The copies' rest rates are equal in every mixture." % (sc["J2"]["clean"], sci(sc["J2"]["largest_miss_of_an_anticommutator"])),
 J3="**Holds. I expected it to fail, and was wrong (§3).** With the second neighbours let in there are still %d clean links and the largest miss is %s. Real second-neighbour hops have no rest-rate part on simple cubic."
    % (sc["J3"]["clean"], sci(sc["J3"]["largest_miss_of_an_anticommutator"])),
 J4="**Holds, all three; (b) and (c) were open.** (a) action %s. (b) A clean link exists: rest-rate part %.3f of its size among all three families, level part and remainder below %s of it. (c) Equal without the second neighbours (miss %s) and with them (%s)."
    % (sci(dm["J4a_two_colour_action"]), dm["J4b"]["levels, contacts and second neighbours"]["rest_over_size"],
       sci(max(max(v["level_over_size"], v["remainder_over_size"]) for v in dm["J4b"].values()), 0), sci(dm["J4c_without_second_neighbours"]["largest_miss_of_an_anticommutator"]), sci(dm["J4c_with_second_neighbours"]["largest_miss_of_an_anticommutator"])),
 J5="**Holds, with the link's size read as its strength, a measure chosen after the output was seen (§3).** Largest over %d links: (a) %s, (b) %s, (c) %s and %s, (d) %s. Worked on all %d joins of the second separation; the test note's 24 was a miscount."
    % (J5["number_of_links_worked"], sci(J5["a_nearest_real"]), sci(J5["b_nearest_with_phases"]), sci(J5["c_second_one_strength"]), sci(J5["c_second_random_made_even"]), sci(J5["d_levels_and_contacts_made_even"]), NFAR),
 J6="**Holds.** Worked on all %d joins of the second separation. Largest rest rate over the 40 draws %.3f; the draw against its uneven part to %s." % (NFAR, J6["largest_rest_rate_over_40_draws_of_unit_size"], sci(J6["worst_miss_between_the_draw_and_its_uneven_part"])),
 J7="**(a), which was open: the four levels stay together**, to %s. **(b) holds:** the middle two meet at P itself. **(c) holds:** in all ten the middle two still meet, the least gap being %s. **(d) holds:** least gap %.6f."
    % (sci(J7["a_parting_of_the_four"]), (sci(max(x["least_gap"] for x in j7c)) + " at most") if max(x["least_gap"] for x in j7c) > 0 else "nought to rounding", J7["d"]["least_gap"]),
 J8="**Holds** in all three cases. At the meeting: %s, %s and %s of the rate. Away from it: %s, %s and %s."
    % (sci(sc["J8"]["miss_at_the_meeting_over_the_rate"]), sci(dm["J8"]["miss_at_the_meeting_over_the_rate"]), sci(pr["J8"]["miss_at_the_meeting_over_the_rate"]),
       sci(max(sc["J8"]["away"])), sci(max(dm["J8"]["away"])), sci(max(pr["J8"]["away"]))),
 J9="**Holds.** (a) to %s; (b) to %s; (c) ratio %.3f; (d) to %s." % (sci(j9["a_worst_miss"]), sci(j9["b_miss"]), j9["c_ratio"], sci(j9["d_worst_miss"])),
 J10="**Holds.** (a) %s at most; (b) as fixed, one half at Brewster's angle to %s; (c) to %s and to %s."
     % (sci(max(j10["a_share_of_the_arriving_hand"].values())), sci(abs(list(j10["b"].values())[3]["share_of_the_arriving_hand"] - 0.5)),
        sci(max(v["miss"] for v in j10["c_step_of_height_2E"].values())), sci(max(v["miss_from_one"] for v in j10["c_step_of_height_E"].values()))),
 J11="**Holds.** Paired levels to %s; the level without a partner as fixed." % sci(j11["worst_miss_of_the_paired_levels"]),
 R1="Reported in §8.",
 S1="**SIMPLE CUBIC: LINK FOUND AND THE COPIES ARE HELD EQUAL. DIAMOND: LINK FOUND AND THE COPIES ARE HELD EQUAL. OUR NET WITH ITS NET OF CELLS: NO EVEN-HANDED LINK, AN UNEVEN ONE EXISTS.**")
fro = []
for line in open(os.path.join(root, prereg), encoding="utf-8").read().split("\n"):
    m = re.match(r'^- ([A-Z]\d+): "(.*)"\s*$', line)
    if m: fro.append('- Frozen (%s): "%s" %s' % (m.group(1), m.group(2), verdict[m.group(1)]))
assert len(fro) == 14, len(fro)
def famrows(fm, order, withx=False):
    rows = []
    for k, lab in order:
        f = fm[k]
        rows.append("| %s | %d | %d | %d | %d | %s%d |" % (lab, f["numbers"], f["actions"], f["rest"], f["level"], ("%s | " % ("yes" if f["alongX"] else "no")) if withx else "", f["clean"]))
    return "\n".join(rows)
o1 = [("levels", "a level on each sphere"), ("contacts", "a real change to each contact's hop"), ("second neighbours", "a real hop between second neighbours"),
      ("levels and contacts", "levels and contacts together"), ("levels, contacts and second neighbours", "all three together")]
o2 = [("levels", "a level on each place"), ("contacts", "a real change to each contact's hop"), ("nearest joins, real", "the nearest joins, real"),
      ("nearest joins, real and with a phase", "the nearest joins, real and with a phase"), ("second joins", "the joins of the second separation, real"), ("all together", "all together")]
# J10 rows
bk = list(j10["b"].keys()); rows10 = []
for k in bk:
    a = float(k); ka = str(a) if str(a) in j10["a_share_of_the_arriving_hand"] else None
    pec = sci(j10["a_share_of_the_arriving_hand"][ka]) if ka else ""
    g = j10["b"][k]; w2 = j10["c_step_of_height_2E"].get(str(a)); w1 = j10["c_step_of_height_E"].get(str(a))
    rows10.append("| %s | %s | %.6f | %.4f | %s | %s |" % (("%.1f" % a) if ka or abs(a - 50) < 1e-9 else ("%.2f (Brewster)" % a), pec, g["share_of_the_arriving_hand"], g["share_turned_back"],
                                                        ("%.6f" % w2["turned_back"]) if w2 else "", ("%.6f" % w1["turned_back"]) if w1 else ""))
x1 = sc["X1_added_after"]; x2 = dm["X2_added_after"]
clean2 = [k for k, v in x2.items() if v["rest"] > 1e-6 and v["level"] < 1e-9 and v["remainder"] < 1e-9]
assert len(clean2) == 4 and len(x1["clean among them"]) == 4
assert sum(1 for v in x2.values() if v["rest"] < 1e-9 and v["level"] < 1e-9 and v["remainder"] > 1e-6) == 10
dr = sorted(x[0] for x in J6["draws"]); ov = pr["R1_overlap_of_filled_over_empty_at_filling_6_with_nearest_joins"]
wh = pr["R1_where_the_middle_levels_still_meet_fractions_of_the_reciprocal_vectors_then_upper_four_levels"]; assert wh and all(abs(x - 0.5) < 1e-3 for x in wh[0][:3])
V = dict(PREREG=prereg, PRECOMMIT=commit, CLOCK=clock, NFAR=str(NFAR), OV0="%.4f" % ov["+0.00"], OV25="%.4f" % ov["+0.25"], OV50="%.4f" % ov["+0.50"], OV100="%.4f" % ov["+1.00"],
 OVU="%.4f" % pr["R1_overlap_with_the_clean_uneven_link_0.05"],
 SC_SN_REST=sci(sc["families"]["second neighbours"]["largest_rest_part_of_one_element_over_its_size"]), ONE_ATP=sci(J5["c_second_one_strength_norm_of_its_matrix_at_P"]),
 ONE_FIRST="%.3f" % J5["c_second_one_strength_by_the_measure_first_coded"], NLINKS=str(J5["number_of_links_worked"]),
 J5_FIRST=sci(J5["largest_over_all_draws_by_the_measure_first_coded_leaving_out_the_equal_joins"]), J7A_ACT=sci(J7["a_action_parts"]["action"]),
 J7A_SHIFT="%.6f" % (J7["a_levels_at_P"][0] - s3), J7A_PART=sci(J7["a_parting_of_the_four"]), J7A_LEV="%.7f" % J7["a_levels_at_P"][0],
 SC_N=str(sc["J0"]["spheres"]), SC_E=str(sc["J0"]["contacts"]), SC_SPREAD=sci(max(abs(x) for x in sc["J0"]["levels_at_k0"])), SC_CLIFF=sci(sc["J0"]["clifford_miss"]),
 SC_DR=str(sc["J0"]["rest_rate_space"]), SC_DS=str(sc["J0"]["level_space"]), SC_FAM=famrows(sc["families"], o1),
 SC_X1_ANTI=sci(x1["largest anticommutator among the clean patterns, over the product of their norms"]), SC_X1_SPAN=sci(x1["largest part of a clean link outside the span of these patterns"]),
 SC_TC_LEVEL=sci(tc["level"]), SC_TC_REM=sci(tc["remainder"]), SC_TC_SQ=sci(tc["square_minus_unit"]), SC_J1_A=sci(sc["J1"]["full_matrix_worst_miss"]["0.3"]), SC_J1_B=sci(sc["J1"]["full_matrix_worst_miss"]["0.001"]),
 SC_J2_MISS=sci(sc["J2"]["largest_miss_of_an_anticommutator"]), SC_J3_MISS=sci(sc["J3"]["largest_miss_of_an_anticommutator"]), SC_J2_CON=sci(sc["J2"]["largest_contrast"]), SC_J3_CON=sci(sc["J3"]["largest_contrast"]),
 SC_J8_A=sci(sc["J8"]["miss_at_the_meeting_over_the_rate"]), SC_J8_B=sci(max(sc["J8"]["away"])),
 D_N=str(dm["J0"]["spheres"]), D_E=str(dm["J0"]["contacts"]), D_DIST=sci(dm["J0"]["distance_from_the_named_place"]), D_SPREAD=sci(dm["J0"]["spread_of_the_meeting_levels"]),
 D_LEVEL="$%.6f$" % dm["J0"]["meeting_level"], D_CLIFF=sci(dm["J0"]["clifford_miss"]), D_FAM=famrows(dm["families"], o1), D_TC_ACT=sci(dm["J4a_two_colour_action"]),
 D_B_LEV="%.3f" % dm["J4b"]["levels"]["rest_over_size"], D_B_CON="%.3f" % dm["J4b"]["contacts"]["rest_over_size"], D_B_SEC="%.3f" % dm["J4b"]["second neighbours"]["rest_over_size"],
 D_B_ALL="%.3f" % dm["J4b"]["levels, contacts and second neighbours"]["rest_over_size"], D_B_OTHER=sci(max(max(v["level_over_size"], v["remainder_over_size"]) for v in dm["J4b"].values()), 0),
 D_X2_REST="%.3f" % x2[clean2[0]]["rest"], D_C_MISS0=sci(dm["J4c_without_second_neighbours"]["largest_miss_of_an_anticommutator"]), D_C_MISS1=sci(dm["J4c_with_second_neighbours"]["largest_miss_of_an_anticommutator"]),
 D_C_CON0=sci(dm["J4c_without_second_neighbours"]["largest_contrast"]), D_C_CON1=sci(dm["J4c_with_second_neighbours"]["largest_contrast"]),
 D_J8_A=sci(dm["J8"]["miss_at_the_meeting_over_the_rate"]), D_J8_B=sci(max(dm["J8"]["away"])),
 P_MISS=sci(pr["J0"]["upper_four_miss_from_root3"]), P_CLIFF=sci(pr["J0"]["clifford_miss"]), P_XOURS="%+d" % round(pr["J0"]["X_on_our_net"]), P_DR=str(pr["J0"]["rest_rate_space"]), P_DS=str(pr["J0"]["level_space"]),
 P_EVEN=sci(pr["plain_hop_is_even_handed_miss"]), P_NEAR=str(pr["joins"]["nearest"]), P_FAM=famrows(pr["families"], o2, True),
 J5A=sci(J5["a_nearest_real"]), J5B=sci(J5["b_nearest_with_phases"]), J5C1=sci(J5["c_second_one_strength"]), J5C2=sci(J5["c_second_random_made_even"]), J5D=sci(J5["d_levels_and_contacts_made_even"]),
 J5_ACT="%.1f" % (sum(J5["action_over_size_of_the_draws_made_even"].values()) / 3), J5_NEARMISS=sci(J5["nearest_joins_are_even_handed_whatever_the_phase_miss"]),
 J6_MIN="%.3f" % dr[0], J6_MAX="%.3f" % dr[-1], J6_MED="%.3f" % dr[len(dr) // 2], J6_MISS=sci(J6["worst_miss_between_the_draw_and_its_uneven_part"]),
 P_SINGLE="%.3f" % pr["families"]["second joins"]["largest_rest_part_of_one_element_over_its_size"], J6_CLEAN=str(J6["clean_links_among_the_second_joins"]),
 J6_EVENACT=sci(J6["clean_link"]["even_part_action"]), J6_RATE="%.3f" % J6["clean_link"]["rate_over_size"], J6_PM=sci(J6["largest_difference_of_rest_rate_between_P_and_minus_P"]),
 J7C_PLO="%.3f" % min(x["parting_of_the_four_at_P"] for x in j7c), J7C_PHI="%.3f" % max(x["parting_of_the_four_at_P"] for x in j7c),
 J7C_DLO="%.3f" % min(x["where_from_P"] for x in j7c), J7C_DHI="%.3f" % max(x["where_from_P"] for x in j7c),
 J7C_GAP=((sci(max(x["least_gap"] for x in j7c)) + " at most") if max(x["least_gap"] for x in j7c) > 0 else "nought to rounding"),
 J7D_LEV=", ".join("%.5f" % x for x in J7["d"]["levels_at_P"]), J7D_GAP="%.6f" % J7["d"]["least_gap"],
 P_J8_A=sci(pr["J8"]["miss_at_the_meeting_over_the_rate"]), P_J8_B=sci(max(pr["J8"]["away"])),
 J9_ZR="%.0f" % j9["a_impedance_ratio_end_to_end"], J9A_LOW=sci(j9["a_lowest_squared_frequency"], 3), J9A_CUT="%.6f" % j9["a_cut_off"], J9A_MISS=sci(j9["a_worst_miss"]),
 J9B_LOW=sci(j9["b_lowest"], 3), J9B_MISS=sci(j9["b_miss"]), J9C_200=sci(j9["c_lowest_200"], 3), J9C_400=sci(j9["c_lowest_400"], 3), J9C_RATIO="%.3f" % j9["c_ratio"],
 J9D_LO="%.6f" % j9["d_band_edges_found"][0], J9D_HI="%.6f" % j9["d_band_edges_found"][1], J9D_MISS=sci(j9["d_worst_miss"]),
 J10_ROWS="\n".join(rows10), BREW="%.2f" % float(bk[3]), J11_MISS=sci(j11["worst_miss_of_the_paired_levels"]),
 SC_SINGLE="%.2f" % sc["families"]["contacts"]["largest_rest_part_of_one_element_over_its_size"], D_SINGLE="%.2f" % dm["families"]["contacts"]["largest_rest_part_of_one_element_over_its_size"],
 SC_GAP="%.6f" % sc["R1_least_gap_over_the_zone_two_colour_level_0.05"], D_GAP="%.5f" % dm["R1_least_gap_over_the_zone_clean_link_larger_rate_0.05"]["least_gap"],
 P_GAP=sci(pr["R1_least_gap_over_the_zone_clean_uneven_link_0.05"]), P_HLEV="%.4f" % wh[0][3], P_HWHERE="(%.1f, %.1f, %.1f)" % tuple(wh[0][:3]), P_HBELOW="%.3f" % (s3 - wh[0][3]),
 RISE=sci(ra["rise_of_impedance_for_each_grain_at_the_grain_bound"], 2), BFLUX=sci(ra["flux_density_tesla"], 2), AREA="%.2f" % ra["area_of_one_unit_over_lambda_bar_squared"],
 UFLUX="%.1f" % ra["field_energy_for_each_lambda_bar_over_electron"])
R = "research/"
HR = R + "2026-12-23_both-hands-at-one-level-found-on-simple-cubic-diamond-and-face-centred-with-half-a-turn-through-their-rings-not-on-our-net-whose-hand-sets-the-two-hands-apart_result.md"
GN = R + "2026-12-23_the-mediums-graph-and-the-graph-of-energy-transfer-how-the-older-work-used-srs-laves-and-k4-and-how-that-sits-against-the-branch_note.md"
RG = R + "2026-12-23_the-pattern-as-a-spinning-superconducting-ring-magnetic-flux-too-large-and-too-magnetic-electric-flux-at-the-electrons-length-a-pierced-voxel-only-the-seat-pair-making-a-gap_result.md"
groups = [
 [(HR, "(d) link of the electron's weight over that hop"), (None, "- **Question 25.** Every case that passes holds two pairs where the electron is one. Is")],
 [(GN, "each side along the line square to its three contacts. The next are six at 1.5811 $d$.")],
 [(RG, "A RING HOLDING WHOLE UNITS OF MAGNETIC FLUX IS TOO LARGE AND TOO MAGNETIC TO BE THE ELECTRON")],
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
T = open(template, encoding="utf-8").read()
T = T.replace("<<FROZEN>>", "\n".join(fro).rstrip()).replace("<<SOURCES>>", "\n".join(src).rstrip())
for k, v in V.items(): T = T.replace("<<" + k + ">>", v)
left = re.findall(r"<<[A-Z0-9_]+>>", T); assert not left, left
open(outp, "w", encoding="utf-8").write(T); print("written", len(T.split("\n")), "lines")
