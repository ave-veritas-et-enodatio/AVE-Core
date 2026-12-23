"""Fill the cage-store result note from stored output.
Usage: store_mknote.py <tests json> <extra json> <prereg> <template> <out> <prereg_commit> <repo root>"""
import json, re, sys, os
J = json.load(open(sys.argv[1])); X = json.load(open(sys.argv[2]))
prereg = open(sys.argv[3], encoding='utf-8').read().split('\n')
tpl = open(sys.argv[4], encoding='utf-8').read(); outp = sys.argv[5]; commit = sys.argv[6]; root = sys.argv[7]
k = {'prereg_commit': commit}; nf = 0
for l in prereg:
    m = re.match(r'^- ([A-Z]\d): "(.*)"\s*$', l)
    if m: k['F_' + m.group(1)] = m.group(2); nf += 1
assert nf == 10, nf
def sci(x, d=1):
    s = f"{x:.{d}e}"; m_, e = s.split('e'); return f"{m_}e{int(e)}"
def only(d, n=None):
    assert len(d) == 1, d; (key, v), = d.items()
    if n is not None: assert v == n, (d, n)
    return int(key)
f2 = lambda v: f"{v:.2f}"; f3 = lambda v: f"{v:.3f}"
a = J['arrangements']; n7, n8 = a['seven'], a['eight']; k['n7'] = str(n7); k['n8'] = str(n8)
assert J['W1_holds'] and J['W2_holds'] and J['W3_holds'] and J['W4_holds']
W1 = J['W1']; s7, z8, tt = W1['stored_seven'], W1['zigzag_eight'], W1['two_triangles']
assert (only(W1['seven_held'], n7), only(W1['seven_alone'], n7), only(W1['eight_held'], n8), only(W1['eight_alone'], n8)) == (4, 0, 6, 1)
k['W1_rows'] = '\n'.join([
    f"| Seven round one ({n7} arrangements) | {s7['contacts']} | 4 in {n7} of {n7} | 0 in {n7} of {n7} | {s7['held']['free']} | {s7['alone']['free_beyond_six']} |",
    f"| Eight round one ({n8} arrangements) | {z8['contacts']} | 6 in {n8} of {n8} | 1 in {n8} of {n8} | {z8['held']['free']} | {z8['alone']['free_beyond_six']} |",
    f"| Six round one in two triangles | {tt['contacts']} | {tt['held']['kept']} | {tt['alone']['kept']} | {tt['held']['free']} | {tt['alone']['free_beyond_six']} |"])
assert (tt['held']['kept'], tt['alone']['kept']) == (3, 0)
k['W2_worst'] = sci(J['W2']['greatest_kept_fraction_of_a_unit_re_seat']); k['W2_tried'] = str(J['W2']['re_seats_tried'])
lo, hi = J['W3']['least_over_greatest_force_left_after_pushes_min_max']; k['W3_lo'] = f"{lo:.5f}"; k['W3_hi'] = f2(hi); assert lo > 1e-6
lo, hi = J['W3']['least_over_greatest_force_on_centres_min_max']; k['W3_f_lo'] = f2(lo); k['W3_f_hi'] = f2(hi)
lo, hi = J['W4']['greatest_kept_fraction_min_max']; k['W4_lo'] = f3(lo); k['W4_hi'] = f3(hi); k['W4_stored'] = f3(J['W4']['stored_arrangement']); assert hi < 0.5
W5 = J['W5']; lo, hi = W5['hub_share_min_max']; k['W5_hub_lo'] = f"{100*lo:.0f}"; k['W5_hub_hi'] = f"{100*hi:.0f}"; k['W5_hub_stored'] = f"{100*W5['hub_share_stored']:.0f}"
assert only(W5['storing_directions_at_a_chain_contact'], 7*n7) == 1 and only(W5['storing_directions_at_a_hub_contact'], 7*n7) == 2
c = W5['chain_storing_direction_cosine_with_the_line_to_the_centre_min']; assert c > 1 - 1e-12; k['W5_cos'] = "equal to 1 within 1e-12"
lo, hi = W5['kept_fraction_chain_min_max']; k['W5_chain_lo'] = f"{lo:.4f}"; k['W5_chain_hi'] = f3(hi)
lo, hi = W5['kept_fraction_hub_min_max']; k['W5_hubf_lo'] = sci(lo); k['W5_hubf_hi'] = f3(hi)
lo, hi = W5['sum_of_kept_fractions_min_max']; assert abs(lo - 4) < 1e-9 and abs(hi - 4) < 1e-9; k['W5_trace'] = "4"
st = W5['kept_fraction_stored']; k['W5_stored_chain'] = ', '.join(f2(v) for v in st['chain'])
k['W5_stored_hub'] = '; '.join(f"{a_:.3f} and {b_:.3f}" for a_, b_ in zip(st['hub_lesser'], st['hub_greater']))
caps = {int(kk): v for kk, v in W5['whole_steps_one_contact_holds'].items()}; tot = sum(caps.values()); assert tot == 21*n7 and min(caps) == 1
k['W5_capn'] = str(tot); k['W5_cap1'] = f"{100*caps[1]/tot:.0f}"; k['W5_cap2'] = f"{100*caps[2]/tot:.0f}"; k['W5_cap3'] = f"{100*caps[3]/tot:.0f}"; k['W5_cap_max'] = str(max(caps))
W6 = J['W6']; k['W6_force'] = sci(W6['net_force_greatest']); k['W6_moment'] = sci(W6['net_moment_greatest']); k['W6_trace'] = sci(W6['first_moment_trace_greatest']); k['W6_skew'] = sci(W6['first_moment_skew_greatest'])
assert max(W6['net_force_greatest'], W6['net_moment_greatest'], W6['first_moment_trace_greatest'], W6['first_moment_skew_greatest']) < 1e-12
k['W6_map_lo'] = f"{f3(W6['first_moment_map_least_min_max'][0])} to {f3(W6['first_moment_map_least_min_max'][1])}"
k['W6_map_hi'] = f"{f2(W6['first_moment_map_greatest_min_max'][0])} to {f2(W6['first_moment_map_greatest_min_max'][1])}"
k['W6_map_stored'] = ', '.join(f2(v) for v in W6['first_moment_map_stored']); assert W6['first_moment_map_least_min_max'][0] > 1e-3
k['W6_trap_stored'] = ', '.join(f2(v) for v in W6['force_on_trapped_centre_map_stored']) + " for the three that push it"; assert W6['force_on_trapped_centre_third_min_max'][0] > 1e-3
W7 = J['W7']; z = W7['zigzag']; sw = [abs(v) for v in z['sideways_slide_force_round_the_chain']]; assert max(sw) - min(sw) < 1e-12
sg = [v > 0 for v in z['sideways_slide_force_round_the_chain']]; assert all(sg[i] != sg[(i+1) % 8] for i in range(8))
k['W7_side'] = f3(sw[0]); k['W7_radial'] = sci(z['greatest_slide_force_along_the_line_to_the_centre']); k['W7_push_chain'] = f3(z['greatest_push_chain']); k['W7_push_hub'] = f3(z['greatest_push_hub']); k['W7_slide_hub'] = f3(z['greatest_slide_hub'])
k['W7_alt'] = sci(W7['sideways_force_fails_to_alternate_by_min_max'][1]); k['W7_share_lo'] = f2(W7['share_of_its_square_in_slide_min_max'][0]); k['W7_share_hi'] = f2(W7['share_of_its_square_in_slide_min_max'][1])
assert only(W7['held_mixes_taken_up_by_pushes'], n8) == 1 and only(W7['held_kept'], n8) == 6
W8 = J['W8']; rows = []
for name in ("seven round one, with spheres two apart in the chain also touching", "seven round one, with spheres three apart in the chain also touching"):
    v = W8[name]; n = v['arrangements']
    rows.append(f"| {name[0].upper() + name[1:]} | {n} | {only(v['contacts'], n)} | {only(v['alone_free_beyond_six'], n)} in {n} of {n} | {only(v['alone_kept'], n)} in {n} of {n} | {only(v['held_kept'], n)} in {n} of {n} |")
    assert (only(v['contacts'], n), only(v['alone_free_beyond_six'], n), only(v['alone_kept'], n)) == (15, 0, 3)
sh = W8['shell of twelve round one']; rows.append(f"| Shell of twelve round one | 1 | {sh['contacts']} | {sh['alone']['free_beyond_six']} | {sh['alone']['kept']} | {sh['held']['kept']} |")
k['W8_rows'] = '\n'.join(rows); k['W8_shell_alone'] = str(sh['alone']['kept']); assert (sh['contacts'], sh['alone']['free_beyond_six'], sh['alone']['kept']) == (36, 0, 36)
W9 = J['W9']; t9 = W9['two_triangles']
k['W9_rows'] = '\n'.join([f"| Seven round one | {only(W9['seven_alone'], n7)} in {n7} of {n7} | {only(W9['seven_held'], n7)} in {n7} of {n7} | {only(W9['seven_alone_free'], n7)} |",
                          f"| Eight round one | {only(W9['eight_alone'], n8)} in {n8} of {n8} | {only(W9['eight_held'], n8)} in {n8} of {n8} | {only(W9['eight_alone_free'], n8)} |",
                          f"| Six round one in two triangles | {t9['alone']['kept']} | {t9['held']['kept']} | {t9['alone']['free_beyond_six']} |"])
k['W9_7_alone'] = str(only(W9['seven_alone'], n7)); assert (only(W9['seven_alone'], n7), only(W9['seven_held'], n7), t9['alone']['kept']) == (14, 18, 12)
X1 = X['X1_small_clusters']; k['X1_rows'] = '\n'.join(f"| {name[0].upper() + name[1:]} | {v['contacts']} | {v['alone']['free_beyond_six']} | {v['alone']['kept']} |" for name, v in X1.items())
assert X1['four all touching']['alone'] == dict(free_beyond_six=0, kept=0) and X1['five, two fours sharing a face']['alone'] == dict(free_beyond_six=0, kept=3)
X2 = X['X2_seven_with_one_more_touch_alone']; a2, b2 = X2['spheres two apart also touching'], X2['spheres three apart also touching']; assert a2['one_step_always_holds'] and b2['one_step_always_holds']
k['X2_a_lo'], k['X2_a_hi'] = (f3(v) for v in a2['greatest_kept_fraction_of_a_unit_slide_re_seat_min_max']); k['X2_b_lo'], k['X2_b_hi'] = (f3(v) for v in b2['greatest_kept_fraction_of_a_unit_slide_re_seat_min_max'])
sh2 = a2['share_of_the_kept_states_in_slide_min_max'] + b2['share_of_the_kept_states_in_slide_min_max']; k['X2_share_lo'] = f2(min(sh2)); k['X2_share_hi'] = f2(max(sh2))
X3 = X['X3_eight_alone_one_sideways_step_at_a_chain_contact']; k['X3_zig'] = f3(X3['kept_fraction_zigzag']); k['X3_lo'] = sci(X3['kept_fraction_min_max'][0]); k['X3_hi'] = f3(X3['kept_fraction_min_max'][1]); k['X3_cap_zig'] = str(X3['whole_steps_held_zigzag'])
X4 = X['X4_seven_held_spread_inside_one_arrangement']; k['X4_lo'] = f"{X4['stored']['least']:.4f}"; k['X4_hi'] = f3(X4['stored']['greatest']); k['X4_mean'] = f3(X4['mean_kept_fraction_over_the_21_storing_directions'])
k['X4_least_lo'] = sci(X4['least_min_max'][0]); k['X4_least_hi'] = f3(X4['least_min_max'][1])
def find(f, ex):
    L = open(os.path.join(root, f), encoding='utf-8').read().split('\n'); h = [i + 1 for i, l in enumerate(L) if ex in l]; assert h, (f, ex); return str(h[0])
RR = 'research/2026-12-23_the-cage-with-rolling-contact-what-can-still-turn-seven-against-eight_result.md'
k['S_d1'] = find('research/2026-12-21_derivation-01-small-signal-wave-equation_prereg.md', "\\Delta = u_j - u_i - \\tfrac{d}{2}\\,(\\theta_i + \\theta_j)\\times n")
k['S_r1'] = find(RR, "| Seven round one | centres free | 42 beyond the six | 42 | 42 | 0 | 0 beyond the six |"); k['S_r2'] = find(RR, "sphere: one free motion comes back, whichever contact it is. Open instead one")
missing = sorted(set(re.findall(r'\{\{(\w+)\}\}', tpl)) - set(k)); assert not missing, missing
unused = sorted(set(k) - set(re.findall(r'\{\{(\w+)\}\}', tpl)))
open(outp, 'w', encoding='utf-8').write(re.sub(r'\{\{(\w+)\}\}', lambda m: k[m.group(1)], tpl))
json.dump(k, open(sys.argv[1].replace('.json', '_filled.json'), 'w'), indent=1)
print("filled", len(k), "keys; unused:", unused)
