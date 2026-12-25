"""Reads the five runs against the lines Q2226 to Q2234, and looks for the reason where a line and a run part.

Added after the runs, and marked so: the electron alone under the same push (tables, no light), Dirac's own equation for
the same cloud and push, the width of the cloud on a block that closes on itself, the pulse's own mix of waves, and the
slide to the side.
"""
from vb_block import *

J = {(q, s): json.load(open(os.path.join(HERE, 'out', f'{q}_{s}.json'))) for q, s in (('coarse', 'rest'), ('coarse', 'axis'), ('coarse', 'contact'), ('fine', 'axis'), ('fine', 'contact'))}
P = json.load(open(os.path.join(HERE, 'out', 'paper.json')))
WAY = dict(rest=np.zeros(3), axis=np.array([1., 0, 0]), contact=np.ones(3) / np.sqrt(3))
SX = np.array([[[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]]])
out = {}


def books(r):
    n = r['ticks']; S = np.array(r['energy'])
    sm = lambda q: np.concatenate([[0], np.cumsum(r[q])]) if r[q] else np.zeros(n + 1)
    push_, pulse_, W = sm('work_push'), sm('work_pulse'), np.array(r['W_own'])
    return S, push_, pulse_, W, push_ + pulse_ - (S - S[0]) - (W - W[0])


for (q, s), r in J.items():
    n, lam, c, mu = r['ticks'], r['lam'], r['c'], r['mu']
    S, wp, wl, W, gap = books(r)
    u = WAY[s]
    walk = np.array(r['walk'])
    tail = max(1, round(1 / mu))                                              # the last unit of time
    speed = (walk[-1] - walk[-1 - tail]) / tail / c
    # momentum at whole ticks: what was handed over up to there, half of the kick of that tick included
    F = np.array(r['force']) * mu ** 2 / c
    p = (np.concatenate([[0], np.cumsum(F)[:-1]]) + F / 2) * lam
    Q = np.sqrt(S ** 2 - p ** 2)
    instep, unused = np.array(r['instep']), 1 - np.array(r['instep']) - np.array(r['follow'])
    e = dict(seconds=r['seconds'], voxels=r['voxels'], start_keV=S[0] * MEC2, end_keV=S[-1] * MEC2, way=float(walk[-1] @ u), way_xyz=walk[-1].tolist(), speed_along=float(speed @ u),
             momentum_end=p[-1], power_factor_end=p[-1] / S[-1], reactive_start_keV=Q[0] * MEC2, reactive_least=Q.min() / Q[0] - 1, reactive_most=Q.max() / Q[0] - 1, reactive_end=Q[-1] / Q[0] - 1,
             handed_over_keV=wp[-1] * MEC2, electron_gains_keV=(S[-1] - S[0]) * MEC2, own_field_gains_keV=(W[-1] - W[0]) * MEC2, own_field_start_keV=W[0] * MEC2,
             lent_by_pulse_end_keV=wl[-1] * MEC2, lent_by_pulse_least_keV=wl.min() * MEC2, lent_by_pulse_most_keV=wl.max() * MEC2, worst_gap_keV=abs(gap).max() * MEC2, end_gap_keV=gap[-1] * MEC2,
             unused_start=unused[0], unused_end=unused[-1], unused_most=unused.max(), in_step_start=instep[0], in_step_end=instep[-1], in_step_swing_in_the_last_unit_of_time=[instep[-1 - tail:].min(), instep[-1 - tail:].max()],
             charge_off=max(abs(np.array(r['norm']) - 1)), field_on_charge_off=max(r['tie_worst']), widths_start=(np.array(r['width'][0]) / lam).tolist(), widths_end=(np.array(r['width'][-1]) / lam).tolist(),
             middle_seems_to_move=(np.array(r['middle'][-1]) - r['middle'][0]).tolist(), energy_most_off_start=float(abs(S / S[0] - 1).max()), in_step_most_off_start=float(abs(instep / instep[0] - 1).max()),
             largest_field_over_pair_level=max(r['largest_field']), tie_end=mu * (instep[-1] - r['follow'][-1]) / mu)
    if s != 'rest':
        pap = P[q][s]
        e['paper'] = dict(way=pap['way_in_contacts'], way_einstein=pap['way_einstein'], speed=pap['end']['speed'], speed_einstein=pap['end']['speed_einstein'], unused=pap['end']['unused'], energy=pap['end']['energy'] * MEC2)
        e['way_against_einstein'] = e['way'] / pap['way_einstein'] - 1
        # vb_paper.py adds up 151 whole ticks where the electron makes 150: half a tick at the end speed too much. Put right here, tick by tick
        M, k, w, psi, _ = cloud_waves(mu, c, BLOCKS[q]['cells'])
        wt, F_, a_, x_ = (abs(psi) ** 2).sum(1), push(mu, c), 0., 0.
        for t in range(n):
            a_ += F_[t]; K_ = (k + a_ * u) * lam
            x_ += c * float(wt @ (K_ @ u / np.sqrt(1 + (K_ ** 2).sum(1))))
        e['put_right'] = dict(way_einstein=x_, way_net=pap['way_in_contacts'] - .5 * c * pap['end']['speed'], half_a_tick=.5 * c * pap['end']['speed_einstein'], way_against_einstein=e['way'] / x_ - 1)
        e['speed_against_einstein'] = e['speed_along'] / pap['end']['speed_einstein'] - 1
        e['way_in_lengths'] = e['way'] / lam
    if s == 'axis':
        lm = np.array(r['light_middle']); at = np.array(r['at'])
        lm = lm + r['sides'][0] * np.cumsum(np.concatenate([[0], np.diff(lm) < -r['sides'][0] / 2]))
        lead = lm - (np.array(r['start'])[0] + walk[at, 0])
        e['light'] = dict(speed_over_long_light=float((lm[-1] - lm[0]) / (at[-1] - at[0]) / c), lead_at_the_end=float(lead[-1]), least_lead_after_the_start=float(lead[1:].min()), first_look_after_ticks=int(at[1]),
                          lead_in_lengths=float(lead[-1] / lam), energy_kept_to=float(abs(np.array(r['W_pulse']) / r['W_pulse'][0] - 1).max()), energy_keV=r['W_pulse'][0] * MEC2)
        # the pulse's own mix of waves, weighted as its energy is
        L = r['sides'][0]; m = np.arange(1, BLOCKS[q]['cells'][0] + 1); k = 2 * np.pi * m / L; K, sg = PULSE_K / lam, PULSE_S * lam
        amp = np.exp(-(k - K) ** 2 * sg * sg / 2) + np.exp(-(k + K) ** 2 * sg * sg / 2)
        sec = 2 / np.sqrt(3); Om = 2 * c / sec * np.sin(k * sec / 2); om = 2 * np.arcsin(Om / 2)
        vg = np.cos(k * sec / 2) / np.sqrt(1 - Om ** 2 / 4)
        wt = (amp * np.sin(om / 2)) ** 2
        e['light']['added_after_its_own_mix_of_waves'] = float((wt * vg).sum() / wt.sum())
    out[f'{q} {s}'] = e

# ------------------------------------------------------------------ added after the runs
extra = {}
for q in ('coarse', 'fine'):
    mu = BLOCKS[q]['mu']; c = light_speed(mu); lam = c / mu
    S8 = voxel(mu)
    M, k, w, psi, L = cloud_waves(mu, c, BLOCKS[q]['cells'])
    F = push(mu, c)
    n = len(F) - 1
    ex = {}
    for s in ('axis', 'contact'):
        u = WAY[s]
        # (a) the electron alone on the same net: tables wave by wave
        x, a, way = psi.copy(), 0., np.zeros(3)
        for t in range(n):
            a -= F[t]
            o = np.concatenate([x[:, :8] @ S8.T, x[:, 8:] @ S8.T], 1)
            js = np.array([(abs(o[:, 2 * j:2 * j + 2]) ** 2).sum() - (abs(o[:, 8 + 2 * j:10 + 2 * j]) ** 2).sum() for j in range(4)])
            way += N4.T @ js
            ph = np.repeat(np.exp(-1j * ((k - a * u) @ N4.T)), 2, axis=1)
            x = np.concatenate([ph.conj() * o[:, 8:], ph * o[:, :8]], 1)
        w0, V = electron_level(k + F.sum() * u, S8, np.sqrt(mu ** 2 + ((k + F.sum() * u) ** 2).sum(1) * c * c) * (1.0 if s == 'axis' else 0.99))
        back = 1 - (abs(np.einsum('kab,ka->kb', V.conj(), x)) ** 2).sum()
        ex[s] = dict(electron_alone_way=float(way @ u), electron_alone_xyz=way.tolist(), share_shaken_off_its_level=float(back))
        # (b) Dirac's equation for the same cloud and push: H = alpha.(k + handed over) + beta, units of the electron, spin up
        kk = k * lam
        al = np.array([np.block([[np.zeros((2, 2)), m], [m, np.zeros((2, 2))]]) for m in SX]); be = np.diag([1, 1, -1, -1]).astype(complex)
        H = lambda K: np.einsum('ki,iab->kab', K, al) + be
        E = np.sqrt(1 + (kk ** 2).sum(1))
        prj = (np.eye(4) + H(kk) / E[:, None, None]) / 2
        y = prj @ np.array([1, 0, 0, 0], complex) * np.exp(-(kk ** 2).sum(1) * CLOUD ** 2)[:, None]
        y /= np.sqrt((abs(y) ** 2).sum())
        pos, A = np.zeros(3), 0.
        for t in range(n):
            A += F[t] * lam                                                   # same kicks at whole ticks, exact turn in between
            K = kk + A * u; e_ = np.sqrt(1 + (K ** 2).sum(1)); h = H(K) / e_[:, None, None]
            for _ in range(4):
                dt = mu / 4
                g = lambda z, T: np.cos(e_ * T)[:, None] * z - 1j * np.sin(e_ * T)[:, None] * np.einsum('kab,kb->ka', h, z)
                mid = g(y, dt / 2)
                pos += dt * np.array([np.einsum('ka,ab,kb->', mid.conj(), al[i], mid).real for i in range(3)])
                y = g(y, dt)
        K = kk + A * u; h = H(K) / np.sqrt(1 + (K ** 2).sum(1))[:, None, None]
        low = (y - np.einsum('kab,kb->ka', h, y)) / 2
        ex[s].update(dirac_share_left_on_the_lower_level=float((abs(low) ** 2).sum()), dirac_way_in_lengths=float(pos @ u), dirac_xyz_in_lengths=pos.tolist(), dirac_way_in_contacts=float(pos @ u * lam))
        r = J[(q, s)]
        run = np.array(r['walk'][-1])
        ex[s]['run_way_in_contacts'] = float(run @ u)
        ex[s]['run_against_electron_alone'] = float(run @ u / (way @ u) - 1)
        ex[s]['run_against_dirac'] = float(run @ u / (pos @ u * lam) - 1)
        v = P[q][s]['end']['speed_einstein']
        side = lambda z: z - (z @ u) * u
        ex[s]['slide_to_the_side_in_lengths'] = dict(electron_alone_on_the_net=(side(way) / lam).tolist(), size=float(np.linalg.norm(side(way)) / lam), dirac=side(pos).tolist(), dirac_size=float(np.linalg.norm(side(pos))),
                                                     run=(side(run) / lam).tolist(), run_size=float(np.linalg.norm(side(run)) / lam))
    # (c) width of the free cloud on a block that closes on itself, no step taken: the same waves, each turned by its own level
    if q == 'coarse':
        b = Block(BLOCKS[q]['cells'])
        m = np.array([START * lam, b.len[1] / 2, b.len[2] / 2])
        rel = lambda x, m: (x - m + b.len / 2) % b.len - b.len / 2
        wd = []
        for t in (0, n):
            wa, wb = b.waves(M, psi * np.exp(-1j * w * t)[:, None], m)
            na, nb = (wa ** 2).sum(0), (wb ** 2).sum(0)
            da, db = rel(b.xa, m), rel(b.xb, m); mean = na @ da + nb @ db
            wd.append((np.sqrt(na @ da ** 2 + nb @ db ** 2 - mean ** 2) / lam).tolist())
        ex['free_cloud_on_the_closed_block'] = dict(widths_start=wd[0], widths_end=wd[1])
    extra[q] = ex
out['added_after_the_runs'] = extra


# ------------------------------------------------------------------ how strongly the electron's level turns the push to the side, spin up, at rest
def smooth_cloud(r):
    """what Maxwell's equations without any voxels give for a smooth charge cloud as wide as the run's, on the same way in the same closed room: field energy in keV"""
    lam, mu = r['lam'], r['mu']
    L = np.array(r['sides']) / lam
    at = np.array(r['at']); tk = np.arange(r['ticks'] + 1)
    wd = np.stack([np.interp(tk, at, np.array(r['width'])[:, i]) for i in range(3)], 1) / lam
    x = np.array(r['walk']) / lam
    m = [np.arange(-int(4.5 / 3 * q / 2 / np.pi) - 1, int(4.5 / 3 * q / 2 / np.pi) + 2) for q in L]
    k = 2 * np.pi * np.stack(np.meshgrid(*m, indexing='ij'), -1).reshape(-1, 3) / L
    k = k[(k ** 2).sum(1) > 1e-12]; k2 = (k ** 2).sum(1); kk = np.sqrt(k2)
    e2V = 4 * np.pi * ALPHA / np.prod(L)
    rho = lambda t: np.exp(-(k ** 2 @ wd[t] ** 2) / 2)
    along = lambda t: e2V / 2 * (rho(t) ** 2 / k2).sum()                      # the part that stands on the charge
    A, dA = np.zeros((len(k), 3), complex), np.zeros((len(k), 3), complex)
    C, S = np.cos(kk * mu)[:, None], np.sin(kk * mu)[:, None]
    c_, s_ = np.cos(kk * mu / 2)[:, None], np.sin(kk * mu / 2)[:, None]
    for t in range(r['ticks']):
        d = x[t + 1] - x[t]; mid = (x[t + 1] + x[t]) / 2
        J = (rho(t) * np.exp(-1j * k @ mid))[:, None] * (d - k * (k @ d / k2)[:, None])   # what flowed in this tick, across the wave
        A, dA = A * C + dA * S / kk[:, None], -A * S * kk[:, None] + dA * C
        A += J * s_ / kk[:, None]; dA += J * c_
    across = e2V / 2 * ((abs(dA) ** 2).sum() + (k2[:, None] * abs(A) ** 2).sum())
    even = e2V / 2 * ((x[-1] - x[0]) ** 2).sum()                              # a closed room: the way of the charge leaves an even field over all of it
    end = along(r['ticks']) + across + even
    return dict(start=along(0) * MEC2, end=end * MEC2, takes=(end - along(0)) * MEC2, standing_on_the_charge=(along(r['ticks']) - along(0)) * MEC2, carried_along_or_given_off=across * MEC2, even_over_the_closed_room=even * MEC2)


out['field_of_a_smooth_cloud_without_voxels'] = {f'{q} {s}': dict(smooth_cloud(r), run_start=out[f'{q} {s}']['own_field_start_keV'], run_takes=out[f'{q} {s}']['own_field_gains_keV']) for (q, s), r in J.items()}


def side_slide(mu, c, h=2e-3):
    """Slide per unit of momentum handed over, from the electron's own waves at the corners of a small square: standard is 1/2 in units of (hbar/mc)^2."""
    S8 = voxel(mu); lam = c / mu
    q = np.array([[0, 0, 0], [h, 0, 0], [h, h, 0], [0, h, 0.]]) / lam
    w, V = electron_level(q, S8, np.sqrt(mu ** 2 + (q ** 2).sum(1) * c * c))
    W = np.eye(2, dtype=complex)
    for i in range(4):
        m = V[i].conj().T @ V[(i + 1) % 4]
        a, _, b = np.linalg.svd(m)
        W = W @ (a @ b)
    ang = np.angle(np.linalg.eigvals(W))
    return float(max(abs(ang)) / h ** 2)


def direction_miss(mu):
    """one wave with momentum sqrt3 mc: speed along an axis and along a contact against Einstein's, from the level's slope"""
    c = light_speed(mu); lam = c / mu; S8 = voxel(mu); P1 = np.sqrt(3) / lam; h = 1e-3 / lam; v = []
    law = lambda q: np.sqrt(mu ** 2 + (q * c) ** 2)
    for u in (WAY['axis'], WAY['contact']):
        g = np.array([mu])
        for q in np.linspace(0, P1, 41):
            w_ = electron_level((q * u)[None], S8, g)[0]; g = w_ + law(q + P1 / 40) - law(q)
        v.append(float((electron_level(((P1 + h) * u)[None], S8, w_)[0] - electron_level(((P1 - h) * u)[None], S8, w_)[0])[0] / (2 * h) / c))
    return dict(axis=v[0] / (np.sqrt(3) / 2) - 1, contact=v[1] / (np.sqrt(3) / 2) - 1, contact_against_axis=v[1] / v[0] - 1)


out['direction_miss_of_one_wave'] = {str(mu): direction_miss(mu) for mu in (0.1, 0.05, 0.025, 0.0125)}
out['side_slide_at_rest_against_standard'] = {str(mu): side_slide(mu, light_speed(mu)) / 0.5 for mu in (0.1, 0.05, 0.025, 0.0125)}


# ------------------------------------------------------------------ the lines, clause by clause, as they stood before the runs
def lines():
    L = {}
    g = lambda ok, *w: dict(holds=bool(ok), read=w)
    r, a, d, fa, fd = (out[q] for q in ('coarse rest', 'coarse axis', 'coarse contact', 'fine axis', 'fine contact'))
    L['Q2226'] = {'middle moves less than 0.05 of a contact (what crossed the contacts)': g(max(abs(np.array(r['way_xyz']))) < .05, r['way_xyz']),
                  'widens from 3.00 to 3.80 and 3.74, to 1 per cent': g(all(abs(x / 3.0 - 1) < .01 for x in r['widths_start']) and abs(r['widths_end'][0] / 3.80 - 1) < .01 and all(abs(x / 3.74 - 1) < .01 for x in r['widths_end'][1:]), r['widths_start'], r['widths_end']),
                  'energy stays at 530.3 keV to 0.1 per cent': g(r['energy_most_off_start'] < 1e-3, r['start_keV'], r['end_keV']),
                  'the share in step keeps its value to 1 part in 1,000': g(r['in_step_most_off_start'] < 1e-3, r['in_step_most_off_start'])}
    L['Q2227'] = {'way within 1 per cent of 32.15 contacts': g(abs(a['way'] / 32.15 - 1) < .01, a['way'], a['way'] / 32.15 - 1), 'speed at the end within 1 per cent of 0.858': g(abs(a['speed_along'] / .858 - 1) < .01, a['speed_along'])}
    L['Q2228'] = {'reactive part within 1.5 per cent of its start': g(max(-a['reactive_least'], a['reactive_most']) < .015, a['reactive_least'], a['reactive_most']),
                  'power factor is the measured speed, to 1 per cent': g(abs(a['power_factor_end'] / a['speed_along'] - 1) < .01, a['power_factor_end'], a['speed_along'])}
    L['Q2229'] = {'gap under 0.1 per cent of what is handed over, at every tick': g(a['worst_gap_keV'] < 1e-3 * a['handed_over_keV'], a['worst_gap_keV'], a['handed_over_keV']),
                  'the light field takes between 0.3 and 3 keV': g(.3 < a['own_field_gains_keV'] < 3, a['own_field_gains_keV'])}
    L['Q2230'] = {'0.06 per cent at rest, to a tenth': g(abs(r['unused_most'] / 6e-4 - 1) < .1, r['unused_start'], r['unused_most']), '2.3 per cent at the end, to a tenth': g(abs(a['unused_end'] / P['coarse']['axis']['end']['unused'] - 1) < .1, a['unused_end'], P['coarse']['axis']['end']['unused'])}
    L['Q2231'] = {'its middle is ahead of the electron at every look': g(a['light']['least_lead_after_the_start'] > 0, a['light']['least_lead_after_the_start'], a['light']['lead_at_the_end']),
                  'runs at 0.9885 of long light, to 0.2 per cent': g(abs(a['light']['speed_over_long_light'] / .9885 - 1) < .002, a['light']['speed_over_long_light'], a['light']['added_after_its_own_mix_of_waves']),
                  'lends less than 0.3 keV on the way': g(max(abs(a['lent_by_pulse_least_keV']), a['lent_by_pulse_most_keV']) < .3, a['lent_by_pulse_least_keV'], a['lent_by_pulse_most_keV'])}
    every = [r, a, d, fa, fd]
    L['Q2232'] = {'charge stays 1 to 1e-12': g(max(e['charge_off'] for e in every) < 1e-12, max(e['charge_off'] for e in every)), 'fields of the four contacts add up to the charge': g(max(e['field_on_charge_off'] for e in every) < 1e-12, max(e['field_on_charge_off'] for e in every))}
    way_, spd = d['way'] / a['way'] - 1, d['speed_along'] / a['speed_along'] - 1
    fway, fspd = fd['way'] / fa['way'] - 1, fd['speed_along'] / fa['speed_along'] - 1
    L['Q2233'] = {'as far along a contact as along a cube axis, to 1 per cent': g(abs(way_) < .01, way_), 'as fast, to 1 per cent': g(abs(spd) < .01, spd)}
    lag = [1 - e['light']['speed_over_long_light'] for e in (a, fa)]
    hand = [light_speed(BLOCKS[q]['mu']) * 3 - 1 for q in ('coarse', 'fine')]
    L['Q2234'] = {"the direction's miss in speed, to a third or less": g(fspd / spd <= 1 / 3, spd, fspd, fspd / spd), "the pulse's lag, to a third or less": g(lag[1] / lag[0] <= 1 / 3, *lag, lag[1] / lag[0]),
                  'the unused share, to a third or less': g(fa['unused_end'] / a['unused_end'] <= 1 / 3, a['unused_end'], fa['unused_end'], fa['unused_end'] / a['unused_end']), 'set by hand, to about half': g(.4 < hand[1] / hand[0] < .6, *hand, hand[1] / hand[0])}
    return {q: dict(holds=all(v['holds'] for v in w.values()), clauses=w) for q, w in L.items()}


out['lines'] = lines()
for q, v in out['lines'].items():
    print(q, 'HOLDS' if v['holds'] else 'FAILS')
    for t, w in v['clauses'].items():
        print('    ', 'yes' if w['holds'] else 'NO ', t, '|', *[np.round(x, 6).tolist() for x in w['read']])
print('direction miss of one wave, by voxel size:', {q: round(100 * v['contact_against_axis'], 3) for q, v in out['direction_miss_of_one_wave'].items()}, 'per cent')
print('slide to the side at rest against the standard one:', {q: round(v, 4) for q, v in out['side_slide_at_rest_against_standard'].items()})
print('field of a smooth cloud without voxels, keV, against the run:', {q: {a: round(float(b), 4) for a, b in v.items()} for q, v in out['field_of_a_smooth_cloud_without_voxels'].items()})
print('left on another level after the push, net and Dirac:', [(q, s, round(extra[q][s]['share_shaken_off_its_level'], 6), round(extra[q][s]['dirac_share_left_on_the_lower_level'], 6)) for q in extra for s in ('axis', 'contact')])
save('read.json', out)
