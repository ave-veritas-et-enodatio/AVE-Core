"""Fills ha_note_template.txt from the saved output in out/ and the frozen lines of the test note, and writes the result note.
Run as: python3 ha_mknote.py HH:MMZ"""
import json, re, sys, glob, os
R = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
pre = glob.glob(R + '/2026-12-25_what-is-an-electron-two-weightless-waves*_prereg.md')[0]
OUT = '2026-12-25_an-electron-is-two-weightless-waves-of-opposite-hand-that-the-vacuum-turns-into-each-other-a-voxel-with-four-ports-passes-them-two-ports-each-and-a-small-miss-turns-them-but-it-has-no-place-for-the-weak-charge_result.md'
assert len(OUT.encode()) < 255, len(OUT.encode())
J = lambda n: json.load(open(os.path.join(os.path.dirname(__file__), 'out', n)))
line, ports, hand, six, speeds, weak, four = (J(x) for x in ('line.json', 'ports.json', 'hand_a.json', 'six.json', 'speeds.json', 'weak.json', 'more_four.json'))


def sci(x, n=1):
    m, e = f'{x:.{n}e}'.split('e')
    return m + r'\times10^{' + str(int(e)) + '}'


V = dict(CLOCK=sys.argv[1], PREREG=os.path.basename(pre))
for q, t in re.findall(r'^- (Q8\d\d): "(.*)"$', open(pre).read(), re.M):
    V[q] = t
assert sum(k.startswith('Q8') for k in V) == 16
hbar, me, c, d = 1.054571817e-34, 9.1093837e-31, 2.99792458e8, 5e-28
k_e = me * c / hbar
V['rate_rad'] = sci(me * c * c / hbar)
sh = ports['Q805_shares']['right_running_up']
V['near'], V['far'] = f"{100 * sh['in_by_pair_it_comes_from']:.0f}", f"{100 * sh['in_by_other_pair']:.0f}"
V['near2'], V['far2'] = f"{100 * sh['in_by_pair_it_comes_from']:.1f}", f"{100 * sh['in_by_other_pair']:.1f}"
assert abs(line['Q802']['needed_per_voxel_four_port_net'] / (k_e * d / 3) - 1) < 1e-6
V['per_net'] = sci(line['Q802']['needed_per_voxel_four_port_net'], 0)
V['vox_per_e'] = '$' + sci(1 / (k_e * d), 0) + '$'
for i, r in enumerate(line['Q800'], 1):
    V[f'i{i}'] = f"{r['off']:.4f}"
    assert abs(r['off'] / (r['theta_sq'] / 3) - 1) < 0.16
V['v1'], V['v2'], V['v3'] = f"{line['Q800'][0]['top_speed']:.3f}", f"{line['Q800'][1]['top_speed']:.4f}", f"{line['Q800'][2]['top_speed']:.5f}"
q = line['Q801']
V.update(same=f"{q['same_sign']:.4f}", below=q['below_fifth'], rmax=f"{q['random_max']:.4f}", rmed=f"{q['random_median']:.4f}")
V['q803'] = '$' + sci(line['Q803']['worst'], 0) + '$'
V['q806'] = f"{100 * max(r['worst_off'] for r in ports['Q806']['rows']):.2f}"
V['coil'] = f"{1e3 * ports['Q807']['coil_for_the_electrons_rate_henry']:.2f}"
V['lcon'] = sci(ports['Q807']['contact_own_inductance_henry'])
V['q808'] = sci(ports['Q808']['worst_off'], 0)
n = [r['nearest'] for r in speeds['Q811']]
V['q811a'], V['q811b'] = f'{min(n):.3f}', f'{max(n):.4f}'
assert sum(r['starts'] for r in four['rows']) == 2700 and min(r['lowest_stop'] or 1 for r in four['rows']) > 0.015
C = [r[k] for r in weak['four_ports'] for k in r if k.startswith('C_') and k.endswith('_32')]
L = [r[k] for r in weak['four_ports'] for k in r if k.startswith('left_only')]
V.update(w1=f'{min(C):.3f}', w2=f'{max(C):.3f}', l1=f'{min(L):.3f}', l2=f'{max(L):.3f}')
V.update(r1=f"{min(weak['reach_in_contacts']):.1f}", r2=f"{max(weak['reach_in_contacts']):.1f}")
V['short'] = '$' + sci(line['Q802']['short_by_at_compton'], 0) + '$'
V['k_e'], V['k_mu'], V['k_tau'] = sci(k_e), sci(206.768 * k_e), sci(3477.2 * k_e)
V['coatshort'] = '$' + sci(2.46e-18 / (1 / k_e / 1.3e13), 0) + '$'
t = open(os.path.join(os.path.dirname(__file__), 'ha_note_template.txt')).read()
t = t.replace(r'\sqrt{{\mu^2+(kd/3)^2}}', r'\sqrt{\mu^2+(kd/3)^2}')
for k, v in V.items():
    t = t.replace('{' + k + '}', str(v))
left = [x for x in re.findall(r'\{[A-Za-z_]+[0-9]*\}', t) if x not in ('{m}',)]
assert not left, left
open(os.path.join(R, OUT), 'w').write(t)
print(os.path.join(R, OUT), len(t), len(OUT.encode()))
print({k: v for k, v in V.items() if not k.startswith('Q8')})
