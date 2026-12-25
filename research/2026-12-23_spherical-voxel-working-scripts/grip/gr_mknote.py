"""Fills gr_note_template.txt from the saved output in out/ and the frozen lines of the test note, and writes the result note.
Run as: python3 gr_mknote.py HH:MMZ"""
import glob, json, math, os, re, sys
H = os.path.dirname(os.path.abspath(__file__))
R = os.path.abspath(os.path.join(H, '..', '..'))
pre = glob.glob(R + '/2026-12-25_what-could-grip-only-the-left-half*_prereg.md')[0]
OUT = '2026-12-25_the-weak-push-takes-hold-of-a-label-on-a-strand-and-not-of-a-hand-every-left-half-then-brings-a-twin-and-a-node-that-could-hide-the-twins-asks-for-quarks-beside-the-electron-three-strands-at-the-least_result.md'
assert len(OUT.encode()) < 255, len(OUT.encode())
J = lambda n: json.load(open(os.path.join(H, 'out', n)))
light, count, node, check = (J(x + '.json') for x in ('light', 'count', 'node', 'check'))


def sci(x, n=1):
    m, e = f'{x:.{n}e}'.split('e')
    return ('' if n == 0 and m == '1' else m + r'\times') + r'10^{' + str(int(e)) + '}'


V = dict(CLOCK=sys.argv[1], PREREG=os.path.basename(pre))
for q, t in re.findall(r'^- (Q8\d\d): "(.*)"$', open(pre).read(), re.M):
    V[q] = t
assert sum(k.startswith('Q8') for k in V) == 9
t16, t17 = light['Q816_turning'], light['Q817']
V['W2'] = f"{t17['second_GeV']:.0f}"
V['off'] = f"{100 * max(r['off'] for r in t16):.2f}"
V['tab816'] = '\n'.join(f"| {r['K']:g} | {abs(r['response']):.4f} | {r['by_head']:.4f} | ${sci(r['turn_rad_per_m'])}$ | ${sci(r['over_sky'], 0)}$ times |" for r in t16)
small = [r['over_half_w'] for r in light['Q816_ripple_rest_rate'] if r['w'] == .02]
V['rr'] = f'{min(small):.2f} to {max(small):.2f}'
assert all(abs(r['count'] - 1) < 1e-9 for r in light['Q816_response_with_ripple_per_three_voxels']) and light['Q816_response_without_ripple_per_three_voxels'] == 1.0 and light['Q816_family']['total'] == 0
assert abs(light['Q816_largest_K_an_electron_alone_may_have'] / 8e-54 - 1) < .01
V['sheets1'], V['sheets2'] = '$' + sci(t17['sheets_if_one_over_S']) + '$', '$' + sci(t17['sheets_at_lights_measured_strength']) + '$'
rows = []
for n in (8, 10, 12):
    w = J(f'twist_{n}.json')
    i, k = w['lam'].index(.5), min(range(len(w['lam'])), key=lambda i: abs(w['lam'][i] - .3))
    near = lambda r: sorted(r, key=lambda q: abs(q[0]))
    a, b = near(w['kinds']['once round'][i]), near(w['kinds']['other way about'][i])
    miss = abs(a[0][0])
    assert max(abs(abs(x[0]) - miss) for x in a[:4] + b[:4]) < 1e-6
    for kind, s in (('once round', 1), ('other way about', -1)):          # who is where before and after the middle
        for l, r in zip(w['lam'], w['kinds'][kind]):
            if 0 < l < 1 and l != .5:
                q = near(r)[:4]
                sign = s * (1 if l < .5 else -1)
                assert sorted(round(x[1] * sign * (1 if x[0] > 0 else -1), 3) > .7 for x in q) == [True] * 4, (n, kind, l, q)
    hand = min(abs(x[1]) for x in near(w['kinds']['once round'][k])[:4])
    fold = min(abs(x[0]) for r in w['kinds']['folded'] for x in r)
    V[f'm{n}'] = f'{miss:.4f}'
    rows.append(f"| {n} | {abs(w['kinds']['once round'][0][0][0]):.3f} | {miss:.4f} hop | {hand:.2f} ({math.cos(math.pi / n) ** 3:.2f}) | {fold:.2f} hop |")
V['tab818'] = '\n'.join(rows)
pretty = lambda q: '$' + q.replace('/', '/') + '$' if q.startswith('-') else q
P, cub = count['Q819_partners'], check['cubes_of_labelled_waves']
V['tab819'] = '\n'.join(('| **{}** | **{}** | **{}** | **{}** | **{}** |' if n == 3 else '| {} | {} | {} | {} | {} |').format(
    n, ' and '.join(pretty(q) for q in P[str(n)]['charges']), 'yes' if P[str(n)]['ways_to_end_together'] else 'no', 'yes' if P[str(n)]['plain_terms'] else 'no', pretty(cub[str(n)])) for n in range(1, 6))
assert count['Q819_even_count_and_no_plain_term'] == [3, 5, 7, 9] and [count['Q819_ways'][str(n)]['alike'] for n in range(1, 7)] == [0, 1, 0, 1, 0, 1]
assert count['Q820_whole_first'][0]['shares'] == ['-1/2', '-1/2', '-1/2', '3/2'] and count['Q820_whole_two_strands'] == 0 and count['Q820_twelfths_first'][0]['shares'] == ['-1/2', '1/6', '1/6', '1/6']
V['cube'] = '$' + cub['3'] + '$'
assert cub['3'] == '-2/9'
ev = lambda q: eval(q.replace('/', '/1.0/')) if '/' in q else float(q)
V['ld1'], V['ld2'] = (f"{ev(count['Q820_twelfths_first'][i]['load']):.2f}" for i in (0, 1))
assert node['ground_count'] == 1 and max(node['left_by_a_turn'].values()) < 1e-12 and abs(node['ground'] ** 2 - 312) < 1e-9
V['gap'], V['one'] = f"{node['gap']:.2f}", f"{node['cost_of_one_wave']:.2f}"
ring = {}
for f in glob.glob(os.path.join(H, 'out', 'ring_*.json')):
    r = json.load(open(f))
    for x in (r if isinstance(r, list) else [r]):
        ring[x['L'], x['g'], ''.join(map(str, x['sector']))] = x


def least(L, g):
    z = ring[L, g, '0000']
    return min([v['lowest'] - z['lowest'] for k, v in ring.items() if k[:2] == (L, g) and k[2] != '0000'] + [z['second'] - z['lowest']])


ratio = lambda g: max(ring[8, g, '0000'][k] / ring[4, g, '0000'][k] for k in ('ripple_filling', 'ripple_filling_odd'))
hops = lambda g: ring[8, g, '0000']['ripple_hops'] / ring[4, g, '0000']['ripple_hops']
V['tab822'] = '\n'.join(f"| {g:.0f} | " + ', '.join(f'{least(L, g):.2f}' for L in (4, 6, 8)) + ' | ' + ', '.join(f'{L * least(L, g):.1f}' for L in (4, 6, 8)) + f" | {ratio(g):.2f} for the filling, {hops(g):.2f} for the hops |" for g in (2., 3., 4.))
V['least82'], V['fall2'], V['rip2'] = f'{least(8, 2.):.2f}', f'{100 * (1 - least(8, 2.) / least(6, 2.)):.0f}', f'{ratio(2.):.2f}'
for g in (3., 4.):
    assert abs(least(8, g) / least(6, g) - 1) < .1 and max(ratio(g), hops(g)) <= .55, (g, least(8, g), least(6, g), ratio(g), hops(g))
assert least(8, 2.) / least(6, 2.) < .9 and ratio(2.) > .55 and least(8, 2.) > .5
b = check['spacing_for_a_bare_node']
V['dbare'] = '$' + sci(b[0]) + '$'
assert check['ring_pairs'] == dict(tried=120, kept=8, kept_that_join_two_waves=0) and check['twist_worst_difference'] < 1e-13
t = open(os.path.join(H, 'gr_note_template.txt')).read()
for k, v in V.items():
    t = t.replace('{' + k + '}', str(v))
left = re.findall(r'\{[A-Za-z_]+[0-9]*\}', t)
assert not left, left
assert '\u2014' not in t
open(os.path.join(R, OUT), 'w').write(t)
print(OUT, len(OUT.encode()), len(t.split()))
print({k: v for k, v in V.items() if not k.startswith('Q8') and k not in ('PREREG',)})
