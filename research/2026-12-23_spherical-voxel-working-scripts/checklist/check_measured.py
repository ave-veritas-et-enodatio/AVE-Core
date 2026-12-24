"""Fixed lines Q112 and Q113 by arithmetic: what extra copies of the electron would do to the hydrogen Lamb shift, the electron's magnet and lithium; and the rest energy in hops.
Usage: check_measured.py <folder of outputs> <out json>
Published figures are in LOOKED_UP with where they were read; the formulas are textbook."""
import json, math, os, sys
F, OUT = sys.argv[1:3]; r = {}
LOOKED_UP = dict(lamb_shift_MHz=(1057.8298, .0032), screening_share_MHz=-27.0, magnet_allowed=1e-12, equal_mass_term=119 / 36 - math.pi ** 2 / 3, muon_loop_term=5.19738670e-7, lithium_first_eV=5.391719, lithium_second_eV=75.6400, heavy_charged_lepton_GeV=100.8, crab_light_eV=1.12e15)
al, mc2, h, Ry, hc = 1 / 137.035999, 510998.95, 4.135667696e-15, 13.605693, 1.973269804e-7; EX = 3
one = 4 / 15 * al ** 5 * mc2 / (8 * math.pi) / h / 1e6; r["one_copy_screens_2S_by_MHz"] = one; assert abs(one / -LOOKED_UP["screening_share_MHz"] - 1) < .02
r["three_more_move_lamb_MHz"] = EX * one; r["over_measurement_error"] = EX * one / LOOKED_UP["lamb_shift_MHz"][1]; r["over_0.01_MHz"] = EX * one / .01
a2 = (al / math.pi) ** 2; r["three_more_move_magnet_by"] = EX * LOOKED_UP["equal_mass_term"] * a2; r["magnet_over_allowed"] = r["three_more_move_magnet_by"] / LOOKED_UP["magnet_allowed"]
heavy = LOOKED_UP["muon_loop_term"] * (105.6583755e6 / mc2) ** 2; r["heavy_loop_number_from_the_muon_term"] = heavy; assert abs(heavy * 45 - 1) < .01
r["extra_copies_heavier_than_by_magnet_in_electrons"] = math.sqrt(EX * heavy * a2 / LOOKED_UP["magnet_allowed"]); r["by_search_in_electrons"] = LOOKED_UP["heavy_charged_lepton_GeV"] * 1e9 / mc2
E = lambda N, Z=3: -N * (Z - 5 / 16 * (N - 1)) ** 2 * 2 * Ry / 2
r["lithium_two_in_the_lowest_orbit_eV"] = E(2); r["same_measured_eV"] = -(LOOKED_UP["lithium_second_eV"] + 9 * Ry); r["lithium_holds_its_third_by_eV"] = E(2) - E(3); r["measured_eV"] = LOOKED_UP["lithium_first_eV"]
rest = json.load(open(os.path.join(F, "rest.json"))); v = rest["speed_in_hops_times_d"]; r["departure_of_half_g_over_R"] = [(-abs(rest[m]["electron"]["half_g"][0][0]) + 1) / rest[m]["R"] for m in ("0.02", "0.01", "0.005")]
for d in (5e-28, 3.5e-29, 7.5e-32): R = mc2 / (hc / d / v); r[f"at a grain of {d} m"] = dict(rest_energy_in_hops=R, magnet_moves_by=R * r["departure_of_half_g_over_R"][-1])
r["speeds_equal_to"] = 2 * (mc2 / LOOKED_UP["crab_light_eV"]) ** 2; r["looked_up"] = LOOKED_UP; json.dump(r, open(OUT, "w"), indent=1); print(json.dumps(r, indent=0))
