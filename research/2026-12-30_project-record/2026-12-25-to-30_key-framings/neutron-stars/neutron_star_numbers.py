"""The simple numbers of test 12 (neutron stars), worked again from nothing but textbook formulas.
Needs numpy and scipy. Runs in a few seconds."""
import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq

a, c, G, eV = 1 / 137.035999, 2.99792458e8, 6.6743e-11, 1.602176634e-19
mu0, year = 4e-7 * np.pi, 3.156e7


def told(what, here, there=""):
    print(f"   {what}: {here}" + (f"   (thread: {there})" if there else ""))


print("1. A deep offset, 0.17 (gravity's strength times mass over radius and c squared), seen from far away")
f = .17
x = brentq(lambda x: 2 * x / (1 + x) ** 2 - f, 0, .5)                       # M/(2 rho) in even coordinates
clock, light, near = (1 - x) / (1 + x), (1 - x) / (1 + x) ** 3, (1 + x) ** 2
told("clocks, light's pace, how much closer voxels lie, how many more a cubic meter", f"{clock:.3f}, {light:.3f}, {near:.3f}, {near ** 3:.2f}", "0.81, 0.67, 1.22, 1.8")
told("a kilogram let down gives off, as a share, and J", f"{1 - clock:.3f}, {(1 - clock) * c * c:.3g}", "0.188, 1.69e16")
told("light on the spot: pace times how much closer over clocks", f"{light * near / clock:.6f}", "1")

print("2. Things that fall")
C = lambda Z, A: .711 * Z * (Z - 1) / A ** (1 / 3) / (A * 931.494)            # electric share of a nucleus's weight, liquid drop
ti, pt, rh = C(22, 47.867), C(78, 195.084), C(45, 102.906)
D = .9 * pt + .1 * rh - ti
eta = 1.5e-15 + 2 * np.hypot(2.3, 1.5) * 1e-15
k = eta / D
told("electric share of titanium, of platinum with a tenth of rhodium, what they differ by", f"{ti:.3g}, {.9 * pt + .1 * rh:.3g}, {D:.3g}")
told("slope of 1/137 for each unit of offset, at most", f"{k:.2g}", "3.5e-12")
told("clocks leave 3.6e-8, so the metals are stricter by", f"{3.6e-8 / k:,.0f}", "10,200")
gal = 1.7e-6
for n, th in ((1, "6e-13"), (2, "3e-8"), (3, "2e-3")):
    told(f"carried to 0.17 as power {n}", f"{k / (n * gal ** (n - 1)) * f ** n:.2g}", th)
print("   an electric share of 1e-4 in close-packed neutrons and 2.3e-6 in how the star falls: slope", f"{2.3e-6 / 1e-4:.3g}", "  (thread: 0.023)")
for n, th in ((1, "4e-3"), (2, "2e-3"), (3, "1.3e-3"), (4, "1e-3")):
    told(f"the falling neutron star, carried to the ground as power {n}", f"{.023 * f / n:.2g}", th)
for was, th in ((39, "450,000"), (24000, "270 million")):
    told(f"a wall law with its own pace: {was:,} times by clocks (4e-8) becomes, by the metals", f"{was * 4e-8 / k:,.0f}", th)
told("lifting and lowering platinum and titanium round and round, J a kilogram, with the clocks' slope and with the metals'",
     f"{3.6e-8 * f * D * c * c:.2g}, {k * f * D * c * c:.3g}", "1.1e6, 107")

print("3. Light in a strong magnet, one loop, from the whole strength of the field (b = magnet over 4.41e9 T)")
told("pair level m^2c^2/(e hbar), T", f"{(9.1093837e-31 * c) ** 2 / (eV * 1.054571817e-34):.3g}", "4.41e9")


def slow(b):
    """1/1 of light's pace lost, for light that swings along the magnet and across it"""
    g = lambda y: y / np.tanh(y) if y > 1e-4 else 1 + y * y / 3 - y ** 4 / 45
    IE = quad(lambda s: np.exp(-s) / s * (g(b * s) - 1), 0, 60, limit=400, epsabs=1e-13)[0]
    L = lambda b: -quad(lambda s: np.exp(-s) / s ** 3 * ((g(b * s) - 1 - (b * s) ** 2 / 3) if b * s > .03 else -(b * s) ** 4 / 45 + 2 * (b * s) ** 6 / 945), 0, 60, limit=400, epsabs=1e-14, epsrel=1e-11)[0] / (8 * np.pi ** 2)
    h = .02 * b
    L1 = (L(b - 2 * h) - 8 * L(b - h) + 8 * L(b + h) - L(b + 2 * h)) / (12 * h)
    L2 = (-L(b - 2 * h) + 16 * L(b - h) - 30 * L(b) + 16 * L(b + h) - L(b + 2 * h)) / (12 * h * h)
    e2 = 4 * np.pi * a
    eps, turn, stiff = a / (3 * np.pi) * IE, -e2 * L1 / b, -e2 * L2
    return (eps - turn) / 2, (turn - stiff) / 2


w = slow(.05)
told("weak end over its textbook law 7 and 4 a b^2/(90 pi)", f"{w[0] / (7 * a * .0025 / (90 * np.pi)):.3f}, {w[1] / (4 * a * .0025 / (90 * np.pi)):.3f}", "1")
for b, th in ((1, "1.4, 0.5"), (5, "14, 2.0"), (10, "33, 2.6")):
    s = slow(b)
    told(f"b = {b}, parts in 10,000, along and across", f"{s[0] * 1e4:.2f}, {s[1] * 1e4:.2f}", th)
told("the Crab pulsar, b = 0.09, parts in a million", f"{slow(.09)[0] * 1e6:.2f}", "datasheet: 1")

print("4. Helium flashes")
for T in (1.5e8, 2.4e8):
    kT = 8.617e-5 * T / 1e3
    told(f"1 per cent more in 1/137 lifts the resonance by 40 keV; at {T / 1e8:.1f}e8 K helium burns slower by", f"{np.exp(40 / kT):.0f} times", "7 to 22")
told("shine of falling matter between flashes over the flash, 1.6 MeV a nucleon", f"{(1 / clock - 1) * 938.9 / 1.6:.0f}", "136")

print("5. The magnetar's books")
R = 1.2e4
for b, name in ((5, "5 at its pole"), (10, "10 at its pole, so 5 at its equator")):
    B = b * 4.414e9
    out, ins = np.pi * B ** 2 * R ** 3 / (3 * mu0), B ** 2 / (2 * mu0) * 4 * np.pi * R ** 3 / 3
    told(f"magnet of {name}: outside, inside, J; years at 2.2e27 W", f"{out:.2g}, {ins:.2g}; {(out + ins) / 2.2e27 / year:,.0f}", "2.8e39, 5.6e39; 120,000")
