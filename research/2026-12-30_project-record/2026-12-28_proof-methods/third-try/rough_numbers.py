"""Rough sums behind the literature table for the third try. No try under the stop rule: nothing here is a result.

Use: python3 -I rough_numbers.py
One-loop running of known physics, by a plain Runge-Kutta. Inputs are measured values, named below.
"""
from math import pi, sqrt, log, exp

HC = 1.973269804e-16      # GeV m, Planck's constant over 2 pi times light's speed
LP = 1.616255e-35         # m, Planck length
V = 174.10                # GeV, the vacuum's bias
MZ = 91.1876
A1, A2, A3 = 59.01, 29.59, 1 / 0.1180   # 1/strengths at the Z: light's hypercharge part (5/3 rule), weak, color
MT, MH = 172.5, 125.20    # GeV, top and Higgs
DM2 = 2.51e-3             # eV^2, the larger difference of the neutrinos' squared weights


def beta(y):
    g1, g2, g3, yt, lam, k = y
    f = 1 / (16 * pi ** 2)
    return [f * 41 / 10 * g1 ** 3, -f * 19 / 6 * g2 ** 3, -f * 7 * g3 ** 3,
            f * yt * (4.5 * yt ** 2 - 17 / 20 * g1 ** 2 - 9 / 4 * g2 ** 2 - 8 * g3 ** 2),
            f * (24 * lam ** 2 - 6 * yt ** 4 + 3 / 8 * (2 * g2 ** 4 + (g2 ** 2 + 0.6 * g1 ** 2) ** 2)
                 + lam * (12 * yt ** 2 - 9 * g2 ** 2 - 9 / 5 * g1 ** 2)),
            f * k * (6 * yt ** 2 + 4 * lam - 3 * g2 ** 2)]


def run(mu, n=4000):
    """Strengths at the energy mu in GeV, starting at the Z. The last entry is the neutrinos' weight over its value at the Z."""
    y = [sqrt(4 * pi / A1), sqrt(4 * pi / A2), sqrt(4 * pi / A3), 0.937 * MT / 172.5 * 1.04, MH ** 2 / (4 * V ** 2), 1.0]
    h = log(mu / MZ) / n
    for _ in range(n):
        a = beta(y)
        b = beta([u + h / 2 * w for u, w in zip(y, a)])
        c = beta([u + h / 2 * w for u, w in zip(y, b)])
        d = beta([u + h * w for u, w in zip(y, c)])
        y = [u + h / 6 * (p + 2 * q + 2 * r + s) for u, p, q, r, s in zip(y, a, b, c, d)]
    return y


def solve(f, lo, hi):
    for _ in range(60):
        mid = sqrt(lo * hi)
        lo, hi = (mid, hi) if (f(mid) > 0) == (f(lo) > 0) else (lo, mid)
    return sqrt(lo * hi)


m3 = sqrt(DM2)
print(f"1. A VOXEL'S SIZE FROM THE HEAVIEST NEUTRINO, {m3:.4f} eV or more")
M = V ** 2 / (m3 * 1e-9)
print(f"   strength 1, no running: {M:.2e} GeV, {HC / M:.2e} m")
mu = solve(lambda q: V ** 2 / (m3 * 1e-9 * run(q)[5]) - q, 1e12, 1e17)
print(f"   strength 1, one-loop running (x{run(mu)[5]:.2f}): {mu:.2e} GeV, {HC / mu:.2e} m")
for s in (0.3, 0.5, 2, 3):
    print(f"   strength {s}: {HC / (s * mu):.2e} m")
yt = run(mu)[3]
print(f"   if the strength is the top's own there, squared ({yt:.2f}^2 = {yt * yt:.2f}): {HC / (yt * yt * mu):.2e} m")
print(f"   the same formula for a voxel of a Planck length: {V ** 2 / (HC / LP) * 1e9:.1e} eV")

print("2. WHERE LIGHT AND COLOR FIT, IF A LINE'S FIVE PLACES ARE ALIKE")
inv = lambda q: [4 * pi / g ** 2 for g in run(q)[:3]]
q = solve(lambda q: 5 / 3 * inv(q)[0] + inv(q)[1] - 8 / 3 * inv(q)[2], 1e12, 1e17)
a = inv(q)
print(f"   {q:.2e} GeV, {HC / q:.2e} m. 1/strengths there: {a[0]:.1f} {a[1]:.1f} {a[2]:.1f}, the weak force is off by {100 * (a[1] / a[2] - 1):.0f} per cent")
al = 1 / a[2]
tau = (q ** 4 / (al ** 2 * 0.938 ** 5)) * 6.582e-25 / 3.156e7
print(f"   proton's life if its three lines can go with an electron's: about 1e{log(tau) / log(10):.0f} years by size alone, 2.4e34 at least is seen")

print("3. WHAT THE CRAB WOULD SAY (voxels that stand still: top energy goes as 1 over the root of the size, 2.3 PeV at 3.65e-31 m)")
for s in (HC / M, HC / mu):
    print(f"   {s:.2e} m: top energy {2.3 * sqrt(3.65e-31 / s):.1f} PeV, {2.3 * sqrt(2.2e-31 / s):.1f} to {2.3 * sqrt(7.3e-31 / s):.1f} over all nets")

print("4. DARK ENERGY BY COUNTING, in units of the measured level")
root_v = (2.998e8 * 4.35e17) ** 2      # root of the past's four-volume, by size alone, m^2
for s in (6 * LP, 7.3 * LP, 12.2 * LP, 1e-31):
    print(f"   voxels of {s / LP:7.1f} Planck lengths: rms {HC * 1.602e-10 / (s ** 2 * root_v) / 5.25e-10:.1e}")

print("5. WEIGHTS")
me, mmu, mtau = 0.51099895, 105.6583755, 1776.93
s = sqrt(me) + sqrt(mmu)
t = solve(lambda x: (me + mmu + x) / (s + sqrt(x)) ** 2 - 2 / 3, 1000, 3000)
print(f"   Koide's rule gives a tau of {t:.2f} MeV, measured {mtau} +- 0.09")
print(f"   next family only: root of down over strange = {sqrt(1 / 19.9):.4f}, measured 0.2251 +- 0.0008")

print("6. WHERE THE BIAS LOSES ITS STIFFNESS (one loop only, so off by powers of ten; print says 1e10 to 1e11 GeV)")
for mu_ in (1e10, 1e12, HC / 1e-31, HC / LP):
    print(f"   {mu_:.1e} GeV: {run(mu_)[4]:+.3f}, at the Z {MH ** 2 / (4 * V ** 2):+.3f}")
