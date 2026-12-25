"""Fills tw_note_template.txt from the saved output in out/ and the frozen lines of the test note, and writes the result note.
Run as: python3 tw_mknote.py HH:MMZ"""
import glob, json, math, os, re, sys
H = os.path.dirname(os.path.abspath(__file__))
R = os.path.abspath(os.path.join(H, '..', '..'))
pre = glob.glob(R + '/2026-12-25_what-could-hide-the-electrons-unseen-twins*_prereg.md')[0]
OUT = '2026-12-25_the-supply-that-gives-the-electron-its-weight-does-not-hide-its-unseen-twins-sealing-voxel-by-voxel-only-moves-them-and-a-label-spread-over-several-voxels-never-makes-them-if-something-protects-it_result.md'
assert len(OUT.encode()) < 255, len(OUT.encode())
J = lambda n: json.load(open(os.path.join(H, 'out', n)))
seal, count, voxel, price, check = (J(x + '.json') for x in ('seal', 'count', 'voxel', 'price', 'check'))


def sci(x, n=1):
    m, e = f'{x:.{n}e}'.split('e')
    return ('' if n == 0 and m == '1' else m + r'\times ') + r'10^{' + str(int(e)) + '}'


up3 = lambda x: f'{math.ceil(x * 1000 - 1e-9) / 1000:.3f}'
V = dict(CLOCK=sys.argv[1], PREREG=os.path.basename(pre))
for q, t in re.findall(r'^- (Q8\d\d): "(.*)"$', open(pre).read(), re.M):
    V[q] = t
assert sorted(k for k in V if k.startswith('Q8')) == [f'Q{i}' for i in range(825, 834)]

# Q825
want = {'open': ([('right', 12)], 1, 0), 'right-handed part sealed': ([], 4, 3), 'whole far sheet sealed': ([('right', 11)], 1, 0)}
for k, (nought, r, l) in want.items():
    c = seal['cases'][k]
    assert [(w['hand'], round(w['sheet'], 6)) for w in c['far_at_nought']] == nought and c['far'] == dict(right=r, left=l) and c['near'] == dict(right=0, left=1), k
assert [seal['plain_space'][k]['levels_below_0_05'] for k in want] == [4, 16, 4]

# Q826
q = count['Q826']
V['m1'], V['m10'], V['m3'], V['m310'] = (q[k] for k in ('one_family_cut_at_the_voxel', 'one_family_cut_at_ten_times', 'three_families_cut_at_the_voxel', 'three_families_cut_at_ten_times'))
assert round(V['m1']) == 117 and round(V['m10']) == 360

# Q827
c = count['Q827']
nought = dict(label2='0', rest2='0', charge2='0', alone='0', color2='0')
assert c['sum of the four counts'] == {**nought, 'label2': '2', 'rest2': '-2', 'cubed': '0', 'squared_with_rest': '0'}
assert all(set(v.values()) == {'0'} for k, v in c.items() if ' less ' in k) and set(c['pushes on the twins of both halves'].values()) == {'0'}

# Q828
S = {}
for f in glob.glob(os.path.join(H, 'out', 'seam_*.json')):
    d = json.load(open(f))
    for r in d['rows']:
        S.setdefault((d['N'], d['kind']), {}).setdefault(r['grip'], []).append(min(abs(x) for x in r['levels']))
top = lambda n, k: max(max(v) for v in S[n, k].values())
at1 = lambda k: S[8, k][1.0]
for n in (6, 8):
    assert abs(min(S[n, 'step'][1.0]) - 1) < 1e-6 and max(top(n, '0'), top(n, '0.2')) < .25, n
V['hi6'], V['hi8'] = (f"{max(top(n, '0'), top(n, '0.2')):.3f}" for n in (6, 8))
V['lo9'], V['up9'] = f"{min(at1('0.9')):.2f}", f"{max(at1('0.9')):.2f}"
assert min(at1('0.9')) > .5
rows = [f"| fully: in step | {top(6, 'step'):.2f} hop | {top(8, 'step'):.2f} hop | {max(at1('step')):.2f} hop |"]
for k in ('0.9', '0.8', '0.6', '0.4', '0.2', '0'):
    six = f"{top(6, k):.2f} hop" if (6, k) in S else 'not possible on so small a net'
    rows.append(f"| {'nothing at all' if k == '0' else k} | {six} | {top(8, k):.2f} hop | " + (f"{min(at1(k)):.2f} to {max(at1(k)):.2f} hop |" if k == '0.9' else f"{max(at1(k)):.3f} hop |"))
V['tab828'] = '\n'.join(rows)
assert check['seam_worst_difference'] < 1e-12

# Q829
b = voxel['by_symmetry']['8']
assert (b['lowest'], b['next'], b['then'], b['one_wave_fewer']) == (-88, -85, -80, -78) and check['voxel']['levels'][:3] == [[-88., 1], [-85., 4], [-80., 9]]
assert all(r['times'] == 1 for r in voxel['rotor'])

# Q830
rows = []
pull, sea = {r['N']: r for r in check['pull'] if r['lam'] == 1}, {r['N']: r for r in check['round']}
for n in (8, 10, 12):
    d = J(f'spread_{n}.json')
    i = d['lam'].index(.5) if .5 in d['lam'] else min(range(len(d['lam'])), key=lambda i: abs(d['lam'][i] - .5))
    on, sp = ([d[k][0][1], d[k][-1][1]] for k in ('on_voxel', 'spread'))
    assert on == [n**3] * 2 and sp == [n**3, n**3 + 2], (n, on, sp)
    cross = sorted(d['spread'][i][0], key=lambda x: abs(x[0]))[:2]
    assert all(x[1] < -.7 for x in cross), cross
    assert abs(sea[n]['back_on_the_voxel']) < 1e-6
    rows.append(f"| {n} | {on[0]} and {on[1]} | {sp[0]} and {sp[1]} | {pull[n]['right']:.3f} and {pull[n]['left']:.2f} hop | {sea[n]['cost']:.2f} hops |")
V['tab830'] = '\n'.join(rows)
big = {l: J(f'big_{l}.json') for l in ('0', '0.5', '1')}
assert [big[l]['below'] for l in ('0', '0.5', '1')] == [4096, 4096, 4098] and not big['1']['others_nearer_the_middle'] and len(big['0.5']['others_nearer_the_middle']) == 2
assert all((r['right_handed'], r['left_handed'], r['levels']) == (32, 32, 64) for r in big['0']['sets'] + big['1']['sets'])
V['off16'] = up3(max(r['right_handed_waves_off_their_level_by_at_most'] for l in ('0.5', '1') for r in big[l]['sets']))
V['set16'] = up3(max(abs(r[k] - r['at_rest']) for r in big['1']['sets'] for k in ('lowest', 'highest')))

# Q831
w = price['W']
V['kap'], V['mW'], V['tune'] = f"{w['stiffness']:.4f}", '$' + sci(w['weight_GeV']) + '$', '$' + sci(1 / w['needed_over_natural_squared'], 0) + '$'
assert .001 < w['stiffness'] < .5 and w['weight_GeV'] > 1e9 and w['needed_over_natural_squared'] < 1e-15
assert all(abs(r['whole_net'] - r['cell']) < 1e-10 for r in check['price'])

# Q832
q = count['Q832']
V['ways'] = q['layerings_by_the_rest_of_the_charge']
assert q['with_colors_and_label_values_alike'] == 1 and q['sum_a2b'] == q['sum_shares'] == '0' and all(r['b'] == r['minus_share'] and r['a'] == '1/2' for r in q['ab'])

t = open(os.path.join(H, 'tw_note_template.txt')).read()
for k, v in V.items():
    t = t.replace('{' + k + ':.0f}', f'{v:.0f}' if isinstance(v, float) else '{' + k + ':.0f}').replace('{' + k + '}', str(v))
left = re.findall(r'\{[A-Za-z_]+[0-9]*(?::[^}]*)?\}', t)
assert not left, left
assert '\u2014' not in t
open(os.path.join(R, OUT), 'w').write(t)
print(OUT, len(OUT.encode()), len(t.split()))
print({k: v for k, v in V.items() if not k.startswith('Q8') and k not in ('PREREG',)})
