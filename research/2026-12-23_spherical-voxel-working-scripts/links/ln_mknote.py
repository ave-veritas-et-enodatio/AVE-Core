"""Fills ln_note_template.txt from the saved output in out/ and the frozen lines of the test note, and writes the result note.
Run as: python3 ln_mknote.py HH:MMZ"""
import glob, json, math, os, re, sys
H = os.path.dirname(os.path.abspath(__file__))
R = os.path.abspath(os.path.join(H, '..', '..'))
pre = glob.glob(R + '/2026-12-25_do-the-mediums-own-linked-lines*_prereg.md')[0]
OUT = '2026-12-25_an-electrons-hand-is-a-direction-and-not-a-thing-that-sits-somewhere-one-link-of-two-flux-lines-changes-the-hand-of-one-electron-and-the-change-outlasts-the-lines-while-light-is-free-nothing-keeps-the-count_result.md'
assert len(OUT.encode()) < 255, len(OUT.encode())
J = lambda n: json.load(open(os.path.join(H, 'out', n + '.json')))
count, coat, arith, lane, check = (J(x) for x in ('count', 'coat', 'arith', 'lane', 'check'))
up = lambda x, n: math.ceil(x * 10**n - 1e-9) / 10**n


def sci(x, n=1):
    m, e = f'{x:.{n}e}'.split('e')
    return '$' + m + r'\times10^{' + str(int(e)) + '}$'


V = dict(CLOCK=sys.argv[1], PREREG=os.path.basename(pre))
for q, t in re.findall(r'^- (Q8\d\d): "(.*)"$', open(pre).read(), re.M):
    V[q] = t
assert sorted(k for k in V if k.startswith('Q8')) == [f'Q{i}' for i in range(834, 843)]

# Q834
s, t = count['Q834_slips'], count['Q834_two_lines']
assert sum(v['patterns'] for v in s.values()) == 1000 and all(x == 0 for v in s.values() for k, x in v.items() if k != 'patterns')
assert t['wrong'] == 0 and t['own_count_against_link_with_the_moved_line'] < 1e-9 and set(t['links_seen']) == {'-1', '0', '1'}
V['pairs'], V['linked'] = t['pairs'], t['pairs'] - t['links_seen']['0']
short = {int(k): v for k, v in t['shortest'].items()}
assert all(set(short[n]['shortest_partner']) == {'never'} for n in (6, 8, 10, 12)) and short[14] == dict(kinds=56, shortest_partner={'never': 49, '14': 7}) and set(short[16]['shortest_partner']) == {'never', '14'}

# Q835
T = {int(k): v for k, v in count['Q835']['table'].items()}
assert count['Q835']['hand_against_mean_of_counts'] < 1e-9
assert [T[n]['lines'] / 2 for n in (6, 8, 10, 12, 14, 16, 18)] == [2, 3, 24, 94, 582, 3126, 19402]
assert set(T[6]['counts']) == {'(0, 0, 0)'} and set(T[8]['counts']) == {'(-1, 0, 1)'} and set(T[8]['hand_in_thirds']) == {'0'} and '1' in T[10]['hand_in_thirds']
assert [T[n]['whole_on_all_axes'] > 0 for n in (6, 8, 10, 12, 14, 16)] == [False] * 5 + [True] and count['smallest_whole']['contacts'] == 16
rows = []
for n, v in T.items():
    h = lambda k: sum(v['hand_in_thirds'].get(str(x), 0) for x in {k, -k}) // 2
    assert sum(h(k) for k in range(5)) * 2 == v['lines']
    rows.append(f'| {n} | {v["lines"] // 2:,} | ' + ' | '.join(f'{h(k):,}' if h(k) else '-' for k in range(5)) + ' |')
V['tab835'] = '\n'.join(rows)

# Q836, Q837
assert count['Q836']['phase_against_minus_exp_of_half_turn_times_hand'] < 1e-9 and count['Q837']['notch_against_plus_or_minus_nothing'] < 1e-9

# Q838, Q839
W = {}
for f in glob.glob(os.path.join(H, 'out', 'trade_*.json')):
    d = json.load(open(f))
    W[d['N'], d['side'], d['kind']] = d['rows']
six = {k: [dict(r, x=r['tau'], step='tau') for r in v['rows']] for k, v in check['full'].items()}
W[6, 3, 'linked'], W[6, 3, 'mirror'], W[6, 3, 'beside'] = (six[k] for k in ('linked', 'mirror', 'beside'))
assert max(v['short_against_full'] for v in check['full'].values()) < 1e-12
V['full'] = 4 * 6**3
rows, worst = [], 0
for N, side in ((6, 3), (8, 4), (10, 5), (12, 6)):
    if (N, side, 'linked') not in W:
        print('no run yet for', N); continue
    r = W[N, side, 'linked']
    off = [100 * (1 - x['slow'] / -x['helicity']) for x in r if 0 < x['flux'] <= .25]
    i = next(i for i, x in enumerate(r) if x['slow'] - x['sea'] > 1)
    end = r[-1]
    assert end['flux'] == 1 or abs(end['flux'] - 1) < 1e-9
    assert abs(end['slow'] - 2) < 1e-6 and abs(end['sea']) < 1e-6 and sum(1 for a, b in zip(r, r[1:]) if abs((b['slow'] - b['sea']) - (a['slow'] - a['sea'])) > 1) == 1
    assert min(off) > 0
    worst = max(worst, max(off))
    rows.append(f"| {N} | {side} | {min(off):.1f} to {max(off):.1f} in 100 | {r[i - 1]['flux']:.2f} to {r[i]['flux']:.2f} of a fluxoid | {end['slow'] / 2:.3f} |")
    if N == 12:
        V['lo12'], V['hi12'] = f'{min(off):.1f}', f'{max(off):.1f}'
        assert max(off) < 10
V['tab838'], V['worst'] = '\n'.join(rows), math.ceil(worst)
b = W[12, 6, 'beside']
V['beside12'] = f"{max(abs(x['slow']) for x in b) / 2:.2f}"
assert max(abs(x['slow']) for x in b) / 2 > .03                 # the clause fails
V['besideoff'] = math.ceil(max(100 * abs(x['slow'] / -x['helicity'] - 1) for x in b if 0 < x['flux'] <= .25))
for key, r in W.items():
    if key[2] in ('beside', 'even', 'apart', 'clear'):
        assert all(abs(x['slow'] - x['sea']) < 1e-9 for x in r) and abs(r[-1]['slow']) < 1e-6, key
    if key[2] == 'mirror':
        assert abs(r[-1]['slow'] + 2) < 1e-6
assert max(abs(x['slow']) for x in W[12, 6, 'apart']) < 1e-9          # its own mirror image: nought by itself, so it tests nothing
a = W[12, 4, 'clear']
V['clear'] = f"{up(max(abs(x['slow']) for x in a) / 2, 3):.3f}"
assert .01 < max(abs(x['slow']) for x in a) / 2 < .03
V['clearoff'] = f"{up(max(abs(x['slow'] + x['helicity']) for x in a if 0 < x['flux'] <= .25) / 2, 3):.3f}"

# Q840
c = coat['coats']
assert c['two_points_differ'] == 0 and c['link_is_minus_wraps'] == 100 and set(c['wraps']) == {str(k) for k in range(-4, 5)}
for k, v in coat['round'].items():
    want = {'once round': '(-1, 1)', 'other way about': '(1, -1)', 'folded': '(0, 0)'}[k.split(' ', 1)[1]]
    assert v['wraps_and_link'] == {want: 20}, k
assert coat['p_and_q']['2,3']['wraps_and_link'] == {'(-6, 6)': 6} and coat['p_and_q']['1,1']['wraps_and_link'] == {'(-1, 1)': 6}
assert all(abs(abs(x[0]) - 1) < 1e-9 and x[0] == -x[1] or abs(x[0] + x[1]) < 1e-9 for x in check['traced'])

# Q841, Q842
assert arith['tag_per_link'] == {'electron': '-1/2', 'red quark': '1/6', 'green quark': '1/6', 'blue quark': '1/6'} and arith['tag_per_link_family'] == '0'
V['lev'], V['vox'], V['grip'] = sci(arith['least_level_GeV']), sci(arith['largest_voxel_m']), sci(arith['grip_at_5e-28_m'])
assert 3.9e9 < arith['least_level_GeV'] < 3.95e9 and arith['largest_voxel_m'] < 5.1e-26 and 99 < arith['below_the_limit_by'] < 101
V['axion'] = arith['weight_from_the_strong_force_micro_eV']
assert round(2 * arith['cost_of_a_ring_as_long_as_2_pi_r_and_as_wide_as_its_radius_in_hbar_c_over_r']) == 861 and round(2 * arith['the_same_MeV_at_the_electrons_length']) == 440

# the lanes
want = dict(none=(1, 1), tube=(0, 1), even=(0, 1), two=(0, 2))
for k, (f, g) in want.items():
    assert lane[k]['right_handed_lanes'] == dict(forward=f, backward=g), k
V['next1'], V['nexte'], V['next2'] = (f"{lane[k]['next_wave_at']:.2f}" for k in ('tube', 'even', 'two'))

text = open(os.path.join(H, 'ln_note_template.txt')).read()
for k in re.findall(r'\{([A-Za-z0-9]+)(?::[^}]*)?\}', text):
    assert k in V or k == 'ae' or not re.fullmatch(r'[A-Za-z]+\d*', k), k         # ae: the foot of a formula in the sources
text = re.sub(r'\{([A-Za-z]+\d*)(:[^{}]*)?\}', lambda m: format(V[m[1]], (m[2] or ':')[1:]) if m[1] in V else m[0], text)
assert '\u2014' not in text
open(os.path.join(R, OUT), 'w').write(text)
print(os.path.join(R, OUT)); print(len(OUT.encode()), 'bytes in the name;', len(text), 'characters')
print({k: v for k, v in V.items() if not k.startswith('Q') and k != 'PREREG'})
