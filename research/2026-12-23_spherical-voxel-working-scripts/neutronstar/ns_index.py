"""How much a steady magnet of any strength slows light in known physics (Q2579), and what voxels could change of it (Q2580).
One loop of electrons (Heisenberg, Euler), slow light, so the photon's energy is far under an electron's rest energy. b = magnet over m^2c^2/(e hbar).
ALONG = the electric field swings in the plane of ray and magnet, ACROSS = at right angles to it. Both formulas are derived from the one Lagrangian:
  along:  ratio of stiffness e = -(a/pi)  Int dx/x exp(-x/b) [ f'/(2x) - f/3 ],   across: m = -(a/2pi) Int dx/x exp(-x/b) [ f'' - f'/x ],   f = x coth x
  1/n^2 = 1 - sin^2 t + sin^2 t / (1 + e/c)   and   1/n^2 = 1 - (m/c) sin^2 t.

ns_index.py     writes out/index.json"""
import json
import math
import os

from scipy.integrate import quad

ALPHA = 1 / 137.035999
PAIR = 4.414005e9                                                                    # tesla
HBARC, ME_EV = 1.973270e-7, 510998.95                                                # eV m, eV
E_OVER_HBAR = 1.519267e15                                                            # 1/(T m^2)


def f0(x):
    if x > 40:
        return x
    return x / math.tanh(x) if x > 0.05 else 1 + x**2 / 3 - x**4 / 45 + 2 * x**6 / 945


def f1(x):
    if x > 40:
        return 1.0
    return 1 / math.tanh(x) - x / math.sinh(x) ** 2 if x > 0.05 else 2 * x / 3 - 4 * x**3 / 45 + 12 * x**5 / 945


def f2(x):
    if x > 40:
        return 0.0
    if x < 0.05:
        return 2 / 3 - 12 * x**2 / 45 + 60 * x**4 / 945
    s = math.sinh(x) ** 2
    return -2 / s + 2 * x * math.cosh(x) / math.sinh(x) ** 3


def loop(g, b):
    ends = sorted({0.0, 60 * b} | {p for p in (0.02, 0.05, 1.0, 5.0, 40.0, b, 5 * b, 20 * b) if p < 60 * b})
    return sum(quad(lambda x: g(x) / x * math.exp(-x / b) if x > 0 else 0.0, lo, hi, epsabs=1e-10 * b * b, epsrel=1e-9, limit=200)[0] for lo, hi in zip(ends, ends[1:]))


def stiffness(b):
    """e and m of the formulas above, and c, what the magnet does to light's whole energy alike"""
    e = -(ALPHA / math.pi) * loop(lambda x: f1(x) / (2 * x) - f0(x) / 3 if x > 0.02 else -7 * x**2 / 45, b)
    m = -(ALPHA / (2 * math.pi)) * loop(lambda x: f2(x) - f1(x) / x if x > 0.02 else -8 * x**2 / 45, b)
    c = 1 + ALPHA / (2 * math.pi) * loop(lambda x: f1(x) / x - 2 / 3 if x > 0.02 else -4 * x**2 / 45, b)
    return e, m, c


def slowing(b, sin2=1.0):
    e, m, c = stiffness(b)
    along = 1 / math.sqrt(1 - sin2 + sin2 / (1 + e / c)) - 1
    across = 1 / math.sqrt(1 - m / c * sin2) - 1
    return along, across, c


def reach(b_pole_side, kev, radius, sin2=1.0, strength=1.0, power=3):
    """where the plane of swing stops following the magnet: known slowing times wave number times distance is one (Heyl and Shaviv)"""
    k = kev * 1000 / HBARC
    a = strength * ALPHA / (30 * math.pi) * b_pole_side**2 * sin2 * k * radius
    return a ** (1 / (2 * power - 1))


def main():
    out = {}
    q = ALPHA / (4 * math.pi)
    print("check, weak end: b = 0.01 over the known (14/45, 8/45)(a/4pi)b^2:", ["%.5f" % (v / (w * q * 1e-4)) for v, w in zip(slowing(0.01)[:2], (14 / 45, 8 / 45))])
    a, x, c = slowing(2.5 / PAIR * 1e6)                                              # a million times 2.5 T, scaled back by the square
    print("check, 2.5 T: difference %.3e, published 2.5e-23 (arXiv 2005.12913)" % ((a - x) / 1e12))
    out["laboratory"] = (a - x) / 1e12
    for b in (1e3, 1e4):
        a, x, _ = slowing(b)
        print("check, strong end: b = %g: along over (2/3)(a/4pi)b %.4f, across over (2/3)(a/4pi) %.4f" % (b, a / (2 / 3 * q * b), x / (2 / 3 * q)))
    print("\n     b      field      along       across   (parts in 10,000)")
    out["table"] = {}
    for b in (0.1, 0.5, 1, 2, 4.5, 5, 7, 10, 20, 50, 100):
        a, x, c = slowing(b)
        out["table"][b] = (a, x)
        print("%6.1f  %.2e T  %9.4f  %9.4f" % (b, b * PAIR, a * 1e4, x * 1e4))
    print("\nwhat voxels could change: the magnet's own length against a voxel")
    for b in (5, 100):
        length = 1 / math.sqrt(E_OVER_HBAR * b * PAIR)
        for s in (3.5e-29, 1.616e-35):
            print("  b = %3g: length %.2e m, voxel %.1e m, (voxel over length)^2 = %.1e; the magnet's angle in one gap %.1e of a turn" % (b, length, s, (s / length) ** 2, s * s / (2 * math.pi * length**2)))
            out["voxel_%g_%g" % (b, s)] = (s / length) ** 2
    print("\nhow far out the plane of swing follows the magnet, in star radii (12 km), b = 5 at the equator:")
    out["reach"] = {}
    for kev in (2, 8):
        for tilt in (7.5, 90):
            s2 = (1.5 * math.sin(math.radians(tilt))) ** 2 if tilt < 20 else 1.0
            r = reach(5, kev * 1.23, 1.2e4, s2)
            out["reach"]["%g keV %g" % (kev, tilt)] = r
            print("  %d keV, looking %4.1f degrees from the magnet's axis: %.0f radii" % (kev, tilt, r))
    weak = [(R / reach(5, 2.46, 1.2e4, (1.5 * math.sin(math.radians(7.5))) ** 2)) ** 5 for R in (1.5, 3.0)]
    light_cylinder = 299792458 * 2.07 / (2 * math.pi) / 1.2e4
    strong = (0.1 * light_cylinder / reach(5, 2.46, 1.2e4, (1.5 * math.sin(math.radians(7.5))) ** 2)) ** 5
    out["strength_window"] = [weak[1], strong]
    print("  so the plane follows out to 3 radii with only %.0e of the known slowing (%.0e for 1.5 radii), and up to %.0e times it stays inside a tenth of the light cylinder" % (weak[1], weak[0], strong))
    print("\nlaboratory: 2.5 T seen (12 +- 17)e-23 for 2.5e-23: %.1f +- %.1f times the known size" % (12 / 2.5, 17 / 2.5))
    json.dump(out, open("out/index.json", "w"), indent=1, default=float)


if __name__ == "__main__":
    os.chdir(os.path.dirname(os.path.abspath(__file__)))
    main()
