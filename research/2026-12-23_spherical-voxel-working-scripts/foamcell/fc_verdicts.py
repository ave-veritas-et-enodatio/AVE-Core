"""Reads what the other scripts stored and says of each fixed line, Q1917 to Q1928, whether it holds. New here is one
thing: for walls all equally thick the stored tables are searched over all directions and not only the scripts' four."""
import numpy as np
from fc_lib import ALPHA, C, D, HBAR, load, save, speeds

foam, count, settled, end, energy = (load('light_' + n) for n in ('foam', 'count', 'settled', 'end', 'energy'))
lift, mirror, cost, edge, free, noise, opp, num = (load('lock_' + n) for n in
                                                   ('lift', 'mirror', 'cost', 'edge', 'free', 'noise', 'opposite', 'numbers'))
thick = load('thick')
fog = {n: load('fog_' + n) for n in ('share', 'thrown20', 'thrown40', 'thrown40_more', 'thrown80', 'evened20', 'evened40')}
R, verdict = {}, {}


def line(q, holds, **k):
    R[q] = {a: ([float(x) for x in b] if isinstance(b, (list, tuple, np.ndarray)) else b) for a, b in k.items()}
    verdict[q] = holds
    print(q, 'HOLDS' if holds else 'FAILS IN PART', {a: ([float(f'{x:.6g}') for x in b] if isinstance(b, list) else b) for a, b in R[q].items()})


ends = lambda v: [min(v), max(v)]
big = [f for f in foam if f['voxels'] != 11]                      # the foams of the frozen lines; boxes of 11 are only for counting
assert len(big) == 14, len(big)

# Q1917
eps = max(abs(np.array(f['share']['eps']) - np.eye(3)).max() for f in big)
mu = max(abs(np.array(f['share']['mu']) - 2 * np.eye(3)).max() for f in big)
wv = ends([x for f in foam for x in f['share']['wave']])
line('Q1917', eps < 1e-5 and mu < 1e-5 and abs(np.array(wv) / 2 - 1).max() < 1e-5 and all(c['at_rest'] == c['voxels'] and c['third'] > 100 for c in count),
     eps_off=eps, mu_off=mu, square_from_waves=wv, counted_whole=len(count), third_least=min(c['third'] for c in count),
     nodes=ends([x for f in foam for x in f['nodes']['light']]), nodes_at_rest=all(f['nodes']['at_rest'] == f['voxels'] for f in foam))

# Q1918
eq = {f['name']: ends(f['equal']['wave']) for f in foam}
v = ends([x for f in big for x in f['equal']['wave']])
i = np.arange(1500) + .5                                          # directions spread evenly over the sphere
p, t = np.arccos(1 - i / 750), np.pi * (1 + 5 ** .5) * i
U = np.c_[np.cos(t) * np.sin(p), np.sin(t) * np.sin(p), np.cos(p)]
every = {f['name']: ends([1 / x for u in U for x in speeds(np.array(f['equal']['eps']), np.array(f['equal']['mu']), u)]) for f in foam}
a = ends([x for f in big for x in every[f['name']]])
line('Q1918', 1.9 < a[0] and a[1] < 2.2 and all(abs(s['share_of_two_thirds'] - 1) < 1e-4 and 2 < s['square'] < 2.02 for s in settled),
     square=v, all_directions=a, thrown_all=ends([x for f in big if f['voxels'] == 40 and 'evened' not in f['name'] for x in every[f['name']]]),
     evened_all=ends([x for f in big if 'evened' in f['name'] for x in every[f['name']]]), cubes=eq['cubes'], kelvin=eq['Kelvin'], rhombic=eq['rhombic dodecahedra'], weaire_phelan=eq['Weaire and Phelan'],
     thrown=ends([x for f in big if f['voxels'] == 40 and 'evened' not in f['name'] for x in f['equal']['wave']]),
     evened=ends([x for f in big if 'evened' in f['name'] for x in f['equal']['wave']]),
     boxes_of_11=ends([x for f in foam if f['voxels'] == 11 for x in every[f['name']]]),
     settled_square=[s['square'] for s in settled], settled_two_thirds_off=[abs(1 - s['share_of_two_thirds']) for s in settled],
     skin=[s['skin'] for s in settled], flat_skin=settled[0]['flat_skin'], flat_two_thirds=settled[0]['flat_share_of_two_thirds'])

# Q1919
rat = {n: f['ohms_over_speed'] for n, f in fog.items() if n != 'share'}
line('Q1919', all(x >= 3 for x in rat.values()) and all(f['in_planck_lengths'] < 1 for n, f in fog.items() if n != 'share'),
     ohms_over_speed=rat, error={n: round(rat[n] * np.sqrt(1 / fog[n]['boxes']), 3) for n in rat},
     fog={n: [round(fog[n]['g'], 4), round(fog[n]['g_error'], 4)] for n in rat}, planck_lengths=ends([fog[n]['in_planck_lengths'] for n in rat]),
     largest_m=ends([fog[n]['largest_voxel_m'] for n in rat]), share=[fog['share']['spread_ohms'], fog['share']['spread_speed']])

# Q1920
e = {(x['foam'], tuple(np.round(x['along'], 2)), x['nodes']): (x['slower'][0], x['faster'][0]) for x in end}
kel = {k: v for k, v in e.items() if k[0] == 'Kelvin' and not k[2]}
line('Q1920', abs(e['cubes', (0.0, 0.0, 1.0), False][0] / 0.3535534 - 1) < 1e-4 and all(.30 < x < .65 for v in kel.values() for x in v),
     cubes=list(e['cubes', (0.0, 0.0, 1.0), False]), kelvin={str(k[1]): [round(x, 4) for x in v] for k, v in kel.items()},
     as_nodes={k[0] + str(k[1]): [round(x, 4) for x in v] for k, v in e.items() if k[2]})

# Q1921
t = {x['t']: x['square'] for x in thick}
line('Q1921', 1.75 < t[0.1] < 1.95 and 1.1 < t[0.5] < 1.4 and all(1 < x < 2 for x in t.values()), square=t,
     own_speed=ends([x['own_speed'] for x in thick]), still_moving=max(abs(x['square'] - x['coarser']) for x in thick))

# Q1922
worst = max(x['worst_of_all'] for x in lift)
mm = {x['beat_over_floor']: x[[k for k in x if k.startswith('back')][-1]] for x in mirror if x['floor'] == 0.02}
line('Q1922', worst < 1e-9 and all(abs(complex(*v) + 1) < 0.05 for x, v in mm.items() if x < 1), worst=worst,
     back={x: [round(abs(complex(*v)), 5), round(float(np.degrees(np.angle(complex(*v)))), 2)] for x, v in mm.items()},
     energy_in_equals_out=max(abs(v - 1) for x in mirror for k, v in x.items() if k.startswith('sum')))

# Q1923
fo = [r for r in cost if r['net'] not in ('three contacts', 'four ports')]
ed = {(r['net'], r['walls'], r['couplings']): r for r in edge['rows']}
fe = [r for k, r in ed.items() if k[0] not in ('three contacts', 'four ports')]
c = ends([r['cost_a'] for r in fo])
v = ends([r[k] for r in fe for k in ('can_stand', 'lies_lower')])
line('Q1923', 1.5 < c[0] and c[1] < 2.1 and .5 < v[0] and v[1] < 1.3, cost=c,
     named={r['net'] + ' ' + r['walls']: round(r['cost_a'], 4) for r in fo if not r['net'].startswith('without')},
     thrown_share=ends([r['cost_a'] for r in fo if r['net'].startswith('without') and 'evened' not in r['net'] and r['walls'] == 'share']),
     evened_share=ends([r['cost_a'] for r in fo if 'evened' in r['net'] and r['walls'] == 'share']),
     thrown_equal=ends([r['cost_a'] for r in fo if r['net'].startswith('without') and 'evened' not in r['net'] and r['walls'] == 'equal']),
     evened_equal=ends([r['cost_a'] for r in fo if 'evened' in r['net'] and r['walls'] == 'equal']),
     single=ends([r[k] for r in fo if 'least' in r for k in ('least', 'most')]), can_stand=ends([r['can_stand'] for r in fe]),
     lies_lower=ends([r['lies_lower'] for r in fe]), tried_first=edge['calibration'])

# Q1924
k, s3, s4 = ed['Kelvin', 'share', 'as the capacitors'], ed['three contacts', 'share', 'as the capacitors'], ed['four ports', 'share', 'as the capacitors']
per = lambda r: [r['per_wall_by_averages_a'], r['per_wall_second_way_a']]
three, four = [[a / b for a, b in zip(per(k), per(s))] for s in (s3, s4)]
line('Q1924', all(.25 <= x <= .6 for x in three), kelvin_wall=per(k), three_contacts=per(s3), four_ports=per(s4), against_three=three, against_four=four)

# Q1925
add = [r['store_added_at_edge'] * max(1, r['lies_lower']) ** 2 for r in fe]
fall = [r['against_last'] for r in free if r['against_last']]
line('Q1925', max(add) < .2 and max(fall) < 1, store_added=ends(add), older_nets=[s4['store_added_at_edge'], s3['store_added_at_edge']],
     feels_the_twist={x: [r['feels'] for r in free if r['sum_over_cost'] == x][-1] for x in (1.0, .5)},
     falls_by_each_voxel={x: [r['against_last'] for r in free if r['sum_over_cost'] == x][-1] for x in (1.0, .5)})

# Q1926
p = num['plain']
ov = ends([x for r in p for q in ('over_by_averages', 'over_if_lies_lower', 'over_if_can_stand') if q in r for x in [r[q]]])
line('Q1926', 300 < ov[0] and ov[1] < 1000, over=ov, by_averages=ends([r['over_by_averages'] for r in p]),
     named={r['foam']: [round(r[q], 1) for q in ('over_by_averages', 'over_if_lies_lower', 'over_if_can_stand') if q in r] for r in p[:4]},
     ohms=ends([r['ohms_needed'] for r in p] + [r['ohms_most'] for r in p if 'ohms_most' in r]),
     hold_back_db=ends([r['hold_back_db'] for r in p] + [r['hold_back_most_db'] for r in p if 'hold_back_most_db' in r]),
     light_noise_degrees={r['foam']: r['degrees'] for r in noise}, coupling_lost=ends([r['coupling_lost'] for r in noise]))

# Q1927
fl = num['floor']
line('Q1927', all(x['nearness'] < 1e-70 for x in fl.values()), nearness={k: x['nearness'] for k, x in fl.items()},
     at_planck={k: x['nearness_planck'] for k, x in fl.items()}, floor_Hz={k: x['floor_at_second_edge_Hz'] for k, x in fl.items()},
     floor_eV={k: x['floor_at_second_edge_eV'] for k, x in fl.items()}, plain_Hz={k: x['floor_plain_Hz'] for k, x in fl.items()}, slope=num['slope'])

# Q1928
w = [x for r in energy if r['cuts'] == 3 for x in r['waves']]
a = [x for r in energy for x in r['waves']]
line('Q1928', max(x['miss'] for x in w) < 1e-3 and all(abs(x['across'] - .5) < 1e-3 for x in a), across=ends([x['across'] for x in a]),
     miss_fine=ends([x['miss'] for x in w]), miss_coarse=max(x['miss'] for x in a), waves=len(a))

print('hold in full:', sum(verdict.values()), 'of', len(verdict), '| fail in part:', [q for q, h in verdict.items() if not h])
u = HBAR * C / D
extra = dict(noise={r['foam']: r['light_noise'] for r in noise}, pull={r['foam']: r['pull_times_share_cubed'] for r in noise},
             pull_equals_noise_at={r['foam']: r['share_where_equal'] for r in noise}, noise_J={r['foam']: r['light_noise'] * u for r in noise},
             opposite={r['foam']: r['more'] for r in opp}, one_charge_GeV=num['charge_on_one_voxel_GeV'],
             one_charge_electrons=num['charge_on_one_voxel_electron_weights'], one_charge_J=num['charge_on_one_voxel_GeV'] * 1.602176634e-10,
             wall_F=num['wall_cap_F'], leak_ohms=num['leak_ohms'], share_if_own_ohms_h_over_e2=float(np.sqrt(2) * ALPHA))
print(extra)
save('verdicts', dict(lines=R, holds=verdict, extra=extra))
