"""Fills the result note of the step on the ring as the source of the missing partner from the saved output.
Usage: twist_mknote.py <prereg> <template> <out> <prereg commit> <repo root> <twist_tests.json>"""
import sys, re, os, json, math
prereg, template, outp, commit, root, fj = sys.argv[1:7]
d = json.load(open(fj))
def find(f, exc):
    L = open(os.path.join(root, f), encoding="utf-8").read().split("\n"); h = [i + 1 for i, l in enumerate(L) if exc in l]; assert h, (f, exc); return h[0]
def sci(v, n=1):
    if v == 0: return "exactly"
    s = ("%." + str(n) + "e") % v; m, e = s.split("e"); return "$%s\\times10^{%d}$" % (m, int(e))
s3 = math.sqrt(3)
K0, K1, K2, K3, K4, K5, K6, R1 = (d[k] for k in ("K0", "K1", "K2", "K3", "K4", "K5", "K6", "R1"))
# ---- the fixed lines, judged
k0 = (max(abs(abs(x) - s3) for x in K0["levels_P"]) < 1e-9 and abs(K0["turning_P"] + 1) < 1e-6 and abs(K0["turning_minus_P"] + 1) < 1e-6
      and max(abs(x - s3) for x in K0["cube_levels_corner"][4:]) < 1e-9 and abs(K0["cube_turning_upper_two_radius_0p3"] + 2) < 1e-4)
k1 = K1["worst"] < 1e-10
k2 = (abs(K2["plain_level_P"] - K2["plain_level_minus_P"]) < 1e-9 and abs(K2["plain_turning_P"] - K2["plain_turning_minus_P"]) < 1e-6 and K2["two_state_places"] == 16
      and K2["two_state_worst_levels_difference"] < 1e-10 and K2["two_state_worst_turning_difference"] < 1e-3)
k3 = len(K3) == 40 and all(r["gap_on_sphere"] > 0.05 and abs(r["turning_upper_two"] + 2) < 1e-4 for r in K3)
k4 = len(K4) == 20 and all(abs(r["product_phase_over_pi"] - 1) * math.pi < 0.02 and r["largest_overlap_with_reverse"] < 0.02 for r in K4)
k5 = all(r["edge_against_winding"] < 1e-12 and r["second_edge_is_first_one_turn_on"] < 1e-12 and max(abs(x + 1) for x in r["band_normal_dot_after_one_turn"]) < 1e-12
         and abs(r["torus_outward_normal_dot_after_one_turn"] - 1) < 1e-12 for r in K5)
k6 = all(r["relative_difference"] < 1e-12 and r["rates_relative_difference"] < 1e-12 for r in K6)
assert all((k0, k1, k2, k3, k4, k5, k6)), (k0, k1, k2, k3, k4, k5, k6)       # the template is written for this outcome
k3gap = min(r["gap_on_sphere"] for r in K3); k3in = max(r["least_middle_gap_inside"] for r in K3); k3t = max(abs(r["turning_upper_two"] + 2) for r in K3)
k4ph = max(abs(r["product_phase_over_pi"] - 1) * math.pi for r in K4); k4ov = max(r["largest_overlap_with_reverse"] for r in K4); k4mod = min(r["product_modulus"] for r in K4)
tb = K2["two_state_turning_by_level"]; assert tb == {"-0.01452": [1], "+0.01452": [-1]}, tb
verdict = dict(
 K0="**Holds.** Levels at P $\\pm$%.6f, each twice; turning number %.6f at P and %.6f at minus P. Cube cell: %d spheres, %d contacts, four levels at $+\\sqrt3$ at the corner; the upper two and lower two are %.3f apart at the least on the sphere, and the turning number of the upper two is %.6f."
    % (K0["levels_P"][3], K0["turning_P"], K0["turning_minus_P"], K0["cube_spheres"], K0["cube_contacts"], K0["cube_gap_on_sphere_between_upper_two_and_lower_two"], K0["cube_turning_upper_two_radius_0p3"]),
 K1="**Holds.** Largest difference %s over all the rules: plain hop %s, sign patterns %s, two-state unit %s at worst."
    % (sci(K1["worst"]), sci(K1["plain hop"]), sci(K1["40 sign patterns on the doubled cell"]), sci(max(K1["two-state unit"].values()))),
 K2="**Holds.** Plain hop: level %.6f at both, turning number %.6f and %.6f. Two-state unit: all sixteen places; levels at the reverse agree to %s and turning numbers to %s."
    % (K2["plain_level_P"], K2["plain_turning_P"], K2["plain_turning_minus_P"], sci(K2["two_state_worst_levels_difference"]), sci(K2["two_state_worst_turning_difference"])),
 K3="**Holds.** In all forty the least gap on the sphere is %.3f or more and the turning number is $-2$ to %s. (A search inside finds the middle levels meeting in every one, gap %s at worst; reported.)" % (k3gap, sci(k3t), sci(k3in)),
 K4="**Holds.** On all twenty planes the phase is within %.4f of $\\pi$ and the overlap with the reverse is %.4f at most. (The product's size is %.3f, short of 1 because the circle is taken in 400 steps.)" % (k4ph, k4ov, k4mod),
 K5="**Holds.** Edge against winding %s; normal reversed to %s; the torus's outward normal the same to %s."
    % (sci(max(r["edge_against_winding"] for r in K5)), sci(max(max(abs(x + 1) for x in r["band_normal_dot_after_one_turn"]) for r in K5)), sci(max(abs(r["torus_outward_normal_dot_after_one_turn"] - 1) for r in K5))),
 K6="**Holds**, in size: %s, %s and %s at the three speeds. The sign is the direction the pattern moves in that frame." % tuple(sci(r["relative_difference"]) for r in K6),
 R1="Reported in §8.",
 S1="**PROGRADE AND RETROGRADE ARE AT ONE LEVEL BUT OF ONE HAND, AND THE RING DOES NOT SUPPLY THE PARTNER.** K1, K2, K3 and K4 all hold.")
fro = []
for line in open(os.path.join(root, prereg), encoding="utf-8").read().split("\n"):
    m = re.match(r'^- ([A-Z]\d+): "(.*)"\s*$', line)
    if m: fro.append('- Frozen (%s): "%s" %s' % (m.group(1), m.group(2), verdict[m.group(1)]))
assert len(fro) == 9, len(fro)
g = R1["geometry"]; rows = []
for r in g:
    a, b = r["q=+3"], r["q=-3"]
    assert a["rise_per_radian_round_axis_outer_half"][0] > -1e-12 and a["rise_per_radian_round_axis_inner_half"][1] < 1e-12 and not a["torsion_one_sign"]
    assert round(a["linking_with_tube_centre_line"]) == -round(b["linking_with_tube_centre_line"]) and abs(abs(a["linking_with_tube_centre_line"]) - 3) < 1e-9
    rows.append("| %.1f | 0 to $+$%.2f | $-$%.2f to 0 | $%+d$ and $%+d$ | $%.3f$ and $%.3f$ | $%+.6f$ and $%+.6f$ |" % (r["tube_over_ring"], a["rise_per_radian_round_axis_outer_half"][1], -a["rise_per_radian_round_axis_inner_half"][0],
                round(a["linking_with_tube_centre_line"]), round(b["linking_with_tube_centre_line"]), a["torsion_least"], a["torsion_greatest"], r["curvature_sum_outer_half_over_4pi"], r["curvature_sum_inner_half_over_4pi"]))
hr = R1["held_ring"]
V = dict(PREREG=prereg, PRECOMMIT=commit,
 K1_WORST=sci(K1["worst"]), K1_PLAIN=sci(K1["plain hop"]), K1_SIGNS=sci(K1["40 sign patterns on the doubled cell"]), K1_TWO=sci(max(K1["two-state unit"].values())),
 K2_LEVEL="%.6f" % K2["plain_level_P"], K2_TP="$%+.6f$" % K2["plain_turning_P"], K2_TM="$%+.6f$" % K2["plain_turning_minus_P"], K2_LV=sci(K2["two_state_worst_levels_difference"]),
 K2_TN=sci(K2["two_state_worst_turning_difference"]), K2_TLO="$%+d$" % tb["-0.01452"][0], K2_THI="$%+d$" % tb["+0.01452"][0],
 K0_CUBE_T="$%.6f$" % K0["cube_turning_upper_two_radius_0p3"], K3_GAP="%.3f" % k3gap, K3_T="$-2$ to " + sci(k3t), K3_IN=sci(k3in),
 GAP_HOPS="%.3f" % R1["two_state_gap_between_hands_in_hops"], GAP_OVER_LINK=sci(R1["gap_over_link"]), LINK=sci(R1["link_over_hop"], 2),
 LINK_P="$%+d$" % round(g[0]["q=+3"]["linking_with_tube_centre_line"]), LINK_M="$%+d$" % round(g[0]["q=-3"]["linking_with_tube_centre_line"]),
 TOR_LO="$%.3f$" % g[0]["q=+3"]["torsion_least"], TOR_HI="$%.3f$" % g[0]["q=+3"]["torsion_greatest"],
 R_PLAIN="%.1f" % hr["no_sign_reversal"]["radius_over_lambda_bar"], R_HALF="%.1f" % hr["sign_reversed_after_a_lap"]["radius_over_lambda_bar"],
 R_PLAIN_M=sci(hr["no_sign_reversal"]["radius_m"], 2), R_HALF_M=sci(hr["sign_reversed_after_a_lap"]["radius_m"], 2),
 NEXT_PLAIN="%d" % hr["no_sign_reversal"]["next_state_over_lowest"], NEXT_HALF="%d" % hr["sign_reversed_after_a_lap"]["next_state_over_lowest"],
 ACTION="%.1f" % R1["tunnelling_action_over_hbar"], GEOM_ROWS="\n".join(rows),
 MIRROR=(lambda v: "exactly" if v == 0 else "to " + sci(v))(max(r["mirror_of_plus3_minus_curve_of_minus3"] for r in g)), FARSIDE=sci(max(r["offset_from_tube_centre_after_one_lap_plus_offset_before"] for r in g)))
R = "research/"
RR = R + "2026-12-23_the-patterns-own-wave-and-its-rest-rate-a-spring-to-ground-or-a-link-between-two-partners-the-medium-lacks-the-partner-and-the-rate-is-put-in_result.md"
HR = R + "2026-12-23_both-hands-at-one-level-found-on-simple-cubic-diamond-and-face-centred-with-half-a-turn-through-their-rings-not-on-our-net-whose-hand-sets-the-two-hands-apart_result.md"
SP = R + "2026-12-22_contact-pattern-medium-spin-one-half-two-places_result.md"
RG = R + "2026-12-23_the-pattern-as-a-spinning-superconducting-ring-magnetic-flux-too-large-and-too-magnetic-electric-flux-at-the-electrons-length-a-pierced-voxel-only-the-seat-pair-making-a-gap_result.md"
WD = R + "2026-12-23_what-holds-a-wide-pattern-open-nothing-in-the-medium-as-it-stands-the-pattern-is-a-small-signal-only-a-kept-action-braces-it-and-the-weight-fixes-one-number_result.md"
groups = [
 [(RR, "1. **A wave with a rest rate is two matched lines of opposite hand with a small link"), (None, "| 4. A wave linked to its time-reverse | the two same-hand crossings at one level | the link | the same; and the count is no longer sharp |"),
  (None, "| 4. Linked to its time-reverse | no | one hand | no: a pairing of charges gives light a rest rate (*standard*, *from memory*) | yes |")],
 [(HR, "A pattern of hop signs always gives an even number of half-turn rings round any"), (None, "equal number, and sit at two different levels, 0.029 hops apart here.")],
 [(SP, "E2 both hands: two-part waves of opposite hand meet at one level and one wave vector")],
 [(RG, "magnetic. With the electric unit it is 2.47 of the electron's own lengths. The two"), (None, "His reading, that the minus one is only for the wave looking out, stands with one")],
 [(WD, "signal by thirty places.** Its amplitude is $3.65\\times10^{-31}$ of the medium's full scale at the"), (None, "4. **A second state cannot be the next rung.** A ladder of kept action would put between")],
]
src = []
for n, gg in enumerate(groups, 1):
    src.append("Sources %d:" % n); src.append(""); last = None
    for f, exc in gg:
        q = exc.strip().replace("**", "").replace('"', '\\"')
        if f is None: f = last; src.append('- same file :%d: "%s"' % (find(f, exc), q))
        else: src.append('- `%s`:%d: "%s"' % (f, find(f, exc), q))
        last = f
    src.append("")
T = open(template, encoding="utf-8").read()
V["FROZEN"] = "\n".join(fro); V["SOURCES"] = "\n".join(src).rstrip()
for k, v in V.items():
    assert ("<<%s>>" % k) in T, k
    T = T.replace("<<%s>>" % k, v)
assert "<<" not in T, re.findall(r"<<[A-Z0-9_]+>>", T)
open(os.path.join(root, outp), "w", encoding="utf-8").write(T); print("written", len(T.split("\n")), "lines")
