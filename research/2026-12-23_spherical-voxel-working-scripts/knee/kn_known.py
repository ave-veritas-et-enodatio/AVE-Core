"""Known physics: how much charge a ball may hold until the electron's lowest level sinks into the filled ones. Lines Q2540 and Q2542.

Radial Dirac equation for the first level at energy -m, in the logarithm of the radius, for an even ball of charge. Light's strength runs with the known particles:
one over it falls by (2 / 3 pi) N Q^2 for each e-fold below a particle's own length, and rises by 7 / 2 pi for the W. The quarks' lengths are set so that 1/127.95
comes out at the Z. usage: kn_known.py"""
import json
from multiprocessing import Pool

from scipy.optimize import brentq

from kn_lib import *

ELECTRON = 3.8615926796e-13                                                                                    # m, its wave over 2 pi
MEV = 1.973269804e-13                                                                                          # m for one over an MeV
ALPHA = 1 / 137.035999
WAVES = [(.51099895, 1.), (105.658, 1.), (1776.9, 1.), (173e3, 4 / 3), (4200., 1 / 3), (1300., 4 / 3)]
LIGHT = 1 / 3 + 4 / 3 + 1 / 3                                                                                  # u, d, s together


def one_over(r, light_mass):
    """one over light's strength between two points r apart (short-way form of the vacuum's answer, switched on below each particle's length)"""
    k = np.euler_gamma + 5 / 6; f = 1 / ALPHA; soft = lambda m: np.logaddexp(0, 2 * (np.log(MEV / (m * r)) - k)) / 2
    for m, s in WAVES + [(light_mass, LIGHT)]: f = f - 2 / (3 * np.pi) * s * soft(m)
    return f + 7 / (2 * np.pi) * soft(80377.)


LIGHT_MASS = brentq(lambda m: one_over(MEV / 91187.6 * np.exp(-np.euler_gamma - 5 / 6), m) - 127.95, 1., 2000.)             # a wave number k belongs to the distance e^-1.41 / k


def limit(R, run=True, bare=None):
    """least charge of an even ball of radius R (m) for which the first level lies at -m. Many charges at once, by equal steps in the logarithm of the radius (Runge and Kutta),
    from the middle outward and from far away inward; the first charge at which the two ways fit"""
    xr = np.log(R / ELECTRON); one = (lambda x: one_over(ELECTRON * np.exp(x), LIGHT_MASS)) if run else (lambda x: 1 / ALPHA + 0 * x)
    if bare is not None: one = bare
    ar = 1 / float(one(np.array([xr]))[0])

    def fit(Z):
        """Z rising; how far the outer way misses the inner one (sine of the angle between them)"""
        a = lambda x: Z / one(np.array([x]))[0] if x >= xr else Z * ar * np.exp(x - xr) * (1.5 - .5 * np.exp(2 * (x - xr)))
        f = lambda x, u: np.array([u[0] + a(x) * u[1], -u[1] + (2 * np.exp(x) - a(x)) * u[0]])
        x0, mid = xr - 4, max(xr + .5, np.log(.05)) if xr < 0 else xr; far = np.log(900 / (8 * min(Z) * ALPHA) + 8 * np.exp(max(xr, 0)))

        def way(u, x, y, step):
            n = int(np.ceil(abs(y - x) / step)); h = (y - x) / n
            for i in range(n):
                p = x + i * h; k1 = f(p, u); k2 = f(p + h / 2, u + h / 2 * k1); k3 = f(p + h / 2, u + h / 2 * k2); k4 = f(p + h, u + h * k3); u = u + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4); u = u / np.hypot(u[0], u[1])
            return u
        r = np.exp(x0); u = way(np.array([np.ones_like(Z), (2 * r - 1.5 * Z * ar * np.exp(x0 - xr)) / 3]), x0, mid, .01)
        w = way(np.array([np.ones_like(Z), -np.sqrt(2 * np.exp(far) / a(far))]), far, mid, .005); return u[0] * w[1] - u[1] * w[0]
    low = .9 * float(one(np.array([xr]))[0]); high = 1.45 / ALPHA if xr < -3 else 3 / ALPHA * max(1., np.exp(xr) * 1.6)
    for _ in range(3):
        Z = np.linspace(low, high, 161); t = fit(Z); i = np.flatnonzero(t[1:] * t[:-1] < 0)
        if len(i) == 0: return np.nan
        low, high = Z[i[0]], Z[i[0] + 1]
    return (low + high) / 2


if __name__ == "__main__":
    out, res = [], {}
    say(out, "effective weight of u, d and s %.0f MeV" % LIGHT_MASS); say(out, "one over light's strength at 1/M_Z %.2f, at 1e-18 m %.2f, 3.5e-29 m %.2f, 8.9e-31 m %.2f, a Planck length %.2f" % tuple(one_over(r, LIGHT_MASS) for r in (MEV / 91187.6, 1e-18, 3.5e-29, 8.9e-31, 1.616e-35)))
    for A in (1.2,):
        Z = 170.
        for _ in range(4): Z = limit(A * 1e-15 * (2.5 * Z) ** (1 / 3), run=False)
        R = A * 1e-15 * (2.5 * Z) ** (1 / 3); say(out, "a bare nucleus with 2.5 parts for each charge, radius %.2f fm: %.1f charges, with running strength %.1f" % (R * 1e15, Z, limit(R))); res["nucleus"] = [R, Z, limit(R)]
    radii = (8.9e-31, 3.5e-29, 1e-27, 1e-24, 1e-21, 1e-19, 1e-18, 1e-17, 1e-16, 1e-15, 3e-15, 7e-15, 1e-14, 3e-14, 1e-13, 1e-12, 3e-12)
    with Pool(4) as pool: got = pool.starmap(limit, [(R, run) for R in radii for run in (True, False)], chunksize=1)
    rows = [[R, got[2 * i], got[2 * i + 1], float(one_over(R, LIGHT_MASS))] for i, R in enumerate(radii)]
    for r in rows: say(out, "ball of radius %8.1e m: %9.1f charges with running strength, %9.1f with 1/137 throughout; one over the strength there %.2f" % tuple(r))
    res["rows"] = rows; keep(out, "known.txt"); json.dump(res, open(os.path.join(OUT, "known.json"), "w"), indent=1)
