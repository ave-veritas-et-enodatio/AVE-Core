"""Fill the cage result note from stored output.
Usage: cage_mknote.py <tests json> <extra json> <prereg> <template> <out> <prereg_commit>"""
import json, re, sys
J = json.load(open(sys.argv[1])); X = json.load(open(sys.argv[2]))
prereg = open(sys.argv[3], encoding='utf-8').read().split('\n')
tpl = open(sys.argv[4], encoding='utf-8').read(); outp = sys.argv[5]; commit = sys.argv[6]
k = {'prereg_commit': commit}; nf = 0
for l in prereg:
    m = re.match(r'^- ([A-Z]\d): "(.*)"\s*$', l)
    if m: k['F_' + m.group(1)] = m.group(2); nf += 1
assert nf == 8, nf
def sci(x, d=1):
    s = f"{x:.{d}e}"; m_, e = s.split('e'); return f"{m_}e{int(e)}"
assert J['K1_holds'] and J['K2_holds'] and J['K3_holds'] and not J['K5_holds'] and not J['K6_any_23']
c = J['closed_form_check_max_difference']; k['chk_first'] = sci(max(v['first'] for v in c.values())); k['chk_second'] = sci(max(v['second'] for v in c.values()))
K1 = J['K1']; k['K1_F'] = f"{K1['E under F']['min']:.1f}"; k['K1_T'] = f"{K1['K under T+']['min']:.0f}"
k['K1_rows'] = '\n'.join(f"| {n.replace('T-', 'T−')} | {v['min']:.4f} | {v['max']:.4f} | {sci(v['spread']) if v['spread'] < 1e-6 else format(v['spread'], '.4f')} |" for n, v in K1.items())
K2 = J['K2']; vals = [v[a]['least_largest_first_difference'] for v in K2.values() for a in v]; k['K2_min'] = f"{min(vals):.2f}"
def small(x): return "0" if abs(x) < 1e-12 else f"{x:.4f}"
k['K2_rows'] = '\n'.join(f"| {n.replace('T-', 'T−')} | {v['every turn allowed']['least_largest_first_difference']:.4f} | {small(v['every turn allowed']['chain_alone'])} | {v['tilt held']['least_largest_first_difference']:.4f} | {small(v['tilt held']['chain_alone'])} |" for n, v in K2.items())
assert all(abs(v['tilt held']['chain_alone']) < 1e-12 for v in K2.values())
k['K3_F'] = sci(J['K3_worst_F']); k['K3_T'] = sci(J['K3_worst_T']); k['K3_lo'] = f"{J['K3']['F']['E 10']:.3f}"; k['K3_hi'] = f"{J['K3']['F']['E 90']:.3f}"
K4 = J['K4']; rows = []
for law in ("F", "T+", "T-"):
    v = K4[law]; assert v['ended_not_at_rest'] == 0 and len(v['resting_states']) == 1 and v['starts'] == 600
    s = v['resting_states'][0]
    def fmt(lst): return "all 0°" if max(lst) < 1e-6 else ", ".join(f"{a:.2f}°" for a in lst)
    rows.append(f"| {law.replace('T-', 'T−')} | 1 | {abs(s['energy']):.4f} | {s['starts']} of {v['starts']} | {s['motions_that_cost_nothing']} | {fmt(s['turns_round_chain_deg'])} | {fmt(s['turns_to_trapped_deg'])} |")
k['K4_rows'] = '\n'.join(rows); k['K4_starts'] = "600"; k['K4_Tm_E'] = f"{K4['T-']['resting_states'][0]['energy']:.4f}"
assert K4['F']['resting_states'][0]['turns_unequal_by'] < 1e-6 and K4['T+']['resting_states'][0]['turns_unequal_by'] < 1e-6
k['K5_uneq'] = f"{J['K5_largest_inequality_of_turns']:.3f}"
K6 = J['K6']; rows = []
def num(x):
    x = 0.0 if abs(x) < 1e-9 else x
    return f"{abs(x):g}"
for law in ("F", "T+", "T-"):
    v = K6[law]; assert v['ended_not_at_rest'] == 0 and len(v['resting_states']) == 1 and not v['any_with_counts_of_a_23']
    s = v['resting_states'][0]
    rows.append(f"| {law.replace('T-', 'T−')} | {v['starts']} | 1 | {abs(s['energy']):.4f} | {num(s['counts_two_phases'][0])}, {num(s['counts_two_phases'][1])} | {num(s['counts_direction_twist'][0])}, {num(s['counts_direction_twist'][1])} | {s['from_random']} | {s['from_near_23']} |")
k['K6_rows'] = '\n'.join(rows); k['K6_starts'] = "700 to 800"
e = K6['T-']['counts_of_the_start_reading_E']; assert K6['F']['counts_of_the_start_reading_E'] == e
k['K6_E_dir'] = num(e[2]); k['K6_E_tw'] = num(e[3])
e = K6['T+']['counts_of_the_start_reading_K']; k['K6_K_a'] = num(e[0]); k['K6_K_b'] = num(e[1])
e = K6['F']['counts_of_the_start_reading_K']; k['K6_KF_dir'] = num(e[2]); k['K6_KF_tw'] = num(e[3])
assert (k['K6_E_dir'], k['K6_E_tw'], k['K6_K_a'], k['K6_K_b'], k['K6_KF_dir'], k['K6_KF_tw']) == ('2', '3', '2', '3', '1', '2')
K7 = J['K7']; rows = []
for name, v in K7.items():
    assert v['ended_not_at_rest'] == 0 and len(v['resting_states']) == 1
    cage, law = name.split(', '); s = v['resting_states'][0]
    rows.append(f"| {cage} | {law.replace('T-', 'T−')} | 1 | {abs(s['energy']):.4f} | {s['starts']} of {v['starts']} |")
k['K7_rows'] = '\n'.join(rows); k['K7_8_E'] = f"{K7['eight round one, T-']['resting_states'][0]['energy']:.4f}"
assert K7['eight round one, T-']['resting_states'][0]['turns_unequal_by'] > 1e-3
A = X['signed_cage']['7']
k['A_ax'] = sci(A['axes_differ_by_seen_from_the_sphere']); k['A_ax2'] = sci(A['axes_differ_by_seen_from_outside']); k['A_ax3'] = sci(A['axes_of_turns_to_trapped_differ_by'])
assert max(A['axes_differ_by_seen_from_the_sphere'], A['axes_differ_by_seen_from_outside'], A['axes_of_turns_to_trapped_differ_by']) < 1e-9
k['A_turns'] = ', '.join(f"{t:.2f}" for t in A['signed_turns_round_chain_deg']); k['A_sum'] = f"{A['their_sum_deg']:.4f}"
ft = A['turn_between_the_frames_at_each_contact_deg']; k['A_across'] = f"{max(ft):.2f}"
st = sorted(set(round(t, 2) for t in ft if t < max(ft) - 1), reverse=True); k['A_steps'] = ', '.join(f"{t:.2f}" for t in st[:-1]) + f" and {st[-1]:.2f}"
k['A_Esigned'] = f"{A['energy_of_the_signed_contact']:.4f}"; assert abs(A['energy'] - K4['T-']['resting_states'][0]['energy']) < 1e-9
B = X['chain_of_seven_alone']; rows = []
for name in ("every turn allowed, F", "every turn allowed, T+", "tilt held, F", "tilt held, T+"):
    parts = []
    for s in B[name]:
        if 'turns_round_chain_deg' in s:
            what = "all agree" if max(s['turns_round_chain_deg']) < 1e-6 else f"one whole turn shared evenly, {s['turns_round_chain_deg'][0]:.2f}° a contact"
        else:
            what = f"phases {num(s['counts_two_phases'][0])}, {num(s['counts_two_phases'][1])} (direction {num(s['counts_direction_twist'][0])}, twist {num(s['counts_direction_twist'][1])})"
        parts.append(f"{what}: {abs(s['energy']):.4f}; {s['starts']}")
    rows.append(f"| {name} | " + " · ".join(parts) + " |")
k['B_rows'] = '\n'.join(rows)
bf = [s for s in B["every turn allowed, F"] if s['energy'] > 1]; assert len(bf) == 1; k['B_F_E'] = f"{bf[0]['energy']:.4f}"
missing = sorted(set(re.findall(r'\{\{(\w+)\}\}', tpl)) - set(k)); assert not missing, missing
unused = sorted(set(k) - set(re.findall(r'\{\{(\w+)\}\}', tpl)))
open(outp, 'w', encoding='utf-8').write(re.sub(r'\{\{(\w+)\}\}', lambda m: k[m.group(1)], tpl))
json.dump(k, open(sys.argv[1].replace('.json', '_filled.json'), 'w'), indent=1)
print("filled", len(k), "keys; unused:", unused)
