# Test 8, the knee: the simple numbers worked again with a program of my own.
# What's here: the electron's own limit for a charged ball of any size (Dirac's equation at the level where a pair forms), the energies by scaling, what clocks allow, the offset.
# Not here: the heavy loads on the net, so 53 to 71 on one voxel and 114, 156 and 178 on patches are taken from the thread's note.
import math
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
hbc = 1.054571817e-34 * 299792458.0; e = 1.602176634e-19; lC = 3.8615926796e-13; A0 = 1 / 137.035999; G = 6.674e-11; c = 299792458.0; lP = 1.616255e-35
# strength of light at a distance r: each charged particle adds (2/3 pi) N Q^2 for each e-fold below its own length (textbook, one loop, Uehling's constant), the W takes 7/2 pi off
KIND = [(0.51099895, 1), (105.658, 1), (1776.9, 1), (1300., 4 / 3), (4200., 1 / 3), (173000., 4 / 3)]
def one_over(r, soft):
    L = lambda m: max(0.0, math.log(1.973269804e-13 / (m * r)) - 0.5772157 - 5 / 6)
    return 137.035999 - sum(2 / (3 * math.pi) * q * L(m) for m, q in KIND + [(soft, 2.0)]) + 7 / (2 * math.pi) * L(80377.)
rZ = 1.973269804e-13 / 91187.6 * math.exp(-0.5772157 - 5 / 6)
SOFT = brentq(lambda m: one_over(rZ, m) - 127.95, 1, 3000)
def limit(R, run):
    """least charge of an even ball for which the electron's first level comes down to the filled ones. R in m"""
    a = lambda r: 1 / one_over(r * lC, SOFT) if run else A0
    R0 = R / lC; aR = a(R0)
    def miss(Z):
        rU = lambda r: Z * a(r) if r >= R0 else Z * aR * (r / R0) * (1.5 - 0.5 * (r / R0) ** 2)
        def f(x, y):                                          # angle between the two parts of the wave, tan y = F/G, in ln r
            r = math.exp(x); u = rU(r); s, k = math.sin(y[0]), math.cos(y[0]); return [-2 * s * k + (2 * r - u) * k * k - u * s * s]
        x0, x1, xm = math.log(R0) - 5, math.log(700 / (8 * Z * A0) + 8 * R0), max(math.log(R0), math.log(0.05)) if R0 < 0.05 else math.log(R0)
        r0 = math.exp(x0); start = math.atan((2 * r0 - rU(r0)) / 3)
        i = solve_ivp(f, (x0, xm), [start], rtol=1e-8, atol=1e-10).y[0, -1]
        o = solve_ivp(f, (x1, xm), [math.atan(-math.sqrt(2 * math.exp(x1) / (Z * a(math.exp(x1)))))], rtol=1e-8, atol=1e-10).y[0, -1]
        return i - o                                          # the angle itself, it runs on smoothly with the charge
    Z = np.linspace(0.85 / a(R0), 1.45 / A0, 40); m = np.array([miss(z) for z in Z]) / math.pi
    if m[-1] < m[0]: m = -m; sg = -1
    else: sg = 1
    want = math.floor(m[0]) + 1; i = int(np.argmax(m >= want))       # the first whole half turn that the two ways differ by
    return brentq(lambda z: sg * miss(z) / math.pi - want, Z[i - 1], Z[i], xtol=1e-4)
print(f"one over light's strength: {one_over(3.5e-29, SOFT):.1f} at the widest voxel, {one_over(8.9e-31, SOFT):.1f} at 8.9e-31 m, {one_over(1e-18, SOFT):.1f} at 1e-18 m")
for name, R, told in (("8.9e-31 m", 8.9e-31, 117.5), ("3.5e-29 m", 3.5e-29, 119.7), ("1e-24 m", 1e-24, 125.8), ("1e-18 m", 1e-18, 137.7), ("1e-15 m", 1e-15, 152.5), ("9 fm", 9.0e-15, 169.4)):
    print(f"ball of {name}: electron pair at {limit(R, True):.1f} charges (thread {told}); with 1/137 throughout {limit(R, False):.1f}")
beat = hbc / 3.5e-29; print(f"a beat {beat:.0f} J; one charge {17.6/beat:.4f} beats; squared up: {17.6*53**2:.0f} J at 53 and {17.6*71.1**2:.0f} J at 71 charges for a plain capacitor (thread 48,400 and 85,000, its store grows 9 to 14 percent)")
print(f"test 6 had 10.5 to 11.1 J with 1/137 and the walls alone; with the strength close in {10.5*137.04/one_over(3.5e-29,SOFT):.1f} to {11.1*137.04/one_over(3.5e-29,SOFT):.1f} J, times 0.359/0.283 {11.1*137.04/one_over(3.5e-29,SOFT)*0.359/0.283:.1f} J")
print(f"on a voxel of 8.9e-31 m: {48400*3.5e-29/8.9e-31:.2e} and {85000*3.5e-29/8.9e-31:.2e} J; the cage's 3.7e6 J at 86 charges was {3.7e6*8.9e-31/3.5e-29:.0f} J at the widest")
for off in (0.17, 0.4, 0.5): print(f"offset {off}: clocks at {math.sqrt(max(0,1-2*off)):.2f}")
for s in (0.0013, 0.050): print(f"limit moves by {s} a unit of offset: {s/4e-8:.2g} times 4e-8")
for s in (1.6e-6, 9.7e-4): print(f"1/137 moves by {s}: {s/4e-8:.3g} times what clocks allow")
for E in (48400, 85000): print(f"own offset at the first pair, rim of a ball with a voxel's room: {G*E/c**4/(0.6204*3.5e-29)/(lP/3.5e-29)**2:.0f} times (Planck length over width) squared")
