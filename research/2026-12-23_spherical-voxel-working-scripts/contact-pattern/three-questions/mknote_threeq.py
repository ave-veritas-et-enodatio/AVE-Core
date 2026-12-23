"""Fill the note on three questions from the stored outputs. Usage: mknote_threeq.py <arith json> <toroid L3 json> <toroid L4 json> <template> <out>"""
import json, sys
o = json.load(open(sys.argv[1])); t3 = json.load(open(sys.argv[2])); t4 = json.load(open(sys.argv[3]))
def sci(x, n=1):
    m, e = f"{x:.{n}e}".split("e"); e = int(e)
    return f"{m}" if e == 0 else f"${m}\\times10^{{{e}}}$"
k12, k3 = "rings sharing 1 or 2 contacts", "rings sharing 3 contacts"
for t in (t3, t4):   # the count's conditions, asserted before anything is written
    assert t["contacts_whose_rings_make_one_closed_chain"] == t["contacts"] == t["distinct_loops"]
    assert t["rings_in_the_chain_min_max"] == [10, 10] and t["cells_on_the_loop_min_max"] == [10, 10]
    assert t["contacts_shared_by_consecutive_rings_of_the_chain"] == [5]
    assert t["shortest_closed_chain_of_cells"] == 10 and t["joins_per_cell_min_max"] == [3, 3]
    assert t["max_net_flux_out_of_a_cell_for_one_contact_turned"] == 0.0 and t["max_abs_D2D3"] == 0.0
    assert t["max_abs_of_abs_overlap_minus_shared_count"] == 0.0 and t["max_abs_A5_minus_(2_minus_cells_table)"] == 0.0
    assert t["energy_of_one_contact_turned_by_Phi_others_fixed_over_kappa_Phi2"] == 5.0
assert abs(o["thomson_m2_from_alpha_lnode"] / o["thomson_m2_CODATA_2022"] - 1) < 1e-9
cm = max(t["max_abs_of_cell_mate_coupling_minus_(1+2eps)K"] for t in (t3, t4))
sc = max(t["max_abs_of_shared_contact_coupling_minus_function_of_K"] for t in (t3, t4))
F = dict(
 ed12=sci(o["eps_times_d_bound_m"][k12]), ed3=sci(o["eps_times_d_bound_m"][k3]),
 e12=sci(o["eps_bound_at_largest_grain"][k12]), e3=sci(o["eps_bound_at_largest_grain"][k3]),
 p12=sci(o["eps_bound_at_Planck_length"][k12]), p3=sci(o["eps_bound_at_Planck_length"][k3]),
 r1=f'{o["reach_over_d"]["0.01"]:.2f}', r5=f'{o["reach_over_d"]["0.05"]:.2f}', r9=f'{o["reach_over_d"]["0.09"]:.1f}', r99=f'{o["reach_over_d"]["0.099"]:.1f}',
 s32=f'{o["reach_small_eps_coefficient_sqrt32"]:.2f}',
 ab=sci(o["reach_bound_from_arrival_times_m"]), tune=sci(o["one_minus_10eps_needed_for_reach_lnode"]), short=sci(o["reach_needed_over_reach_allowed"]),
 gl=sci(o["grain_level_field_over_E_S"], 0), gl90=sci(o["grain_level_over_needed_90"], 0), gllhc=sci(o["grain_level_over_LHC_limit"], 0),
 pa=sci(o["linear_reach_for_whole_rest_energy_m"], 2), pal=f'{o["linear_reach_for_whole_rest_energy_over_lnode"]:.5f}',
 cm=sci(cm), sc=sci(sc),
 E3=f'{t3["contacts"]}', ok3=f'{t3["contacts_whose_rings_make_one_closed_chain"]}', nl3=f'{t3["distinct_loops"]}', g3=f'{t3["shortest_closed_chain_of_cells"]}',
 E4=f'{t4["contacts"]}', ok4=f'{t4["contacts_whose_rings_make_one_closed_chain"]}', nl4=f'{t4["distinct_loops"]}', g4=f'{t4["shortest_closed_chain_of_cells"]}',
 cost=f'{t3["energy_of_one_contact_turned_by_Phi_others_fixed_over_kappa_Phi2"]:.1f} $\\kappa\\Phi^2$',
 sT=sci(o["thomson_m2_from_alpha_lnode"], 3), geo=f'{o["geometric_over_thomson"]:,.0f}', ext=f'{o["extinction_over_thomson"]:,.0f}',
 kR=f'{o["kR_where_long_wave_formula_equals_thomson"]:.3f}', EkeV=f'{o["photon_energy_there_keV"]:.1f}',
 r2eV=sci(o["long_wave_ratio_at_2eV"]), r10k=f'{o["long_wave_ratio_at_10keV"]:.4f}',
 rT=sci(o["radius_whose_geometric_area_is_thomson_m"], 2), rTl=f'{o["that_radius_over_lnode"]:.4f}',
)
T = open(sys.argv[4], encoding="utf-8").read()
for k, v in F.items():
    assert "{{" + k + "}}" in T, k
    T = T.replace("{{" + k + "}}", v)
assert "{{" not in T, T[T.index("{{"):][:40]
open(sys.argv[5], "w", encoding="utf-8").write(T)
json.dump(F, open(sys.argv[1].replace(".json", "_filled.json"), "w"), indent=1)
print("keys", len(F))
