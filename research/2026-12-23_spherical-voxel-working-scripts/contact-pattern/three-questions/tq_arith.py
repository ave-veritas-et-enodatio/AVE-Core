# Arithmetic for the note on three questions (coupling between rings, toroids, the short circuit), 2026-12-23. No model; ratios of figures already on the branch.
import json, math, os
hbarc_GeV_m = 1.973269804e-16          # hbar c in GeV m (CODATA 2018 exact)
lP = 1.616255e-35                      # Planck length, m (CODATA 2018)
lnode = 3.8615926744e-13               # hbar/(m_e c), m (CODATA 2022)
alpha = 1/137.035999177
E_S = 1.3232854777e18                  # V/m
d_max = 5e-28                          # largest grain the arrival-time bound allows (wave note, 3.5)
gd_bound = 3.2e-51                     # m, bound on g d from rotation of polarization (derivation 1 result)
g_over_eps = {"rings sharing 1 or 2 contacts": 4.246, "rings sharing 3 contacts": 1.414}   # independent check, not recomputed here
o = {}
o["eps_times_d_bound_m"] = {k: gd_bound / v for k, v in g_over_eps.items()}
o["eps_bound_at_largest_grain"] = {k: gd_bound / v / d_max for k, v in g_over_eps.items()}
o["eps_bound_at_Planck_length"] = {k: gd_bound / v / lP for k, v in g_over_eps.items()}
# coupling in proportion to shared contacts: energy (1 - 10 eps) K + eps K^2, long waves K -> 32 (k d)^2
reach = lambda eps: math.sqrt(32 * eps / (1 - 10 * eps))
o["reach_over_d"] = {str(e): reach(e) for e in (1e-4, 1e-2, 0.05, 0.09, 0.099)}
o["reach_small_eps_coefficient_sqrt32"] = math.sqrt(32)
E_QG2 = 7.3e11                         # GeV, the branch's retrieved figure (wave note, 3.5)
o["reach_bound_from_arrival_times_m"] = hbarc_GeV_m / E_QG2
ratio = lnode / d_max
o["lnode_over_largest_grain"] = ratio
o["one_minus_10eps_needed_for_reach_lnode"] = 32 * 0.1 / ratio**2
o["reach_needed_over_reach_allowed"] = lnode / o["reach_bound_from_arrival_times_m"]
# grain-level knee
V_unit = 6.4e18                        # V, one unit on one contact's capacitor at d_max (electrical review, 2.1)
o["grain_level_field_over_E_S"] = V_unit / d_max / E_S
o["grain_level_over_needed_90"] = o["grain_level_field_over_E_S"] / 89.69
o["grain_level_over_LHC_limit"] = o["grain_level_field_over_E_S"] / 1.16e10
# linear law with a reach (Bopp-Podolsky form): point charge's field energy e^2/(8 pi eps0 a) = m c^2 -> a = alpha lnode / 2
o["linear_reach_for_whole_rest_energy_m"] = alpha * lnode / 2
o["linear_reach_for_whole_rest_energy_over_lnode"] = alpha / 2
# a short-circuit (perfectly conducting) sphere of radius R = lnode against the measured Thomson figure
sigma_T = (8 * math.pi / 3) * (alpha * lnode) ** 2
o["thomson_m2_from_alpha_lnode"] = sigma_T
o["thomson_m2_CODATA_2022"] = 6.6524587051e-29
o["geometric_over_thomson"] = 3 / (8 * alpha ** 2)                       # pi R^2 / sigma_T at R = lnode
o["extinction_over_thomson"] = 2 * o["geometric_over_thomson"]           # 2 pi R^2 / sigma_T
kR_equal = (0.8 * alpha ** 2) ** 0.25                                    # (10 pi/3)(kR)^4 R^2 = sigma_T
o["kR_where_long_wave_formula_equals_thomson"] = kR_equal
o["photon_energy_there_keV"] = kR_equal * 510.99895069
o["long_wave_ratio_at_2eV"] = (10 * math.pi / 3) * (2.0 / 510998.95069) ** 4 * lnode ** 2 / sigma_T
o["long_wave_ratio_at_10keV"] = (10 * math.pi / 3) * (1.0e4 / 510998.95069) ** 4 * lnode ** 2 / sigma_T
o["radius_whose_geometric_area_is_thomson_m"] = math.sqrt(8 / 3) * alpha * lnode
o["that_radius_over_lnode"] = math.sqrt(8 / 3) * alpha
json.dump(o, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "tq_arith.json"), "w"), indent=1)
print(json.dumps(o, indent=1))
