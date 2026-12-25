"""Reads the five runs on foam against the lines Q2235 to Q2243, clause by clause as they stood before the runs."""
from fr_paper import DIRS
from fr_lib import *

RUNS = [(q, s) for q, s in (('foam', 'rest'), ('foam', 'x'), ('foam', 'diagonal'), ('foam', 'third'), ('finer', 'x')) if os.path.exists(os.path.join(HERE, 'out', f'{q}_{s}.json'))]
J = {q: json.load(open(os.path.join(HERE, 'out', '%s_%s.json' % q))) for q in RUNS}
X = json.load(open(os.path.join(HERE, 'out', 'expect.json')))
KEV = MEC2


def books(r):
    """energy of the electron, paid by the push, lent by the flash, held by the field, and the gap, at every whole tick, in mc^2"""
    S = np.array(r['energy'])
    sm = lambda q: np.concatenate([[0], np.cumsum(r[q])]) if r[q] else np.zeros(len(S))
    paid, lent, W = sm('work_push'), sm('work_pulse'), np.array(r['W_own'])
    return S, paid, lent, W, paid + lent - (S - S[0]) - (W - W[0])


def smooth_cloud(r):
    """what Maxwell's equations without any voxels give for a smooth charge cloud as wide as the run's, on the same way in the same closed box: field energy in keV (as in ../voxelrun/vb_read.py)"""
    lam, mu = r['lam'], r['mu']
    L = np.array(r['sides']) / lam
    at, tk = np.array(r['at']), np.arange(r['ticks'] + 1)
    wd = np.stack([np.interp(tk, at, np.array(r['width'])[:, i]) for i in range(3)], 1) / lam
    x = np.array(r['walk']) / lam
    m = [np.arange(-int(4.5 / 3 * q / 2 / np.pi) - 1, int(4.5 / 3 * q / 2 / np.pi) + 2) for q in L]
    k = 2 * np.pi * np.stack(np.meshgrid(*m, indexing='ij'), -1).reshape(-1, 3) / L
    k = k[(k ** 2).sum(1) > 1e-12]; k2 = (k ** 2).sum(1); kk = np.sqrt(k2)
    e2V = 4 * np.pi * ALPHA / np.prod(L)
    rho = lambda t: np.exp(-(k ** 2 @ wd[t] ** 2) / 2)
    along = lambda t: e2V / 2 * (rho(t) ** 2 / k2).sum()
    A, dA = np.zeros((len(k), 3), complex), np.zeros((len(k), 3), complex)
    C, S = np.cos(kk * mu)[:, None], np.sin(kk * mu)[:, None]
    c_, s_ = np.cos(kk * mu / 2)[:, None], np.sin(kk * mu / 2)[:, None]
    for t in range(r['ticks']):
        d = x[t + 1] - x[t]; mid = (x[t + 1] + x[t]) / 2
        cur = (rho(t) * np.exp(-1j * k @ mid))[:, None] * (d - k * (k @ d / k2)[:, None])
        A, dA = A * C + dA * S / kk[:, None], -A * S * kk[:, None] + dA * C
        A += cur * s_ / kk[:, None]; dA += cur * c_
    across = e2V / 2 * ((abs(dA) ** 2).sum() + (k2[:, None] * abs(A) ** 2).sum())
    even = e2V / 2 * ((x[-1] - x[0]) ** 2).sum()
    return dict(start=along(0) * KEV, takes=(along(r['ticks']) + across + even - along(0)) * KEV, even_over_the_closed_box=even * KEV)


out = {}
for (q, s), r in J.items():
    n, lam, c, mu = r['ticks'], r['lam'], r['c'], r['mu']
    S, paid, lent, W, gap = books(r)
    u, walk = np.array(r['way']), np.array(r['walk'])
    tail = round(1 / mu)
    speed = (walk[-1] - walk[-1 - tail]) / tail / c
    F = np.array(r['force']) * mu ** 2 / c
    p = (np.concatenate([[0], np.cumsum(F)[:-1]]) + F / 2) * lam
    Q = np.sqrt(S ** 2 - p ** 2)
    instep = np.array(r['instep']); unused = 1 - instep - np.array(r['follow'])
    slide = walk[-1] - (walk[-1] @ u) * u
    e = dict(seconds=r['seconds'], voxels=r['voxels'], start_keV=S[0] * KEV, end_keV=S[-1] * KEV, energy_most_off_start=float(abs(S / S[0] - 1).max()), way_xyz=walk[-1].tolist(), way=float(walk[-1] @ u), way_in_lengths=float(walk[-1] @ u / lam),
             speed=float(speed @ u), slide_in_lengths=float(np.linalg.norm(slide) / lam), slide_xyz_in_lengths=(slide / lam).tolist(), momentum_end=float(p[-1]), power_factor=float(p[-1] / S[-1]), reactive_end=float(Q[-1] / Q[0] - 1),
             reactive_most=float(abs(Q / Q[0] - 1).max()), paid_keV=paid[-1] * KEV, gains_keV=(S[-1] - S[0]) * KEV, field_start_keV=W[0] * KEV, field_takes_keV=(W[-1] - W[0]) * KEV, lent_end_keV=lent[-1] * KEV, lent_most_keV=float(abs(lent).max() * KEV),
             gap_end_keV=gap[-1] * KEV, gap_worst_keV=float(abs(gap).max() * KEV), unused_start=unused[0], unused_end=unused[-1], in_step_most_off_start=float(abs(instep / instep[0] - 1).max()), charge_off=float(abs(np.array(r['norm']) - 1).max()),
             lines_off=float(max(r['lines_worst'])), widths_start=(np.array(r['width'][0]) / lam).tolist(), widths_end=(np.array(r['width'][-1]) / lam).tolist(), middle_moved=(np.array(r['middle'][-1]) - r['middle'][0]).tolist(),
             astray_start=r['fog'][0]['astray'], astray_end=r['fog'][1]['astray'], on_smooth_waves_end=r['fog'][1]['on_smooth_waves'], momentum_seen_in_lengths=r['fog'][1]['momentum'], largest_field=max(r['largest_field']), field_without_voxels=smooth_cloud(r))
    if s != 'rest':
        x = X[q][s]
        e.update(way_over_einstein=e['way_in_lengths'] / x['way_einstein'] - 1, speed_over_einstein=e['speed'] / x['speed_einstein'] - 1, way_over_dirac=e['way_in_lengths'] / x['dirac']['way'] - 1, slide_over_dirac=e['slide_in_lengths'] / x['dirac']['slide'],
                 slide_away_from_diracs_direction=float(np.linalg.norm(slide / lam - np.array(x['dirac']['slide_xyz']) * e['slide_in_lengths'] / x['dirac']['slide'])))
    if r['light_middle']:
        lm, at = np.array(r['light_middle']), np.array(r['at'])
        lm = lm + r['sides'][0] * np.cumsum(np.concatenate([[0], np.diff(lm) < -r['sides'][0] / 2]))
        lead = lm - r['start'][0] - walk[at, 0]
        wp = np.array(r['W_pulse'])
        e['flash'] = dict(speed=float((lm[-1] - lm[0]) / (at[-1] - at[0]) / c), way=float(lm[-1] - lm[0]), first_look=int(at[1]), lead_at_first_look=float(lead[1]), least_lead=float(lead[1:].min()), lead_at_the_end=float(lead[-1]), energy_keV=wp[0] * KEV,
                          energy_kept_to=float(abs(wp / wp[0] - 1).max()), even_share_end=r['light_even'][-1])
    out[f'{q} {s}'] = e

g = lambda ok, *w: dict(holds=bool(ok), read=[float(x) for v in w for x in np.ravel(v)])
near = lambda a, b, d: abs(a / b - 1) < d
L = {}
r, x, d, h = (out[f'foam {s}'] for s in ('rest', 'x', 'diagonal', 'third'))
three = [x, d, h]
fine = out.get('finer x')
every = list(out.values())
L['Q2235'] = {'the middle moves by less than 0.05 of a spacing': g(np.abs([r['way_xyz'], r['middle_moved']]).max() < .05, r['way_xyz'], r['middle_moved']),
              'widens as a free cloud in the closed box, to 1 per cent': g(all(near(a, b, .01) for a, b in zip(r['widths_start'] + r['widths_end'], (3.05, 3.10, 3.10, 3.85, 3.96, 3.96))), r['widths_start'], r['widths_end']),
              'energy 530.3 keV to 0.1 per cent': g(near(r['start_keV'], 530.3, 1e-3) and r['energy_most_off_start'] < 1e-3, r['start_keV'], r['end_keV'], r['energy_most_off_start']),
              'share in step keeps to 2 parts in 1,000': g(r['in_step_most_off_start'] < 2e-3, r['in_step_most_off_start'])}
way, spd = [e['way'] for e in three], [e['speed'] for e in three]
L['Q2236'] = {'three ways alike to 0.5 per cent': g(max(way) / min(way) - 1 < .005, way, max(way) / min(way) - 1), 'three speeds alike to 1 per cent': g(max(spd) / min(spd) - 1 < .01, spd, max(spd) / min(spd) - 1)}
L['Q2237'] = {'8.55 lengths each, to 1 per cent': g(all(near(e['way_in_lengths'], 8.55, .01) for e in three), [e['way_in_lengths'] for e in three]),
              '0.821, 0.820, 0.819 at the end, to 1 per cent': g(all(near(e['speed'], v, .01) for e, v in zip(three, (.821, .820, .819))), spd)}
rat = lambda a, b: a / b
if fine:
    a, b = rat(fine['way_over_einstein'], x['way_over_einstein']), rat(fine['speed_over_einstein'], x['speed_over_einstein'])
    L['Q2238'] = {"the way's miss, 0.4 to 0.6 of what it was": g(.4 < a < .6, x['way_over_einstein'], fine['way_over_einstein'], a), "the speed's miss, 0.4 to 0.6 of what it was": g(.4 < b < .6, x['speed_over_einstein'], fine['speed_over_einstein'], b)}
    L['Q2239'] = {'reactive part falls by 5.0, to half a point': g(abs(x['reactive_end'] + .050) < .005, x['reactive_end']), 'by 2.8 on the finer foam': g(abs(fine['reactive_end'] + .028) < .005, fine['reactive_end']),
                  'power factor 0.869 and speed 0.821': g(abs(x['power_factor'] - .869) < .005 and abs(x['speed'] - .821) < .005, x['power_factor'], x['speed']), 'finer: 0.864 and 0.841': g(abs(fine['power_factor'] - .864) < .005 and abs(fine['speed'] - .841) < .005, fine['power_factor'], fine['speed'])}
L['Q2240'] = {'gap under 0.1 per cent of what is handed over, at every tick': g(all(e['gap_worst_keV'] < 1e-3 * e['paid_keV'] for e in every if e['paid_keV'] > 1), [[e['gap_worst_keV'], e['paid_keV']] for e in every]),
              'the field takes what Maxwell gives without voxels, to 5 per cent': g(all(near(e['field_takes_keV'], e['field_without_voxels']['takes'], .05) for e in every if e['paid_keV'] > 1), [[e['field_takes_keV'], e['field_without_voxels']['takes']] for e in every]),
              'charge whole to 1e-12, lines end on charge': g(max(max(e['charge_off'], e['lines_off']) for e in every) < 1e-12, max(e['charge_off'] for e in every), max(e['lines_off'] for e in every))}
L['Q2241'] = {'less than 1 per cent astray at the end': g(max(e['astray_end'] for e in every) < .01, [e['astray_end'] for e in every]),
              'unused numbers 3.6 per cent at the end, to a tenth': g(all(near(e['unused_end'], .0358, .1) for e in three), [e['unused_end'] for e in three]), **({'1.8 on the finer foam': g(near(fine['unused_end'], .0183, .1), fine['unused_end'])} if fine else {})}
z = x['flash']
L['Q2242'] = {'ahead from the first look on': g(z['least_lead'] > 0, z['lead_at_first_look'], z['least_lead'], z['lead_at_the_end']), '0.991 of long light, to 0.2 per cent': g(near(z['speed'], .991, .002), z['speed']), 'lends less than 0.3 keV': g(x['lent_most_keV'] < .3, x['lent_most_keV'], x['lent_end_keV'])}
L['Q2243'] = {'0.311, 0.249, 0.306 lengths, to a tenth': g(all(near(e['slide_in_lengths'], v, .1) for e, v in zip(three, (.311, .249, .306))), [e['slide_in_lengths'] for e in three], [e['slide_over_dirac'] for e in three]),
              'to the side that the spin asks for and nowhere else (0.02 lengths)': g(max(e['slide_away_from_diracs_direction'] for e in three) < .02, [e['slide_away_from_diracs_direction'] for e in three]), **({'0.339 on the finer foam': g(near(fine['slide_in_lengths'], .339, .1), fine['slide_in_lengths'])} if fine else {})}
out['lines'] = {q: dict(holds=all(v['holds'] for v in w.values()), clauses=w) for q, w in L.items()}
for q, v in out['lines'].items():
    print(q, 'HOLDS' if v['holds'] else 'FAILS')
    for t, w in v['clauses'].items():
        print('    ', 'yes' if w['holds'] else 'NO ', t, '|', np.round(w['read'], 6).tolist())
json.dump(out, open(os.path.join(HERE, 'out', 'read.json'), 'w'), indent=1, default=float)
if __name__ == '__main__' and '-v' in sys.argv:
    print(json.dumps({q: v for q, v in out.items() if q != 'lines'}, indent=1, default=float))
