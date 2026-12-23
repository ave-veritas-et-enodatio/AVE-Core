"""Fill the result note from stored output.
Usage: eobj_mknote.py <tests json> <extra json> <prereg> <template> <out> <prereg_commit>"""
import json, re, sys
J = json.load(open(sys.argv[1])); X = json.load(open(sys.argv[2]))
prereg = open(sys.argv[3], encoding='utf-8').read().split('\n')
tpl = open(sys.argv[4], encoding='utf-8').read(); outp = sys.argv[5]; commit = sys.argv[6]
k = {'prereg_commit': commit}
n_frozen = 0
for l in prereg:
    m = re.match(r'^- ([A-Z]\d): "(.*)"\s*$', l)
    if m: k['F_' + m.group(1)] = m.group(2); n_frozen += 1
assert n_frozen == 13, n_frozen
def sci(x, d=1):
    s = f"{x:.{d}e}"; m_, e = s.split('e'); return f"{m_}e{int(e)}"
def tex(x, d=1):
    s = f"{x:.{d}e}"; m_, e = s.split('e'); return f"${m_}\\times10^{{{int(e)}}}$"
for t in ("W1", "W2", "C1", "C2", "H1", "B1", "B2", "B3"): assert J[t + "_holds"] is True, t
# W1
k['W1_cases'] = str(J['W1_cases']); k['W1_dev'] = sci(J['W1_worst_dev']); assert J['W1_bad'] == 0 and J['W1_K_bad'] == 0
k['W1_Kdir'] = str(int(round(abs(J['W1_readingK_23_direction_turns'])))); k['W1_Ktw'] = str(int(round(abs(J['W1_readingK_23_twist_turns']))))
assert k['W1_Kdir'] == '1' and k['W1_Ktw'] == '5'
k['W2_list'] = ', '.join(f"({p},{q})" for p, q in J['W2_list'][:6]); assert J['W2_first_pair_both_2_or_more'] == [2, 3]
k['C1_N'] = str(J['C1_shortest_chain'])
g = J['C2_shortest_closed_chain_on_net']; k['C2_g216'] = str(g['216']); k['C2_g512'] = str(g['512'])
k['C2_nn'] = f"{J['ring_of_ten_closest_non_neighbours_in_d']:.3f}"
# H1
rows = []
for key, name in (("E/frame", ("E", "frame")), ("E/two-valued", ("E", "two-valued")), ("K/frame", ("K", "frame")), ("K/two-valued", ("K", "two-valued"))):
    v = J['H1'][key]; assert v['not_a_minimum'] and v['free_motions_taken_out'] == 6
    if v['pushed'] and v['negative']: what = "pushed, and unstable besides"
    elif v['pushed']: what = "pushed"
    else: what = "at rest on the top of the hill: every neighbour a half turn away"
    if not v['pushed']: assert abs(v['energy_per_link'] - 2.0) < 1e-12
    rows.append(f"| {name[0]} | {name[1]} | {v['energy_per_link']:.4f} | {v['largest_first_difference']:.4f} | {v['least_second_difference']:.4f} | {what} |")
k['H1_rows'] = '\n'.join(rows)
# H2
rows = []
for N in range(7, 15):
    c = [J['H2'][key][str(N)] for key in ("E/frame", "E/two-valued", "K/frame", "K/two-valued")]
    assert all(x['largest_first_difference'] < 1e-6 for x in c)
    rows.append(f"| {N} | " + " | ".join(f"{x['least_second_difference']:+.4f}" for x in c) + " |")
k['H2_rows'] = '\n'.join(rows)
F = J['H2_smallest_ring_above_mark']; assert F['E/frame'] is None and F['K/frame'] is None
k['H2_E_tv'] = str(F['E/two-valued']); k['H2_K_tv'] = str(F['K/two-valued'])
assert abs(J['H2']['E/two-valued']['10']['least_second_difference']) < 1e-6 and abs(J['H2']['K/two-valued']['12']['least_second_difference']) < 1e-6
# B
B = J['B1']; k['B1_m'] = f"{B['four_margin']:.4f}"; k['B1_tri'] = f"{B['random_triples_tried']:,}"; k['B1_d'] = f"{B['centres_apart_in_d']:.4f}"
assert B['random_triples_that_fix'] == 0 and not any(B['three_of_the_four_fix'])
B = J['B2']; k['B2_c'] = str(B['contacts']); k['B2_per'] = str(B['contacts_per_sphere'][0]); assert len(B['contacts_per_sphere']) == 1
k['B2_counts'] = ', '.join(str(B['closed_chains_by_length'][str(n)]) for n in range(7, 13))
k['B2_chordless'] = ', '.join(sorted(B['chains_touching_only_neighbours_by_length'], key=int)[:-1]) + ' and ' + sorted(B['chains_touching_only_neighbours_by_length'], key=int)[-1]
k['B2_long'] = str(B['longest_chain_touching_only_neighbours'])
B = J['B3']; k['B3_lat'] = f"{B['latitude_deg']:.2f}"; k['B3_oth'] = f"{B['nearest_other_pair_in_d']:.4f}"; k['B3_deg'] = f"{B['nearest_other_pair_angle_deg']:.2f}"; k['B3_m'] = f"{B['margin']:.4f}"
B = J['B4']; k['B4_found'] = f"{B['arrangements_found']:,}"; k['B4_starts'] = f"{B['starts']:,}"; k['B4_fix'] = str(B['that_fix_the_inner_sphere'])
k['B4_m'] = f"{B['largest_margin']:.4f}"; k['B4_oth'] = f"{B['its_nearest_other_pair_in_d']:.4f}"
# M1
allr = [(r, f"{pq} under the {key.split('/')[1]} law, reading {key.split('/')[0]}") for key, tab in J['M1'].items() for pq, r in tab.items()]
lo = min(allr); hi = max(allr); assert abs(hi[0] - J['M1_largest_ratio']) < 1e-12 and J['M1_within_0p1pc_of_a_target'] == [] and hi[0] < 10
k['M1_min'] = f"{lo[0]:.3f}"; k['M1_min_at'] = lo[1]; k['M1_max'] = f"{hi[0]:.3f}"; k['M1_max_at'] = hi[1]
k['M1_pairs'] = ', '.join(f"({p},{q})" for p, q in J['M1_pairs'])
assert not any('(2,7)' in pq for tab in J['M1'].values() for pq in tab)
# R1
R = J['R1']; W = R['widths_in_grains']
k['R1_ten'] = f"{W['ring of ten on the net']:.2f}"; k['R1_seven'] = f"{W['free ring of seven']:.2f}"; k['R1_w'] = f"{R['widest_in_grains']:.0f}"
assert abs(R['widest_in_grains'] - 4) < 1e-9
k['R1_m'] = tex(R['widest_in_m_at_largest_grain'], 0); k['R1_s'] = tex(R['scattering_figure_over_width'], 0); k['R1_l'] = tex(R['l_node_over_width'], 1)
# extras
S = X['seven_best']; assert S['fixed_by_sampling']; k['XS_n'] = "400,000"; k['XS_w'] = f"{S['least_blocking_over_400000_directions']:.3f}"
for n, nm in ((5, 'five'), (6, 'six')):
    v = X[f'{nm}_round_one']; assert v['that_fix_the_inner_sphere'] == 0
    k[f'X{n}_found'] = str(v['arrangements_found']); k[f'X{n}_fix'] = str(v['that_fix_the_inner_sphere'])
    k[f'X{n}_m'] = f"{v['largest_margin']:.3f}" if abs(v['largest_margin']) > 1e-3 else "0.000"
fl = X['frame_law_tilt_held']; k['X_E_frame'] = str(fl['E']['smallest_ring_above_mark']); k['X_K_frame'] = str(fl['K']['smallest_ring_above_mark'])
k['X_diff'] = sci(max(fl['E']['max_difference_from_frozen_run_7_to_14'], fl['K']['max_difference_from_frozen_run_7_to_14']))
hc = 197.3269804e-15  # MeV m
k['L_lo'] = tex(hc / 10.3e6, 1); k['L_hi'] = tex(hc / 8.3e6, 1)
missing = sorted(set(re.findall(r'\{\{(\w+)\}\}', tpl)) - set(k)); assert not missing, missing
unused = sorted(set(k) - set(re.findall(r'\{\{(\w+)\}\}', tpl)))
out = re.sub(r'\{\{(\w+)\}\}', lambda m: k[m.group(1)], tpl)
open(outp, 'w', encoding='utf-8').write(out)
json.dump(k, open(sys.argv[1].replace('.json', '_filled.json'), 'w'), indent=1)
print("filled", len(k), "keys; unused:", unused)
