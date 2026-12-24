"""Fills the result note of the step on whether light would notice the circulation, from the saved output and the looked-up figures.
Usage: light_mknote.py <prereg> <template> <out> <prereg commit> <repo root> <light_tests.json> <looked_up.json> <phase_tests.json> <clock>"""
import sys, re, os, json, math
prereg, template, outp, commit, root, fj, lj, pj, clock = sys.argv[1:10]
d = json.load(open(fj)); L = json.load(open(lj)); ph = json.load(open(pj))
ALPHA = 1 / 137.035999; STEP = 0.2090
def find(f, exc):
    Ls = open(os.path.join(root, f), encoding="utf-8").read().split("\n"); h = [i + 1 for i, l in enumerate(Ls) if exc in l]; assert h, (f, exc); return h[0]
def sci(v, n=1):
    v = abs(v)
    if v == 0: return "nought"
    s = ("%." + str(n) + "e") % v; m, e = s.split("e"); return "$%s\\times10^{%d}$" % (m, int(e))
sc, dm, v1, v2, v4, v5 = d["simple cubic"], d["diamond"], d["V1"], d["V2"], d["V4"], d["V5"]
# ---- the outcome this template is written for
assert sc["V0"]["holds"] and dm["V0"]["holds"] and sc["V0"]["c_sign"] == -1 and dm["V0"]["c_sign"] == -1
assert v1["holds_formula"] and not v1["holds_figure"] and v1["degrees_for_pi_to_four_places"] == "0.2091" and v2["holds"]
for r in (sc, dm):
    t = r["two_by_two_added_after"]; assert t["sign"] == -1 and t["with_sign_minus"] < 1e-9 and t["form_miss_of_the_block"] < 1e-9 and max(t["frames_miss"]) < 1e-9 and t["real_links_all_positive"]
    assert all(abs(abs(x) - math.pi) < 1e-9 for x in t["angle_of_each_clean_link_with_a_phase_alone"]) and r["clean_links"] == dict(real=4, with_a_phase=4)
    assert all(abs(x["ratio_minus_R_over_R"]) < 1e-9 for x in r["settings_on_this_net_added_after"]["rows"])
# ---- V3 by the rule as fixed
rows3 = []; allowed = 0
for a in L["analyses"]:
    sg = max(a["sigma_up"], a["sigma_down"]); top = abs(a["beta"]) + 2 * sg; ok = not (STEP > top); allowed += ok
    ok91 = not (0.2091 > top); assert ok == ok91
    turns = math.radians(top) / ALPHA                      # 2 pi (|beta| + 2 sigma)/alpha radians, over 2 pi
    dist = (STEP - a["beta"]) / (a["sigma_up"] if STEP > a["beta"] else a["sigma_down"])
    err = ("$\\pm%g$" % a["sigma_up"]) if a["sigma_up"] == a["sigma_down"] else ("$^{+%g}_{-%g}$" % (a["sigma_up"], a["sigma_down"]))
    rows3.append("| %s | %s | $%s$ %s | %.3f | %s | %.2f | %.1f |" % (a["name"], a["data"], ("%.2f" if abs(a["beta"] * 100 - round(a["beta"] * 100)) < 1e-9 else "%.3f") % a["beta"], err, top, "ALLOWED" if ok else "EXCLUDED", turns, abs(dist)))
assert allowed == len(L["analyses"]) == 6
tops = [abs(a["beta"]) + 2 * max(a["sigma_up"], a["sigma_down"]) for a in L["analyses"]]
GEV = 5.0677307e15                                          # one GeV in inverse metres
g = L["growing_with_path"]; ks_m, kt_m = g["spacelike_GeV"] * GEV, g["timelike_GeV"] * GEV
node = ph["diamond"]["N7_closer_added_after"]["its_distance_from_k0"]; rate = ALPHA / math.pi * node / v4["grain_bound_m"]
assert 1e18 < rate < 1e19 and rate * (v4["link_over_hop_heavier_copy"] / 0.02) ** 2 / kt_m > 1e20
setm = max(abs(x["ratio_minus_R_over_R"]) for r in (sc, dm) for x in r["settings_on_this_net_added_after"]["rows"])
seta = max(abs(abs(x["angle_found_times_sign"]) - x["angle_set"]) for r in (sc, dm) for x in r["settings_on_this_net_added_after"]["rows"])
verdict = dict(
 V0="**Holds on both nets; it could have failed.** (a) %s and %s, the two rest rates never closer to vanishing than a ratio of %.3f. (b) %s and %s, all positive. (c) %s and %s radians, with the sign minus one on both nets; with the other sign the miss is %.2f and %.2f radians."
    % (sci(sc["V0"]["a_largest_miss_of_the_size_over_the_squared_product"]), sci(dm["V0"]["a_largest_miss_of_the_size_over_the_squared_product"]), min(sc["V0"]["least_ratio_of_the_two_rates_among_the_draws"], dm["V0"]["least_ratio_of_the_two_rates_among_the_draws"]),
       sci(sc["V0"]["b_largest_imaginary_part_over_size"]), sci(dm["V0"]["b_largest_imaginary_part_over_size"]), sci(sc["V0"]["c_largest_miss_in_radians_with_sign_minus"]), sci(dm["V0"]["c_largest_miss_in_radians_with_sign_minus"]),
       sc["V0"]["c_largest_miss_in_radians_with_sign_plus"], dm["V0"]["c_largest_miss_in_radians_with_sign_plus"]),
 V1="**The formula holds at all four settings (largest miss %s radians); the figure is NOT MET AS WRITTEN.** For half a turn the plane turns by %.5f degrees, which is 0.2091 to four places and not 0.2090: I had cut the figure short (§4). No frequency enters."
    % (sci(max(r_["miss"] for r_ in v1["rows"])), v1["degrees_for_pi"]),
 V2="**Holds**, as arithmetic must: the three settings return the ratio to %s. Reported in §3." % sci(max(r_["miss_over_R"] for r_ in v2["rows"])),
 V3="**ALLOWED BY EVERY ANALYSIS FOUND**, as I expected from memory. Six analyses; the least of the values of |beta| + 2 sigma is %.2f degrees, against the step's 0.2090. Reported in §5, with the limit on a turning that grows with the path in §6." % min(tops),
 V4="**Reported** in §6: %s for the electron, %s for the heavier copy, %s for the grain." % (sci(v4["link_over_hop_electron"], 2), sci(v4["link_over_hop_heavier_copy"], 2), sci(v4["square_of_grain_over_500_nm"], 0)),
 V5="**Reported** in §6: a half-width of %s; the settings for the measured ratio lie %.0f and %.0f half-widths from equal." % (sci(v5["half_width_by_extending_the_open_rows"]), v5["in_half_widths"][0], v5["in_half_widths"][1]),
 S3="**LIGHT DOES NOT NOTICE A UNIFORM CIRCULATION OF THIS KIND, TO THE ORDER OF THE MEETING'S OWN EQUATIONS. A CHANGE OF THE LINK'S ANGLE BY HALF A TURN ALONG LIGHT'S PATH IS ALLOWED BY MEASUREMENT.** V0 holds and V1 holds in its formula.",
)
P = open(prereg, encoding="utf-8").read().split("\n"); frozen = []
for l in P:
    m = re.match(r'^- ([A-Z]\d+): "(.*)"\s*$', l)
    if m: frozen.append('- Frozen (%s): "%s" %s' % (m.group(1), m.group(2), verdict[m.group(1)]))
assert len(frozen) == 7
v1rows = "\n".join("| $%s$ | %.9f | %.5f | %.6f |" % (r_["change_of_the_angle"].replace("pi", "\\pi").replace("2 ", "2"), r_["turned_radians"], r_["turned_degrees"], r_["share_of_power_passed"]) for r_ in v1["rows"])
v2rows = "\n".join("| %s | %.9f | %.4f | %.7f |" % (r_["angle"], r_["ratio_of_the_two_kinds_b_over_a"], r_["Theta_degrees"], r_["ratio_returned"]) for r_ in v2["rows"])
PR = "research/2026-12-23_a-phase-in-the-link-a-phase-with-a-real-link-parts-the-two-copies-on-simple-cubic-and-diamond-by-a-rule-of-sum-and-difference-the-phase-must-sit-off-the-contacts-and-the-ratio-is-a-dial_result.md"
LK = "research/2026-12-21_contact-pattern-medium-lock-and-mass_result.md"
cites = [(PR, "2. **The rule is sum and difference.** For a real part of size $|A|$ and a part with a"), (None, "So on diamond the gap between the fourth and fifth levels is closed over a narrow band"), (LK, "| $5\\times10^{-28}$ m | $2.5\\times10^{12}$ MeV, $4.9\\times10^{12}$ electrons |")]
src = ["Sources 1:", ""]; last = None
for f, exc in cites:
    q = exc.strip().replace("**", "").replace('"', '\\"')
    if f is None: f = last; src.append('- same file :%d: "%s"' % (find(f, exc), q))
    else: src.append('- `%s`:%d: "%s"' % (f, find(f, exc), q))
    last = f
tw = lambda r: r["two_by_two_added_after"]
rep = {
 "CLOCK": clock, "PREREG": prereg, "PRECOMMIT": commit, "FROZEN": "\n".join(frozen), "SOURCES": "\n".join(src),
 "SC_SV": sci(tw(sc)["its_two_sizes_are_the_two_rates_miss"]), "D_SV": sci(tw(dm)["its_two_sizes_are_the_two_rates_miss"]),
 "SC_B": sci(sc["V0"]["b_largest_imaginary_part_over_size"]), "D_B": sci(dm["V0"]["b_largest_imaginary_part_over_size"]),
 "SC_C": sci(sc["V0"]["c_largest_miss_in_radians_with_sign_minus"]), "D_C": sci(dm["V0"]["c_largest_miss_in_radians_with_sign_minus"]),
 "SC_A": sci(sc["V0"]["a_largest_miss_of_the_size_over_the_squared_product"]), "D_A": sci(dm["V0"]["a_largest_miss_of_the_size_over_the_squared_product"]),
 "SC_LR": "%.3f" % sc["V0"]["least_ratio_of_the_two_rates_among_the_draws"], "D_LR": "%.3f" % dm["V0"]["least_ratio_of_the_two_rates_among_the_draws"],
 "SC_S": "minus one", "D_S": "minus one", "SC_C2": sci(tw(sc)["with_sign_minus"]), "D_C2": sci(tw(dm)["with_sign_minus"]), "NCL": "four",
 "FRAME": sci(max(tw(sc)["frames_miss"] + tw(dm)["frames_miss"])), "FORM": sci(max(tw(sc)["form_miss_of_the_block"], tw(dm)["form_miss_of_the_block"])),
 "PURE": "each of the four on each net sits at half a turn, to rounding", "SET_MISS": sci(setm), "SET_ANG": sci(seta),
 "DEG_PI": "%.4f" % v1["degrees_for_pi"], "DEG_PI_LONG": "%.5f" % v1["degrees_for_pi"], "DEG_PI_4": v1["degrees_for_pi_to_four_places"],
 "V1ROWS": v1rows, "V1MIX": sci(max(r_["mixing_of_the_two_circular_waves"] for r_ in v1["rows"])), "V2ROWS": v2rows, "V3ROWS": "\n".join(rows3),
 "STATED": "\n".join("- %s: %s." % (a["name"], a["stated"]) for a in L["analyses"]),
 "V4E": sci(v4["link_over_hop_electron"], 2), "V4M": sci(v4["link_over_hop_heavier_copy"], 2), "V4G": sci(v4["square_of_grain_over_500_nm"], 0),
 "BAND_HW": sci(v5["half_width_by_extending_the_open_rows"]), "BAND_IN": sci(v5["largest_listed_distance_still_closed"], 0), "BAND_OUT": sci(v5["least_listed_distance_open"], 0), "BAND_OFF": sci(v5["gap_short_of_first_order_mean"]),
 "BAND_D1": "%.5f" % v5["distance_of_the_settings_for_R_from_1"][0], "BAND_D2": "%.5f" % v5["distance_of_the_settings_for_R_from_1"][1], "BAND_N1": "%.0f" % v5["in_half_widths"][0], "BAND_N2": "%.0f" % v5["in_half_widths"][1],
 "BAND_N": "%.0f" % (round(min(v5["in_half_widths"]) / 10) * 10), "NODE": sci(node),
 "KS": "%.2f\\times10^{-44}" % (g["spacelike_GeV"] / 1e-44), "KT": "$%.2f\\times10^{-44}$" % (g["timelike_GeV"] / 1e-44), "KS_M": sci(ks_m), "KT_M": sci(kt_m),
 "LAWS": "\n".join("- %s: %s. %s" % (x["name"], x["what"], x["url"]) for x in L["law"]),
 "MEAS": "\n".join("- %s (%s): %s" % (a["name"], a["data"], a["url"]) for a in L["analyses"]) + "\n- %s (%s; the limit on a turning that grows with the path): %s" % (g["name"], g["data"], g["url"]),
}
T = open(template, encoding="utf-8").read()
for k in sorted(rep, key=len, reverse=True):
    assert ("<<%s>>" % k) in T, k; T = T.replace("<<%s>>" % k, rep[k])
left = re.findall(r"<<[A-Z0-9_]+>>", T); assert not left, left
open(outp, "w", encoding="utf-8").write(T)
print("written", len(T.split("\n")), "lines;", len(frozen), "frozen lines; rate", "%.2e" % rate, "ks_m %.2e kt_m %.2e" % (ks_m, kt_m), "tops", ["%.3f" % t for t in tops])
