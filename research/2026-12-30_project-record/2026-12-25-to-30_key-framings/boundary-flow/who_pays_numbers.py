"""Test 16 of the plan (framing 90): could energy from far off pay for new voxels? The simple numbers worked again, and a small fit.

Own code from start to end. Standard constants and the standard picture of a growing flat universe. No voxel model in here, except
light's own noise per voxel, taken over from the wall law thread (10,200 J at 3.5e-29 m, falling as one over the width).
Fit: DESI's 13 distances (second release) and three numbers of the oldest light, with or without one set of supernovae (Union3.1).
Usage: python3 -I who_pays_numbers.py <folder with the public files>
"""
import math
import sys

import numpy as np
from scipy.integrate import cumulative_simpson, quad
from scipy.interpolate import CubicSpline
from scipy.optimize import brentq, least_squares

DATA = sys.argv[1]
c, G, hb, kB = 2.99792458e8, 6.67430e-11, 1.054571817e-34, 1.380649e-23
Msun, Mpc, yr = 1.98841e30, 3.0856776e22, 3.15576e7
Gyr, ly = 1e9 * yr, 9.4607e15
h, OM, OL = 0.6736, 0.315, 0.685
H0 = h * 1e5 / Mpc
crit = 3 * H0 ** 2 * c ** 2 / (8 * math.pi * G)
u = 5.25e-10                                                   # today's level as the thread has it, J/m^3
print("A. THE BILL")
RH = c / H0
bill = 3 * H0 * u
PG = c ** 5 / G
V = 4 / 3 * math.pi * RH ** 3
print(f"  level from the measured shares {OL * crit:.3g}, used {u:.3g} J/m3; bill {bill:.3g} W per m3; an Earth-sized room {bill * 4 / 3 * math.pi * 6.371e6 ** 3:.2g} W")
print(f"  out to {RH / ly / 1e9:.1f} billion light-years {bill * V:.3g} W = {bill * V / PG:.3f} c^5/G; per square meter of that edge {bill * V / (4 * math.pi * RH ** 2):.3f} W; pull times area times c {u * 4 * math.pi * RH ** 2 * c:.3g} W")


def E(a):
    return math.sqrt(OM / a ** 3 + OL)


print("B. THE WAY FROM THERE TO HERE")
far = quad(lambda x: 1 / math.sqrt(OM * x ** 3 + OL), 0, 1)[0]          # x = 1/a, from today to for ever, over c/H0
print(f"  what sets out today from beyond {far * RH / ly / 1e9:.1f} billion light-years never gets here")


def way(a1):                                                            # comoving way of light from today to growth a1, over c/H0
    return quad(lambda x: 1 / math.sqrt(OM * x ** 3 + OL), 1 / a1, 1)[0]
aend = brentq(lambda a: way(a) - 1, 1.01, 50)
tend = quad(lambda a: 1 / (a * E(a)), 1, aend)[0] / H0
print(f"  what sets out today where space recedes at light's speed gets here in {tend / Gyr:.1f} billion years, space {aend:.2f} times wider, so with 1/{aend:.1f} of its energy")
def back(z):
    return quad(lambda x: 1 / math.sqrt(OM * x ** 3 + OL), 1, 1 + z)[0]
zc = brentq(lambda z: back(z) / (1 + z) * E(1 / (1 + z)) - 1, 0.5, 5)
tc = quad(lambda a: 1 / (a * E(a)), 1 / (1 + zc), 1)[0] / H0
print(f"  what gets here today was there at redshift {zc:.2f}, {tc / Gyr:.1f} billion years ago")
for z in (0.5, 0.72, 1, 2):
    print(f"  redshift {z}: {quad(lambda a: 1 / (a * E(a)), 1 / (1 + z), 1)[0] / H0 / Gyr:.1f} billion years ago")

print("C. HOW MUCH WOULD BE UNDER WAY, for a payer of the whole bill, over the level (by hand: 3/4 x ((growth on the way)^4 - 1))")
print(f"  a flow that is to go on: {0.75 * (aend ** 4 - 1):.0f} times, today. My first pass, with a space that stands still, had 0.75 to 3.6")
for z in (0.5, 1, zc, 2):
    w = 0.75 * ((1 + z) ** 4 - 1)
    allz = OM * (1 + z) ** 3 + OL
    print(f"  a flow that ends today and set out at redshift {z:.2f}: {w:.1f} times the level at that time, {w * OL / allz:.2f} times all other energy there; paying 1 per cent of the bill it makes space grow {0.5 * w * OL / allz:.1f} per cent faster there")

print("D. THE FIT")
# ---------------------------------------------------------------- contents
OG = 4 * 5.670374419e-8 * 2.7255 ** 4 / c ** 3 / (3 * (1e5 / Mpc) ** 2 / (8 * math.pi * G))
TNU = 2.7255 * (4 / 11) ** (1 / 3) * (3.044 / 3) ** 0.25
ONU = 7 / 8 * (TNU / 2.7255) ** 4 * OG                                  # one light neutrino
y0 = 0.06 * 1.602176634e-19 / (kB * TNU)
_x = np.linspace(1e-4, 40, 4001)
_w = _x ** 2 / (np.exp(_x) + 1)
_norm = np.trapezoid(_w * _x, _x)
_ay = np.exp(np.linspace(-9, 0.2, 200))
_fy = np.array([np.trapezoid(_w * np.sqrt(_x ** 2 + (y0 * a) ** 2), _x) / _norm for a in _ay])     # the 0.06 eV one, by its own sum
_heavy = CubicSpline(np.log(_ay), np.log(_fy))


def rest(x):
    """light and neutrinos, times h^2, at 1+z = x"""
    a = 1 / x
    return OG * x ** 4 + ONU * x ** 4 * (2 + np.exp(_heavy(np.clip(np.log(a), -9, 0.2))))


REST0 = float(rest(np.array([1.0]))[0])


def sound(wb, wbc, zstop):
    """how far sound gets before redshift zstop, Mpc; 2997.92 is light's speed over 100 km/s"""
    ls = np.linspace(math.log(1 + zstop), math.log(1e8), 401)
    x = np.exp(ls)
    R = 3 * wb / (4 * OG) / x
    return float(cumulative_simpson(2997.92458 / np.sqrt(3 * (1 + R)) / np.sqrt(wbc * x ** 3 + rest(x)) * x, x=ls, initial=0)[-1])


def zstar(wb, wm):                                                       # Hu and Sugiyama 1996
    g1 = 0.0783 * wb ** -0.238 / (1 + 39.5 * wb ** 0.763)
    g2 = 0.560 / (1 + 21.1 * wb ** 1.81)
    return 1048 * (1 + 0.00124 * wb ** -0.738) * (1 + g1 * wm ** g2)


# the two rulers are set so that Planck's own best fit comes out: r* = 144.43, rd = 147.09 Mpc
_K = 144.43 / sound(0.02237, 0.14237, zstar(0.02237, 0.14301))


def rstar(wb, wbc):
    return _K * sound(wb, wbc, zstar(wb, wbc + 0.00064))


def rdrag(wb, wbc):
    return 147.05 * (wb / 0.02236) ** -0.13 * (wbc / 0.1432) ** -0.23 * (3.044 / 3.04) ** -0.1


rows = [ln.split() for ln in open(DATA + "/desi_gaussian_bao_ALL_GCcomb_mean.txt") if ln.strip() and not ln.startswith("#")]
BZ, BV, BK = np.array([float(r[0]) for r in rows]), np.array([float(r[1]) for r in rows]), [r[2] for r in rows]
BL = np.linalg.cholesky(np.linalg.inv(np.loadtxt(DATA + "/desi_gaussian_bao_ALL_GCcomb_cov.txt"))).T
SKY = np.array([0.0104110, 0.02223, 0.14208])
SL = np.linalg.cholesky(np.linalg.inv(1e-9 * np.array([[0.006621, 0.12444, -1.1929], [0.12444, 21.344, -94.001], [-1.1929, -94.001, 1488.4]]))).T
raw = open(DATA + "/u31_main.fits", "rb").read()
arr = np.frombuffer(raw, dtype=">f8", count=23 * 23, offset=2880).astype(float).reshape(23, 23)
SZ, SM, SI = arr[0, 1:], arr[1:, 0], arr[1:, 1:]
one = np.ones(len(SZ))
SI = SI - np.outer(SI @ one, one @ SI) / (one @ SI @ one)               # the brightness scale is free
w_, v_ = np.linalg.eigh((SI + SI.T) / 2)
SR = (v_ * np.sqrt(np.clip(w_, 0, None))).T


def model(p, flow, s, sn):
    hh, wb, wbc = p[0], p[1], p[2]
    wl = hh ** 2 - wbc - REST0
    kind, zs = flow
    top = math.log(1301.0)
    cut = math.log(1 + zs) if zs else 0.7
    l1, l2 = np.linspace(0, cut, 601), np.linspace(cut, top, 2401)

    def H(l, on):
        x = np.exp(l)
        lev = np.ones_like(x)
        if kind == "ends" and on:
            lev = lev + 0.75 * s * (x ** 4 - 1)
        if kind == "goes on":
            lev = 1 + s * under(l, p)
            lev = lev / (1 + s * under(np.array([0.0]), p)[0])
        return 100 * np.sqrt(wbc * x ** 3 + rest(x) + wl * lev), x
    H1, x1 = H(l1, True)
    H2, x2 = H(l2, False)
    d1 = cumulative_simpson(299792.458 * x1 / H1, x=l1, initial=0)
    d2 = d1[-1] + cumulative_simpson(299792.458 * x2 / H2, x=l2, initial=0)
    s1, s2 = CubicSpline(l1, d1), CubicSpline(l2, d2)
    h1, h2 = CubicSpline(l1, H1), CubicSpline(l2, H2)

    def D(z):
        l = math.log(1 + z)
        return float(s1(l) if l <= cut else s2(l))

    def Hz(z):
        l = math.log(1 + z)
        return float(h1(l) if l <= cut else h2(l))
    rd = rdrag(wb, wbc)
    out = []
    for z, k in zip(BZ, BK):
        dm, dh = D(z), 299792.458 / Hz(z)
        out.append({"DM_over_rs": dm, "DH_over_rs": dh, "DV_over_rs": (z * dm * dm * dh) ** (1 / 3)}[k] / rd)
    res = [BL @ (np.array(out) - BV)]
    zs_ = zstar(wb, wbc + 0.00064)
    res.append(SL @ (np.array([rstar(wb, wbc) / D(zs_), wb, wbc]) - SKY))
    if sn:
        mu = np.array([5 * math.log10((1 + z) * D(z)) + 25 for z in SZ])
        res.append(SR @ (mu - SM))
    return np.concatenate(res)


def under(l, p):
    """a flow that keeps coming over the place where space recedes at light's speed: what is under way, over (share x level)"""
    hh, wbc = p[0], p[2]
    om, orr = (wbc + 0.00064) / hh ** 2, (OG + 2 * ONU) / hh ** 2
    ol = 1 - om - orr
    m = np.linspace(-8, 6, 5601)
    g = np.exp(m)
    run = 1 / np.sqrt(om / g + orr / g ** 2 + ol * g ** 2)
    chi = cumulative_simpson(run, x=m, initial=0)
    arr_ = np.interp(chi + run, chi, m)
    n = np.clip(-np.asarray(l), -8, 0)
    return 0.75 * (np.exp(4 * (np.interp(n, m, arr_) - n)) - 1)


def best(flow, s, sn, p0):
    r = least_squares(lambda q: model(q, flow, s, sn), p0, x_scale=[0.01, 1e-4, 1e-3], xtol=1e-11, ftol=1e-11)
    return 2 * r.cost, r.x


def limit(flow, sn, p0, chi0, first):
    """share at which chi squared stands 4 above the best with a share of nought or more"""
    grid = [0.0]
    val = [chi0]
    p = p0
    s = first
    low = chi0
    while True:
        x, p = best(flow, s, sn, p)
        low = min(low, x)
        grid.append(s), val.append(x)
        if x > low + 9:
            break
        s *= 1.35
    cs = CubicSpline(grid, val)
    fine = np.linspace(0, grid[-1], 4001)
    vals = cs(fine)
    i = int(np.argmin(vals))
    j = i + int(np.argmax(vals[i:] > vals[i] + 4))
    return fine[j], fine[i], chi0 - vals[i]


for sn, nm in ((False, "no supernovae"), (True, "with Union3.1")):
    chi0, p0 = best(("none", None), 0.0, sn, np.array([0.683, 0.02235, 0.1415]))
    print(f"  {nm}: a steady level has chi squared {chi0:.2f} on {13 + 3 + (len(SZ) - 1 if sn else 0)} numbers, h {p0[0]:.4f}, matter {(p0[2] + 0.00064) / p0[0] ** 2:.4f}")
    for z, first in ((0.5, 0.03), (1.0, 0.012), (1.6, 0.004), (2.0, 0.003)):
        lim, at, gain = limit(("ends", z), sn, p0, chi0, first)
        print(f"    like light, set in at redshift {z}, used up today: at most {100 * lim:.2f} per cent (best {100 * at:.2f}, gain {gain:.2f})")
    lim, at, gain = limit(("goes on", None), sn, p0, chi0, 2e-6)
    print(f"    over the edge at all times, and it goes on: at most {100 * lim:.5f} per cent (best {100 * at:.5f}, gain {gain:.2f})")

print("E. BLACK HOLES")
rho = 5e7 * Msun * c ** 2 / Mpc ** 3
room = 1 - 1.5 ** -3
life = rho / bill
print(f"  5e7 suns per cubic megaparsec: {rho / crit:.2e} of everything; empty after {life / yr / 1e6:.2f} million years; {100 * rho / (u * room):.3f} per cent of what the room since redshift 0.5 holds")
M = 10 * Msun
print(f"  a hole of ten suns would give off {M * c ** 2 / life:.2g} W, {M * c ** 2 / life / 3.828e26:.2g} Suns; it glows with {hb * c ** 6 / (15360 * math.pi * G ** 2 * M ** 2):.1g} W by itself")
for nm, P, mb, ms, seen, err in (("A0620-00", 0.32301414 * 86400, 6.61, 0.40, -0.60, 0.08), ("XTE J1118+480", 0.16993404 * 86400, 7.46, 0.18, -1.90, 0.57)):
    dP = 2 * (yr / life) * mb / (mb + ms) * P * 1e3
    print(f"  {nm}: the round would get longer by {dP:.1f} ms a year; seen {seen} +- {err}; apart by {(dP - seen) / err:.0f} errors")
R = math.sqrt(3 * H0 * 100 * Mpc ** 3 / (4 * math.pi * c))
print(f"  voxels out of one hole in 100 cubic megaparsecs outrun light within {R / ly:.3g} light-years")

print("F. LIGHT'S NOISE")
for w, n in ((3.5e-29, 10200.0), (3.65e-31, 10200.0 * 3.5e-29 / 3.65e-31)):
    d = n / w ** 3
    print(f"  voxels of {w:.3g} m: {n:.3g} J each, {d / u:.2g} times the level; out to the edge {3 * H0 * d * V:.2g} W; a flow of 2 c^5/G = {2 * PG:.3g} W feeds a ball of {(2 * PG / (3 * H0 * d) * 3 / (4 * math.pi)) ** (1 / 3):.2g} m")
d = 10200.0 / 3.5e-29 ** 3
print(f"  a supply that doesn't answer to the pull has to match the room to 1 part in {0.4 * d / (0.1 * u):.2g} to {10 * d / (0.1 * u):.2g}")
print(f"  gravity's own purse {crit:.3g} J/m3, {d / crit:.2g} times too small for the noise")

print("G. ENERGY, one cubic meter of today's room since redshift 0.5")
print(f"  share of the room that came in since {room:.3f}; in from the pull {u * room:.3g} J, stored {u:.3g} J, there before {u * (1 - room):.3g} J, out nothing")
print(f"  matter it would use up without the pull: {OL * room / OM:.2f} times all there is")
print(f"  one new voxel of 3.5e-29 m: {u * 3.5e-29 ** 3:.3g} J from the pull; its walls take {bill * 3.5e-29 ** 3:.2g} W")
print(f"  matter that leaves over the event horizon {OM / OL * RH / (far * RH):.3f} of the bill inside, {OM * crit * 4 * math.pi * (far * RH) ** 2 * c:.3g} W")
