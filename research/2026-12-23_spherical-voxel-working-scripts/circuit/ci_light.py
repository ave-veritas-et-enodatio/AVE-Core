"""Q1900 to Q1903 and Q1912: light's lane on the four-port net. The closed form, the hard edge by direction, slabs cut from the net between smooth
lines, what gives light a floor, and light's noise for each voxel."""
from ci_lib import *
from scipy.optimize import brentq, minimize

out = {}
rng = np.random.default_rng(1900)

# ---------------------------------------------------------------- Q1900: the two waves over the whole zone
ks = rng.random((20000, 3)) @ G
K = rings_of(ks)
lam = np.linalg.eigvalsh(np.swapaxes(K.conj(), 1, 2) @ K) / (L0 * C0)     # beats squared, four for each wave number
two, form = lam[:, 2:], closed_form(ks)
w = np.sqrt(two)
top = max((-minimize(lambda x: -closed_form(x), k0, method='Nelder-Mead', options=dict(xatol=1e-10, fatol=1e-15)).fun) for k0 in ks[np.argsort(-form)[:5]])
out['Q1900'] = dict(wave_numbers=len(ks), largest_split_of_the_two=float(abs(w[:, 1] / w[:, 0] - 1).max()),
                    largest_miss_of_the_closed_form=float(abs(two / form[:, None] - 1).max() / 2), the_other_two_largest=float(abs(lam[:, :2]).max()),
                    top_of_the_band=float(np.sqrt(top)), top_over_sqrt3=float(np.sqrt(top) / RT3), top_found_by_eigenvalues=float(w.max()),
                    top_Hz=float(RT3 * C / D / (2 * np.pi)), top_eV=float(RT3 * HBAR * C / D / Q))

# ---------------------------------------------------------------- Q1901: the ladder along two directions, and the hard edge in all
cube, contact = np.array([1., 0, 0]), np.array([1., 1, 1]) / RT3
t = np.linspace(0.01, 2.7, 270)
lad = {}
for nm, u, sec in (('cube axis', cube, 2 / RT3), ('contact', contact, 4 / 3)):
    tt = t[t * sec / 2 < np.pi / 2]
    kk = tt[:, None] * u
    KK = rings_of(kk)
    ev = np.sqrt(np.linalg.eigvalsh(np.swapaxes(KK.conj(), 1, 2) @ KK)[:, 2:] / (L0 * C0))
    ladder = 2 / sec * np.sin(tt * sec / 2)
    lad[nm] = dict(section=sec, hard_edge=2 / sec, worst=float(abs(ev / ladder[:, None] - 1).max()), wave_number_at_the_edge=float(np.pi / sec))


def edge(u):
    """first place along a direction where the beat stops rising"""
    u = u / np.linalg.norm(u)
    s = np.linspace(0.02, 6.5, 1300)
    f = closed_form(s[:, None] * u)
    i = np.nonzero(np.diff(f) < 0)[0]
    if len(i) == 0:
        return np.sqrt(f.max())
    a, b = s[max(i[0] - 1, 0)], s[i[0] + 1]
    for _ in range(60):                                                  # golden section
        c1, c2 = b - (b - a) * 0.6180339887, a + (b - a) * 0.6180339887
        if closed_form(c1 * u) < closed_form(c2 * u):
            a = c1
        else:
            b = c2
    return float(np.sqrt(closed_form((a + b) / 2 * u)))


dd = np.vstack([dirs(20000, 1901), [cube], [contact], [[1, 1, 0]]])
ed = np.array([edge(u) for u in dd])
low = min((minimize(edge, dd[i], method='Nelder-Mead', options=dict(xatol=1e-9, fatol=1e-13)) for i in np.argsort(ed)[:6]), key=lambda r: r.fun)
out['Q1901'] = dict(ladders=lad, directions=len(dd), lowest_hard_edge=float(min(low.fun, ed.min())), at_direction=sorted(abs(low.x / np.linalg.norm(low.x)).tolist()),
                    highest_hard_edge=float(ed.max()), mean_hard_edge=float(ed[:20000].mean()), face_diagonal=float(ed[-1]))

# ---------------------------------------------------------------- Q1902: a slab cut from the net, between two smooth lines of 377 ohms


def slab(u, e, N, w, cut='contact'):
    """|S11|, |S21| of N sections of the net across direction u for a field along e, straight in. Contacts and rings are taken from the net itself; the
    two outer layers of contacts are cut through their middle. Contacts and rings that repeat sideways are one unknown."""
    area = {}                                                            # one repeat of the net sideways: its area, from the layer distance
    step = sorted({round(abs(v @ u), 9) for v in NET.cell if abs(v @ u) > 1e-9})[0]
    A = 2 * NET.V / step                                                 # area for one contact of each kind in one layer
    sec = {'cube': 2 / RT3, 'contact': 4 / 3}['cube' if abs(u @ cube) > .99 else 'contact']
    volt = NET.vec @ e                                                   # voltage on each kind of contact for a unit field along e
    live = [q for q in range(4) if abs(volt[q]) > 1e-9]
    x0 = NET.mid[live[0]] @ u
    con, idx = [], {}
    for q in range(4):
        for n in range(-6 * N - 12, 6 * N + 13):
            x = NET.mid[q] @ u + n * step
            if x0 - 1e-6 <= x <= x0 + N * sec + 1e-6:
                idx[(q, round(x, 6))] = len(con)
                con.append((q, x))
    rows = []
    for st, ar, cen in NET.rings:
        for n in range(-6 * N - 12, 6 * N + 13):
            xc = cen @ u + n * step
            row = np.zeros(len(con)); ok = True
            for q, sg, c in st:
                key = (q, round((NET.mid[q] + np.array(c) @ NET.cell) @ u + n * step, 6))
                if key in idx:
                    row[idx[key]] += sg
                else:
                    ok = False
            if ok and np.any(row):
                rows.append(row)
            elif not ok and np.any(row) and x0 < xc < x0 + N * sec:
                live_row = [i for i in np.nonzero(row)[0] if con[i][0] in live]
                if live_row:
                    rows.append(row)                                     # a ring that sticks out only with contacts the field does not touch
    R = np.array(rows)
    ends = np.array([(abs(x - x0) < 1e-6) * 1 + (abs(x - x0 - N * sec) < 1e-6) * 2 for q, x in con])
    half = np.where(ends > 0, .5, 1.)
    res = []
    src = np.zeros((len(con), 2))
    for i, (q, x) in enumerate(con):
        if ends[i]:
            src[i, ends[i] - 1] = volt[q]                                # a sheet current J along e feeds each contact by its share of e
    for ww in np.atleast_1d(w):
        Y = np.diag(1j * ww * C0 * half) + R.T @ R / (1j * ww * L0)      # currents into the contacts for given voltages, one of each kind
        # power for one repeat: sum of V times current = A E H, so a sheet current H is A H volt[q] shared among the live contacts of that layer
        # the contacts in a layer keep to one field: V[q] = E volt[q]; found, not assumed, by solving with the currents shared as volt
        norm = sum(volt[q] ** 2 for q in live if (q, round(x0, 6)) in idx)
        V = np.linalg.solve(Y + sum(np.outer(src[:, p], src[:, p]) * A / norm ** 2 for p in (0, 1)), src[:, 0] * 2 * A / norm)
        E1 = src[:, 0] @ V / norm; E2 = src[:, 1] @ V / norm
        res.append((E1 - 1, E2))
    return np.array(res), len(con), len(rows)


def through(N, x):
    """share of the power through N alike sections against x = beat over the hard edge, at the edge and past it too"""
    th = np.arccos(1 - 2 * np.asarray(x) ** 2 + 0j)
    s = np.sin(th)
    u = np.where(abs(s) < 1e-9, N, np.sin(N * th) / np.where(abs(s) < 1e-9, 1, s))
    return 1 / (1 + x ** 6 * (u ** 2).real)


x = np.linspace(0.02, 1.3, 65)
res = {}
for nm, u, e, hard in (('cube axis', cube, np.array([0, 1, 1]) / np.sqrt(2), RT3), ('contact', contact, np.array([1, -1, 0]) / np.sqrt(2), 1.5)):
    rr = {}
    for N in (1, 2, 3, 5, 8):
        s, nc, nr = slab(u, e, N, x * hard)
        form = through(N, x)
        rr[N] = dict(contacts=nc, rings=nr, worst_against_the_formula=float(abs(abs(s[:, 1]) ** 2 - form).max()),
                     what_is_lost=float(abs(abs(s ** 2).sum(1) - 1).max()))
    one, _, _ = slab(u, e, 1, [hard * (1 - 1e-9)])
    rr['one section at the hard edge, dB'] = float(20 * np.log10(abs(one[0, 1])))
    one, _, _ = slab(u, e, 1, [2 * hard, 4 * hard])
    rr['one section, dB lost from twice to four times the hard edge'] = float(20 * np.log10(abs(one[0, 1]) / abs(one[1, 1])))
    res[nm] = rr


pts = {}
for N in list(range(1, 201)) + [1000, 10000]:
    n = 400 * N + 4000
    g = np.sin(np.linspace(1e-4, np.pi / 2 - 1e-7, min(n, 4000000)))     # beats over the hard edge, dense near it
    p = through(N, g) - 0.5
    i = np.nonzero(p <= 0)[0]
    pts[N] = float(brentq(lambda y: through(N, y) - 0.5, g[i[0] - 1], g[i[0]])) if len(i) else 1.0
g = np.sin(np.linspace(1e-4, np.arcsin(0.9), 200000))
out['Q1902'] = dict(slabs_from_the_net=res, minus_3dB_over_hard_edge={N: pts[N] for N in (1, 2, 3, 4, 5, 10, 20, 50, 100, 200, 1000, 10000)},
                    least=min(pts.values()), at_N=min(pts, key=pts.get), most=max(pts.values()), bound=float(np.sqrt(2 * (np.sqrt(2) - 1))),
                    worst_dB_below_0p9=float(10 * np.log10(min(through(N, g).min() for N in range(1, 201)))),
                    worst_dB_at_half={N: float(10 * np.log10(through(N, np.linspace(1e-3, .5, 20000)).min())) for N in (1, 10, 200)})

# ---------------------------------------------------------------- Q1903: what gives light a floor
worst, floors = 0, []
for t_ in range(200):
    wg, wr = rng.uniform(0.01, 1, 2) * rng.integers(0, 2, 2) if t_ % 4 else rng.uniform(0.01, 1, 2)
    k = rng.random(3) @ G
    K1 = rings_of(k)[0]
    n = 4
    Z = np.zeros((n, n)); I = np.eye(n)
    # A' = V; C0 V' = K+ I - A/Lg; L0 I' = -K V - p/Cr; p' = I, with 1/Lg = C0 wg^2 and 1/Cr = L0 wr^2
    M = np.block([[Z, I, Z, Z], [-wg ** 2 * I, Z, K1.conj().T / C0, Z], [Z, -K1 / L0, Z, -wr ** 2 * I], [Z, Z, I, Z]])
    ev = np.sort(abs(np.linalg.eigvals(M).imag)) ** 2
    wk = closed_form(k)
    a, b, c = 1, -(wg ** 2 + wr ** 2 + wk), wg ** 2 * wr ** 2
    r = np.sqrt(b * b - 4 * a * c); hi = (-b + r) / 2; lo = c / hi
    ask = np.sort([hi] * 4 + [lo] * 4 + [wg ** 2] * 4 + [wr ** 2] * 4)
    worst = max(worst, float(abs(np.sqrt(ev) - np.sqrt(ask)).max()))
one = {}
for nm, wg, wr in (('neither', 0, 0), ('coil to ground', .1, 0), ('capacitor in each ring', 0, .1), ('both', .1, .15)):
    row = []
    for kd in (1e-3, .05, .2):
        K1 = rings_of(kd * np.array([1, 2, 3]) / np.sqrt(14))[0]
        Z = np.zeros((4, 4)); I = np.eye(4)
        M = np.block([[Z, I, Z, Z], [-wg ** 2 * I, Z, K1.conj().T / C0, Z], [Z, -K1 / L0, Z, -wr ** 2 * I], [Z, Z, I, Z]])
        ev = np.linalg.eigvals(M).imag
        row.append([kd] + [round(float(q), 6) for q in np.sort(ev[ev > 1e-6])])
    one[nm] = row
# hidden parts of any other kind: contact and ring as random lossless two-terminal parts, open and short at rest
lows = []
for t_ in range(200):
    def part(n):
        p, q = rng.uniform(.1, 1, n + 1), rng.uniform(.3, 6, n)
        return lambda s: p[0] + sum(p[i + 1] / (1 - s / q[i] ** 2) for i in range(n))
    cc, ll = part(int(rng.integers(1, 5))), part(int(rng.integers(1, 5)))
    row = []
    for kd in (1e-3, 1e-4, 1e-5):
        wk2 = closed_form(kd * np.array([1, 2, 3]) / np.sqrt(14))
        s = brentq(lambda s: s * cc(s) * ll(s) - wk2, 0, wk2 / (cc(0) * ll(0)) * 1.0000001)
        row.append(np.sqrt(s) / kd * np.sqrt(cc(0) * ll(0)))
    lows.append(row)
lows = np.array(lows)
out['Q1903'] = dict(draws=200, worst_beat_against_the_formula=worst, beats_at=one,
                    hidden_parts=dict(draws=200, beat_over_wave_number_least=float(lows.min()), most=float(lows.max()), floor_at_kd_1e_5_most=float(lows[:, 2].max() * 1e-5)))

# ---------------------------------------------------------------- Q1912: light's noise for each voxel
no = {}
for n in (48, 96):
    f1 = (np.arange(n) + .5) / n
    F = np.stack(np.meshgrid(f1, f1, f1, indexing='ij'), -1).reshape(-1, 3) @ G
    no[n] = float(np.sqrt(closed_form(F)).mean())
m = no[96]
unit = HBAR * C / D / Q
V = NET.V * D ** 3
out['Q1912'] = dict(mean_beat=no, waves_for_each_voxel=1, half_a_quantum_eV=m / 2 * unit, joule=m / 2 * unit * Q, density_J_m3=m / 2 * unit * Q / V,
                    over_the_measured_level_5p25e_10=m / 2 * unit * Q / V / 5.25e-10, room_of_a_voxel_m3=V)
save('light', out)
