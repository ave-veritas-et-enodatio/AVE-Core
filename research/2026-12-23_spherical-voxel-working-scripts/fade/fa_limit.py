"""Q1114. My own code for the published limit on a bias: how fast can the noise's push on it (dimension D of the squared bias) fade, if the bias itself has dimension d?

One reads a four-part bias (a vector of SO(4), two complex numbers) at four places. Pairing the readings one way or the other must give the same answer, and each pairing is a sum of shares p >= 0 of things that come in blocks g(D, l). In equations, with F-, F+ = v^d g(u,v) -+ u^d g(v,u):
  sum over S of p (0, F-, F+)  +  sum over T of p (F-, (1-2/N) F-, -(1+2/N) F+)  +  sum over A of p (-F-, F-, -F+) = 0,
S (one, even l) with the plain vacuum in it at D = 0, T (symmetric, even l), A (turns, odd l).
If a set of weights on the derivatives at the middle, z = zb = 1/2, makes every share count upward from a lowest D of S on, no such vacuum exists. The search for the weights is a linear program.
Blocks in four dimensions of space and time: g = z zb/(z - zb) [k(D+l, z) k(D-l-2, zb) - (z <-> zb)], k(b, z) = z^(b/2) 2F1(b/2, b/2; b; z). Everything is multiplied by (z - zb), the same for all, so that only products of one-number functions are left.
One top speed for all is put in (the blocks), a steady push is put in (no level on the way), and that no share is negative. Nothing else.
Usage: fa_limit.py check | one | four"""
import json, math, os, sys, time
from concurrent.futures import ProcessPoolExecutor
import numpy as np
from scipy.special import hyp2f1, gammaln

HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(HERE, "out")
M = 24                                                                                       # Taylor terms kept
published = lambda d: 2 + 3.119 * (d - 1) + .398 * (1 - np.exp(-12 * (d - 1)))                # arXiv:1109.5176, Eq. 3.3, SO(4) or SU(2)
first_paper = lambda d: 2 + .7 * (d - 1) ** .5 + 2.1 * (d - 1) + .43 * (d - 1) ** 1.5          # arXiv:0807.0004, one plain wave, sixth order


def taylor_k(b):
    """Taylor terms of k(b, z) round z = 1/2, one row for each b. Start values from the hypergeometric function, the rest from the equation it solves: z^2 (1-z) k'' - z^2 k' = (b/2)(b/2 - 1) k."""
    b = np.atleast_1d(np.asarray(b, float)); h = b / 2; x = .5; c = np.zeros((len(b), M))
    near = np.abs(b) < 1e-9; two = np.abs(b + 2) < 1e-9; hh = np.where(near | two, 1., h)
    F = hyp2f1(hh, hh, 2 * hh, x); dF = hh * hh / (2 * hh) * hyp2f1(hh + 1, hh + 1, 2 * hh + 1, x)
    c[:, 0] = x ** hh * F; c[:, 1] = x ** hh * (hh / x * F + dF)
    c[near, 0] = 1.; c[near, 1] = 0.
    c[two, 0] = 1 / x - .5; c[two, 1] = -1 / x ** 2                                            # k(-2, z) = 1/z - 1/2
    e = h * (h - 1)
    # z = 1/2 + y; z^2 (1-z) = 1/8 + y/4 - y^2/2 - y^3; z^2 = 1/4 + y + y^2
    P = (1 / 8, 1 / 4, -1 / 2, -1.); Q = (1 / 4, 1., 1.)
    for n in range(M - 2):
        s = e * c[:, n]
        for j in (1, 2, 3):
            i = n + 2 - j
            if i >= 2: s = s - P[j] * i * (i - 1) * c[:, i]
        for j in (0, 1, 2):
            i = n + 1 - j
            if i >= 1: s = s + Q[j] * i * c[:, i]
        c[:, n + 2] = s / (P[0] * (n + 2) * (n + 1))
    return c


def dressed(b, d):
    """Taylor terms of z (1-z)^d k(b, z)."""
    t = np.zeros(M); t[0] = .5 ** d
    for n in range(1, M): t[n] = -t[n - 1] * (d - n + 1) / n / .5                              # (1/2 - y)^d
    w = np.zeros(M); w[0] = .5 * t[0]; w[1:] = .5 * t[1:] + t[:-1]
    k = taylor_k(b); r = np.zeros_like(k)
    for n in range(M): r[:, n] = k[:, :n + 1] @ w[n::-1]
    return r


def places(order):
    """Which derivatives of (z - zb) F are free: F- has the even, F+ the odd ones, m > n, m + n up to order + 1."""
    pairs = [(m, n) for m in range(order + 2) for n in range(m) if m + n <= order + 1]
    return [p for p in pairs if sum(p) % 2 == 0], [p for p in pairs if sum(p) % 2 == 1]


def G(D, l, d, order):
    D = np.atleast_1d(np.asarray(D, float)); a, b = dressed(D + l, d), dressed(D - l - 2, d); odd, even = places(order)
    f = lambda ps: np.stack([a[:, m] * b[:, n] - a[:, n] * b[:, m] for m, n in ps], 1)
    return f(odd), f(even)                                                                       # F-, F+


def rows(kind, D, l, d, order, N):
    m, p = G(D, l, d, order); z = np.zeros_like(m)
    if kind == "S": return np.hstack([z, m, p])
    if kind == "T": return np.hstack([m, (1 - 2 / N) * m, -(1 + 2 / N) * p])
    return np.hstack([-m, m, -p])


def ladder(low, high=70.):
    """Values of D from the lowest allowed one up, fine at the bottom."""
    s = np.concatenate([[0, 1e-4, 1e-3, 4e-3], np.arange(.01, .3, .01), np.arange(.3, 1.5, .03), np.arange(1.5, 6, .08), np.arange(6, 16, .25), np.arange(16, 40, 1.), np.arange(40, high, 3), [100, 150, 220]])
    return low + s


def best(A, u, steps=80):
    """Largest u.w with A w >= 0 and every w between -1 and 1, by a path through the inside (predictor and corrector). Returns the value found and what is left of the gap."""
    n = A.shape[1]; I = np.eye(n); Gm = np.vstack([-A, I, -I]); h = np.concatenate([np.zeros(len(A)), np.ones(2 * n)]); c = -u
    x = np.zeros(n); s = np.maximum(h, 1.); z = np.ones(len(h)) / len(h)
    for it in range(steps):
        rd = c + Gm.T @ z; rp = Gm @ x + s - h; mu = s @ z / len(h)
        if mu * len(h) < 1e-11 and np.abs(rp).max() < 1e-10 and np.abs(rd).max() < 1e-9: break
        W = z / s; K = Gm.T @ (W[:, None] * Gm); K[np.diag_indices(n)] *= 1 + 1e-14
        try: L = np.linalg.cholesky(K)
        except np.linalg.LinAlgError: break
        def step(rc):
            y = np.linalg.solve(L, -rd - Gm.T @ ((-rc + z * rp) / s)); dx = np.linalg.solve(L.T, y); ds = -rp - Gm @ dx; return dx, ds, (-rc - z * ds) / s
        far = lambda v, dv: min(1., .995 * float(np.min(np.where(dv < 0, -v / np.where(dv < 0, dv, -1.), np.inf))))
        dx, ds, dz = step(s * z); ap, ad = far(s, ds), far(z, dz); sig = (((s + ap * ds) @ (z + ad * dz)) / len(h) / mu) ** 3
        dx, ds, dz = step(s * z + ds * dz - sig * mu); ap, ad = far(s, ds), far(z, dz)
        x = x + ap * dx; s = s + ap * ds; z = z + ad * dz
    return float(u @ x), float(s @ z), float(np.abs(rp).max())


def solve(A, unit, mark=1e-6):
    """Is there a set of weights w with w.unit > 0 and w.row >= 0 for all rows, each w between -1 and 1 in units that fit the rows? Yes if the largest w.unit is above the mark."""
    B = A / np.abs(A).max(1, keepdims=True); c = np.sqrt((B ** 2).mean(0)); A = B / c; A = A / np.abs(A).max(1, keepdims=True); u = unit / c; u = u / np.abs(u).max()
    return best(A, u)[0] > mark


def limit(d, order=9, N=4, tol=.006, lo=None, hi=None):
    """Lowest D of S from which on the weights exist, so that it cannot lie higher. Shares with l up to 2 (order + 1) are asked for."""
    top = max(24, 2 * order + 2)
    if N == 1:
        rest = np.vstack([G(ladder(l + 2), l, d, order)[0] for l in range(2, top, 2)]); unit = G([0.], 0, d, order)[0][0]; free = lambda D: G(ladder(D), 0, d, order)[0]
    else:
        rest = np.vstack([rows("S", ladder(l + 2), l, d, order, N) for l in range(2, top, 2)] + [rows("T", ladder(1 + 1e-7 if l == 0 else l + 2), l, d, order, N) for l in range(0, top, 2)] + [rows("A", ladder(l + 2), l, d, order, N) for l in range(1, top, 2)])
        unit = rows("S", [0.], 0, d, order, N)[0]; free = lambda D: rows("S", ladder(D), 0, d, order, N)
    lo, hi = lo or 2 * d - .01, hi or 2 * d + 2.6
    if not solve(np.vstack([rest, free(hi)]), unit) or solve(np.vstack([rest, free(lo)]), unit): return float("nan")
    while hi - lo > tol:
        mid = (lo + hi) / 2; lo, hi = (lo, mid) if solve(np.vstack([rest, free(mid)]), unit) else (mid, hi)
    return (lo + hi) / 2


def shares(d, n, l):
    """How much of each block a plain vacuum has whose loads do not feel each other (published closed form), in the blocks used here up to a factor that hangs on l alone. h = 2."""
    lp = lambda a, k: gammaln(a + k) - gammaln(a); h = 2
    # (d-h+1)_n^2 (d)_{l+n}^2 / [n! l! (l+h)_n (2d+n-2h+1)_n (2d+2n+l-1)_l (2d+n+l-h)_n]
    x, y = d - h + 1, 2 * d + n - 2 * h + 1
    return 2 * math.exp(2 * lp(x, n) + 2 * lp(d, l + n) - gammaln(n + 1) - gammaln(l + 1) - lp(l + h, n) - lp(y, n) - lp(2 * d + 2 * n + l - 1, l) - lp(2 * d + n + l - h, n))


def plain_vacuum(d, order=9, N=4, nmax=40, lmax=60):
    """The three equations for loads that do not feel each other: S and T hold u^d + (u/v)^d, A holds (u/v)^d - u^d. What is left over, against the plain vacuum's own share."""
    tot = rows("S", [0.], 0, d, order, N)[0].copy(); size = np.abs(tot)
    for l in range(lmax):
        for n in range(nmax):
            p = shares(d, n, l) / 2; D = [2 * d + 2 * n + l]
            add = p * rows("A", D, l, d, order, N)[0] if l % 2 else p * (2 / N * rows("S", D, l, d, order, N)[0] + rows("T", D, l, d, order, N)[0])
            tot += add; size += np.abs(add)
    return float(np.max(np.abs(tot) / size))


def one(a):
    return a, limit(*a[:3], .004, *a[3:])


TABLE = {1.05: (2.5358, 2.2596), 1.1: (2.848, 2.4448), 1.2: (3.354, 2.7757), 1.3: (3.841, 3.085), 1.5: (4.785, 3.693)}      # one plain wave, sixth and eighteenth order: arXiv:0905.2211, Table 1; the last from the fits' own values


if __name__ == "__main__":
    what = sys.argv[1]; t = time.time()
    if what == "check":
        import mpmath as mp
        k = taylor_k([3.7, -1.3, 41., 0., -2.]); f = lambda b: (lambda z: z ** (b / 2) * mp.hyp2f1(b / 2, b / 2, b, z)); worst = 0.
        for i, b in enumerate((3.7, -1.3, 41.)):
            ex = [float(x) for x in mp.taylor(f(b), .5, M - 1)]; worst = max(worst, max(abs(k[i, j] / ex[j] - 1) for j in range(M)))
        out = {"Taylor terms against another library, largest relative error": worst, "loads that do not feel each other: what is left over in the three equations": {str(d): plain_vacuum(d, 21) for d in (1.2, 1.4999999, 1.8)}}
        jobs = [(d, o, 1) for d in TABLE for o in (7, 19)]
        with ProcessPoolExecutor(4) as ex: res = dict(ex.map(one, jobs))
        out["one plain wave, here and published"] = {str(d): {"sixth order": [res[d, 7, 1], TABLE[d][0]], "eighteenth order": [res[d, 19, 1], TABLE[d][1]]} for d in TABLE}
    if what == "fixed":                                                                         # what the line fixed: orders 7 and 9
        jobs = [(d, o, 4, None, 2 * d + 4.5) for d in (1.1, 1.2, 1.3, 1.4, 1.5) for o in (7, 9)]
        with ProcessPoolExecutor(4) as ex: res = dict(ex.map(one, jobs))
        out = {str(d): {"published": float(published(d)), "order 7": res[d, 7, 4, None, 2 * d + 4.5], "order 9": res[d, 9, 4, None, 2 * d + 4.5]} for d in (1.1, 1.2, 1.3, 1.4, 1.5)}
    if what == "high":                                                                          # added after: order 21, near the published curve
        ds = (1.1, 1.2, 1.3, 1.4, 1.5, 1.52, 1.55, 1.6); jobs = [(d, 21, 4, max(2 * d - .01, float(published(d)) - .15), float(published(d)) + .25) for d in ds]
        with ProcessPoolExecutor(4) as ex: res = [x for _, x in ex.map(one, jobs)]
        out = {str(d): {"published": float(published(d)), "order 21": x} for d, x in zip(ds, res)}
        out["crosses 4 at d"] = float(np.interp(4., res, ds)); from scipy.optimize import brentq
        out["the published curve crosses 4 at d"] = brentq(lambda d: published(d) - 4, 1.2, 1.8)
    print(json.dumps(out, indent=1), "%.0fs" % (time.time() - t)); json.dump(out, open(os.path.join(OUT, "limit_%s.json" % what), "w"), indent=1)
