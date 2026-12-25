"""Added after the runs: where the small gap in the books comes from, what the quick push shakes loose, and at what beat the share in step swings at rest."""
from fr_paper import DIRS
from fr_lib import *

X, P = (json.load(open(os.path.join(HERE, 'out', q + '.json'))) for q in ('expect', 'paper'))
load = lambda q: json.load(open(os.path.join(HERE, 'out', q + '.json')))
out = {}
for name, runs in (('foam', ('x', 'diagonal', 'third')), ('finer', ('x',))):
    p, e0 = P[name], X[name]
    mu, lam = p['mu'], p['lam']
    L = SIDES * (p['voxels'] / np.prod(SIDES)) ** (1 / 3) / lam
    m = [np.arange(-int(1.5 * s / 2 / np.pi), int(1.5 * s / 2 / np.pi) + 1) for s in L]
    k = 2 * np.pi * np.stack(np.meshgrid(*m, indexing='ij'), -1).reshape(-1, 3) / L
    E = np.sqrt(1 + (k ** 2).sum(1))
    w = np.exp(-2 * (k ** 2).sum(1) * CLOUD ** 2) * (((E + 1) / (2 * E)) ** 2 + (k ** 2).sum(1) / (4 * E ** 2)); w /= w.sum()
    level = lambda K2: np.sqrt(1 + K2) * np.interp(np.sqrt(K2), p['q'], e0['level_over_einstein'])
    short = lambda e: float(w @ (mu * e) ** 5) / 30 / mu * MEC2              # (8 sin w - sin 2w) / 6 = w - w^5 / 30: how far the energy, read from three ticks, falls short
    Q = lambda s: np.sqrt(s * s - (P_END * MEC2) ** 2)
    for d in runs:
        r = load(f'{name}_{d}'); S = np.array(r['energy']) * MEC2
        sm = lambda z: np.concatenate([[0], np.cumsum(r[z])]) if r[z] else np.zeros(len(S))
        W = np.array(r['W_own']) * MEC2
        gap = (sm('work_push') + sm('work_pulse')) * MEC2 - (S - S[0]) - (W - W[0])
        e = e0[d]; D = e['dirac']['energy'] * MEC2
        share = (e['end_einstein_keV'] - D) / 2 / e['end_einstein_keV']       # what Dirac's equation leaves on the lower level after this same push
        out[f'{name} {d}'] = dict(gap_end_keV=gap[-1], gap_worst_keV=float(abs(gap).max()), energy_read_short_by_keV=short(level(((k + P_END * DIRS[d]) ** 2).sum(1))) - short(level((k ** 2).sum(1))),
                                  shaken_loose_by_dirac=share, reactive_dirac=Q(D) / e0['start_einstein_keV'] - 1, reactive_from_levels=e['reactive_end'], reactive_from_levels_and_shake=Q(e['end_keV'] * (1 - 2 * share)) / e0['start_keV'] - 1, reactive_run=Q(S[-1]) / S[0] - 1)
    if name == 'foam':
        r = load('foam_rest'); y, t = np.array(r['instep'])[6:], np.arange(6, r['ticks'] + 1)
        best = min((np.linalg.lstsq(A, y, rcond=None)[1][0], v) for v in np.linspace(.05, 1.5, 3000) for A in [np.stack([np.ones(len(t)), t, np.cos(v * t), np.sin(v * t)], 1)])[1]
        c = np.linalg.lstsq(np.stack([np.ones(len(t)), t, np.cos(best * t), np.sin(best * t)], 1), y, rcond=None)[0]
        sin2 = float(w @ ((E * E - 1) / (E * E)))                             # the cross term of a trace b sin(theta) on the other sign swings by b sin^2(theta)
        swing = float(np.hypot(c[2], c[3])); b = swing / sin2
        out['at rest'] = dict(swing_of_the_share_in_step=swing, beat_over_rest_rate=best / mu, twice_the_clouds_own_beat=2 * float(w @ E), trace_of_the_other_sign_needed_for_it=b * b * sin2)
print(json.dumps(out, indent=1, default=float))
json.dump(out, open(os.path.join(HERE, 'out', 'after.json'), 'w'), indent=1, default=float)
