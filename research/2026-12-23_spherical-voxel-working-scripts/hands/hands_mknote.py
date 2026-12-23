"""Fills the result note of the step on both hands at one level from the saved output.
Usage: hands_mknote.py <prereg> <template> <out> <prereg commit> <repo root> <hands_tests.json> <hands_extra.json> <log of the stopped first pass>"""
import sys, re, os, json
import numpy as np
prereg, template, outp, commit, root, fj, fx, flog = sys.argv[1:9]
d = json.load(open(fj)); x = json.load(open(fx))
def find(f, exc):
    L = open(os.path.join(root, f), encoding="utf-8").read().split("\n"); h = [i + 1 for i, l in enumerate(L) if exc in l]; assert h, (f, exc); return h[0]
def sci(v, n=1):
    s = ("%." + str(n) + "e") % v; m, e = s.split("e"); return "$%s\\times10^{%d}$" % (m, int(e))
r1 = d["rule1"]; r2 = d["rule2"]
def pat(net, bits): return [p for p in r1[net]["patterns"] if tuple(p["half_turn_kinds"]) == tuple(bits)][0]
sc = pat("simple cubic", (1, 1, 1)); di = pat("diamond", (1, 1, 1, 1)); th = pat("ths", (1, 1, 1, 1))
fc = [p for p in r1["face-centred"]["patterns"] if p["found"]]; assert len(fc) == 2
assert sc["found"] == [4] and di["found"] == [4, 12] and th["found"] == [4, 12, 20, 28] and all(p["found"] == [4] for p in fc)
for n in ("srs", "body-centred"): assert not any(p["found"] or p["undecided"] for p in r1[n]["patterns"])
for n in r1: assert sum(1 for p in r1[n]["patterns"] if p["found"]) == {"srs": 0, "ths": 1, "diamond": 1, "simple cubic": 1, "body-centred": 0, "face-centred": 2}[n]
m = lambda p, nu: p["meets"][str(nu)]
x2 = x["X2"]["carried net of the spin step, -120 degrees"]; lv = sorted(float(k) for k in x2["turning_by_level"])
assert x2["two_level_places"] == 16 and x2["count_by_level"] == {str(lv[0]): 8, str(lv[1]): 8}
assert x["X2"]["carried net of the spin step, +120 degrees"]["two_level_places"] == 0
x2m = x["X2"]["its mirror image, +120 degrees"]
assert all(x2m["turning_by_level"][k] == [-v for v in x2["turning_by_level"][k]] for k in x2["turning_by_level"])
x3d = x["X3"]["diamond, first of four levels filled"]; x3s = x["X3"]["simple cubic, first of two levels filled"]
hbar = 6.62607015e-34 / (2 * np.pi); c = 299792458.0; me = 9.1093837015e-31
lamb = hbar / (me * c); dl = 5e-28 / lamb; dp = 1.616255e-35 / lamb
vs = dict(sc=2.0, di=2 / np.sqrt(3), fcc=2 * np.sqrt(2))
assert abs(m(sc, 4)["speed"][1] - vs["sc"]) < 1e-3 and abs(m(di, 4)["speed"][1] - vs["di"]) < 1e-3 and abs(m(fc[0], 4)["speed"][1] - vs["fcc"]) < 1e-3
srs_r1ov = min(p["least_overlap"][0] for p in r1["srs"]["patterns"])
first_pass = re.findall(r"^\[\s*([0-9.]+)s\]", open(flog).read(), re.M)[-1]
h8 = d["H8b"]; h8dev = max(abs(v - r["formula"]) for a, recs in h8.items() for r in recs for v in r["levels"])
h8tw = max(abs(r["turning"] - round(r["turning"])) for a, recs in h8.items() for r in recs)
L = d["light"]; sp = lambda n: 0.5 * (L[n]["c2_greatest"] - L[n]["c2_least"]) / L[n]["c2_greatest"]
top_srs = sorted(set(round(p["largest_level"], 5) for p in r1["srs"]["patterns"]))
V = dict(
 PREREG=prereg, PRECOMMIT=commit, SC_PERDEG="%.3f" % (2 * np.pi / 180), SRS_SPLIT="%.3f" % (lv[1] - lv[0]),
 N_SC=str(r1["simple cubic"]["patterns_that_can_be_laid"]), N_DI=str(r1["diamond"]["patterns_that_can_be_laid"]),
 N_FCC=str(r1["face-centred"]["patterns_that_can_be_laid"]), N_THS=str(r1["ths"]["patterns_that_can_be_laid"]), N_BCC=str(r1["body-centred"]["patterns_that_can_be_laid"]),
 LV_SC="%.4f" % abs(m(sc, 4)["points"][0]["level"]), LV_DI="%.4f" % abs(m(di, 4)["points"][0]["level"]), LV_FCC="%.4f" % abs(m(fc[0], 4)["points"][0]["level"]),
 LV_THS1="%.4f" % abs(m(th, 4)["points"][0]["level"]), LV_THS2="%.4f" % abs(m(th, 12)["points"][0]["level"]),
 SP_SC="%.4f to %.4f" % tuple(m(sc, 4)["speed"]), SP_DI="%.4f to %.4f" % tuple(m(di, 4)["speed"]), SP_FCC="%.4f to %.4f" % tuple(m(fc[0], 4)["speed"]),
 SP_THS1="%.3f to %.3f" % tuple(m(th, 4)["speed"]), SP_THS2="%.3f to %.3f" % tuple(m(th, 12)["speed"]),
 SL_SC="%.4f" % max(x["X6"]["simple cubic"]["largest_slope_found"], m(sc, 4)["largest_slope_on_grid"]), SLG_SC="%.4f" % m(sc, 4)["largest_slope_on_grid"],
 SL_DI="%.4f" % max(x["X6"]["diamond"]["largest_slope_found"], m(di, 4)["largest_slope_on_grid"]),
 SL_FCC="%.4f" % max(x["X6"]["face-centred"]["largest_slope_found"], m(fc[0], 4)["largest_slope_on_grid"]), SL_THS="%.4f (grid)" % m(th, 4)["largest_slope_on_grid"],
 TOP_SC="%.4f" % sc["largest_level"], TOP_DI="%.4f" % di["largest_level"], TOP_FCC="%.4f" % fc[0]["largest_level"], TOP_THS="%.4f" % th["largest_level"],
 FCC_SQ=sci(max(v["square_of_matrix_off_a_multiple_of_unity"] for v in x["X4"]["patterns"].values())),
 HOLO=sci(max(x["X7"]["simple cubic at 180.0000 degrees"]["worst_off_a_signed_unit"], x["X7"]["diamond at 120.0000 degrees"]["worst_off_a_signed_unit"])),
 SRS_OV="%.4f" % d["rule0"]["srs"]["least_overlap"][0], SRS_R1OV="%.4f" % srs_r1ov,
 X2_LO="$%+.5f$" % lv[0], X2_HI="$%+.5f$" % lv[1], X2_TLO="$%+d$" % x2["turning_by_level"][str(lv[0])][0], X2_THI="$%+d$" % x2["turning_by_level"][str(lv[1])][0],
 X3_SC0=sci(abs(x3s["180.0"])), X3_SC01="%.5f" % x3s["179.9"], X3_SC1="%.4f" % x3s["179.0"], X3_SC75="%.4f" % x3s["172.5"],
 X3_DI0=sci(abs(x3d["120.0"])), X3_DI01="%.5f" % x3d["119.9"], X3_DI1="%.4f" % x3d["119.0"], X3_DI75="%.4f" % x3d["112.5"],
 SC_OVDEG="%.4f" % x3s["179.0"], DI_OVDEG="%.4f" % x3d["119.0"],
 T_SC="%.4f" % (1 / vs["sc"]), T_DI="%.4f" % (1 / vs["di"]), T_FCC="%.4f" % (1 / vs["fcc"]),
 LK_SC=sci(vs["sc"] * dl, 2), LK_DI=sci(vs["di"] * dl, 2), LK_FCC=sci(vs["fcc"] * dl, 2), LP_SC=sci(vs["sc"] * dp, 2), LP_DI=sci(vs["di"] * dp, 2), LP_FCC=sci(vs["fcc"] * dp, 2),
 THS_R2OV="%.3f" % min(r["least_overlap"][0] for r in r2["ths"].values()), BCC_R2OV="%.3f" % min(r["least_overlap"][0] for r in r2["body-centred"].values() if r["least_overlap"]),
 FCC_R2OV="%.3f" % min(r["least_overlap"][0] for r in r2["face-centred"].values() if r["least_overlap"]),
 X1_12="%.6f" % x["X1"]["largest level on a centred grid of 12 each way"], TOP_SRSD="%.5f" % top_srs[0],
 X5_BCC=str(x["X5"]["body-centred"]["distinct_places_found"]), X5_LINE=sci(x["X5"]["body-centred, greatest gap along the reasoned line"]),
 FIRST_PASS="%.0f" % float(first_pass), SECONDS="%.0f" % d["seconds"])
assert abs(x["X1"]["largest level on a centred grid of 12 each way"] - x["X1"]["largest level on a centred grid of 24 each way"]) < 1e-9
assert top_srs == [2.79156, 2.79793, 3.0], top_srs
H0 = d["H0ab"]; tn = H0["turning"]
assert [round(tn[k]) for k in ("srs, P, level +root3", "srs, -P, level +root3", "srs, P, level -root3", "srs, -P, level -root3")] == [-1, -1, 1, 1]
assert [round(tn[k]) for k in ("srs mirror, P, level +root3", "srs mirror, -P, level +root3", "srs mirror, P, level -root3", "srs mirror, -P, level -root3")] == [1, 1, -1, -1]
devA = max(np.abs(np.array(H0["levels_centre"]) - np.array([-1, -1, -1, 3])).max(), np.abs(np.abs(np.array(H0["levels_P"])) - np.sqrt(3)).max())
H2 = d["H2"]
VERD = {
 "H0": "**Holds in (a) and (b); fails in one clause of (c) and in (d), both traced (§8).** (a) To %s. (b) $-1$, $-1$, $+1$, $+1$ on the carried net and the reverse on its mirror image. (c) Eight can be laid, one, four and three alike; the largest levels are 3.00000, %s and %s. The second misses the fixed 2.7913 by $2.6\\times10^{-4}$ where $2\\times10^{-4}$ was allowed. (d) On the net this line names, the unit at $+120^\\circ$ has no such points; the sixteen are at $-120^\\circ$, at $\\pm$%s." % (sci(devA), "%.5f" % top_srs[0], "%.5f" % top_srs[1], "%.5f" % lv[1]),
 "H1": "**Holds.** No whole filling passes on any of the eight. srs, its mirror and the pair: a surface at every filling, least overlap %s hops. ths: surfaces, and along lines at half filling. Diamond: along lines." % V["SRS_OV"],
 "H2": "**Holds.** The levels agree %s; turning numbers $-1$ and $+1$; overlap %.7f and %.7f against $\\sqrt3-1=%.7f$. The two nets sit %.4f $d$ apart." % (("exactly" if H2["pair_levels_against_srs_twice"] == 0 else "to " + sci(H2["pair_levels_against_srs_twice"])), H2["overlap_filled_to_upper_two_part_level"], H2["overlap_filled_to_lower_two_part_level"], H2["root3_minus_1"], d["pair_least_distance_between_the_two_nets"]),
 "H3": "**Holds.** One meeting of all eight levels, turning number 0; every level leaves at %s; largest slope %s." % (V["SP_SC"].split(" to ")[0], V["SL_SC"]),
 "H4": "**Fails to find, as expected.** With one kind of square, and with two, the half-filled sea's levels meet along lines or a surface, and every other filling ends on a surface.",
 "H5": "**Holds: found. Not expected.** One pattern of the eight, half a turn through every six-ring, at a quarter and at three quarters filling (§3). P5 holds; P6 fails.",
 "H6": "**Holds: found, without one speed.** One pattern of the eight, half a turn through every ten-ring, at four fillings (§3). P5 fails.",
 "H7": "**Holds: found on the face-centred net; not on the body-centred.** Face-centred: %s patterns can be laid and two pass, one the reverse of the other in the hop's sign (§3); P5 and P6 hold. Body-centred: %s patterns, none passes." % (V["N_FCC"], V["N_BCC"]),
 "H8": "**Holds.** (a) Eight points, turning number $+1$ at four and $-1$ at four, level 0, speed 2.0000; P5 and P6 hold. (b) At the %d other angles the eigenvalue is the formula's to %s and the turning numbers are whole to %s, alike for $m$ even, alike for $m$ odd, opposite between the two; P1 fails at every one." % (len(h8) - 1, sci(h8dev), sci(h8tw)),
 "H9": "**Holds: found on diamond at $120^\\circ$, and nowhere else on the list.** Eight points at each of two fillings, four of each hand, speed %s. It is H5's case seen again (§3). ths: no angle passes. Body-centred and face-centred: lines at $180^\\circ$, surfaces elsewhere." % V["SP_DI"],
 "H10": "**Fails as written; holds with the angle's sign set right (§8).** At $+120^\\circ$ on the net H0 names there are no sixteen points. At $-120^\\circ$ there are: eight at %s with turning number %s and eight at %s with turning number %s (*added after*)." % (V["X2_LO"], V["X2_TLO"], V["X2_HI"], V["X2_THI"]),
 "H11": "**Holds for simple cubic, diamond and face-centred; fails for ths.** Two waves go to zero in all 21 directions on each. One speed to %s (simple cubic, $c^2=%.4f\\,\\kappa d^2/\\rho$), %s (diamond, %.4f) and %s (face-centred, %.4f); on ths $c^2$ runs from %.2f to %.2f with direction. Simple cubic: the formula to %s, no other wave. Diamond has no other wave; face-centred has three more." % (sci(sp("simple cubic")), L["simple cubic"]["c2_greatest"], sci(sp("diamond")), L["diamond"]["c2_greatest"], sci(sp("face-centred")), L["face-centred"]["c2_greatest"], L["ths"]["c2_least"], L["ths"]["c2_greatest"], sci(L["simple cubic"]["worst_deviation_from_formula"])),
 "R1": "Reported in §7.",
 "S1": "**FOUND, BUT NOT ON OUR NET.** Simple cubic with half a turn through every square: P5, P6 and H11 hold. Diamond with half a turn through every six-ring: P5 and H11 hold, P6 fails. Face-centred with half a turn through the faces of every second tetrahedron: P5, P6 and H11 hold. ths with half a turn through every ten-ring: P5 and H11 fail.",
}
assert L["simple cubic"]["waves_at_a_general_wave_vector"] == [2] and L["diamond"]["waves_at_a_general_wave_vector"] == [2] and L["face-centred"]["waves_at_a_general_wave_vector"] == [5]
assert all(L[n]["waves_going_to_zero_by_direction"] == [2] for n in L) and max(sp("simple cubic"), sp("diamond"), sp("face-centred")) < 1e-6
fro = []
for line in open(os.path.join(root, prereg), encoding="utf-8").read().split("\n"):
    mm = re.match(r'^- ([A-Z]\d+): "(.*)"\s*$', line)
    if mm: fro.append('- Frozen (%s): "%s" %s' % (mm.group(1), mm.group(2), VERD[mm.group(1)]))
assert len(fro) == 14
R = "research/"
SP_ = R + "2026-12-22_contact-pattern-medium-spin-one-half-two-places_result.md"
RS = R + "2026-12-22_contact-pattern-medium-ring-signs-other-than-rest_result.md"
SS = R + "2026-12-22_contact-pattern-medium-a-spin-on-each-sphere_result.md"
NH = R + "2026-12-21_derivation-01-attempt-2-non-handed-nets_result.md"
WC = R + "2026-12-21_contact-pattern-medium-wave-and-charge-count_result.md"
RR = R + "2026-12-23_the-patterns-own-wave-and-its-rest-rate-a-spring-to-ground-or-a-link-between-two-partners-the-medium-lacks-the-partner-and-the-rate-is-put-in_result.md"
groups = [
 [(SP_, "W2 handed: the determinant of M is not zero"), (None, "E2 both hands: two-part waves of opposite hand meet at one level and one wave vector"),
  (None, "E3 speed: the two-part wave's speed v can be set equal to light's without any wave of the same unit going faster than light"),
  (None, "into the ring term: Levin and Wen's rotor model (§5). It reports the same two limits found")],
 [(RS, "F1 a sea with points only at its top: for at least one pattern on the list and one filling"), (None, "| D | 4 | yes | one half | $-2.7913\\,t$ | 4 | a surface |"),
  (None, "L3 every pattern is a pattern of hop signs")],
 [(SS, "B5 a sea with points only at its top: for at least one turning angle on the list"), (None, "threefold axes, the cube's body diagonals: eight at level $+0.01452$, at $0.3287$ of"),
  (None, "empty one by $2\\epsilon$, between $0.0006$ and $0.114$ at the 28 angles."), (None, "Half filling of a two-state sphere is one unit on each sphere, a")],
 [(NH, "all sideways, all at $v^2 = 1/16$ at")],
 [(WC, "K2 cells: the ten-rings close into cells, as many cells as spheres, each bounded by exactly three rings"),
  (None, "medium carries exactly two waves at every wavelength and nothing else. Both are sideways,")],
 [(RR, "Our net has one hand at each level (*carried*, Sources"), (None, "- Whether any net or sign rule the branch allows has both hands at one level as its")],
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
V["FROZEN"] = "\n".join(fro); V["SOURCES"] = "\n".join(src).rstrip()
for k, v in V.items():
    assert ("<<%s>>" % k) in T, k
    T = T.replace("<<%s>>" % k, v)
assert "<<" not in T, re.findall(r"<<[A-Z0-9_]+>>", T)
open(os.path.join(root, outp), "w", encoding="utf-8").write(T); print("written", len(T.split("\n")), "lines")
