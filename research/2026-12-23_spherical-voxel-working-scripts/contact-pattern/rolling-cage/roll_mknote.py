"""Fill the rolling-cage result note from stored output.
Usage: roll_mknote.py <tests json> <extra json> <prereg> <template> <out> <prereg_commit>"""
import json, re, sys
J = json.load(open(sys.argv[1])); X = json.load(open(sys.argv[2]))
prereg = open(sys.argv[3], encoding='utf-8').read().split('\n')
tpl = open(sys.argv[4], encoding='utf-8').read(); outp = sys.argv[5]; commit = sys.argv[6]
k = {'prereg_commit': commit}; nf = 0
for l in prereg:
    m = re.match(r'^- ([A-Z]\d): "(.*)"\s*$', l)
    if m: k['F_' + m.group(1)] = m.group(2); nf += 1
assert nf == 7, nf
def sci(x, d=1):
    s = f"{x:.{d}e}"; m_, e = s.split('e'); return f"{m_}e{int(e)}"
def only(d, n):
    assert len(d) == 1, d; (key, v), = d.items(); assert v == n, (d, n); return int(key)
a = J['arrangements']; n7, n8 = a['seven'], a['eight']; k['n7'] = str(n7); k['n8'] = str(n8); k['s7'] = str(a['searches_for_seven']); k['s8'] = str(a['searches_for_eight'])
assert J['L1_holds'] and J['L2_holds'] and J['L3_holds']
assert only(J['L1']['free_turning_motions_by_number_of_arrangements'], n7) == 0 and J['L1']['stored_arrangement'] == 0
lo, hi = J['L1']['least_singular_value_over_largest_min_max']; k['L1_sv_lo'] = f"{lo:.3f}"; k['L1_sv_hi'] = f"{hi:.3f}"
assert only(J['L2']['free_turning_motions_by_number_of_arrangements'], n8) == 1 and J['L2']['zigzag'] == 1
k['L2_diff'] = sci(J['L2']['worst_difference_from_the_stated_motion']); k['L2_hub'] = sci(J['L2']['largest_turn_of_the_trapped_sphere_in_it'])
assert only(J['L3']['seven'], n7) == 0 and only(J['L3']['eight'], n8) == 0
rows = []; L4 = J['L4']
for cage, n in (("seven", n7), ("eight", n8)):
    for tw in ("free", "gripped"):
        c = only(L4[f"{cage}, twist {tw}"]['extra_free_motions_by_number_of_arrangements'], n)
        rows.append(f"| {cage.capitalize()} round one | {tw} | {c}, in {n} of {n} |")
k['L4_rows'] = '\n'.join(rows)
assert only(L4["seven, twist free"]['extra_free_motions_by_number_of_arrangements'], n7) == 0 and only(L4["eight, twist free"]['extra_free_motions_by_number_of_arrangements'], n8) == 1
L5 = J['L5']; k['L5_b7'] = f"{only(L5['bare chain of seven'], n7)}, in {n7} of {n7}"; k['L5_b8'] = f"{only(L5['bare chain of eight'], n8)}, in {n8} of {n8}"
k['L5_tet'] = str(L5['four round one']); k['L5_hex'] = str(L5['flat six round one']); k['L5_hexg'] = str(L5['flat six round one, twist gripped'])
k['L5_co'] = str(L5['shell of twelve round one']); k['L5_co_contacts'] = str(L5['shell of twelve, contacts'])
assert (only(L5['bare chain of seven'], n7), only(L5['bare chain of eight'], n8), L5['four round one'], L5['flat six round one'], L5['shell of twelve round one']) == (7, 8, 7, 3, 0)
L6 = J['L6']; f4 = lambda v: f"{v:.4f}"; f3 = lambda v: f"{v:.3f}"
k['L6_7_lo'] = f"{f4(L6['seven_least_min_max'][0])} to {f4(L6['seven_least_min_max'][1])}"; k['L6_7_hi'] = f"{f3(L6['seven_greatest_min_max'][0])} to {f3(L6['seven_greatest_min_max'][1])}"
k['L6_7_ratio'] = f"{L6['seven_ratio_greatest_to_least_min_max'][0]:.0f} to {L6['seven_ratio_greatest_to_least_min_max'][1]:.0f}"
k['L6_8_lo'] = f4(L6['eight_zigzag_least_nonzero']); k['L6_8_hi'] = f3(L6['eight_zigzag_greatest']); k['L6_8_ratio'] = f"{L6['eight_zigzag_greatest']/L6['eight_zigzag_least_nonzero']:.0f}"
assert abs(L6['eight_zigzag'][0]) < 1e-12 and L6['eight_zigzag'][1] > 0.1
E1 = X['E1_conditions_against_freedoms']; rows = []
for cage in ("seven", "eight"):
    h = E1[cage]['centres_held']; f = E1[cage]['centres_free']
    rows.append(f"| {cage.capitalize()} round one | centres held | {h['freedoms']} | {h['conditions']} | {h['independent']} | {h['spare']} | {h['free']} |")
    rows.append(f"| {cage.capitalize()} round one | centres free | {f['freedoms_beyond_six']} beyond the six | {f['conditions']} | {f['independent']} | {f['spare']} | {f['free_beyond_six']} beyond the six |")
k['E1_rows'] = '\n'.join(rows); k['E1_7_cond'] = str(E1['seven']['centres_free']['conditions']); k['E1_7_free'] = str(E1['seven']['centres_free']['freedoms_beyond_six'])
assert E1['seven']['centres_free']['spare'] == 0 and E1['seven']['centres_free']['free_beyond_six'] == 0 and E1['eight']['centres_free']['spare'] == 1
E2 = X['E2_eight_centres_free']; k['E2_resid'] = sci(E2['stated_motion_breaks_the_conditions_by']); k['E2_notrigid'] = f"{E2['part_of_it_that_is_not_a_rigid_motion']:.3f}"
assert E2['stated_motion_breaks_the_conditions_by'] < 1e-12 and E2['rigid_motions_break_them_by'] < 1e-12
E3 = X['E3_nine_and_ten']
assert only(E3['9']['free_turning_motions_by_number_of_arrangements'], E3['9']['arrangements']) == 0 and only(E3['10']['free_turning_motions_by_number_of_arrangements'], E3['10']['arrangements']) == 1
k['E3_9'] = f"{E3['9']['arrangements']} of {E3['9']['arrangements']}"; k['E3_10'] = f"{E3['10']['arrangements']} of {E3['10']['arrangements']}"
names = {'3': 'Three', '4': 'Four', '5': 'Five', '6': 'Six'}; rows = []; E7 = X['E7_three_to_six_round_one']
for n in ('3', '4', '5', '6'):
    v = E7[n]; assert v['place_of_trapped_sphere_fixed_in'] == 0
    h = only(v['centres_held'], v['arrangements']); f = only(v['centres_free_beyond_six'], v['arrangements']); assert h == f == (0 if int(n) % 2 else 1)
    rows.append(f"| {names[n]} | {v['arrangements']} | {h} | {f} |")
k['E7_rows'] = '\n'.join(rows)
assert X['E4_seven_with_one_chain_contact_opened'] == [1] and X['E4_seven_with_one_contact_to_the_trapped_sphere_opened'] == [0] and X['E4_eight_with_one_chain_contact_opened'] == [1]
k['E4_chain'] = "one"; k['E4_hub'] = "none"; k['E4_8'] = "one"
E5 = X['E5_net_two_colouring']; assert all(v['two_colourable'] and v['connected_pieces'] == 1 for v in E5.values())
sizes = sorted(v['spheres'] for v in E5.values()); k['E5_a'] = str(sizes[0]); k['E5_b'] = str(sizes[1])
E6 = X['E6_rates_in_c_over_d']; f2 = lambda v: f"{v:.2f}"
k['E6_7_lo'] = f2(E6['seven_lowest'][0]); k['E6_7_hi'] = f2(E6['seven_highest'][1])
k['E6_7_lo_r'] = f"{f2(E6['seven_lowest'][0])} to {f2(E6['seven_lowest'][1])}"; k['E6_7_hi_r'] = f"{f2(E6['seven_highest'][0])} to {f2(E6['seven_highest'][1])}"
k['E6_8_lo'] = f2(E6['eight_lowest']); k['E6_8_hi'] = f2(E6['eight_highest'])
E8 = X['E8_cages_that_are_not_one_closed_chain']; rows = []
for name in ("second triangle turned a sixth of a turn (antiprism)", "second triangle straight below the first (prism)"):
    v = E8[name]; assert v['no_overlap'] and v['contacts'] == 12 and v['touching_pairs_among_the_six'] == 6 and v['place_of_trapped_sphere_fixed']
    rows.append(f"| Two triangles, {name} | yes | {v['free_turning_centres_held_twist_free']} | {v['beyond_six_centres_free']} |")
v = E8["second triangle tilted at random, kept if nothing overlaps and the place is fixed"]; (key, cnt), = v['by_free_turning_and_beyond_six'].items(); assert key == "0, 0" and cnt == v['kept']
rows.append(f"| Two triangles, the second tilted at random ({v['kept']} kept of {v['tried']} tried) | yes, by selection | 0 in {cnt} of {v['kept']} | 0 in {cnt} of {v['kept']} |")
k['E8_rows'] = '\n'.join(rows); k['E8_contacts'] = "12"
t = E8["triangle of three and one sphere opposite"]; assert t['place_of_trapped_sphere_fixed'] and t['free_turning_centres_held_twist_free'] == 1 and t['twist_gripped'] == 0; k['E8_t1'] = "one"
missing = sorted(set(re.findall(r'\{\{(\w+)\}\}', tpl)) - set(k)); assert not missing, missing
unused = sorted(set(k) - set(re.findall(r'\{\{(\w+)\}\}', tpl)))
open(outp, 'w', encoding='utf-8').write(re.sub(r'\{\{(\w+)\}\}', lambda m: k[m.group(1)], tpl))
json.dump(k, open(sys.argv[1].replace('.json', '_filled.json'), 'w'), indent=1)
print("filled", len(k), "keys; unused:", unused)
