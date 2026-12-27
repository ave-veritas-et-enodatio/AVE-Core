"""Helium flashes on a neutron star as a gauge of 1/137 at its ground (Q2575 to Q2577).
Matter falls on, its lower layer warms, and helium catches fire where heating by the fusion of three helium nuclei outruns cooling (Cumming and Bildsten's condition,
one layer, flux from below and from hydrogen). That fusion goes through a resonance 379.4 keV up, which moves by 3.99 MeV times the relative change of 1/137
(arXiv 1303.4856, 1906.00607). So the wait between flashes tells 1/137 on the ground.

ns_flash.py     writes out/flash.json"""
import json
import math
import os

from scipy.integrate import solve_ivp
from scipy.optimize import brentq

A_RAD, C, KB, ME, MU, HBAR, E2 = 7.5657e-15, 2.99792e10, 1.380649e-16, 9.10938e-28, 1.66054e-24, 1.054572e-27, (4.80320e-10) ** 2     # cgs
MEV = 1.602177e-6                                                                                                                    # erg
RESONANCE, MOVES = 379.4, 3990.0                                                                                                     # keV, and keV for a whole relative change


def electrons(rho, T, ye):
    """pressure of electrons, plain gas and cold degenerate gas joined as the root of the squares (Paczynski)"""
    n = rho * ye / MU
    x = HBAR * (3 * math.pi**2 * n) ** (1 / 3) / (ME * C)
    if x < 1e-2:
        cold = ME**4 * C**5 / (24 * math.pi**2 * HBAR**3) * (8 / 5) * x**5
    else:
        cold = ME**4 * C**5 / (24 * math.pi**2 * HBAR**3) * (x * math.sqrt(1 + x * x) * (2 * x * x - 3) + 3 * math.asinh(x))
    return math.hypot(cold, n * KB * T), x


class Layer:
    """matter of hydrogen X, helium 1 - X - Z, the rest as oxygen"""

    def __init__(self, X, Z, change=0.0, g=2.45e14):
        self.X, self.Z, self.Y, self.g, self.change = X, Z, 1 - X - Z, g, change
        self.parts = lambda X, Y: ((X, 1, 1.0), (Y, 2, 4.0), (Z, 8, 16.0))

    def rho(self, y, T, X, Y):
        ye, ions = X + (Y + self.Z) / 2, X + Y / 4 + self.Z / 16
        P = self.g * y - A_RAD * T**4 / 3
        f = lambda r: electrons(r, T, ye)[0] + r * ions * KB * T / MU - P
        return brentq(f, 1e-8, 1e10)

    def kappa(self, rho, T, X, Y):
        """scattering, free-free and conduction; each with its own power of 1/137"""
        ye = X + (Y + self.Z) / 2
        a = 1 + self.change
        es = 0.4 * ye / ((1 + 2.7e11 * rho / T**2) * (1 + (T / 4.5e8) ** 0.86)) * a**2
        ff = 7.53 * (rho / 1e5) * ye / (T / 1e8) ** 3.5 * sum(w * z * z / A for w, z, A in self.parts(X, Y)) * 1.2 * a**3
        n = rho * ye / MU
        x = electrons(rho, T, ye)[1]
        m = ME * math.sqrt(1 + x * x)
        zz = sum(w * z * z / A for w, z, A in self.parts(X, Y)) / ye                                                                 # mean of Z^2 over mean of Z
        nu = 4 * E2**2 * m * zz / (3 * math.pi * HBAR**3) * a**2
        K = math.pi**2 * KB**2 * T * n / (3 * m * nu)
        cond = 4 * A_RAD * C * T**3 / (3 * rho * K)
        return 1 / (1 / (es + ff) + 1 / cond)

    def three_helium(self, rho, T, Y):
        T8 = T / 1e8
        zeta = math.sqrt(6 / 4)
        screen = min(0.188 * 12 * zeta * math.sqrt(rho) / (T / 1e6) ** 1.5, 5.0)
        gap = RESONANCE + MOVES * self.change
        kt = KB * T / MEV * 1000                                                                                                     # keV
        return 5.3e21 * (rho / 1e5) ** 2 * Y**3 / T8**3 * math.exp(-gap / kt + screen) * (1.9 if self.X > 0 else 1) * (1 + self.change)

    def base(self, yb, crust):
        """heat and state at the depth yb; crust: flux from below"""
        eh = 5.8e13 * (self.Z / 0.01) * (1 + 8 * self.change) if self.X > 0 else 0.0                                                  # hydrogen's slow steps: some 8 in 100 faster for 1 in 100
        used = 6.0e18                                                                                                                # erg for each gram of hydrogen
        self_x = lambda y: max(self.X - eh * (y / self.mdot) / used, 0.0) if self.X > 0 else 0.0
        burnt = lambda y: min(y, self.X * used * self.mdot / eh) if self.X > 0 else 0.0

        def slope(s, T):
            y = math.exp(s)
            X = self_x(y)
            Y = 1 - X - self.Z
            F = crust + eh * (burnt(yb) - burnt(y))
            r = self.rho(y, T[0], X, Y)
            return [y * 3 * self.kappa(r, T[0], X, Y) * F / (4 * A_RAD * C * T[0] ** 3)]

        y0 = 1e4
        F0 = crust + eh * burnt(yb)
        T0 = (3 * 0.2 * F0 * y0 / (A_RAD * C)) ** 0.25
        T = solve_ivp(slope, (math.log(y0), math.log(yb)), [T0], rtol=1e-6).y[0][-1]
        X = self_x(yb)
        Y = 1 - X - self.Z
        r = self.rho(yb, T, X, Y)
        cool = A_RAD * C * T**4 / (3 * self.kappa(r, T, X, Y) * yb**2)
        heat = self.three_helium(r, T, Y)
        gap = (RESONANCE + MOVES * self.change) / (KB * T / MEV * 1000)
        return dict(T=T, rho=r, X=X, Y=Y, over=math.log(heat * (gap - 3) / (4 * cool)))

    def fire(self, mdot, crust_mev, mean_over_now=2.0):
        self.mdot = mdot
        crust = crust_mev * MEV / MU * mdot * mean_over_now
        f = lambda s: self.base(math.exp(s), crust)["over"]
        s = brentq(f, math.log(1e6), math.log(1e11), xtol=1e-6)
        y = math.exp(s)
        return dict(depth=y, wait_h=y * 1.31 / mdot / 3600, **self.base(y, crust))


def main():
    out = {}
    print("against Cumming's own figures (arXiv astro-ph/0306245): helium alone 5.4 to 7e8 g/cm2 and 16.5 h; with 0.1 hydrogen 2e8 and 4.4 h")
    cases = {"helium": (0.0, 0.01, 1.2e4, 0.1), "helium, heavier fall": (0.0, 0.01, 2.0e4, 0.15), "hydrogen 0.1": (0.1, 0.01, 1.2e4, 0.1), "hydrogen 0.7 (GS 1826-24)": (0.7, 0.02, 8.0e3, 0.1)}
    for name, (X, Z, mdot, q) in cases.items():
        got = {d: Layer(X, Z, d).fire(mdot, q) for d in (-0.05, -0.03, -0.02, -0.01, -0.001, 0.0, 0.001, 0.01, 0.02, 0.03, 0.05)}
        base = got[0.0]
        steep = (math.log(got[0.001]["wait_h"]) - math.log(got[-0.001]["wait_h"])) / 0.002
        print("\n%s: fire at %.2e g/cm2, %.0f million degrees, %.1e g/cm3, wait %.1f h; the wait goes as the power %.0f of 1/137" % (name, base["depth"], base["T"] / 1e6, base["rho"], base["wait_h"], steep))
        print("   1/137 changed by ... the wait is longer by   " + "  ".join("%+.0f%%: %.2f" % (100 * d, v["wait_h"] / base["wait_h"]) for d, v in got.items() if abs(d) > 0.002))
        lim = {}
        for F in (1.5, 2.0, 3.0):
            off = lambda d, F=F: abs(math.log(Layer(X, Z, d).fire(mdot, q)["wait_h"] / base["wait_h"])) - math.log(F)
            wide = 0.15 if X > 0.5 else 0.06
            down, up = brentq(off, -0.06, -1e-4), brentq(off, 1e-4, wide)
            lim[F] = (down, up)
            print("   a factor of %.1f in the wait holds 1/137 between %+.3f and %+.3f" % (F, down, up))
        kt = KB * base["T"] / MEV * 1000
        out[name] = dict(base=base, power=steep, waits={d: v["wait_h"] for d, v in got.items()}, limits=lim, burning_for_one_percent=math.exp(-MOVES * 0.01 / kt))
        print("   at that heat one per cent more in 1/137 makes the burning %.2f times as fast" % out[name]["burning_for_one_percent"])
    # what falls gives off against what a flash gives off: seen from afar z c^2 over the fuel's yield
    print("\nfall over flash, seen from afar:")
    out["ratio"] = {}
    for U in (0.15, 0.17, 0.20, 0.25):
        z = 1 / math.sqrt(1 - 2 * U) - 1
        r = z * 939.0 / 1.6
        out["ratio"][U] = r
        print("  offset %.2f: 1+z = %.3f, helium at 1.6 MeV a nucleon gives %.0f" % (U, 1 + z, r))
    seen = {"1997 (arXiv 1703.07485)": 138.5, "2009 (the same)": 160.1, "1985 (Haberl)": 142.0, "mean of Cumming": 120.0}
    for n, v in seen.items():
        z = v * 1.6 / 939
        U = (1 - 1 / (1 + z) ** 2) / 2
        print("  seen %-26s %.0f, that asks for an offset of %.3f" % (n, v, U))
        out["ratio"][n] = dict(seen=v, offset=U)
    # the brightness limit: far out against at the ground
    print("\nbrightness limit, skin lifted to an offset of 0.03 over skin at the ground at 3.3 keV:")
    out["bright"] = {}
    for U in (0.15, 0.17, 0.20, 0.25):
        hot = 1 + (3.3 / 39.4) ** 0.976
        r = math.sqrt((1 - 2 * 0.03) / (1 - 2 * U)) / hot
        out["bright"][U] = r
        print("  offset %.2f: clocks alone %.2f, with hot electrons scattering less %.2f" % (U, math.sqrt((1 - 0.06) / (1 - 2 * U)), r))
    print("  seen (arXiv 0712.0412): 1.0 to 1.2 for the most, 1.6 at the top, where no disk stands in the way")
    out["scatter_at_ground"] = [1.0 / out["bright"][0.17], 1.2 / out["bright"][0.17]]
    print("  so scattering at the ground over scattering far out lies between %.2f and %.2f at an offset of 0.17" % tuple(out["scatter_at_ground"]))
    json.dump(out, open("out/flash.json", "w"), indent=1, default=float)


if __name__ == "__main__":
    os.chdir(os.path.dirname(os.path.abspath(__file__)))
    main()
