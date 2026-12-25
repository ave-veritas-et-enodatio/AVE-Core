"""Q1403 and Q1404: levels of several makes put to DESI's second release (13 distances) and the early sky's three numbers.

The distances are Table IV of arXiv:2503.14738 and the three numbers R, l_a, omega_b with their covariance are those listed in arXiv:2608.23633,
both read through a page reader. All distances are sums over redshift. A clamp's level goes as H^(1/n), so H solves an equation at each redshift.

gr_survey.py   writes out/survey.txt"""
import math, os

import numpy as np
from scipy.optimize import least_squares

from gr_const import C, HBAR, keep, say                  # noqa: F401

HERE = os.path.dirname(os.path.abspath(__file__))
CKMS = C / 1e3
# z, D_M/r_d, error, D_H/r_d, error, correlation
PAIRS = [(0.510, 13.588, 0.167, 21.863, 0.425, -0.459), (0.706, 17.351, 0.177, 19.455, 0.330, -0.404),
         (0.934, 21.576, 0.152, 17.641, 0.193, -0.416), (1.321, 27.601, 0.318, 14.176, 0.221, -0.434),
         (1.484, 30.512, 0.760, 12.817, 0.516, -0.500), (2.330, 38.988, 0.531, 8.632, 0.101, -0.431)]
BGS = (0.295, 7.942, 0.075)
SKY = np.array([1.74963, 301.80845, 0.02237])
SKYCOV = 1e-8 * np.array([[1598.9554, 17112.007, -36.311179], [17112.007, 811208.45, -494.79813], [-36.311179, -494.79813, 2.1242182]])
SKYROOT = np.linalg.cholesky(np.linalg.inv(SKYCOV)).T
OG = 2.4728e-5                                           # light alone, times h^2
OR = OG * (1 + 0.2271 * 3.046)                           # with three light neutrinos

X, W = np.polynomial.legendre.leggauss(64)


def total(a_inv, om, orad, make, par):
    """(H/H0)^2 at 1+z = a_inv, for a flat universe"""
    y = np.asarray(a_inv, float)
    base = om * y ** 3 + orad * y ** 4
    ol = 1 - om - orad
    if make == "steady":
        return base + ol
    if make == "clamp":                                  # level = ol * E^(1/n), par = 1/n
        E = np.sqrt(base + ol)
        for _ in range(60):
            f = E ** 2 - base - ol * E ** par
            E = E - f / (2 * E - par * ol * E ** (par - 1))
        return E ** 2
    if make == "power":                                  # level = ol * a^-par
        return base + ol * y ** par
    if make == "two":
        w0, wa = par
        return base + ol * y ** (3 * (1 + w0 + wa)) * np.exp(-3 * wa * (1 - 1 / y))
    raise ValueError(make)


def integral(f, lo, hi, parts):
    edge = np.linspace(lo, hi, parts + 1)
    mid, half = (edge[1:] + edge[:-1]) / 2, (edge[1:] - edge[:-1]) / 2
    x = mid[:, None] + half[:, None] * X[None]
    return float((W[None] * f(x) * half[:, None]).sum())


def misses(p, make, sky=True, parts=None):
    om, h, wb = p[0], p[1], p[2]
    par = make[1] if len(make) > 1 else None
    if par is None and len(p) > 3:
        par = p[3] if len(p) == 4 else tuple(p[3:5])
    kind = make[0]
    orad = OR / h ** 2
    E2 = lambda y: total(y, om, orad, kind, par)
    dm = lambda z: CKMS / (100 * h) * integral(lambda t: np.exp(t) / np.sqrt(E2(np.exp(t))), 0, math.log(1 + z), 4 if z < 5 else 12)
    dh = lambda z: CKMS / (100 * h) / math.sqrt(float(E2(1 + z)))

    def sound(z):                                        # way of a sound wave up to redshift z, Mpc
        rb = 3 * wb / (4 * OG)
        f = lambda t: np.exp(t) / np.sqrt(E2(np.exp(t))) / np.sqrt(3 * (1 + rb * np.exp(-t)))
        return CKMS / (100 * h) * integral(f, math.log(1 + z), math.log(1e9), 24)

    wm = om * h ** 2
    g1 = 0.0783 * wb ** -0.238 / (1 + 39.5 * wb ** 0.763)
    g2 = 0.560 / (1 + 21.1 * wb ** 1.81)
    zstar = 1048 * (1 + 0.00124 * wb ** -0.738) * (1 + g1 * wm ** g2)
    # the end of the drag: the sound's way is taken from the integral at the redshift 1060, which gives 147.1 Mpc for Planck's own numbers
    rd = sound(1060.0) * RDFIX
    r = [((dm(BGS[0]) ** 2 * dh(BGS[0]) * BGS[0]) ** (1 / 3) / rd - BGS[1]) / BGS[2]]
    for z, m, dm_, k, dk, c in PAIRS:
        a, b = (dm(z) / rd - m) / dm_, (dh(z) / rd - k) / dk
        r += [a, (b - c * a) / math.sqrt(1 - c * c)]
    if sky:
        D = dm(zstar)
        v = np.array([math.sqrt(om) * 100 * h * D / CKMS, math.pi * D / sound(zstar), wb]) - SKY
        r += list(SKYROOT @ v)
    return np.array(r)


RDFIX = 1.0


def rd_check():
    h, wb, wm = 0.6736, 0.02237, 0.1430
    om, orad = wm / h ** 2, OR / h ** 2
    rb = 3 * wb / (4 * OG)
    f = lambda t: np.exp(t) / np.sqrt(total(np.exp(t), om, orad, "steady", None)) / np.sqrt(3 * (1 + rb * np.exp(-t)))
    return CKMS / (100 * h) * integral(f, math.log(1061), math.log(1e9), 24)


def fit(make, start):
    best = None
    for s in start:
        lo, hi = [0.02, 0.2, 0.01] + [-9.0] * (len(s) - 3), [0.9995, 1.5, 0.04] + [9.0] * (len(s) - 3)
        q = least_squares(misses, s, args=(make,), bounds=(lo, hi), x_scale=[0.01, 0.01, 1e-4] + [0.1] * (len(s) - 3), max_nfev=400)
        if best is None or q.cost < best.cost:
            best = q
    cov = np.linalg.inv(best.jac.T @ best.jac)
    return 2 * best.cost, best.x, np.sqrt(np.diag(cov)), cov


if __name__ == "__main__":
    out = []
    raw = rd_check()
    RDFIX = 147.09 / raw
    say(out, "way of sound to z=1060 for Planck's numbers", raw, "Mpc", f"set to Planck's 147.09 by the factor {RDFIX:.4f} in all fits")
    three = [[0.30, 0.68, 0.0224]]
    base, x0, e0, _ = fit(("steady",), three)
    say(out, "steady: chi2", base, "", f"for 16 numbers and 3 dials; matter {x0[0]:.4f} +- {e0[0]:.4f}, h {x0[1]:.4f} +- {e0[1]:.4f}")
    c, x, e, _ = fit(("power",), [[0.30, 0.68, 0.0224, 0.0]])
    say(out, "one constant w: chi2 less steady's", c - base, "", f"w = {-1 + x[3] / 3:.3f} +- {e[3] / 3:.3f}")
    c2, x2, e2, cov2 = fit(("two",), [[0.31, 0.67, 0.0224, -0.9, -0.3], [0.35, 0.64, 0.0224, -0.5, -1.5]])
    say(out, "two numbers w0, wa: chi2 less steady's", c2 - base, "", f"w0 = {x2[3]:.2f} +- {e2[3]:.2f}, wa = {x2[4]:.2f} +- {e2[4]:.2f}, matter {x2[0]:.3f}, h {x2[1]:.3f}")
    lv = lambda z: (1 + z) ** (3 * (1 + x2[3] + x2[4])) * math.exp(-3 * x2[4] * z / (1 + z))
    say(out, "   that level at z = 0.5, 1, 2 over today", lv(0.5), "", f"{lv(1.0):.3f} {lv(2.0):.3f}")
    cf, xf, ef, _ = fit(("clamp",), [[0.30, 0.68, 0.0224, 0.0], [0.30, 0.68, 0.0224, 0.2], [0.30, 0.69, 0.0224, -0.2]])
    say(out, "clamp with a free steepness: 1/n", xf[3], "", f"+- {ef[3]:.3f}; chi2 less steady's {cf - base:.2f}")
    for name, inv in (("clamp n=374", 1 / 373.8), ("clamp n=135", 1 / 135.0), ("clamp n=20", 0.05), ("clamp n=10", 0.1), ("clamp n=6", 1 / 6), ("clamp n=3", 1 / 3),
                      ("resistor n=1", 1.0)):
        q, xq, _, _ = fit(("clamp", inv), three)
        say(out, f"{name}: chi2 less steady's", q - base, "", f"matter {xq[0]:.3f}, h {xq[1]:.3f}")
    # least steepness at two sigma: chi2 four above the best with a free 1/n, and four above the steady level
    def rise(inv, ref):
        return fit(("clamp", inv), three)[0] - ref - 4
    for label, ref, lo in (("two sigma from the best fit", cf, max(xf[3], 0.0)), ("chi2 four above a steady level", base, 0.0)):
        a, b = lo, 1.0
        for _ in range(28):
            m = (a + b) / 2
            a, b = (m, b) if rise(m, ref) < 0 else (a, m)
        say(out, f"least steepness, {label}", 1 / a if a > 0 else float("inf"), "", f"1/n = {a:.4f}")
    # for a level that thins out the dial is its share today, so that the sum stays flat and positive
    for name, power in (("stretch left over, thinned as matter", 3.0), ("stretch left over, its stored part alone", 6.0)):
        best = None
        for lg in np.concatenate([np.arange(-16, -2, 1.0), np.arange(-2, -0.05, 0.1)]):
            f = lambda p: misses([1 - 10 ** lg - OR / p[0] ** 2, p[0], p[1]], ("power", power))
            for h in (0.45, 0.7):
                q = least_squares(f, [h, 0.0224], bounds=([0.2, 0.005], [1.5, 0.1]), x_scale=[0.01, 1e-4], max_nfev=200)
                best = (q.cost, lg, q.x) if best is None or q.cost < best[0] else best
        say(out, f"{name}: chi2 less steady's", 2 * best[0] - base, "", f"its share today {10 ** best[1]:.2g}, h {best[2][0]:.3f}")
    keep(out, os.path.join(HERE, "out", "survey.txt"))
