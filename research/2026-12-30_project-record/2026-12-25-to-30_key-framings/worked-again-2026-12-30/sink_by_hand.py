"""The sink as a circuit (SPICE thread, sheets M9 and M9b), its simple numbers worked again by another road.
Framings thread, December 30, 2026. Known physics only: nothing here predicts anything.
Run: python3 -I sink_by_hand.py
"""
import numpy as np
pi = np.pi
h, e, c, eps0 = 6.62607015e-34, 1.602176634e-19, 299792458.0, 8.8541878128e-12
hbar = h / (2 * pi)

print("1. THE SMOOTH SHEET, 5 cm by 3 cm, closed walls, a tap at 1.5 cm and a drain at 3.5 cm on the middle line")
# Fourier across the sheet. For each ripple n the flow through the half-way line is cosh(1.5 k)/cosh(2.5 k), k = n pi/3
def share(a, b, nmax=400):
    s = (b - a) / 3.0
    for n in range(1, nmax):
        k = n * pi / 3
        g = np.exp(-k) * (1 + np.exp(-3 * k)) / (1 + np.exp(-5 * k))
        s += 2 / (n * pi) * np.cos(n * pi / 2) * (np.sin(n * pi * b / 3) - np.sin(n * pi * a / 3)) * g
    return s
print("   middle third %.4f, each rim %.4f, sum %.6f" % (share(1, 2), share(0, 1), share(0, 1) + share(1, 2) + share(2, 3)))

print("2. THE SHEET'S OWN NET, 15 squares, solved as exact fractions")
from fractions import Fraction as F
nx, ny = 5, 3
idx = lambda i, j: j * nx + i
N = nx * ny
A = [[F(0)] * (N + 1) for _ in range(N)]
for j in range(ny):
    for i in range(nx):
        for a, b in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            if 0 <= i + a < nx and 0 <= j + b < ny:
                A[idx(i, j)][idx(i, j)] += 1
                A[idx(i, j)][idx(i + a, j + b)] -= 1
A[idx(1, 1)][N] += 1
A[idx(3, 1)][N] -= 1
A[0] = [F(0)] * (N + 1); A[0][0] = F(1)          # one corner is ground
for p in range(N):
    q = next(r for r in range(p, N) if A[r][p] != 0)
    A[p], A[q] = A[q], A[p]
    d = A[p][p]
    A[p] = [x / d for x in A[p]]
    for r in range(N):
        if r != p and A[r][p] != 0:
            m = A[r][p]
            A[r] = [x - m * y for x, y in zip(A[r], A[p])]
v = [A[r][N] for r in range(N)]
mid = v[idx(1, 1)] - v[idx(2, 1)]
rim = v[idx(1, 0)] - v[idx(2, 0)]
drop = v[idx(1, 1)] - v[idx(3, 1)]
print("   middle", mid, "= %.6f, each rim" % float(mid), rim, "= %.6f, the whole net counts as" % float(rim), drop, "squares in a row")

print("3. THE PUMP'S THREE BILLS (0.1 cm3 a second, or 0.0001 cm3 pushed on, gap 1 mm)")
gap, flow, shift, sq = 1e-3, 1e-7, 1e-10, float(drop)
Rw = 12 * 1e-3 / gap**3; Lc = 145 / gap; Cj = gap**3 / (12 * 100)
print("   water: %.4f microwatts for as long as it runs" % (flow**2 * sq * Rw * 1e6))
print("   a liquid without friction: %.7f microjoules, once" % (0.5 * sq * Lc * flow**2 * 1e6))
print("   jelly: %.7f microjoules, once" % (0.5 * sq * shift**2 / Cj * 1e6))

print("4. TWO WHEELS AT EACH WALL that turn against each other, for walls 1e-31 m apart")
a = 1e-31
for name, E in (("1 V a meter", 1.0), ("a Bohr radius from a proton", e / (4 * pi * eps0 * (5.29177e-11)**2))):
    f = E * a / (h / e)
    print("   %s: one turn in %.3g s = %.3g years = %.3g hours" % (name, 1 / f, 1 / f / 3.15576e7, 1 / f / 3600))
Q = 1e-6 * 1e3
print("   with ONE wheel at each wall a capacitor of 1 uF at 1 kV over 10 um would take up a spin of %.3g J s" % (Q / e * hbar * 1e-5 / a))
print("   for comparison: a steel disk, 1 m radius, 5 tons, 1,000 turns a minute: %.3g J s" % (0.5 * 5000 * 1.0**2 * 2 * pi * 1000 / 60))

print("5. A STREAM THAT THE VOXELS GRIP: the grip that light's measured lack of weight leaves (1e-18 eV)")
w = 1e-18 * e / hbar
C = eps0 * a
L = 1 / (w * w * C)
print("   beat %.3g rad/s, coil across each wall %.3g H, grip %.3g A" % (w, L, h / e / (2 * pi * L)))

print("6. CONTROL: the lines can't tell, but one thing can. What must the tap deliver in 1,000 seconds?")
print("   water and the liquid without friction: %.3g cm3, and it grows on and on; jelly: %.3g cm3, once" % (flow * 1e6 * 1000, shift * 1e6))

print("7. DOES SOMETHING HAVE TO MOVE? Nets whose parts only hold strain: capacitors, tied by resistors and ideal windings")
rng = np.random.default_rng(1230)
def slowest_ring(gyr):
    n = rng.integers(3, 12)
    T = rng.normal(size=(n, n)); C = T @ np.diag(rng.lognormal(size=n)) @ T.T          # any windings between capacitors
    S = rng.normal(size=(n, n)); G = S @ np.diag(rng.lognormal(size=n)) @ S.T * 0.01   # any windings between resistors
    if gyr:
        W = rng.normal(size=(n, n)); G = G + (W - W.T)                                 # gyrators, which burn nothing
    s = np.linalg.eigvals(-np.linalg.solve(C, G))
    return np.abs(s.imag).max() / np.abs(s).max(), s.real.max()
plain = [slowest_ring(False) for _ in range(2000)]
gyr = [slowest_ring(True) for _ in range(2000)]
print("   2,000 random nets: none rings (largest turning part %.1e of the rate, rounding)" % max(p[0] for p in plain))
print("   why: C v' = -G v with C and G alike both ways and never under nought has only real rates, so it creeps and never swings")
print("   control, with gyrators between the same capacitors: %d of 2,000 ring" % sum(p[0] > 1e-6 for p in gyr))
