"""Arithmetic behind the note "What AVE's books say about quarks, and what of it fits a foam seam".

Run with: python3 quark_checks.py   (needs numpy, takes a few seconds)
Inputs are measured constants, the books' own formulas, and Planck's constant (put in, not derived).
"""
import itertools
import math

import numpy as np

HBAR = 1.054571817e-34        # J s
C = 299792458.0               # m/s
E_CHARGE = 1.602176634e-19    # C
M_E = 9.1093837139e-31        # kg
M_P = 1.67262192595e-27       # kg
ALPHA = 7.2973525643e-3
HBAR_C = HBAR * C             # J m
HBAR_C_GEV_FM = 0.1973269804
FM = 1e-15
GEV_PER_FM = 1e9 * E_CHARGE / FM        # one GeV per femtometer, in newtons
VOXEL = 3.5e-29                         # m, the ceiling in use on the four-port net
L_ELECTRON = HBAR / (M_E * C)           # the electron's own length, 386 fm


def tube_width():
    """Pull of a tube of width d that carries one whole unit: about hbar c / d^2."""
    pull = 0.445**2 / HBAR_C_GEV_FM * GEV_PER_FM     # lattice string tension, sqrt(sigma) = 445 MeV
    width = math.sqrt(HBAR_C / pull)
    print("TUBE WIDTH")
    print(f"  pull between quarks          {pull:.4g} N, {pull / 9.80665 / 1000:.1f} tonnes")
    print(f"  width that gives it          {width / FM:.2f} fm, {width / VOXEL:.2g} voxels")
    for name, d in (("the electron's own length", L_ELECTRON), ("one voxel", VOXEL)):
        f = HBAR_C / d**2
        print(f"  as wide as {name:26s} {f:.3g} N, {f / pull:.2g} of the pull")
    product = 3 * (M_P / M_E) / ALPHA
    print(f"  the books' factor 3 (mp/me)/alpha = {product:,.0f}, giving {product * HBAR_C / L_ELECTRON**2:,.0f} N")
    print(f"  stored at the snapping length, 1.211 fm: {pull / GEV_PER_FM * 1.211:.2f} GeV")


def bundling():
    """Energy per length of a tube with a fixed flux F, against its cross-section A.

    w(A) = A u(D), with D = F/A and u the energy density at that flux density. Units: eps0 = limit = F = 1.
    A law keeps lines bundled only if w stops falling as the tube widens.
    """
    def density(field, d, n=4000):
        x = np.linspace(0.0, d, n + 1)
        y = field(x)
        return float(np.sum((y[1:] + y[:-1]) * np.diff(x)) / 2)

    laws = {
        "ordinary vacuum": lambda d: d,
        "books, eps = eps0 S": lambda d: np.sqrt((1 - np.sqrt(np.clip(1 - 4 * d * d, 0, None))) / 2),
        "books, C = C0 / S": lambda d: d / np.sqrt(1 + d * d),
        "shut below a threshold of 0.3": lambda d: 0.3 + d,
    }
    areas = np.geomspace(2.05, 2e6, 400)
    print("BUNDLING (pull at a narrow tube, then at a very wide one)")
    for name, field in laws.items():
        w = np.array([a * density(field, 1 / a) for a in areas])
        print(f"  {name:30s} {w[0]:.3f}  {w[-1]:.2e}   always gains by widening: {bool((np.diff(w) < 0).all())}")
    price = 0.05
    w = areas * (price + 0.5 / areas**2)
    print(f"  opening costs {price} per volume      best width at A = {areas[np.argmin(w)]:.2f}, pull {w.min():.3f}")


def arrows():
    """Equal arrows that cancel: how they can stand."""
    rng = np.random.default_rng(1)
    print("EQUAL ARROWS THAT CANCEL")
    for n in (3, 4):
        gaps = []
        for _ in range(1000):
            angle = rng.uniform(0, 2 * np.pi, n)
            for _ in range(200):
                total = np.array([np.cos(angle).sum(), np.sin(angle).sum()])
                if np.abs(total).max() < 1e-13:
                    break
                slope = np.vstack([-np.sin(angle), np.cos(angle)])
                angle = angle - np.linalg.lstsq(slope, total, rcond=None)[0]
            if abs(np.exp(1j * angle).sum()) < 1e-10:
                s = np.sort(np.mod(angle, 2 * np.pi))
                gaps.append(np.degrees(np.diff(np.append(s, s[0] + 2 * np.pi))))
        gaps = np.array(gaps)
        print(f"  {n} arrows, {len(gaps)} starts: gaps from {gaps.min():.1f} to {gaps.max():.1f} degrees")
    t = np.linspace(0, 2 * np.pi, 400, endpoint=False)
    waves = np.array([np.cos(t + 2 * np.pi * k / 3) for k in range(3)])
    print(f"  three phases of one wave make {np.linalg.matrix_rank(waves, tol=1e-8)} independent waves")


def quark_weights():
    """The books' six formulas against the Particle Data Group's 2026 listing, in MeV."""
    strong, cos_w = ALPHA ** (3 / 7), math.sqrt(7) / 3
    me, mmu, mtau, v = 0.51099895, 105.6583755, 1776.93, 246219.65
    books = {"up": me / (2 * strong), "down": me / (strong * cos_w), "strange": mmu * cos_w,
             "charm": mmu / math.sqrt(ALPHA), "bottom": mtau * cos_w * 8 / 3, "top": v / math.sqrt(2)}
    measured = {"up": (2.16, 0.07), "down": (4.70, 0.07), "strange": (92.9, 0.7),
                "charm": (1272.9, 4.5), "bottom": (4186, 6), "top": (172600, 260)}
    # How many equally simple formulas land in the error bar by chance: one of four weights,
    # times at most two of: a small ratio, cos_w, the strong strength, a power of alpha.
    ratios = [1, 1 / 2, 2, 1 / 3, 3, 2 / 3, 3 / 2, 4 / 3, 3 / 4, 3 / 8, 8 / 3, 1 / math.sqrt(2), math.sqrt(2)]
    crowd = [b * r * cos_w**i * strong**j * ALPHA**k
             for b, r, i, j, k in itertools.product((me, mmu, mtau, v), ratios, (-1, 0, 1), (-1, 0, 1), (-1, -.5, 0, .5, 1))
             if (r != 1) + (i != 0) + (j != 0) + (k != 0) <= 2]
    print(f"QUARK WEIGHTS (strong strength in the books {strong:.4f}; {len(crowd)} equally simple formulas)")
    for k, (m, err) in measured.items():
        near = sum(abs(math.log(x / m)) < 0.5 for x in crowd)
        print(f"  {k:8s} books {books[k]:10.4g}  measured {m:g} +- {err:g}  off by {(books[k] - m) / err:+.1f} error bars"
              f"   chance hits expected {near * 2 * err / m:.2f}")
    print(f"  top with the books' own 248.8 GeV: {248800 / math.sqrt(2):.0f}, off by {(248800 / math.sqrt(2) - 172600) / 260:+.1f}")


def string_slope():
    """Slope = 1 / (2 pi T), with T in GeV^2."""
    t_newton = HBAR_C / L_ELECTRON**2
    t_gev2 = t_newton / GEV_PER_FM * HBAR_C_GEV_FM
    print("STRING SLOPE")
    print(f"  {t_newton:.3f} N is {t_gev2:.3g} GeV^2, so the slope is {1 / (2 * math.pi * t_gev2):,.0f} per GeV^2")
    print(f"  the books' 0.750 comes from reading the newtons as GeV^2: {1 / (2 * math.pi * t_newton):.3f}")


if __name__ == "__main__":
    for check in (tube_width, bundling, arrows, quark_weights, string_slope):
        check()
        print()
