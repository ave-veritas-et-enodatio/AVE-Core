"""Added after the seven fixed lines were worked (labelled so in the note). Static arithmetic on the stored
output of wide_tests.py, plus two published figures looked up after the tests.
Usage: wide_extra.py <wide_tests.json> <out json>"""
import json, sys
from math import pi, sqrt
o = json.load(open(sys.argv[1])); out = {}
# 1. a closed form for the lattice's correction, seen in the 21 directions after the tests
dev = 0.0; rows = {}
for name, r in o["W3"]["rows"].items():
    n = r["direction"]; s4 = sum(x**4 for x in n)
    b0 = [b1 + (b1 - b2) / 3 for b1, b2 in zip(r["beta_at_kd_0.01"], r["beta_at_kd_0.02"])]   # limit of long waves
    form = 3 / 8 - s4 / 12
    dev = max(dev, max(abs(x - form) for x in b0)); rows[name] = {"sum_of_fourth_powers": s4, "beta_long_wave_limit": b0, "closed_form": form}
out["beta_closed_form"] = {"form": "3/8 - (nx^4 + ny^4 + nz^4)/12", "rows": rows, "worst_difference_over_21_directions": dev,
                           "least": 3 / 8 - 1 / 12, "greatest": 3 / 8 - 1 / 36}
c = o["constants"]; lam = c["lambda_bar_m"]; alpha = c["alpha"]; mc2 = c["mc2_J"]
# 2. the amplitude if the grain were the electron's own length; the lattice's correction at the electron's width
out["amplitude_if_grain_equals_lambda_bar"] = (8 / pi) * sqrt(alpha)
out["lattice_correction_at_the_electrons_width"] = {"least": out["beta_closed_form"]["least"] * (5e-28 / lam) ** 2, "greatest": out["beta_closed_form"]["greatest"] * (5e-28 / lam) ** 2}
# 3. a kept action in a hollow whose wall reflects with minus one: xi = first root
xi = o["R1"]["d_first_root_of_d_dx_x_j1"]
out["hollow_at_first_root"] = {"xi": xi, "widths_in_lambda_bar": {str(q): (1 + 1 / q) * xi for q in (1, 2, 3)},
                               "T_N": o["W4"]["T_N_at_xi_1"] / xi, "b_J_per_m2": o["W4"]["b_J_per_m2_at_xi_1"] / xi**2, "B_Pa": o["W4"]["B_Pa_at_xi_1"] / xi**3,
                               "second_root_over_first": o["R1"]["d_first_root_of_j1"] / xi}
# 4. the next rung against a published search (looked up after the tests)
lim_TeV = 3.9
src = "CMS collaboration, 'Search for excited leptons in l l gamma final states in proton-proton collisions at sqrt(s) = 13 TeV', arXiv 1811.03052 (2018): 'Excited electrons and muons are excluded for masses below 3.9 and 3.8 TeV', 'under the assumption that the excited lepton mass equals the compositeness scale' (read through a tool, 2026-12-23, after the tests were worked)"
mev = mc2 / 1.602176634e-13
rung = {}
for name, p in (("q = 1", 0.5), ("q = 2", 2 / 3), ("q = 3", 0.75), ("wall at a fixed place", 1.0)):
    w = 2 ** p * mev
    rung[name] = {"second_rung_MeV": w, "limit_over_it": lim_TeV * 1e6 / w}
out["next_rung"] = {"published_limit_TeV": lim_TeV, "source": src, "electron_MeV": mev, "rows": rung}
# 5. by-head figures that were wrong (neither was in a fixed line)
out["by_head_slips"] = {"b_J_per_m2_by_head": 0.081, "b_J_per_m2_found": o["W4"]["b_J_per_m2_at_xi_1"],
                        "grain_for_amplitude_one_over_lambda_bar_by_head": 0.47, "found": o["R1"]["a_that_grain_over_lambda_bar"]}
json.dump(out, open(sys.argv[2], "w"), indent=1)
print("beta closed form worst difference", dev); print({k: round(v["limit_over_it"]) for k, v in rung.items()}); print(out["hollow_at_first_root"]); print(out["amplitude_if_grain_equals_lambda_bar"], out["lattice_correction_at_the_electrons_width"])
