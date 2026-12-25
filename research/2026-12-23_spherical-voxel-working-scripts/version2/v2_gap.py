"""Q1948 to Q1951: can one preference for opposite neighbors hold a wall's gap open? One wall. Writes out/gap_wall.json.

Energies per area of a wall with gap t, over hbar c_w (c_w: the speed in the gap). Lengths in depths where M = 1.
  coupling      -J opposite, +J alike, J = J0 exp(-t/l)
  light's noise -pi^2/720 t^3
  filled waves  -(1/pi^2) int q^2 ln(1 -+ rho^2 e^(-2qt)) dq, rho = M/(q + sqrt(q^2 + M^2)), minus opposite, plus alike
Everything is at rest: sums, roots and one matrix, no steps in time."""
import sys
import time
import numpy as np
from scipy.interpolate import CubicSpline
from scipy.optimize import brentq
from scipy.special import gammaincc, gamma
from v2_lib import save

PI2 = np.pi ** 2
S = np.linspace(np.log(1e-9), np.log(60), 6001)                                         # u = q t, even steps in ln u
U = np.exp(S)
WT = np.full(len(S), S[1] - S[0])
WT[[0, -1]] /= 2


def F(y, sign):
    """t^3 times the filled waves' energy per area; y: gap in depths; sign +1 opposite, -1 alike"""
    rho = y / (U + np.sqrt(U * U + y * y))
    return -(WT * U ** 3 * np.log1p(-sign * rho ** 2 * np.exp(-2 * U))).sum() / PI2


LY = np.linspace(np.log(1e-4), np.log(1e6), 1201)
TAB = {s: CubicSpline(LY, [F(np.exp(v), s) for v in LY]) for s in (1, -1)}
LIGHT = PI2 / 720


def walls(t, M, sign, nu=0, light=1.0, kinds=1.0):
    """light's pull and the filled waves for a gap t: the energy, or its first or second derivative. M = inf: hard faces."""
    t = np.asarray(t, float)
    if np.isinf(M):
        c = kinds * (PI2 / 360 if sign > 0 else -7 * PI2 / 2880) - light * LIGHT
        return c * {0: t ** -3., 1: -3 * t ** -4., 2: 12 * t ** -5.}[nu]
    v = np.log(M * t)
    f = [kinds * TAB[sign](v, k) - (light * LIGHT if k == 0 else 0) for k in range(3)]
    if nu == 0:
        return f[0] / t ** 3
    if nu == 1:
        return (f[1] - 3 * f[0]) / t ** 4
    return (f[2] - 7 * f[1] + 12 * f[0]) / t ** 5


def rests(G, l, M, sign, grid=None, **kw):
    """all resting gaps (lowest places) and sills (highest places) of one wall, found on a grid and then sharpened. G = J0 l^3."""
    t = np.geomspace(1e-3, 60, 4000) * l if grid is None else grid
    d = lambda x: sign * G / l ** 4 * np.exp(-x / l) + walls(x, M, sign, 1, **kw)
    v = d(t)
    i = np.nonzero(np.sign(v[1:]) != np.sign(v[:-1]))[0]
    out = {'rest': [], 'sill': []}
    for j in i:
        out['rest' if v[j] < 0 else 'sill'].append(brentq(d, t[j], t[j + 1], xtol=1e-14 * t[j]))
    return out


def energy(t, G, l, M, sign, **kw):
    return -sign * G / l ** 3 * np.exp(-t / l) + walls(t, M, sign, 0, **kw)


def ring(t, kind, a=.02, D=12., lam=(4., 5., 6.5, 8.)):
    """filled levels on a ring: voxel, gap, voxel, gap; both voxels of depth D (M = 1), alike or opposite. Energy per area,
    summed over all directions along the wall with the smooth end exp(-E^2/lam^2)."""
    nD, nt = int(round(D / a)), int(round(t / a))
    m = np.concatenate([np.ones(nD), np.zeros(nt), np.full(nD, 1. if kind == 'alike' else -1.), np.zeros(nt)])
    N = len(m)
    A = np.zeros((N, N))
    i = np.arange(N)
    A[i, i] = -1 / a + m / 2
    A[i, (i + 1) % N] += 1 / a + m / 2
    e = np.linalg.svd(A, compute_uv=False) ** 2
    return np.array([-(2 / (4 * np.pi)) * L ** 3 * (gammaincc(1.5, e / L ** 2) * gamma(1.5)).sum() for L in lam]), nt * a


if __name__ == '__main__':
    t0 = time.time()
    res = {}
    # ---- Q1949: the two ends, and where the push begins to win
    res['ends_over_pi2'] = dict(opposite=float(F(1e6, 1) / PI2), opposite_by_hand=1 / 360, alike=float(F(1e6, -1) / PI2), alike_by_hand=-7 / 2880,
                                both_opposite=float((F(1e6, 1) - LIGHT) / PI2), both_alike=float((F(1e6, -1) - LIGHT) / PI2), by_hand=[1 / 720, -11 / 2880])
    top = brentq(lambda y: float(walls(y, 1., 1, 1)), .5, 40)
    nought = brentq(lambda y: float(walls(y, 1., 1, 0)), .5, 40)
    y = np.geomspace(top, 300, 4000)
    push = -walls(y, 1., 1, 1)
    res['push_begins_to_win_at_depths'] = top
    res['energy_passes_nought_at_depths'] = nought
    res['greatest_push'] = dict(at_depths=float(y[push.argmax()]), over_M4=float(push.max()))
    res['table'] = [dict(gap_in_depths=v, opposite=float(F(v, 1)), alike=float(F(v, -1)), light=-LIGHT) for v in (.25, .5, 1, 2, 4, 8, 16, 32)]
    # second way: levels on a ring
    lev = []
    for t in (1., 2., 4., 8.):
        (ea, tt), (eo, _) = ring(t, 'alike'), ring(t, 'opposite')
        d = (ea - eo) / 2
        lam = np.array([4., 5., 6.5, 8.])
        fit = np.polyfit(lam ** -2., d, 2)[-1]                                          # the end taken away
        want = float(walls(tt, 1., -1, 0, light=0) - walls(tt, 1., 1, 0, light=0))
        lev.append(dict(gap_in_depths=tt, with_ends=d.tolist(), end_taken_away=float(fit), integral=want, off=float(fit / want - 1)))
    res['ring'] = lev
    print('ring', [(r['gap_in_depths'], round(r['off'], 4)) for r in lev], round(time.time() - t0, 1), 's', flush=True)

    # ---- Q1948: the preference alone, several shapes that fade, and one with a peak
    alone = []
    for name, J in dict(exponential=lambda t: np.exp(-t), bell=lambda t: np.exp(-t * t), cube=lambda t: 1 / (1 + t) ** 3, slow=lambda t: 1 / (1 + t) ** .5,
                        screened=lambda t: np.exp(-t) / t).items():
        t = np.linspace(.01, 8, 2000)
        dJ = np.gradient(J(t), t)
        alone.append(dict(shape=name, opposite_pulled_everywhere=bool((-dJ > 0).all()), alike_pushed_everywhere=bool((dJ < 0).all())))
    t = np.linspace(.01, 8, 80001)
    J = t * np.exp(-t)
    i = J.argmax()
    c = (J[i + 1] - 2 * J[i] + J[i - 1]) / (t[1] - t[0]) ** 2
    res['alone'] = dict(fading=alone, with_a_peak=dict(peak_at=float(t[i]), bend_opposite=float(-c), bend_alike=float(c)))

    # ---- Q1950, Q1951, hard faces
    hard = {}
    peak = 4 ** 4 * np.exp(-4)
    b, a = PI2 / 720, 11 * PI2 / 2880
    G0 = 3 * a / peak
    r = lambda G: (rests(G, 1., np.inf, 1), rests(G, 1., np.inf, -1))
    lo, hi = .001, .2
    for _ in range(60):                                                                 # least strength by halving, without the formula
        mid = (lo + hi) / 2
        o, k = r(mid)
        lo, hi = (lo, mid) if o['rest'] and k['rest'] else (mid, hi)
    o, k = r(hi * (1 + 1e-9))
    hard['least_strength'] = dict(searched=hi, by_formula=float(G0), opposite_alone=float(3 * b / peak))
    hard['at_least_strength'] = dict(opposite=o['rest'][0], alike=k['rest'][0], ratio=k['rest'][0] / o['rest'][0])
    hard['stronger'] = []
    for g in (1.1, 1.5, 2, 3, 5, 10, 30, 100):
        o, k = r(G0 * g)
        hard['stronger'].append(dict(times_least=g, opposite=o['rest'][0], alike=k['rest'][0], ratio=k['rest'][0] / o['rest'][0], alike_sill=k['sill'][0],
                                     opposite_energy=float(energy(o['rest'][0], G0 * g, 1., np.inf, 1)), alike_energy=float(energy(k['rest'][0], G0 * g, 1., np.inf, -1)),
                                     sill_energy=float(energy(k['sill'][0], G0 * g, 1., np.inf, -1))))
    power = []
    for n in (.5, 1, 2, 2.5, 2.9, 3.1, 3.5, 4, 6):
        t = np.geomspace(1e-14, 1e14, 20001)
        got = []
        for sign, cc in ((1, b), (-1, -a)):
            d = sign * n * .1 * t ** (-n - 1) - 3 * cc * t ** -4.                       # dE/dt for E = -sign J + cc/t^3, J = 0.1/t^n
            j = np.nonzero(np.sign(d[1:]) != np.sign(d[:-1]))[0]
            got.append(bool(len(j) and d[j[0]] < 0))
        power.append(dict(power=n, holds_opposite=got[0], holds_alike=got[1]))
    hard['one_power'] = power
    # other matter: kinds of two halves, and light-like waves
    hard['with_more_waves'] = []
    for name, nf, nb in (('one electron and light', 1, 1), ('all known matter and light', 22.5, 1), ('all known matter, light, W, Z and gluons', 22.5, 12)):
        bb, aa = (8 * nf - 4 * nb) * PI2 / 2880, (7 * nf + 4 * nb) * PI2 / 2880
        G = 3 * max(aa, bb) / peak * (1 + 1e-9)
        xo = brentq(lambda x: x ** 4 * np.exp(-x) - 3 * bb / G, 1e-3, 4)
        xk = brentq(lambda x: x ** 4 * np.exp(-x) - 3 * aa / G, 4, 60)
        hard['with_more_waves'].append(dict(waves=name, push=bb / PI2, pull=aa / PI2, least_strength=G, opposite=xo, alike=xk, ratio=xk / xo))
    res['hard'] = hard

    # ---- Q1950, Q1951, with a depth: window of strength for every reach
    win = []
    for l in np.r_[np.geomspace(.3, 3, 24), np.geomspace(3.2, 200, 25)]:
        ok = []
        for G in np.geomspace(1e-5, 3, 500):
            o, k = rests(G, l, 1., 1, np.geomspace(1e-2, 60, 700) * l), rests(G, l, 1., -1, np.geomspace(1e-2, 60, 700) * l)
            if o['rest'] and k['rest']:
                ok.append((G, o['rest'][0], k['rest'][0]))
        win.append(dict(reach_in_depths=float(l), strengths=len(ok), least=ok[0] if ok else None, most=ok[-1] if ok else None,
                        least_ratio=min(x[2] / x[1] for x in ok) if ok else None))
    res['window'] = win
    have = [w for w in win if w['strengths']]
    lo, hi = max((w['reach_in_depths'] for w in win if not w['strengths'] and w['reach_in_depths'] < have[0]['reach_in_depths']), default=.3), have[0]['reach_in_depths']

    def any_ok(l):
        for G in np.geomspace(1e-4, 1, 1500):
            if rests(G, l, 1., 1, np.geomspace(1e-2, 60, 900) * l)['rest'] and rests(G, l, 1., -1, np.geomspace(1e-2, 60, 900) * l)['rest']:
                return True
        return False
    for _ in range(9):
        mid = np.sqrt(lo * hi)
        lo, hi = (lo, mid) if any_ok(mid) else (mid, hi)
    res['least_reach_in_depths'] = float(hi)
    res['least_ratio_anywhere'] = min(w['least_ratio'] for w in have)
    res['smallest_opposite_gap_in_depths'] = min(min(w['least'][1], w['most'][1]) for w in have)
    save('gap_wall', res)
    print({k: res[k] for k in ('ends_over_pi2', 'push_begins_to_win_at_depths', 'energy_passes_nought_at_depths', 'greatest_push', 'least_reach_in_depths', 'least_ratio_anywhere',
                               'smallest_opposite_gap_in_depths')})
    print(hard['least_strength'], hard['at_least_strength'])
    for x in hard['stronger'] + hard['one_power'] + hard['with_more_waves']:
        print({k: (float(f'{v:.4g}') if isinstance(v, float) else v) for k, v in x.items()})
    for x in win[::4]:
        print({k: ([float(f'{q:.3g}') for q in v] if isinstance(v, tuple) else float(f'{v:.4g}') if isinstance(v, float) else v) for k, v in x.items()})
    print(round(time.time() - t0, 1), 's')
