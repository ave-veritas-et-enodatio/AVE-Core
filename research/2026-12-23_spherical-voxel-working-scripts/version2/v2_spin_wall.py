"""Q1960 to Q1966, Q1968, Q1971 to Q1973: which push keeps two voxels apart. One wall, or boxes in a row.
Run with one of: hand, planar, chain, check, sea, cube, squeeze, phase. Writes out/spin_<part>.json. cube and squeeze use four processes.

Everything is at rest: sums, roots and small matrices, no steps in time. Energies over hbar c_w (c_w: the speed in the gap) and a length.
  light's pull     -pi^2/720 t^3 per area, hard faces
  fast charges     energy = wave number inside a voxel; in the gap they would need M (planar, two halves each) or kappa0 (cubes)
  slow charges     energy = wave number squared
  filled waves     -(1/2 pi^2) int q^2 ln(1 + 2 rho^2 cos(D) e^(-2qt) + rho^4 e^(-4qt)) dq for two faces whose phases differ by D"""
import sys
import time
from multiprocessing import Pool
from v2_lib import *
from scipy.integrate import quad
from scipy.optimize import brentq
from scipy.special import gammaincc, gamma

PI2 = np.pi ** 2
LIGHT = PI2 / 720
GL, GW = np.polynomial.legendre.leggauss(400)
rest = lambda x, z: np.arctan(x * (r := 2 / (np.exp(np.minimum(2 * z, 700)) + 1)) / (1 + x * x * (1 - r)))      # arctan(x) - arctan(x tanh z), good far out too


def hand():
    """Q1960, Q1963 and the arithmetic of Q1961: closed formulas"""
    r = {}
    r['whole_voxels_beats_each'] = {f'{s} ways': .75 * (6 * PI2 / s) ** (1 / 3) for s in (1, 2, 4)}
    r['pressure_of_charges_inside'] = {f'{n:.0f}': dict(beats_over_room=.25 * (6 * PI2 / 2) ** (1 / 3) * n ** (4 / 3),
                                                        over_light_at_a_tenth=.25 * (6 * PI2 / 2) ** (1 / 3) * n ** (4 / 3) / (PI2 / 240 * 1e4),
                                                        energy_beats=.75 * (6 * PI2 / 2) ** (1 / 3) * n ** (4 / 3)) for n in (1e3, 1e4, 1e5, 2e5)}
    peak = 4 ** 4 * np.exp(-4)
    out = {}
    for name, n in (('light', 1), ('light, W, Z, gluons', 12)):
        lo, hi = 1e-4, 10.                                                              # least strength by halving, not by the formula
        t = np.geomspace(.05, 80, 40001)
        for _ in range(60):
            mid = np.sqrt(lo * hi)
            lo, hi = (lo, mid) if (mid * np.exp(-t) > 3 * n * LIGHT / t ** 4).any() else (mid, hi)
        i = (hi * np.exp(-t) * t ** 4).argmax()
        out[name] = dict(searched=hi, by_formula=3 * n * LIGHT / peak, rests_at_reaches=float(t[i]))
    r['least_strength'] = out
    # the same balance at three sizes of voxel: hbar c over a length on both sides
    G, l, res = 1., .05, []
    for size in (1., 1e3, 1e6):
        L = l * size
        f = lambda t: G / L ** 4 * np.exp(-t / L) - 3 * LIGHT / t ** 4
        res.append(brentq(f, 5 * L, 60 * L, xtol=1e-14 * L) / size)
    r['same_share_at_any_size'] = res
    save('spin_hand', r)
    print(json.dumps(r, indent=1))


def planar():
    """Q1961 and Q1965: two half spaces of free charges with a gap. Fast ones with two halves each, or slow ones at an even barrier."""
    r = {}
    P = lambda u, mu: (GL + 1) / 2 * mu if u else GW / 2 * mu

    def fast(mu, t, M=1.):
        e, w = P(1, mu), P(0, mu)
        k = np.sqrt(M * M - e * e)
        th = np.tanh(k * t)
        T = 1 / (np.cosh(k * t) ** 2 + (e / k * np.sinh(k * t)) ** 2)
        dphi = e / np.cosh(k * t) ** 2 / (1 + (e / k * th) ** 2)
        g = w * e * (mu - e) / PI2                                                      # per kind (two spins)
        return dict(push=float((g * rest(e / k, k * t)).sum()), slope=float((g * dphi).sum()), shut=float((g * (e - dphi)).sum()),
                    open=float((w * e * T).sum() / np.pi), pressure=mu ** 4 / 12 / PI2)

    def slow(mu, t, V=1.):
        e, w = P(1, mu), P(0, mu)                                                       # energy k^2, barrier V
        q, k = np.sqrt(e), np.sqrt(V - e)
        x = (k * k - q * q) / (2 * k * q)
        T = 1 / (np.cosh(k * t) ** 2 + (x * np.sinh(k * t)) ** 2)
        # per area: states along the wall 1/4 pi per energy and spin; both spins
        g = w * (mu - e) / (2 * PI2)
        return dict(push=-float((g * rest(x, k * t)).sum()), open=float((w * T).sum() / (2 * np.pi)))

    # Q1961: at a fixed distance of the middles the charges press the gap shut, whatever leaks
    worst = np.inf
    for mu in np.linspace(.02, .999, 60):
        for t in np.geomspace(1e-3, 30, 60):
            f = fast(mu, t)
            worst = min(worst, f['shut'] / f['pressure'])
    r['shut_over_pressure_least'] = worst
    # Q1965: the push over what the open channels would store, 1/4 pi t each
    tab = []
    for mu in (.1, .3, .5, .7, .9, .97):
        for t in (.5, 1., 2., 4., 8., 16., 32., 64.):
            f = fast(mu, t)
            tab.append(dict(level=mu, gap=t, fast=f['push'] / (f['open'] / (4 * np.pi * t)), slope_times_reach=f['slope'] / f['push']))
    r['push_per_open_channel_fast'] = tab
    tab = []
    for mu in (.05, .2, .4, .49, .51, .6, .8, .95):
        row = []
        for t in (1., 2., 4., 8., 16.):
            s = slow(mu, t)
            row.append(s['push'] / (s['open'] / (4 * np.pi * t)))
        tab.append(dict(level_over_height=mu, over_open=row))
    r['push_per_open_channel_slow'] = tab
    lo, hi = .2, .8                                                                     # where slow ones turn from pulling to pushing
    turn = {}
    for t in (2., 4., 8., 16.):
        turn[str(t)] = brentq(lambda m: slow(m, t)['push'] * np.exp(2 * t * np.sqrt(1 - m)), .05, .98)
    r['slow_turn_over_height'] = turn
    # what one open channel a wall can hold: ratio of the slopes, area A in d^2, reach l in d. Smallest gap where the push holds light's pull
    hold = []
    for A in (.515, 1.):
        for l in (.1, .03, .01):
            for n in (1., 2.3):
                # best case: push = n/(4 pi t) with slope 1/l + 1/t
                f = lambda t: n / (4 * np.pi * t) * (1 / l + 1 / t) - 3 * LIGHT * A / t ** 4
                hold.append(dict(area=A, reach=l, channels=n, thinnest=brentq(f, 1e-3, 3.)))
    r['thinnest_gap_held'] = hold
    # how many open channels light stands (published for grains, d = 3, both spins): (2/3) ln(Ec/delta); Ec = 1.79 alpha beats on Kelvin's foam (9YB)
    ch = []
    for n in (1e3, 1e4, 1e5, 2e5):
        for g in (.1, .3):
            mu = (3 * PI2 * n) ** (1 / 3) / (1 - g) * np.sqrt(2)                        # beats, inside speed as in the gap, sqrt2 c
            delta = mu / (3 * n / 2)                                                    # step between levels, one spin
            ch.append(dict(charges=n, gap=g, Ec_over_delta=1.79 * ALPHA / delta, open_channels=max(0., 2 / 3 * np.log(1.79 * ALPHA / delta))))
    r['channels_light_stands'] = ch
    # the largest store for one open channel, fast; and slow ones far out against 1 - level/2 height in hbar times their own speed
    best = max((fast(mu, t)['push'] / (fast(mu, t)['open'] / (4 * np.pi * t)), mu, t) for mu in np.linspace(.05, .995, 60) for t in np.geomspace(.3, 60, 60))
    r['fast_most_per_channel'] = dict(times=best[0], level=best[1], gap=best[2])
    r['slow_far_out'] = [dict(level=mu, found=slow(mu, t)['push'] / (slow(mu, t)['open'] / (4 * np.pi * t)) / (2 * np.sqrt(mu)), rule=1 - 1 / (2 * mu)) for mu, t in ((.3, 150.), (.5, 150.), (.7, 150.), (.9, 300.))]
    save('spin_planar', r)
    print(r['fast_most_per_channel'], r['slow_far_out'])
    print('shut least', worst)
    print(turn, [round(h['thinnest'], 3) for h in hold], [round(float(c['open_channels']), 2) for c in ch])



# ---- voxels as boxes: a wave that would need kappa0 in the gaps, in a row of wells (width a, gaps t) or in cubes on a cubic grid

def edges(k0, a, t, N):
    """bottom and top of the bands 1..N of a row of wells, and the levels of a single one, as wave numbers inside; good above the wall too (while q t < pi)"""
    n = np.arange(1, N + 1)[:, None]

    def side(p, kind):
        K2 = k0 * k0 - p * p
        k = np.sqrt(np.abs(K2)) + 1e-300
        if kind == 'one':
            return np.where(K2 > 0, k, 0.)
        h = np.minimum(k * t / 2, 350.)
        up = K2 > 0
        if kind == 'bottom':
            return np.where(up, k * np.tanh(h), -k * np.tan(np.minimum(h, 1.57)))
        return np.where(up, k / np.tanh(h), k / np.tan(np.minimum(h, 1.57)))

    out = []
    for kind in ('bottom', 'top', 'one'):
        lo, hi = np.full((N, 1), 1e-9), n * np.pi / a
        for _ in range(60):
            m = (lo + hi) / 2
            up = m * a - (n - 1) * np.pi - 2 * np.arctan(side(m, kind) / m) > 0
            lo, hi = np.where(up, lo, m), np.where(up, m, hi)
        out.append(((lo + hi) / 2)[:, 0])
    return out


def bands(k0, a, t, N, nk=12):
    """p of band n at nk places between k = 0 and the edge (midpoints): array (N, nk)"""
    lo, hi, one = edges(k0, a, t, N)
    want = np.cos((np.arange(nk) + .5) * np.pi / nk)[None, :]

    def f(p):
        K2 = k0 * k0 - p * p
        k = np.sqrt(np.abs(K2)) + 1e-300
        z = np.minimum(k * t, 700.)
        c, sh = np.where(K2 > 0, np.cosh(z), np.cos(z)), np.where(K2 > 0, np.sinh(z), np.sin(z)) / k
        return np.cos(p * a) * c + (K2 - p * p) / (2 * p) * np.sin(p * a) * sh
    sg = np.where(np.arange(1, N + 1) % 2, 1., -1.)[:, None]                            # odd bands start at k = 0, even ones at the edge
    a0, b0 = np.repeat(lo[:, None], nk, 1), np.repeat(hi[:, None], nk, 1)
    for _ in range(56):
        m = (a0 + b0) / 2
        up = sg * (f(m) - want) < 0
        a0, b0 = np.where(up, a0, m), np.where(up, m, b0)
    return (a0 + b0) / 2, lo, hi, one


def bands2(M, a, t, N, nk=12):
    """the same for charges with two halves each, no weight inside and a term M in the gaps: cos(ea + phi) = sqrt(T) cos(kd), tan(phi) = (e/k) tanh(kt)"""
    n = np.arange(1, N + 1)[:, None]
    sg = np.where(n % 2, 1., -1.)

    def solve(c, far=False):
        lo, hi = np.zeros((N, c.shape[1])) + 1e-9, np.repeat(n * np.pi / a, c.shape[1], 1)
        for _ in range(60):
            e = (lo + hi) / 2
            K2 = M * M - e * e
            k = np.sqrt(np.abs(K2)) + 1e-300
            z = np.minimum(k * t, 350.)
            up = K2 > 0
            if far:
                x, T = np.where(up, e / k, 1e9), 0.
            else:
                x = e / k * np.where(up, np.tanh(z), np.tan(np.minimum(z, 1.57)))
                T = 1 / np.where(up, np.cosh(z) ** 2 + (e / k * np.sinh(z)) ** 2, np.cos(z) ** 2 + (e / k * np.sin(z)) ** 2)
            h = e * a + np.arctan(x) - (n - .5) * np.pi + sg * np.arcsin(np.clip(np.sqrt(T) * c, -1, 1))
            lo, hi = np.where(h > 0, lo, e), np.where(h > 0, e, hi)
        return (lo + hi) / 2

    c = np.repeat(np.cos((np.arange(nk) + .5) * np.pi / nk)[None, :], N, 0)
    ends = solve(np.repeat(np.array([[1., -1.]]), N, 0))
    return solve(c), ends.min(1), ends.max(1), solve(np.zeros((N, 1)), True)[:, 0]


KINDS = {'plain wave': bands, 'two halves': bands2}


def chain():
    """Q1962: does a full band lie higher than the level of a single well? Plain waves (energy as p squared or as p) and charges with two halves"""
    r = {}
    rows = []
    for name, B in KINDS.items():
        for k0 in (1., 2., 3., 4., 6., 8., 16., 32., 64.):                              # the wall's height times the width a = 1
            for t in (.01, .02, .05, .1, .2, .3, .5, 1., 2.):
                p, lo, hi, one = B(k0, 1., t, 6, 24)
                for n in range(6):
                    if one[n] >= .999 * k0 or hi[n] >= k0:
                        continue
                    kap = np.sqrt(k0 ** 2 - one[n] ** 2)
                    if 2 * kap * t > 26:
                        continue
                    f = (one[n] / k0) ** 2
                    rows.append(dict(wave=name, height=k0, gap=t, band=n + 1, level_over_height=f, gap_in_reaches=2 * kap * t, by_rule=2 * f * (1 + t / (1 + 2 / kap)) - 1,
                                     slow=float((p[n] ** 2).mean() - one[n] ** 2), fast=float(p[n].mean() - one[n]), scale=float(np.exp(-2 * kap * t))))
    r['rows'] = rows
    for name in KINDS:
        for kind in ('slow', 'fast'):
            x = [q for q in rows if q['wave'] == name]
            bad = [q for q in x if q[kind] <= 0]
            far = [q for q in x if q['gap_in_reaches'] > 3]
            r[f'{name}, {kind}'] = dict(cases=len(x), pulls=len(bad), widest_pulling_gap_in_reaches=max((q['gap_in_reaches'] for q in bad), default=0.),
                                        beyond_three_reaches=len(far), of_these_pull=sum(q[kind] <= 0 for q in far),
                                        rule_right=sum((q[kind] > 0) == (q['by_rule'] > 0) for q in far),
                                        highest_level_that_pulls=max((q['level_over_height'] for q in far if q[kind] <= 0), default=0.),
                                        lowest_level_that_pushes=min((q['level_over_height'] for q in far if q[kind] > 0), default=0.))
    save('spin_chain', r)
    print(json.dumps({k: v for k, v in r.items() if k != 'rows'}, indent=1, default=float))



def own_sea(t, M):
    """two-half charges have as many levels under zero, all filled. What those store across a wall of height M and width t, one kind, per area, and dE/dt (positive: pulls)"""
    m = M * t
    top = 14 / t * (1 + np.sqrt(m) / 2) / (1 + m / 2)                                   # the sum falls as e^(-2 t k)
    q, w = (GL + 1) / 2 * top, GW / 2 * top
    k = np.sqrt(q * q + M * M)
    y = (M / (q + k)) ** 2 * np.exp(-2 * k * t)
    return -float((w * q * q * np.log1p(y)).sum() / PI2), float((w * q * q * 2 * k * y / (1 + y)).sum() / PI2)


def sea():
    """Q1962, what the test note left out: charges with two halves have levels under zero, and those pull. How high must the filled ones above zero stand for a push to be left?"""
    def push(mu, t):                                                                    # planar, wall of height 1: the levels from 0 to mu, one kind
        e, w = (GL + 1) / 2 * mu, GW / 2 * mu
        k = np.sqrt(1 - e * e)
        return float((w * e * (mu - e) / PI2 * rest(e / k, k * t)).sum())
    r = dict(level_where_push_begins=[])
    for t in (1., 1.5, 2., 3., 4., 6., 8., 12., 20.):
        h = 1e-4 * t
        net = lambda mu: (push(mu, t - h) - push(mu, t + h)) / (2 * h) - own_sea(t, 1.)[1]
        mu = brentq(net, .02, .9995) if net(.9995) > 0 else None
        r['level_where_push_begins'].append(dict(gap_times_height=t, level_over_height=mu, gap_in_reaches_of_the_top_level=None if mu is None else 2 * t * np.sqrt(1 - mu * mu)))
    # second way: a row of wells, two-part waves on a line of places, all levels under zero, a soft cut, summed over the momentum along the wall
    def ring(t, n, lam, a=6.):
        h, out = 1 / n, 0.
        N = int(round((a + t) * n))
        z = (np.arange(N) + .5) * h
        mc = np.where(z < a, 0., 1.)
        i = np.arange(N)
        for turn in (0, 1):
            B = np.zeros((N, N))
            s_ = np.where((i == N - 1) & (turn == 1), -1., 1.)
            B[i, (i + 1) % N] += s_ * (1 / h + mc / 2); B[i, i] += -1 / h + mc / 2
            e = np.linalg.svd(B, compute_uv=False)
            out -= (lam ** 3 * gamma(1.5) * gammaincc(1.5, e * e / lam ** 2)).sum() / (4 * np.pi)
        return float(out)
    r['ring'] = []
    for n, lam in ((20, 3.), (40, 5.)):
        far = [ring(x, n, lam) for x in (8., 10.)]                                      # volume and surface parts, linear in the gap, taken out
        for t in (1., 2.):
            r['ring'].append(dict(gap=t, cut=lam, ring=ring(t, n, lam) - far[0] - (far[1] - far[0]) / 2 * (t - 8), formula=own_sea(t, 1.)[0]))
    save('spin_sea', r)
    print(json.dumps(r, indent=1, default=float))


def sets(n):
    s_ = np.array([(a, b, c) for a in range(1, n + 1) for b in range(1, a + 1) for c in range(1, b + 1)])
    return s_, np.array([1 if a == c else 3 if a == b or b == c else 6 for a, b, c in s_])


def voxel(kind, k0, t, n, nk=6):
    """a voxel of width 1 with gaps t in a cubic grid, up to n levels along each direction. For every set of levels, in order of energy: how many alike, the mean over
    its band, the level of a voxel alone, bottom and top of the band, and the tallest direction's share of the wall; energy = root of the summed squares"""
    S, many = sets(n)
    p, lo, hi, one = KINDS[kind](k0, 1., t, n + 1, nk)
    A, B, C_ = S.T - 1
    q = p ** 2
    E = np.sqrt(q[A][:, :, None, None] + q[B][:, None, :, None] + q[C_][:, None, None, :]).mean((1, 2, 3))
    f = lambda v: np.sqrt(v[A] ** 2 + v[B] ** 2 + v[C_] ** 2)
    e1 = f(one)
    ok = one[A] < .999 * k0
    o = np.argsort(np.where(ok, e1, e1 + 1e6))
    above = min(np.sqrt(lo[n] ** 2 + 2 * lo[0] ** 2), f(lo)[~ok].min() if (~ok).any() else np.inf)                           # the lowest level that is not in the table
    o = o[:int(ok.sum())]
    return many[o], E[o], e1[o], f(lo)[o], f(hi)[o], (one[A][o] / k0) ** 2, above


def full(kind, k0, t, n, nk=6):
    """for every number of filled sets: levels filled, energy over a voxel alone (one kind, two spins, three walls, the levels under zero with it), sill over the level"""
    many, E, one, lo, hi, tall, above = voxel(kind, k0, t, n, nk)
    N = np.cumsum(many)
    e = 2 * np.cumsum(many * (E - one)) + (3 * own_sea(t, k0)[0] if kind == 'two halves' else 0.)
    nxt = np.minimum(np.append(np.minimum.accumulate(lo[::-1])[::-1][1:], np.inf), above)
    return N, e, (nxt - np.maximum.accumulate(hi)) / one, 2 * np.cumsum(many * one), one, np.maximum.accumulate(tall)


WIDE = .05                                                                              # a sill of a twentieth of the level: shells that stay full if voxels differ a little
GAPS = {.05: 26, .1: 18, .15: 14, .2: 12, .25: 10, 1 / 3: 8, .4: 6, .5: 5}


def rests(kind, g, reaches):
    """all full shells of all heights, of one kind of charge or more, that rest at a share g of the spacing against light's pull, the push falling by e over at most
    gap / reaches (reaches = 4: the margin). More than a million kinds are left out: there the push drowns in the rounding"""
    t, out = g / (1 - g), []
    for m in np.geomspace(1.5, 24, 240):                                                # height times gap
        k0 = m / t
        if k0 < 1.2:
            continue
        h = 2e-3 * t
        w = {u: full(kind, k0, t + u * h, GAPS[g]) for u in (-1, 0, 1)}
        n = min(len(v[0]) for v in w.values())
        N, e, sill, own, one, tall = [v[:n] for v in w[0]]
        push = (w[-1][1][:n] - w[1][1][:n]) / (2 * h)
        bend = (w[-1][1][:n] - 2 * e + w[1][1][:n]) / h ** 2
        with np.errstate(all='ignore'):
            K_ = 9 * LIGHT / t ** 4 / push
            good = (sill > 0) & (push > 0) & (bend / push * t >= reaches) & (K_ >= 1) & (K_ < 1e6)
        for i in np.where(good)[0]:
            K = K_[i]                                                                   # three walls a voxel, faces of area 1
            sea_ = 3 * own_sea(t, k0)[1] if kind == 'two halves' else 0.
            out.append(dict(kinds=float(K), levels=int(N[i]), charges=float(2 * K * N[i]), height=float(k0), reaches=float(bend[i] / push[i] * t), sill_over_level=float(sill[i]),
                            tallest_over_height=float(tall[i]), under_zero_take=float(sea_ / (push[i] + sea_)), energy_inside_beats=float(K * own[i] * np.sqrt(2) / (1 - g))))
    return out


def show(name, d):
    print(name, {k: v if not isinstance(v, dict) else {a: float(f'{c:.4g}') for a, c in v.items()} for k, v in d.items()}, flush=True)


def squeeze():
    """Q1971, Q1972: voxels of two-half charges, their levels under zero counted, that rest at a gap of eight reaches: what it takes to shut it, what goes out while it
    settles, what is stored"""
    beat = HBAR * C / D
    r = []
    gaps = (.1, .15, .2, .25, 1 / 3)
    with Pool(4) as pool:
        found = pool.starmap(rests, [('two halves', g, 8) for g in gaps], chunksize=1)
    for g, b in zip(gaps, found):
        t0, a = g / (1 - g), 1 - g
        for name, x in (('fewest charges', b), ('wide sill', [q for q in b if q['sill_over_level'] >= WIDE])):
            if not x:
                r.append(dict(gap=g, which=name, found=False))
                continue
            c = min(x, key=lambda q: q['charges'])
            K, k0, N = c['kinds'], c['height'], c['levels']
            i = int(np.where(full('two halves', k0, t0, GAPS[g])[0] == N)[0][0])
            ts = t0 * np.linspace(1, .01, 100)
            w = [full('two halves', k0, t, GAPS[g]) for t in ts]
            e = np.array([K * v[1][i] - 3 * LIGHT / t ** 3 for v, t in zip(w, ts)])
            top = int(e.argmax())                                                       # past this light's pull wins again
            op = next((q for q, v in enumerate(w) if v[2][i] <= 0), len(ts) - 1)
            end = min(op, top)                                                          # the wall gives way at the first of the two
            unit = np.sqrt(2) / a                                                       # hbar times the speed in the gap over a, in beats
            f = -np.gradient(e, ts)                                                     # push less pull, all three walls
            most = float((f / 3 / (1 + ts) ** 2)[:end + 1].max())
            lone = w[0][3][i] * K
            blob = .75 * (6 * PI2 * N) ** (1 / 3) * np.sqrt(2)                          # each charge of one kind and spin, N to a voxel's whole room
            r.append(dict(gap=g, which=name, found=True, **c, out_beats=-float(e[0]) * unit, gives_way_at_gap=float(ts[end] / t0), gives_way_at_share_of_voxel=float(ts[end]),
                          shells_open_first=bool(op < top), work_to_get_there_beats=float(e[end] - e[0]) * unit, light_wins_at_gap=float(ts[top] / t0), most_pressure_beats_a_room=most * unit / a ** 2,
                          most_pressure_Pa=most * unit / a ** 2 * beat / D ** 3, own_energy_beats=lone * unit, blob_lower_for_each=lone / (2 * K * N) * unit - blob))
            print({k: (v if isinstance(v, (str, bool)) else float(f'{v:.4g}')) for k, v in r[-1].items()}, flush=True)
    save('spin_squeeze', dict(rest_at_eight_reaches=r, beat_J=beat, Pa_of_one_beat_a_room=beat / D ** 3))


def cube():
    """Q1964: boxes on a cubic grid. How many charges hold light's pull at the margin, with the levels under zero counted, and whether their shells stay full"""
    x12 = lambda n, m: (8 / PI2 * n * m / (n * n - m * m) ** 2) ** 2 if (n + m) % 2 else 0.
    r = {}
    with Pool(4) as pool:
        found = dict(zip([(k, g) for g in GAPS for k in KINDS], pool.starmap(rests, [(k, g, 4) for g in GAPS for k in KINDS], chunksize=1)))
    for kind in KINDS:
        r[kind] = {}
        for g in GAPS:
            b = found[kind, g]
            pick = lambda x, key: min(x, key=lambda q: q[key]) if x else None
            wide = [q for q in b if q['sill_over_level'] >= WIDE]
            r[kind][f'{g:.3f}'] = dict(cases=len(b), fewest_charges=pick(b, 'charges'), wide_sill=pick(wide, 'charges'), widest_sill=max((q['sill_over_level'] for q in b), default=None))
            show(f'{kind} {g:.3f}', r[kind][f'{g:.3f}'])
    # what it takes for the inside to hold one potential to a tenth: eps inside at least 10 a/t; standing waves of a hard box, an estimate
    inside = {}
    levels = sorted((a * a + b * b + c * c, (a, b, c)) for a in range(1, 12) for b in range(1, 12) for c in range(1, 12))
    for want in (1, 4, 7, 11, 20, 38, 57, 81, 136, 196):
        have = {v for _, v in levels[:want]}
        sig = 0.
        for (a, b, c) in have:
            for m in range(1, 60):
                if (m, b, c) not in have and (m + a) % 2:
                    sig += x12(a, m) / (np.pi * (np.sqrt(m * m + b * b + c * c) - np.sqrt(a * a + b * b + c * c)))
        inside[want] = sig
    r['answer_of_the_inside'] = inside
    for g in (.05, .1, .2, 1 / 3):
        ag = ALPHA / (np.sqrt(2) * g)
        r.setdefault('kinds_for_one_potential', {})[f'{g:.3f}'] = {n: (10 * (1 - g) / g - 1) / (16 * np.pi * ag * s_) for n, s_ in inside.items()}
    save('spin_cube', r)
    print({g: {n: (round(v), round(2 * n * v)) for n, v in q.items()} for g, q in r['kinds_for_one_potential'].items()})


# ---- the known particles' filled waves between two voxels whose phases differ

XQ, WQ = np.polynomial.legendre.leggauss(240)


def slope_filled(delta, t, M):
    """-dE/dt of one field's filled waves (push positive) between faces of depth 1/M whose phases differ by delta; M = None: hard faces"""
    u = (XQ + 1) * 30.                                                                  # u = 2 q t up to 60
    q = u / (2 * t)
    rho2 = 1. if M is None else (M / (q + np.sqrt(q * q + M * M))) ** 2
    y = rho2 * np.exp(-u)
    f = (-4 * q * np.cos(delta) * y - 4 * q * y * y) / (1 + 2 * np.cos(delta) * y + y * y)          # d/dt of the log
    return float((WQ * 30. / (2 * t) * q * q * f).sum() / (2 * PI2))


def phase():
    """Q1966, Q1968: at what angle between two voxels' phases the filled waves push, alone and against light's pull, and in how deep a voxel"""
    r = {}
    three = lambda t: 3 * LIGHT / t ** 4
    turn = lambda n, pull, t=1., M=None: np.degrees(brentq(lambda d: n * slope_filled(d, t, M) - pull * three(t), 1e-3, np.pi)) if n * slope_filled(np.pi, t, M) > pull * three(t) else None
    r['turn_hard_faces_degrees'] = dict(waves_alone=turn(1, 0), one_electron_and_light=turn(1, 1), all_matter_and_light=turn(22.5, 1), with_right_handed_neutrinos=turn(24, 1), all_matter_and_twelve=turn(22.5, 12))
    r['hard_faces_against_closed_form'] = [dict(degrees=d, by_sum=slope_filled(np.radians(d), 1., None) / 3, closed=(-7 / 720 + (d / 180) ** 2 / 24 - (d / 180) ** 4 / 48) * PI2 / 4) for d in (0., 60., 90., 109.47, 120., 180.)]
    # second way: a ring of two voxels, levels of a small matrix. H = [[m sin, -d + m cos], [d + m cos, -m sin]]; upper parts on places, lower ones between
    def ring(one, two, t, n, lam=5., M=1., a=6.):
        h = 1 / n
        L = 2 * (a + t)
        N = int(round(L / h))
        zu, zl = np.arange(N) * h, (np.arange(N) + .5) * h
        def m(z, part):
            z = z % L
            v = np.where((z > 0) & (z < a), M, 0.) + np.where(np.isclose(z % (a + t), 0) | np.isclose(z, a) | np.isclose(z, 2 * a + t), M / 2, 0.)
            w = np.where((z > a + t) & (z < 2 * a + t), M, 0.)
            th = np.where(z < a + t / 2, one, two)
            v = np.where(z < a + t / 2, v, np.where(np.isclose(z, a + t) | np.isclose(z, 2 * a + t), M / 2, w))
            return v * (np.cos(th) if part == 'c' else np.sin(th))
        Dn = np.zeros((N, N)); idx = np.arange(N)                                       # lower(i+1/2) from upper(i+1) - upper(i): rows between, columns places
        Dn[idx, (idx + 1) % N] += 1 / h; Dn[idx, idx] -= 1 / h
        Av = np.zeros((N, N)); mc = m(zl, 'c')
        Av[idx, (idx + 1) % N] += mc / 2; Av[idx, idx] += mc / 2
        B = Dn + Av
        H_ = np.block([[np.diag(m(zu, 's')), B.T], [B, -np.diag(m(zl, 's'))]])
        e = np.linalg.eigvalsh(H_)
        return -float((lam ** 3 * gamma(1.5) * gammaincc(1.5, e * e / lam ** 2)).sum() / (4 * np.pi))
    F = lambda d, t: -quad(lambda q: q * q * np.log(1 + 2 * (x := (1 / (q + np.sqrt(q * q + 1))) ** 2 * np.exp(-2 * q * t)) * np.cos(d) + x * x), 0, 40 / t, limit=400)[0] / (2 * PI2)
    out = []
    for d in (90., 109.47, 180.):
        v = {}
        for n, lam in ((30, 5.), (60, 10.)):                                            # finer step, softer cut; the small matrix knows a turned voxel from another: taken out
            v[f'cut at {lam:g}'] = (ring(0., np.radians(d), 1., n, lam) - ring(0., 0., 1., n, lam) / 2 - ring(np.radians(d), np.radians(d), 1., n, lam) / 2) / 2
        out.append(dict(gap=1., degrees=d, ring=v, formula=F(np.radians(d), 1.) - F(0., 1.)))
    r['ring_against_formula'] = out
    # with a depth: the thinnest gap, in depths, at which the push at 109.5 and at other angles beats light's pull
    r['push_begins_at_gap_in_depths'] = {}
    for name, n, pull in (('one electron and light', 1, 1), ('all known matter and light', 22.5, 1), ('all known matter, light, W, Z and gluons', 22.5, 12)):
        row = {}
        for d in (104.48, 109.47, 120., 150., 180.):
            f = lambda t: n * slope_filled(np.radians(d), t, 1.) - pull * three(t)
            ts = np.geomspace(.02, 400, 240)
            v = np.array([f(t) for t in ts])
            k = np.where((v[:-1] < 0) & (v[1:] >= 0))[0]
            row[f'{d:g}'] = brentq(f, ts[k[0]], ts[k[0] + 1]) if len(k) else (0. if v[0] > 0 else None)
        r['push_begins_at_gap_in_depths'][name] = row
    save('spin_phase', r)
    print(json.dumps(r, indent=1, default=float))



def check():
    """second way for Q1962: the same bands from small matrices on a line of places, a ring of one well at phase 0 and at half a turn, against one well with wide walls"""
    def plain(k0, a, t, turn, n):
        h = 1 / n
        L = a + t
        N = int(round(L / h))
        z = (np.arange(N) + .5) * h
        V = np.where(z < a, 0., k0 ** 2)
        H_ = np.diag(2 / h ** 2 + V) - np.eye(N, k=1) / h ** 2 - np.eye(N, k=-1) / h ** 2
        H_[0, -1] = H_[-1, 0] = -(1 if not turn else -1) / h ** 2
        return np.linalg.eigvalsh(H_)

    def halves(M, a, t, turn, n):
        h = 1 / n
        N = int(round((a + t) / h))
        mc = np.where((np.arange(N) + .5) * h < a, 0., M)                               # the lower parts sit between the upper ones
        B = np.zeros((N, N))
        i = np.arange(N)
        s_ = np.where(i == N - 1, -1. if turn else 1., 1.)
        B[i, (i + 1) % N] += s_ * (1 / h + mc / 2); B[i, i] += -1 / h + mc / 2
        return np.sort(np.linalg.svd(B, compute_uv=False))

    rows = []
    for name, k0, t, band in (('plain wave', 16., .1, 1), ('plain wave', 6., .3, 1), ('plain wave', 6., .3, 2), ('two halves', 16., .1, 1), ('two halves', 6., .3, 1), ('two halves', 6., .3, 2)):
        B = KINDS[name]
        p, lo, hi, one = B(k0, 1., t, 4, 24)
        far = 26 / k0
        far = round(far * 20) / 20
        res = {}
        for n in (200, 400):
            if name == 'plain wave':
                f = lambda t_, turn: np.sqrt(plain(k0, 1., t_, turn, n)[band - 1])
            else:
                f = lambda t_, turn: halves(k0, 1., t_, turn, n)[band - 1]
            res[n] = (f(t, 0) + f(t, 1)) / 2 - f(far, 0)
        rows.append(dict(wave=name, height=k0, gap=t, band=band, two_ends_by_formula=float((lo[band - 1] + hi[band - 1]) / 2 - one[band - 1]), by_matrix=res, mean_over_band=float(p[band - 1].mean() - one[band - 1])))
        print({k: (round(v, 6) if isinstance(v, float) else v) for k, v in rows[-1].items()}, flush=True)
    save('spin_check', rows)


if __name__ == '__main__':
    t0 = time.time()
    dict(hand=hand, planar=planar, chain=chain, cube=cube, squeeze=squeeze, phase=phase, check=check, sea=sea)[sys.argv[1]]()
    print(round(time.time() - t0, 1), 's')
