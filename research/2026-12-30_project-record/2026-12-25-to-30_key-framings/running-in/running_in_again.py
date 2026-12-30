"""Simple numbers behind the independent check of 26 December (voxels handed along by one rule; nets in good order), worked again.
Units in the first two parts: G = c = M = 1. No voxel physics is tested here, only sums."""
import numpy as np
from math import pi, sqrt
G, c, hbar, eV = 6.67430e-11, 2.99792458e8, 1.054571817e-34, 1.602176634e-19
d = 3.5e-29; beat = hbar * c / d; lP = sqrt(hbar * G / c**3)
CMAX = 3 * sqrt(3) / 4

print("1. A hole that was always there: no matter, no momentum anywhere. Nows of the same rule (as many voxels in as out), both far clocks forward")
def pace(C):
    """strength C -> time far away. Nows are r_min .. infinity and back; f = 1 - 2/r + C^2/r^4"""
    roots = np.roots([1, -2, 0, 0, C * C]); r0 = max(x.real for x in roots if abs(x.imag) < 1e-9 and x.real < 2)
    # T = - PV int C dr / (r^2 (1-2/r) sqrt f); r = r0 + s^2 takes the root away; the pole at r = 2 is taken out by hand
    g = lambda r: C / (r * r * (1 - 2 / r)) / np.sqrt(np.maximum(1 - 2 / r + C * C / r**4, 1e-300))
    S = np.sqrt(2 - r0); h = 2e-6
    def part(a, b, n=400001):
        s = a + (np.arange(n) + .5) * (b - a) / n; return np.sum(g(r0 + s * s) * 2 * s) * (b - a) / n
    eps = 1e-4
    near = part(1e-9, S - eps) + part(S + eps, 6) ; far = 0
    u = (np.arange(200000) + .5) / 200000 / 6; s = 1 / u; far = np.sum(g(r0 + s * s) * 2 * s * s * s) / 200000 / 6
    return -(near + far), r0
for C in (0.70, 1.199, 1.298, 1.29903):
    T, r0 = pace(C); print(f"   strength {C:<8} at far time {T:6.2f} GM/c^3, throat at {r0:.4f}")
print(f"   it ends at 3 sqrt 3 / 4 = {CMAX:.6f}, the same as for a star that falls in")

print("2. Sliding outside the edge, in units of the hole's own energy")
r = 2 + np.exp(np.linspace(np.log(1e-9), np.log(1e6), 2000001)); m = (r[1:] + r[:-1]) / 2; dr = np.diff(r)
f = 1 - 2 / m + CMAX**2 / m**4
print(f"   by local rulers {np.sum(1.5 * CMAX**2 / m**4 / np.sqrt(f) * dr):.4f}, as seen from far away {1.5 * CMAX**2 / 24:.4f}")

print("3. How much a voxel may give in the sag, if only 1/137 shifts with it")
al = 1 / 137.036; per = al * (41 / 6 - 19 / 6) / (2 * pi)
plain = lambda Z, A: .711 * Z * Z / A**(1 / 3) / (931.5 * A)
dQ = plain(78, 195.1) - plain(22, 47.9); eta = 1.5e-15 + 2 * np.hypot(2.3, 1.5) * 1e-15
for name, k in (("clocks", 3.6e-8), ("falling platinum and titanium", eta / dQ)):
    s = k / per; cs = 1 / sqrt(3 * s)
    print(f"   {name}: 1/137 follows the pull by at most {k:.1e}; a voxel by {s:.1e}; swelling outruns light {cs:,.0f} times; stiffness over weight {cs * cs:.1e}")
print(f"   electric share of the weight: platinum {plain(78, 195.1):.2e}, titanium {plain(22, 47.9):.2e}; at 8.5e-6 the two would part by {8.5e-6 * per * dQ:.0e}, seen is under {eta:.0e}")

print("4. Which beat")
print(f"   one voxel's own beats against the voxel below it at the ground: one beat in c/g = {c / 9.81 / 86400:.0f} days")

print("5. A pattern that can be felt")
for x in (1.0, 0.21): print(f"   stiffness {x} beat a voxel: gravity's waves weigh {hbar * sqrt(16 * pi * G * x * beat / d**3 / c**2) / eV:.1e} eV; measured under 1.9e-23")

print("6. Sizes")
print(f"   3 Planck lengths = {3 * lP:.1e} m; 3.5e-29 m is {d / 3 / lP:.1e} times wider; 24 grips: 5.4e-30 m is {d / 5.4e-30:.1f} times finer, 1.3e-32 m {d / 1.3e-32:.0f} times")
