"""Q1704, Q1706 to Q1709 and Q1716: figures from closed formulas and published limits, and the energy ledger's figures."""

import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq

c, G, hbar = 299792458.0, 6.6743e-11, 1.054571817e-34
F = c**4 / (4 * np.pi * G)
lP = np.sqrt(hbar * G / c**3)
le = 3.8615926796e-13
GMsun, GMearth = 1.32712440018e20, 3.986004418e14
alpha = 1 / 137.035999

print("F = %.4g N, Planck length %.4g m" % (F, lP))

print("\nQ1704. waves that a mass sends out, scattered after each step l: spread D = c l/3, energy P/(4 pi D r)")
r_moon, v_orbit, v_sky = 3.844e8, 2.98e4, 3.7e5
lab = 1e-4
for v in (v_orbit, v_sky):
    need = 3 * v * r_moon / c
    print("   to keep up with the Earth at %.3g m/s as far as the Moon: l over %.2g m; the laboratory test asks l under %.0e m: clash %.1e" % (v, need, lab, need / lab))
D = v_orbit * r_moon
print("   what a mass would have to give off, as a share of its rest energy each second: D w0/F = %.2g per (J/m^3) of w0," % (D / F))
print("   w0 the energy that slows a place by its whole pace. With one voxel's unit per voxel, d = 3.5e-29 m: w0 = %.2g, share %.2g a second" % (hbar * c / 3.5e-29**4, D / F * hbar * c / 3.5e-29**4))

print("\nQ1706. how alike L and C must follow the load")
clock = 14e-9 + 2 * 11e-9
print("   clocks: 1/137 follows by at most %.1e of the sag, %.1f dB" % (clock, -20 * np.log10(clock)))
Q = lambda Z, A: -1.4e-4 + 7.7e-4 * Z * (Z - 1) / A ** (4 / 3)
ti, pt = Q(22, 47.867), Q(78, 195.084)
eta = 1.5e-15 + 2 * np.hypot(2.3e-15, 1.5e-15)
print("   shares of a nucleus's weight that go with 1/137: Ti %.2e, Pt %.2e; allowed unlike fall %.1e: at most %.1e of the sag, %.1f dB" % (ti, pt, eta, eta / (pt - ti), -20 * np.log10(eta / (pt - ti))))

print("\nQ1707. law A and law B at the Sun")
m = GMsun / c**2
b = 6.957e8
print("   sag at the Sun's edge %.3e; at the ground %.3e" % (m / b, GMearth / c**2 / 6.371e6))


def laws(name):
    """Pace N and length factor h as functions of the far distance r."""
    if name == "A":  # sqrt(N) = 1 - m/2r solves the law with q = -1
        return lambda r: (1 - m / (2 * r)) ** 2, lambda r: 1.0
    return lambda r: np.exp(-m / r), lambda r: np.exp(m / r)


def bending(name):
    N, h = laws(name)
    # index n = h/N; angle = - int d(ln n)/dr * b / sqrt(r^2 - b^2) * 2, first order in m
    dln = lambda r: (np.log(h(r * 1.0001) / N(r * 1.0001)) - np.log(h(r * 0.9999) / N(r * 0.9999))) / (0.0002 * r)
    # r = b / cos(a), dr = b sin(a)/cos(a)^2 da, b/sqrt(r^2-b^2) = cos(a)/sin(a)
    f = lambda a: -dln(b / np.cos(a)) * b / np.cos(a)
    return 2 * quad(f, 0, np.pi / 2 - 1e-9)[0] * 206264.806


def turn(name):
    """Turn of Mercury's near point, seconds of arc a century, from the path itself (u = 1/r, energy and swing kept)."""
    a, ec, year = 5.790905e10, 0.20563, 87.9691
    up, um = 1 / (a * (1 - ec)), 1 / (a * (1 + ec))
    N, h = laws(name)
    # (du/dphi)^2 = h^2 (E^2/N^2 - 1)/l^2 - u^2, zero at both ends of the path
    q = lambda u: h(1 / u) ** 2
    # expand in m to second order by a fit through the exact end points, to keep 12 figures
    from mpmath import mp, mpf, quad as mquad, exp, sqrt, pi, sin, cos

    mp.dps = 40
    M = mpf(GMsun) / mpf(c) ** 2
    up, um = 1 / (mpf(a) * (1 - mpf(ec))), 1 / (mpf(a) * (1 + mpf(ec)))
    if name == "A":
        n2 = lambda u: (1 - M * u / 2) ** 4
        h2 = lambda u: mpf(1)
    else:
        n2 = lambda u: exp(-2 * M * u)
        h2 = lambda u: exp(2 * M * u)
    # two unknowns E^2, 1/l^2 from the two ends: h2 (E2/n2 - 1) L = u^2
    # L*E2 * h2/n2 - L*h2 = u^2
    a11, a12, b1 = h2(up) / n2(up), -h2(up), up**2
    a21, a22, b2 = h2(um) / n2(um), -h2(um), um**2
    det = a11 * a22 - a12 * a21
    X, Lq = (b1 * a22 - b2 * a12) / det, (a11 * b2 - a21 * b1) / det
    mid, half = (up + um) / 2, (up - um) / 2

    def f(th):
        u = mid + half * sin(th)
        g = X * h2(u) / n2(u) - Lq * h2(u) - u**2
        return half * cos(th) / sqrt(g)

    e_ = mpf(10) ** -12
    ang = 2 * mquad(f, [-pi / 2 + e_, 0, pi / 2 - e_]) + 4 * e_ * f(mpf(0))
    return float((ang - 2 * pi) * 36525 / mpf(year) * mpf("206264.806"))


for name in ("A", "B"):
    print("   law %s: light at the Sun's edge bent by %.4f seconds of arc; Mercury's near point turns by %.2f seconds a century" % (name, bending(name), turn(name)))
print("   law A has gamma = 0; the measured 1 is known to 2.3e-5: off by %.1e uncertainties" % (1 / 2.3e-5))

print("\nQ1708. law C and 1/137")
known = 11 / 3 / (2 * np.pi)
pair = 2 * (2 / (3 * np.pi)) * 8 / 3
for name, B in (("known particles only", known), ("and three pairs of families", known + 3 * pair)):
    print("   %-28s 1/alpha gains %.4f for each factor e; 1/137 shifts by %.4f of the sag; allowed %.1e: too much by %.1e" % (name, B, B * alpha, clock, B * alpha / clock))
print("   for falling bodies: too much by %.1e to %.1e" % (known * alpha / (eta / (pt - ti)), (known + 3 * pair) * alpha / (eta / (pt - ti))))
print("   the loads above the weak scale would have to cancel to %.1e for each factor e" % (clock / alpha))

print("\nQ1709. law B, extra voxels")
g = GMearth / 6.371e6**2
H0 = 70e3 / 3.0857e22
for v in (v_orbit, v_sky):
    rate = 3 * v * g / c**2
    print("   Earth moving at %.3g m/s: %.2e a second at the ground, %.1e times the 3 H0 = %.2e by which space grows" % (v, rate, rate / (3 * H0), 3 * H0))
print("   extra voxels at the ground: %.1e of all; round the whole Earth out to the Moon's distance r: 3 u (4/3) pi r^3 with u at r: %.1e of all there" % (3 * g * 6.371e6 / c**2, 4.5 * GMearth / c**2 / r_moon))

print("\nQ1716. the spring that gravity asks for, k = (4/sqrt3) F d")
for name, d in (("3.5e-29 m", 3.5e-29), ("the Planck length", lP)):
    kk = 4 / np.sqrt(3) * F * d
    unit = hbar * c / d
    print("   d = %-18s k = %.3g J, %.3g of the voxel's unit; (electron over voxel's unit)^2 = %.2e; product 1/(sqrt3 pi k) (d/le)^2 = %.3e = G m^2/(hbar c)" % (name, kk, kk / unit, (d / le) ** 2, (d / le) ** 2 / (np.sqrt(3) * np.pi * kk / unit)))
print("   spacing at which k is one unit: %.3g m = %.2f Planck lengths" % (np.sqrt(np.sqrt(3) * np.pi) * lP, np.sqrt(np.sqrt(3) * np.pi)))
print("   added after: the waves' own share of the spring, -0.2155 (geometric mean) and -0.4311 (harmonic) of a unit, over the needed one: %.2f and %.2f at the Planck length, %.1e and %.1e at 3.5e-29 m" % (
    0.2155 / (lP**0 / (np.sqrt(3) * np.pi)), 0.4311 / (1 / (np.sqrt(3) * np.pi)), 0.2155 * np.sqrt(3) * np.pi * (lP / 3.5e-29) ** 2, 0.4311 * np.sqrt(3) * np.pi * (lP / 3.5e-29) ** 2))

print("\nEnergy ledger")
print("   1 kg brought from far to the ground: comes out %.3e J; its own rest energy falls by %.3e J, the Earth's by as much, the sag gains %.3e J" % (GMearth / 6.371e6, GMearth / 6.371e6, GMearth / 6.371e6))
print("   sag of the Earth at the ground: %.2e J/m^3 = g^2/(8 pi G)" % (g**2 / (8 * np.pi * G)))
W = 3 * GMearth**2 / (5 * G * 6.371e6)
print("   whole sag of the Earth, even ball: %.2e J, %.1e of its rest energy" % (W, W / (GMearth / G * c**2)))
