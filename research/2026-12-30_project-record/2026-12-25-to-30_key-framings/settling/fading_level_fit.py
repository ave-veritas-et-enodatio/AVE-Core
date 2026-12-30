"""How badly does a level of empty space that fades with a power of the growth rate fit the sky surveys? (settling test, question 2)
Own fit, 2026-12-28 (UTC): DESI's 13 distances of the second release and three numbers of the oldest light, flat space.
The level goes as (growth rate / today's)^p; p = 0 is a steady level, p = 1 fades with the growth rate, p = 2 with its square.
Contents, sound and rulers are those of my fit for test 16 (boundary-flow/who_pays_numbers.py).
Usage: python3 -I fading_level_fit.py <folder with the two public DESI files>"""
import math, sys
import numpy as np
from scipy.integrate import cumulative_simpson
from scipy.interpolate import CubicSpline
from scipy.optimize import least_squares, brentq
DATA = sys.argv[1]
c, G, kB, Mpc = 2.99792458e8, 6.67430e-11, 1.380649e-23, 3.0856776e22
OG = 4 * 5.670374419e-8 * 2.7255 ** 4 / c ** 3 / (3 * (1e5 / Mpc) ** 2 / (8 * math.pi * G))
TNU = 2.7255 * (4 / 11) ** (1 / 3) * (3.044 / 3) ** 0.25
ONU = 7 / 8 * (TNU / 2.7255) ** 4 * OG
y0 = 0.06 * 1.602176634e-19 / (kB * TNU)
_x = np.linspace(1e-4, 40, 4001); _w = _x ** 2 / (np.exp(_x) + 1); _n = np.trapezoid(_w * _x, _x)
_ay = np.exp(np.linspace(-9, 0.2, 200))
_h = CubicSpline(np.log(_ay), np.log([np.trapezoid(_w * np.sqrt(_x ** 2 + (y0 * a) ** 2), _x) / _n for a in _ay]))
def rest(x):
    return OG * x ** 4 + ONU * x ** 4 * (2 + np.exp(_h(np.clip(np.log(1 / x), -9, 0.2))))
REST0 = float(rest(np.array([1.0]))[0])
def sound(wb, wbc, zs):
    ls = np.linspace(math.log(1 + zs), math.log(1e8), 401); x = np.exp(ls); R = 3 * wb / (4 * OG) / x
    return float(cumulative_simpson(2997.92458 / np.sqrt(3 * (1 + R)) / np.sqrt(wbc * x ** 3 + rest(x)) * x, x=ls, initial=0)[-1])
def zstar(wb, wm):
    g1 = 0.0783 * wb ** -0.238 / (1 + 39.5 * wb ** 0.763); g2 = 0.560 / (1 + 21.1 * wb ** 1.81)
    return 1048 * (1 + 0.00124 * wb ** -0.738) * (1 + g1 * wm ** g2)
_K = 144.43 / sound(0.02237, 0.14237, zstar(0.02237, 0.14301))
rows = [ln.split() for ln in open(DATA + "/desi_gaussian_bao_ALL_GCcomb_mean.txt") if ln.strip() and not ln.startswith("#")]
BZ, BV, BK = np.array([float(r[0]) for r in rows]), np.array([float(r[1]) for r in rows]), [r[2] for r in rows]
BL = np.linalg.cholesky(np.linalg.inv(np.loadtxt(DATA + "/desi_gaussian_bao_ALL_GCcomb_cov.txt"))).T
SKY = np.array([0.0104110, 0.02223, 0.14208])
SL = np.linalg.cholesky(np.linalg.inv(1e-9 * np.array([[0.006621, 0.12444, -1.1929], [0.12444, 21.344, -94.001], [-1.1929, -94.001, 1488.4]]))).T
l = np.linspace(0, math.log(1301.0), 3001); x = np.exp(l)
def res(q, p):
    hh, wb, wbc = q
    wl = hh ** 2 - wbc - REST0
    m = wbc * x ** 3 + rest(x)
    e2 = m + wl                                            # h^2 (H/H0)^2; solve e2 = m + wl (e2/h^2)^(p/2)
    for _ in range(200):
        f = e2 - m - wl * (e2 / hh ** 2) ** (p / 2); d = 1 - wl * (p / 2) * (e2 / hh ** 2) ** (p / 2) / e2
        e2n = np.maximum(e2 - f / d, 0.2 * m)
        if np.max(np.abs(e2n / e2 - 1)) < 1e-12: break
        e2 = e2n
    H = 100 * np.sqrt(e2)
    D = CubicSpline(l, cumulative_simpson(299792.458 * x / H, x=l, initial=0)); Hs = CubicSpline(l, H)
    rd = 147.05 * (wb / 0.02236) ** -0.13 * (wbc / 0.1432) ** -0.23 * (3.044 / 3.04) ** -0.1
    out = []
    for z, k in zip(BZ, BK):
        dm, dh = float(D(math.log(1 + z))), 299792.458 / float(Hs(math.log(1 + z)))
        out.append({"DM_over_rs": dm, "DH_over_rs": dh, "DV_over_rs": (z * dm * dm * dh) ** (1 / 3)}[k] / rd)
    zs = zstar(wb, wbc + 0.00064)
    return np.concatenate([BL @ (np.array(out) - BV), SL @ (np.array([_K * sound(wb, wbc, zs) / float(D(math.log(1 + zs))), wb, wbc]) - SKY)])
def chi(p, q0):
    r = least_squares(res, q0, args=(p,), x_scale=[0.01, 1e-4, 1e-3], xtol=1e-11, ftol=1e-11)
    return 2 * r.cost, r.x
c0, q = chi(0.0, np.array([0.683, 0.02235, 0.1415]))
print("steady level: chi squared %.2f on 16 numbers, h %.4f, matter %.4f" % (c0, q[0], (q[2] + 0.00064) / q[0] ** 2))
q1, prev = q, 0.0
for p in (0.05, 0.1, 0.15, 0.2, 0.3, 0.5, 0.75, 1.0, 1.25):
    ch, q1 = chi(p, q1)
    print("  power %.2f: chi squared %+.1f, h %.4f, matter %.4f" % (p, ch - c0, q1[0], (q1[2] + 0.00064) / q1[0] ** 2))
f = lambda p: chi(p, q)[0] - c0 - 4
print("  four more at a power of %.3f (two sigma, one number, if the best power is held at nought or more)" % brentq(f, 0.01, 0.4, xtol=1e-3))
