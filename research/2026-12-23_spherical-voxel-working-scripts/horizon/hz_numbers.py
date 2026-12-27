"""Test 16: the closed sums (Q2772, Q2773, Q2775, Q2778, Q2779, Q2782 to Q2785). No survey is fitted here.
The universe is flat, with today's pace 67.4 km/s for each megaparsec and matter 0.315, so that dark energy's level is the branch's
5.25e-10 J/m^3; the fits (hz_fit.py) prefer 68 to 69 and 0.30 to 0.31, which moves the numbers below by a few per cent.
What was read from papers is named READ, with its place. Writes out/numbers.json."""
import json
import math
import os

from scipy.integrate import quad
from scipy.optimize import brentq

HERE = os.path.dirname(os.path.abspath(__file__))
C, G, HBAR, KB = 299792458.0, 6.67430e-11, 1.054571817e-34, 1.380649e-23
SIGMA = math.pi ** 2 * KB ** 4 / (60 * HBAR ** 3 * C ** 2)
SUN, MPC, YR = 1.98841e30, 3.0856775814913673e22, 3.15576e7
LY = C * YR
H0, OM = 67.4e3 / MPC, 0.315
OG = 2.47282e-5 / 0.674 ** 2                                         # the oldest light, 2.7255 K
ONU = OG * 0.2271                                                    # one weightless neutrino
OR = OG + 3.044 * ONU
OL = 1 - OM - OR
RHOC = 3 * H0 ** 2 * C ** 2 / (8 * math.pi * G)                      # J/m^3
U = OL * RHOC
out = {}


def say(key, value, text):
    out[key] = value
    print(f"  {text}")


def e(z):
    return math.sqrt(OM * (1 + z) ** 3 + OR * (1 + z) ** 4 + OL)


def way(a, b):
    """comoving way of light over c/H0 between two redshifts; -1 is the end of time"""
    return quad(lambda z: 1 / e(z), a, b, epsabs=0, epsrel=1e-11, limit=400)[0]


def years(a, b):
    """from redshift b to redshift a"""
    return quad(lambda z: 1 / ((1 + z) * e(z)), a, b, epsabs=0, epsrel=1e-11, limit=400)[0] / H0 / YR


R = C / H0                                                           # where space recedes at light's speed
BALL = 4 / 3 * math.pi * R ** 3
P0 = C ** 5 / G

print("THE BILL (Q2772)")
say("level", U, f"level {U:.3e} J/m^3, everything together {RHOC:.3e}; bill 3Hu = {3 * H0 * U:.3e} W for each cubic meter; in a room as large as the Earth {3 * H0 * U * 1.0832e21:.2e} W")
out["bill per m3"] = 3 * H0 * U
say("bill", 3 * H0 * U * BALL, f"out to c/H = {R / LY / 1e9:.2f} billion light-years: {3 * H0 * U * BALL:.3e} W = {3 * H0 * U * BALL / P0:.3f} c^5/G (1.5 times {OL:.3f}); for each square meter of that edge {H0 * U * R:.4f} W")
out["edge"], out["per m2"], out["over c5/G"] = R / LY / 1e9, H0 * U * R, 3 * H0 * U * BALL / P0
say("pull's work", U * 4 * math.pi * R ** 2 * C, f"the pull's work inward over that edge {U * 4 * math.pi * R ** 2 * C:.3e} W, what the voxels carry out {U * 4 * math.pi * R ** 2 * C:.3e} W: left over, nought")
say("event", way(-1, 0) * R / LY / 1e9, f"event horizon {way(-1, 0) * R / LY / 1e9:.2f} billion light-years, farthest light in view {way(0, 1e7) * R / LY / 1e9:.1f}")
leave = {}
for z in (0, 0.5, 1, 2):
    x = way(-1, z) / (1 + z) * e(z)                                  # event horizon over c/H at that time
    leave[z] = OM * (1 + z) ** 3 / OL / x
say("leaves", leave, "matter that leaves over the event horizon, over the bill inside it: " + ", ".join(f"{v:.3f} at redshift {z}" for z, v in leave.items()))
ev = way(-1, 0)
say("matter out W", leave[0] * 3 * H0 * U * BALL * ev ** 3, f"today that is {leave[0] * 3 * H0 * U * BALL * ev ** 3:.2e} W, against a bill of {3 * H0 * U * BALL * ev ** 3:.2e} W inside the event horizon")

print("\nFROM A HORIZON TO HERE (Q2773)")
za = brentq(lambda z: way(z, 0) - 1, -0.99, -0.1)
say("arrive", [years(za, 0) / 1e9, 1 / (1 + za)], f"what sets out today from c/H gets here in {years(za, 0) / 1e9:.1f} billion years, space having grown {1 / (1 + za):.2f} times, with 1/{1 / (1 + za):.1f} of its energy; from beyond {ev * R / LY / 1e9:.2f} never")
zc = brentq(lambda z: way(0, z) / (1 + z) * e(z) - 1, 0.5, 5)
say("crossed", [zc, years(0, zc) / 1e9], f"ADDED AFTER: what gets here today and came over the place where space recedes at light's speed was there at redshift {zc:.2f}, {years(0, zc) / 1e9:.1f} billion years ago")
flux = SIGMA * 2.7255 ** 4
say("oldest light", [flux, H0 * U * R / flux], f"the oldest light from one side {flux:.3e} W/m^2, {H0 * U * R / flux:.0f} times too little")
for name, dn in (("0.107 (READ: 95 per cent, arXiv 2603.13226)", 0.107), ("0.3 (test note)", 0.3)):
    say(f"early {dn}", 4 / 3 * dn * ONU / OL, f"under way since the early sky, with {name} kinds of neutrino to spare: at most {4 / 3 * dn * ONU / OL:.2e} of the bill")
say("room", (1 - 1.5 ** -3) * OL / OM, f"the room since redshift 0.5 is {1 - 1.5 ** -3:.4f} of today's; without the pull it would have used up {(1 - 1.5 ** -3) * OL / OM:.2f} times all the matter there is today")
going = {}
for more in (0, 1e9, 1e10, years(za, 0)):
    a1 = 1.0 if more == 0 else 1 / (1 + brentq(lambda z: years(z, 0) - more, -0.999, -1e-6))
    going[f"{more:.3g}"] = 0.75 * (a1 ** 4 - 1)
say("going on", going, "ADDED AFTER: a flow like light that is to go on has tomorrow's pay under way today, over (share x level): " +
    ", ".join(f"{v:.3g} for {float(k) / 1e9:.1f} billion years more" for k, v in going.items()))

fits = json.load(open(os.path.join(HERE, "out", "fits.json")))       # hz_fit.py has to have run
got = []
for r in fits.values():
    m = r["matter"]
    f = lambda z: 1 / math.sqrt(m * (1 + z) ** 3 + OR * (1 + z) ** 4 + 1 - m - OR)                       # noqa: E731
    a = 1 / (1 + brentq(lambda z: quad(f, z, 0)[0] - 1, -0.99, -0.1))
    got.append([m, a, quad(lambda z: f(z) / (1 + z), 1 / a - 1, 0)[0] / (100 * r["h"] * 1e3 / MPC) / YR / 1e9])
say("arrive, fits", got, "with the numbers that the fits prefer: " + ", ".join(f"matter {m:.3f}: {t:.1f} billion years, 1/{a:.1f}" for m, a, t in got))

print("\nMATTER THAT PAYS (Q2775): distances see (rho_m + phi u) a^-3 + (1 - phi) u")
worst = 0.0
for phi in (0.05, 0.3, 0.9):
    for z in (0.3, 1.0, 5.0, 1000.0):
        # step the books by themselves: matter loses 3 phi u for each e, the level holds
        n = 4000
        dn, m = math.log(1 + z) / n, OM
        for i in range(n):                                           # backward in time from today
            def f(m):
                return 3 * m + 3 * phi * OL
            k1 = f(m)
            k2 = f(m + dn / 2 * k1)
            k3 = f(m + dn / 2 * k2)
            k4 = f(m + dn * k3)
            m += dn / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
        same = (OM + phi * OL) * (1 + z) ** 3 + (1 - phi) * OL
        worst = max(worst, abs((m + OL) / same - 1))
say("identity", worst, f"matter that pays phi of the bill at all times, stepped by itself: the total is that of a steady level (1 - phi) u to {worst:.0e}, for phi = 0.05, 0.3, 0.9 out to redshift 1000")
print("  counts of matter today (READ), and the most of the bill that matter could have paid at all times, at two sigma of the count:")
counts = {"lensing and clustering, DES six years (2601.14559)": (0.333, 0.028), "lensing, KiDS-Legacy with DES three years (2503.19442)": (0.277, 0.028),
          "clusters of galaxies, eROSITA (2402.08458)": (0.29, 0.02)}
out["counts"] = {}
for nm, (m, s) in counts.items():
    r = []
    for eff in (0.302, 0.315):                                       # what the distances and the early sky call matter: hz_fit's and Planck's
        miss = eff - (m - 2 * s)
        x = miss / (1 - eff)                                         # phi/(1 - phi)
        r.append(x / (1 + x))
    out["counts"][nm] = r
    print(f"    {nm}: {m} - 2 x {s}: {100 * r[0]:.1f} to {100 * r[1]:.1f} per cent")
print("  ADDED AFTER: if it pays on the spot it has to be where the new room is, and that is in the voids")
voids = {}
for d in (-0.8, -0.9):
    m = OM * (1 + d)
    voids[d] = [m / OL / (1 + m / OL * 0), None]
    # rho = m a^-3 as gravity would have it; what is left of matter there today is m - phi u' (1 - V0/V) with u' = OL/(1-phi)
    linear = {-0.8: -0.65, -0.9: -0.80}[d]                           # roughly how empty such a void was at redshift 0.5 (spherical top hat, by hand)
    v = OM * (1 + linear) * 1.5 ** 3 / m                             # how much its room has grown since
    a = [m / OL / (1 + m / OL), None]
    k = m / (OL * (1 - 1 / v))
    voids[d] = [a[0], k / (1 + k)]
    print(f"    in a void with {100 * (1 + d):.0f} per cent of the mean density all matter is used up if it pays {100 * voids[d][0]:.1f} per cent at all times, or {100 * voids[d][1]:.1f} since redshift 0.5 (its room grew {v:.1f} times since)")
out["voids"] = {str(k): v for k, v in voids.items()}

print("\nBLACK HOLES (Q2778, Q2779)")
NBH, NBIG = 5e7, 5e5                                                 # suns for each cubic megaparsec; READ: Sicilia and others 2022, arXiv 2110.15607 (stars' holes; the big ones over a hundred times less)
ohole = NBH * SUN * C ** 2 / MPC ** 3 / RHOC
TAU = ohole / (3 * H0 * OL)
say("holes share", ohole, f"holes left by stars, {NBH:.0e} suns for each cubic megaparsec: {ohole:.2e} of everything; empty after {TAU / YR / 1e6:.2f} million years")
out["holes last"] = TAU / YR / 1e6
say("holes since .5", ohole / (OL * (1 - 1.5 ** -3)), f"ADDED AFTER: all their energy is {ohole / (OL * (1 - 1.5 ** -3)):.1e} of the bill since redshift 0.5")
atoms = 0.02237 / 0.674 ** 2
say("tenth in atoms", 0.1 * OL * (1 - 1.5 ** -3) / atoms, f"ADDED AFTER: a tenth of that bill is {0.1 * OL * (1 - 1.5 ** -3) / atoms:.2f} times all the atoms there are")
ten = 10 * SUN * C ** 2 / TAU
rs = 2 * G * 10 * SUN / C ** 2
glow = HBAR * C ** 6 / (15360 * math.pi * G ** 2 * (10 * SUN) ** 2)
say("ten suns", [ten, ten / 3.828e26, glow], f"a hole of ten suns would give off {ten:.2e} W, {ten / 3.828e26:.1e} Suns; what it glows by itself {glow:.1e} W; the same as a flow over its edge {ten / (4 * math.pi * rs ** 2):.1e} W/m^2")
orbits = {"A0620-00": (0.32301415, 6.61, 0.060, -0.60, 0.08), "XTE J1118+480": (0.16993404, 7.46, 0.024, -1.90, 0.57), "Nova Muscae 1991": (0.4326, 11.0, 0.079, -20.7, 12.7)}
out["orbits"] = {}
print("  orbits (READ: arXiv 1311.5412, 1609.02961); a steady loss from the hole alone, alike to all sides, widens the orbit by 2 x loss / whole mass:")
for nm, (days, m, q, seen, err) in orbits.items():
    w = 2 * days * 86400 / (1 + q) / (TAU / YR) * 1e3                # ms a year
    out["orbits"][nm] = [w, (w - seen) / err]
    print(f"    {nm}: {w:.1f} ms a year wider; seen {seen} +- {err}: off by {(w - seen) / err:.0f} times the error")
mpc3 = MPC ** 3


def loop(suns, per):
    """voxels that a river of light's speed carries in over the edges of holes, over those that form"""
    r = 2 * G * suns * SUN / C ** 2
    return per / mpc3 * 4 * math.pi * r * r * C / (3 * H0)


say("loop", [loop(10, NBH / 10), loop(1e8, NBIG / 1e8), loop(1e9, NBIG / 1e9)], f"voxels that run into holes over those that form: {loop(10, NBH / 10):.1e} if stars' holes weigh ten suns, "
    f"{loop(1e8, NBIG / 1e8):.1e} to {loop(1e9, NBIG / 1e9):.1e} if the big ones hold {NBIG:.0e} suns for each cubic megaparsec and weigh 1e8 to 1e9")
fast = [math.sqrt(3 * H0 / (4 * math.pi * n / mpc3 * C)) / LY for n in (0.01, NBH / 10)]
say("faster than light", fast, f"voxels that come out of holes and fill all new room outrun light within {fast[0]:.3g} light-years of the hole in each big galaxy (one in 100 cubic megaparsecs), {fast[1]:.1f} light-years of each hole of ten suns")

print("\nLIGHT'S NOISE (Q2782 to Q2784)")
top = 2 * P0
say("top", top, f"most that a flow can bring into any ball: 2 c^5/G = {top:.3e} W")
out["noise"] = {}
for s in (3.5e-29, 3.65e-31, 1.616255e-35):
    J = 10200 * 3.5e-29 / s                                          # the noise of light in one voxel (section 9LB), as one over the size
    dens = J / s ** 3
    r = (top / (4 * math.pi * dens * H0)) ** (1 / 3)
    out["noise"][f"{s:.3g}"] = [J, dens, 3 * H0 * dens * BALL, r, dens / RHOC, dens * (1 - 1.5 ** -3)]
    print(f"  voxels of {s:.3g} m: {J:.3g} J each, {dens:.3g} J/m^3, bill out to c/H {3 * H0 * dens * BALL:.3g} W = {3 * H0 * dens * BALL / P0:.3g} c^5/G; largest ball a flow can feed {r:.3g} m; over gravity's purse {dens / RHOC:.3g}; room of one cubic meter since redshift 0.5 {dens * (1 - 1.5 ** -3):.3g} J")
dens = out["noise"]["3.5e-29"][1]
say("match", [0.1 * U / (10 * dens), 0.1 * U / (0.4 * dens)], f"a supply that does not answer to the pull has to match the growth of room to 1 part in {10 * dens / (0.1 * U):.1e} to {0.4 * dens / (0.1 * U):.1e} for a tenth of the level (spring 10 to 0.4 times the noise)")
say("purse", RHOC, f"gravity's purse -{RHOC:.3e} J/m^3 against +{RHOC:.3e} of all that gravity reads")
say("push", dens * 3 * H0 * BALL / P0 / 2, f"ADDED AFTER: to feed light's noise out to c/H without closing it off a push would have to run at {dens * 3 * H0 * BALL / P0 / 2:.1e} times light's speed")
T = HBAR * H0 / (2 * math.pi * KB)
say("glow", [T, SIGMA * T ** 4 / (H0 * U * R)], f"a horizon at c/H glows by itself at {T:.2e} K, {SIGMA * T ** 4 / (H0 * U * R):.1e} of what would be needed")
say("box", HBAR * C / R ** 4, f"light's noise shifted by a box of that size {HBAR * C / R ** 4:.1e} J/m^3, {HBAR * C / R ** 4 / U:.1e} of the level")

print("\nENERGY FOR ONE CUBIC METER OF TODAY'S ROOM SINCE REDSHIFT 0.5 (Q2785)")
new = 1 - 1.5 ** -3
say("in", new * U, f"in, from the pull, with no flow {new * U:.3e} J; stored {U:.3e} J, of which {U * (1 - new):.3e} was there; out nothing")
most = [r["flows"]["light, from outside | 0.5"]["at most"] for r in fits.values()]
row = {}
for f in (min(most), max(most)):
    set_out = 0.75 * f * (1.5 ** 4 - 1) / 1.5 ** 3 * U               # for the same matter-free cubic meter of today's room
    row[f"{f:.4f}"] = [(1 - f) * new * U, f * new * U, set_out, set_out - f * new * U]
say("with a flow", row, "with the largest flow like light since then: " + "; ".join(f"share {100 * float(k):.1f} per cent: pull {v[0]:.3e}, flow {v[1]:.3e} (it set out with {v[2]:.3e}, the stretch of space took {v[3]:.2e})" for k, v in row.items()))
one = (3.5e-29) ** 3
say("one voxel", [one * U, 10200.0, one * U * H0], f"one new voxel of 3.5e-29 m: dark energy's part {one * U:.2e} J, from the pull; light's noise 10,200 J; the walls of one voxel do {3 * H0 * one * U:.1e} W")
json.dump(out, open(os.path.join(HERE, "out", "numbers.json"), "w"), indent=1)
