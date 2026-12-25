"""Q1907 and Q1908: one box for light and for the electron on one set of contacts, and where the energy sits in both lanes. The tables are in ci_tables.py."""
from ci_tables import *

out = {}
rng = np.random.default_rng(1907)

# ---------------------------------------------------------------- Q1907
ks = rng.random((900, 3)) @ G
ks = np.vstack([ks, dirs(500, 11) * (0.55 * rng.random((500, 1)) ** .5)])
kk = fold(ks)
M0 = 0.05
UL, UE = turns_l(ks), turns_e(ks)
res = {}
for nm, U, S in (('light, with the turn', UL, light), ('electron, b = 1', UE, electron(0, M0, 1.0)), ('electron, b = -1', UE, electron(0, M0, -1.0))):
    b = beats(U, S, 1e-6 if nm[0] == 'l' else -.5, .5)
    n = [len(x) for x in b]
    law = lambda k: k if nm[0] == 'l' else np.sqrt(M0 ** 2 + k * k)
    want = 2 if nm[0] == 'l' else 4
    miss = max([abs(abs(e) / law(k) - 1) for x, k in zip(b, kk) for e in x if len(x)], default=0)
    # which wave numbers have a beat under half, and does the count change only at the edge of that ball
    has = np.array([len(x) > 0 for x in b])
    res[nm] = dict(found=int(sum(n)), counts=sorted(set(n)), wave_numbers_with_beats=int(has.sum()), largest_wave_number_with_one=float(kk[has].max()),
                   least_wave_number_without=float(kk[~has].min()), worst_miss_of_the_law=float(miss))
out['Q1907'] = dict(tc=TC, tau=TAU, w0=M0, wave_numbers=len(ks), lanes=res)

# speeds of long waves, and how the miss grows
uu = np.vstack([dirs(40, 812), [[1, 0, 0]], [[1, 1, 1] / np.sqrt(3)], [[1, 1, 0] / np.sqrt(2)]])
lw = {}
for nm, S, tau in (('store of d/12c in each pattern', light, TAU), ('no store', lambda E: light(E, 0.), 0.)):
    r = []
    for k in (.02, .04, .08, .16, .32):
        v = np.concatenate([x for x in beats(turns_l(uu * k), S, 1e-6, 2.2 * k, 12)]) / k
        r.append([k, len(v) / len(uu), float(v.min()), float(v.max())])
    lw[nm] = r
lw['power of the miss'] = slope([q[0] for q in lw['store of d/12c in each pattern']], [max(abs(q[2] - 1), abs(q[3] - 1)) for q in lw['store of d/12c in each pattern']])
out['Q1907']['light_long_waves'] = dict(columns='kd, waves each way, slowest, fastest over c', **lw)
el = {}
for b in (1.0, -1.0):
    for m in (1e-7,):
        r = []
        for k in (.05, .1, .2, .4):
            x = beats(turns_e(uu * k), electron(0, m, b), 1e-6, .7, 24)
            v = np.array([e for q in x for e in q]) / k
            r.append([k, len(v) / len(uu), float(v.min()), float(v.max())])
        el[b] = r
out['Q1907']['electron_long_waves'] = dict(columns='kd, levels up, slowest, fastest over c', **{str(q): v for q, v in el.items()})
# what else could be done with light's two left-over patterns, without a gyrator
oth = {}
for nm, left in (('both kept (+1)', REST), ('both turned over (-1)', -REST), ('the turn', J)):
    r = []
    for k in (.04, .08):
        x = beats(turns_l(uu * k), lambda E, left=left: light(E, TAU, left), 1e-6, .5, 30)
        v = [len(q) for q in x]; w = np.array([e for q in x for e in q]) / k
        r.append([k, min(v), max(v), float(w.min()), float(w.max())])
    oth[nm] = dict(rows=r, real=bool(abs(port(left).imag).max() < 1e-12), alike_both_ways=bool(abs(port(left) - port(left).T).max() < 1e-12))
out['Q1907']['left_over_patterns'] = dict(columns='kd, fewest and most beats between nought and 0.5 c/d, slowest and fastest over c', **oth)

# counted a second way: the sum of all angles is known in closed form (every contact and every store adds its own), so the number of beats under 0.5 c/d
# follows from the angles at the two ends alone
def by_angles(U, S, lo, hi, stores):
    a0, a1 = (np.sum(np.mod(angles(U, S, E), 2 * np.pi), axis=1) for E in (lo, hi))
    return np.round(((16 * (hi - lo) * TC + stores * (4 * np.arctan(hi * TAU) - 4 * np.arctan(lo * TAU))) - (a1 - a0)) / (2 * np.pi), 6)


nl, ne = by_angles(UL, light, 1e-6, .5, 6), by_angles(UE, electron(0, M0, 1.0), -.5, .5, 0)
out['Q1907']['counted_a_second_way'] = dict(light=int(nl.sum()), light_kinds=sorted(set(nl.tolist())), electron=int(ne.sum()), electron_kinds=sorted(set(ne.tolist())))

# the electron's own top speed on this box against its weight: E^2 = m^2 + v^2 k^2 read off a slow wave
sh = []
for b in (1.0, -1.0):
    for m in (.08, .04, .02, .01):
        k = .2 * m
        e = np.array([x[-1] for x in beats(turns_e(uu[-6:] * k), electron(0, m, b), .5 * m, 1.5 * m, 6)])
        v = np.sqrt(e ** 2 - m ** 2) / k
        sh.append([b, m, float((v.min() - 1) / m), float((v.max() - 1) / m)])
out['Q1907']['top_speed_moves_with_the_weight'] = dict(columns='b, w0, slowest and fastest (v/c - 1)/w0', rows=sh, at_35e_30_m=float(D / LAM / 3))

# ---------------------------------------------------------------- Q1908: energy held = power in times delay
e8 = {}


def ladder(N, x):
    """light: N sections of the net along a cube axis or a contact, coil 1 and capacitor 1 a section, halves of a capacitor at the ends, lines of 1 ohm"""
    w = 2 * x
    Cn = np.ones(N + 1); Cn[[0, -1]] = .5
    Y = np.diag(1j * w * Cn).astype(complex)
    for i in range(N):
        Y[i:i + 2, i:i + 2] += np.array([[1, -1], [-1, 1]]) / (1j * w)
    Y[0, 0] += 1; Y[-1, -1] += 1
    V = np.linalg.solve(Y, 2 * np.eye(N + 1)[0])
    I = (V[:-1] - V[1:]) / (1j * w)
    return np.array([V[0] - 1, V[-1]]), .5 * (Cn * abs(V) ** 2).sum(), .5 * (abs(I) ** 2).sum()


rows = []
for N in (1, 3, 10):
    for x in (.05, .3, .6, .9, .98, 1.05, 1.3):
        s0, uc, ul = ladder(N, x)
        q = 2e-5
        der = (np.array([ladder(N, x + j * q)[0] for j in (-2, -1, 1, 2)]).T @ np.array([1, -8, 8, -1]) / (12 * q)) / 2       # to beats, w = 2 x
        delay = float((1j * s0.conj() @ der).real)                            # parts written for exp(+i w t) here, so the sign is turned
        rows.append([N, x, float(abs(s0[1]) ** 2), delay, float((uc + ul) / delay - 1), float(uc / (uc + ul))])
e8['light'] = dict(columns='sections, beat over the hard edge, power through, delay in roots of LC, energy over power times delay less 1, share on the contacts', rows=rows,
                   worst=float(max(abs(r[4]) for r in rows)))
kk3 = rng.random((300, 3)) @ G
K = rings_of(kk3)
lam, V = np.linalg.eigh(np.swapaxes(K.conj(), 1, 2) @ K)
half = [float(abs((abs(K[i] @ V[i][:, q]) ** 2).sum() / lam[i, q] - 1)) for i in range(300) for q in (2, 3)]
e8['light']['running_waves_contacts_against_rings_worst'] = max(half)

rows = []
for m, N, b in ((.15, 13, 1.0), (.3, 8, -1.0)):
    for E in (0., .5 * m, .95 * m, 1.1 * m, 2 * m, 5 * m, -1.7 * m):
        S0 = electron(0, m, b)
        T, a = slab(N, S0, E)
        q = 1e-4
        dT = sum(c * slab(N, S0, E + j * q)[0] for j, c in ((-2, 1), (-1, -8), (1, 8), (2, -1))) / (12 * q)
        W = -1j * T.conj().T @ dT
        U = TC * (a.conj().T @ a)                                            # a wave spends tc between two voxels
        rows.append([m, N, E / m, float(np.linalg.norm(T[4:, :4]) ** 2 / 4), float(abs(T.conj().T @ T - np.eye(8)).max()), float(np.trace(U).real / 8), float(abs(U - W).max() / abs(U).max())])
e8['electron'] = dict(columns='w0, layers, beat over w0, power through, loss, delay in d/c, energy held against power times delay (worst entry)', rows=rows, worst=float(max(r[6] for r in rows)))
sh = []
for m in (.04, .02, .01, .005):
    for r in (0., .3, 1., 3.):
        k = r * m
        u = np.array([1, 2, 3]) / np.sqrt(14)
        S0 = electron(0, m, 1.0)
        Uk = turns_e((u * k)[None])
        E = beats(Uk, S0, .5 * m, 4 * m, 12)[0][-1] if r else m
        L = np.exp(2j * E * TC) * (Uk[0].conj().T @ S0 @ Uk[0] @ S0)
        w, X = np.linalg.eig(L)
        x = X[:, np.argmin(abs(w - 1))]
        p = [float((x.conj() @ P @ x).real / (x.conj() @ x).real) for P in (P6, P7, P8)]
        v = r / np.sqrt(1 + r * r)
        sh.append([m, r, p[0], p[1], p[2], (1 + m / E) / 2, float(p[0] - (1 + m / E) / 2), float(2 * np.sqrt(max(p[0] * p[1], 0)) - v)])
e8['electron_shares'] = dict(columns='w0, k over w0/c, share common, half, third pattern, (1 + w0/w)/2, common less that, twice the root of the product less v/c', rows=sh,
                             power_of_the_miss=slope([.04, .02, .01, .005], [abs(q[6]) for q in sh if q[1] == 1.]))
m, N = .05, 320
T, a = slab(N, electron(0, m, 1.0), 0.)
held = (abs(a[:, :4]) ** 2).sum(1).reshape(N, 8).sum(1)
x_ = (np.arange(N) + .5) / RT3 * m                                           # depth in fade lengths, layer by layer
cum = np.cumsum(held) / held.sum()
e8['under_the_edge'] = dict(comes_back=float(np.linalg.norm(T[:4, :4]) ** 2 / 4), depth_with_nine_tenths=float(np.interp(.9, cum, x_ + .5 * m / RT3)), by_the_law=float(np.log(10) / 2))
out['Q1908'] = e8
save('box', out)
