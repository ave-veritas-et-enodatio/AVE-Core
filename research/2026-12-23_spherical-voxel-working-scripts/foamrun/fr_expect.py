"""From the levels and the pushed waves to the numbers in the test note: the cloud's own spread of waves put in, and how fast the flash should run."""
from fr_wave import *

P, V = (json.load(open(os.path.join(HERE, 'out', q + '.json'))) for q in ('paper', 'wave'))
box0 = SIDES * (P['foam']['voxels'] / np.prod(SIDES)) ** (1 / 3)
out = {}
for name in ('foam', 'finer'):
    p = P[name]; mu, c, lam, n = p['mu'], p['c'], p['lam'], p['ticks']
    L = SIDES * (p['voxels'] / np.prod(SIDES)) ** (1 / 3) / lam
    q = np.array(p['q'])
    r = np.mean([np.array(p[d])[:, 0] for d in DIRS], 0) / np.hypot(mu, q * mu)             # level over Einstein's
    fit = np.polyfit(q ** 2, (r ** 2 * (1 + q ** 2) - 1 - q ** 2) / np.maximum(q ** 2, 1e-9) * (q > 0), 2)   # (w/mu)^2 = 1 + q^2 (1 + f(q^2))
    lev = lambda K2: np.sqrt(1 + K2 * (1 + np.polyval(fit, K2)))
    m = [np.arange(-int(1.5 * s / 2 / np.pi), int(1.5 * s / 2 / np.pi) + 1) for s in L]
    k = 2 * np.pi * np.stack(np.meshgrid(*m, indexing='ij'), -1).reshape(-1, 3) / L
    E = np.sqrt(1 + (k ** 2).sum(1))
    w = np.exp(-2 * (k ** 2).sum(1) * CLOUD ** 2) * (((E + 1) / (2 * E)) ** 2 + (k ** 2).sum(1) / (4 * E ** 2)); w /= w.sum()
    F = push(mu, c) * lam
    e = dict(level_over_einstein=r.tolist(), grain=float(-fit[-1] * lam ** 2), start_keV=float(w @ lev((k ** 2).sum(1))) * MEC2, start_einstein_keV=float(w @ E) * MEC2)
    for d, u in DIRS.items():
        K2 = ((k + P_END * u) ** 2).sum(1); h = 1e-4
        en = w @ lev(K2); ei = w @ np.sqrt(1 + K2)
        way = a = wayE = 0.
        for t in range(n):
            a += F[t]
            Kp, Km = (((k + (a + s) * u) ** 2).sum(1) for s in (h, -h))
            way += mu * float(w @ (lev(Kp) - lev(Km))) / 2 / h; wayE += mu * float(w @ (np.sqrt(1 + Kp) - np.sqrt(1 + Km))) / 2 / h
        Kp, Km = (((k + (P_END + s) * u) ** 2).sum(1) for s in (h, -h))
        Q = lambda x: np.sqrt(x * x - P_END ** 2)
        e[d] = dict(end_keV=float(en) * MEC2, end_einstein_keV=float(ei) * MEC2, gain_keV=float(en - w @ lev((k ** 2).sum(1))) * MEC2, gain_einstein_keV=float(ei - w @ E) * MEC2, reactive_end=float(Q(en) / (w @ lev((k ** 2).sum(1))) - 1),
                    reactive_end_einstein=float(Q(ei) / (w @ E) - 1), power_factor=float(P_END / en), power_factor_einstein=float(P_END / ei), speed_levels=float(w @ (lev(Kp) - lev(Km)) / 2 / h), speed_einstein=float(w @ (np.sqrt(1 + Kp) - np.sqrt(1 + Km)) / 2 / h),
                    way_levels=float(way), way_einstein=float(wayE), way_spacings=V[f'{name} {d}']['way'] * lam, **{s: V[f'{name} {d}'][s] for s in ('way', 'speed', 'slide', 'rest_end')}, dirac=V[f'{name} {d}']['dirac_cloud'])
    out[name] = e
# the flash: flat waves of light of one, two and three wavelengths in a small foam's box, then the flash's own mix of waves, weighed as its energy is
p = P['foam']; mu, c, lam = p['mu'], p['c'], p['lam']
n = 60000; L = np.full(3, n ** (1 / 3)); got = []
for s in (21, 22):
    f = Foam(thrown(n, L, s), L); r = Run(f, mu, c); mid = f.x[f.a] + f.way / 2
    for j in (2, 3):
        k = np.array([2 * np.pi * j / L[0], 0, 0]); k1 = k[0]
        wave = lambda t: f.way[:, 1] * np.exp(1j * (mid @ k - c * k1 * t)) * np.sinc((f.way @ k) / 2 / np.pi)
        now, before = wave(0.5), wave(0.5 - 1 / NSUB)
        q = []
        for g in (np.real, np.imag):                                           # light knows no complex numbers: the two halves of the wave one after the other
            th, F_ = g(now).copy(), r.cleaned(g(before - now) * NSUB * r.cap) * r.cw
            q.append([th, F_, r.rings(th + F_ / NSUB)])
        ph = []
        for t in range(71):
            ph.append(np.vdot(now * r.cap, q[0][0] + 1j * q[1][0]))
            r.light(q[0]); r.light(q[1])
        ph = np.unwrap(np.angle(np.array(ph)))
        got.append((k1, abs(np.polyfit(np.arange(10, 71), ph[10:], 1)[0]) / (c * k1)))
got = np.array(got)
K, sg, L0 = PULSE_K / lam, PULSE_S * lam, box0[0]
k = 2 * np.pi * np.arange(1, 60) / L0
wt = (np.exp(-(k - K) ** 2 * sg * sg / 2) + np.exp(-(k + K) ** 2 * sg * sg / 2)) ** 2 * k ** 2
b = (got[:, 0] ** 2 @ (1 - got[:, 1])) / (got[:, 0] ** 4).sum()
out['flash'] = dict(phase_lag=[[float(a_), float(1 - b_)] for a_, b_ in got], lag_times_k2=float(b), speed=float((wt * (1 - 3 * b * k * k)).sum() / wt.sum()))
print(json.dumps({q: {a_: b_ for a_, b_ in v.items() if a_ != 'phase_lag'} for q, v in out.items()}, indent=1, default=float))
print(np.round(got, 5).tolist())
json.dump(out, open(os.path.join(HERE, 'out', 'expect.json'), 'w'), indent=1, default=float)
