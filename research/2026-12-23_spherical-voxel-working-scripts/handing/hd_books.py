"""Voxels in and out, energy in, stored and out, growth, and count against beat (Q1779, Q1791 to Q1793).

Usage: python hd_books.py   (a second)
"""
import numpy as np
from mpmath import findroot, mp, mpf
from scipy.integrate import quad

from hd_common import FULL, HUBBLE, PC, PRICE, SPACING, SUN, SUNS, UNREST, WEIGHS, YEAR, c, G, hbar, length, math, save
from hd_shell import kap

out = {}
beat = hbar * c / SPACING

# ------------------------------------------------ 1. voxels (Q1791)
rows = {}
for name, suns in SUNS.items():
    m = length(suns)
    room = 4 * math.pi * FULL * m * m * c                             # m^3 a second
    good = (FULL * m * m * c / HUBBLE) ** (1 / 3)
    ball = 4 / 3 * math.pi * (2 * m) ** 3
    rows[name] = dict(m=m, room=room, voxels=room / SPACING**3, good_pc=good / PC, stock=room * 1e10 * YEAR / ball)
    print("%-20s takes in %.3e m^3 a second, %.2e voxels at 3.5e-29 m; growth makes it good inside %.3g pc; in 1e10 years %.2e balls of the edge's radius"
          % (name, room, rows[name]["voxels"], rows[name]["good_pc"], rows[name]["stock"]))
out["voxels"] = rows

# ------------------------------------------------ 2. energy (Q1792)
# sliding: A_ij A^ij = 6 C^2/r^6, its energy a cubic meter A^2/16 pi, room 4 pi r^2 dr/W. The bending of the room at each place is the same with the other sign.
C2 = 27 / 16
W = lambda r: (r - 1.5) * math.sqrt(kap(r)) / r**2
slide = quad(lambda z: 6 * C2 / 4 * z * z / W(1 / z), 0, 0.5, epsabs=1e-13)[0]
print("sliding outside the edge at full strength: %.4f of M c^2" % slide)
# the bending, straight from the shape of the now: R = 2 (1 - (r W^2)')/r^2 for dl = dr/W; against A^2
bend = []
for r in (1.6, 2.0, 3.0, 10.0, 50.0):
    h = 1e-3 * r
    f = lambda x: x * (1 - 2 / x + C2 / x**4)                         # r W^2
    d = (f(r - 2 * h) - 8 * f(r - h) + 8 * f(r + h) - f(r + 2 * h)) / (12 * h)
    bend.append([r, 2 * (1 - d) / r**2, 6 * C2 / r**6])
print("  bending of the room against sliding, place by place:", "  ".join("%g: %.6e %.6e" % tuple(b) for b in bend))
neck = 6 * C2 / (16 * math.pi * 1.5**6) * 4 * math.pi * FULL
print("  each m/c the neck behind the edge gains %.4f M c^2 of sliding and as much bending: together nought" % neck)
# the mass seen from far away does not know the strength: the pull is the slope of the pace, r^2 dN/dr
far = [[C, (lambda r, h=1.0: r * r * (math.sqrt(1 - 2 / (r + h) + C * C / (r + h) ** 4) - math.sqrt(1 - 2 / (r - h) + C * C / (r - h) ** 4)) / (2 * h))(1e4)] for C in (0.0, 0.5, FULL)]
print("  pull at 10,000 m for strengths 0, 0.5, full:", "  ".join("%.8f" % f[1] for f in far))
m = length(SUNS["our galaxy's hole"])
unrest = UNREST * beat / SPACING**3
gain = unrest * rows["our galaxy's hole"]["room"] / c**2 / (SUNS["our galaxy's hole"] * SUN)
print("if a voxel's unrest of %.0f beats weighed: %.2e J/m^3, and our galaxy's hole would gain %.1e times its mass a second" % (UNREST, unrest, gain))
# who holds what: the floor has to be right to one part in
allowed = 0.1 * SUNS["our galaxy's hole"] * SUN * c**2 / (1e10 * YEAR) / rows["our galaxy's hole"]["room"]
print("  to grow by under a tenth in 1e10 years it may bring %.2e J/m^3, so the floor has to be right to 1 part in %.0e" % (allowed, unrest / allowed))
out["energy"] = dict(slide=slide, bend=bend, neck=neck, far=far, unrest=unrest, gain=gain, allowed=allowed, digits=math.log10(unrest / allowed))
ten = length(10)
dens = 6 * C2 / 64 / ten**2 * c**4 / (16 * math.pi * G)
print("  at the edge of ten suns the sliding holds %.2e J/m^3, %.1e beats a voxel; one voxel slides past its neighbor by its own width in %.2e beats" % (dens, dens * SPACING**3 / beat, 1 / (math.sqrt(6 * C2 / 64) / ten * SPACING)))
out["energy"].update(edge_J_m3=dens, edge_beats=dens * SPACING**3 / beat)

# ------------------------------------------------ 3. growth (Q1793)
# space grows by H at each place: spheres shrink by C/r^2 - H r, with H^2 = Lambda/3 in the vacuum round the hole:
# W^2 = 1 - 2 (m + H C)/r + C^2/r^4. So the choke is that of a mass m + H C
mp.dps = 40
grow = {}
for name, suns in SUNS.items():
    h = mpf(HUBBLE) * length(suns) / c
    C = mpf(27) ** mpf("0.5") / 4
    for _ in range(50):
        C = mpf(27) ** mpf("0.5") / 4 * (1 + h * C) ** 2
    # second way: the double root itself
    F = lambda r, CC: 1 - 2 / r - h * h * r * r + (h * r - CC / r**2) ** 2
    dF = lambda r, CC: 2 / r**2 - 2 * h * h * r + 2 * (h * r - CC / r**2) * (h + 2 * CC / r**3)
    r0, C0 = findroot(lambda r, CC: [F(r, CC), dF(r, CC)], (mpf("1.4999"), mpf("1.2989")))
    grow[name] = dict(h=float(h), strength=float(C / (mpf(27) ** mpf("0.5") / 4) - 1), choke=float(r0 / mpf("1.5") - 1), second=float(C0 / C - 1))
    # creep of the mass, |dM/dT| = (price/6) C |dK/dT| (Jacobson and Pulakkat, their eq. 5.46), dK/dT = 3 dH/dT, dH/dT = -1.5 * 0.315 H^2
    # too small by 3: PRICE limits lambda - 1, a third of the price that belongs in 5.46. Left as it was run, put right in hd_check.py
    creep = PRICE / 6 * FULL * 3 * 1.5 * 0.315 * float(h) * HUBBLE
    grow[name]["creep"] = creep
    print("%-20s H m/c = %.2e: strength up by %.2e, choke out by %.2e (second way agrees to %.0e); mass creeps by %.1e of itself a second" % (name, h, grow[name]["strength"], grow[name]["choke"], abs(grow[name]["second"]), creep))
out["growth"] = grow

# ------------------------------------------------ 4. count against beat (Q1779)
n = 1 / SPACING**3
mu = WEIGHS / n                                                       # J, what one voxel weighs at most
kD = (6 * math.pi**2 * n) ** (1 / 3)
share = kD**2 * SPACING**2 / (8 * math.pi**2)                          # <phase^2> = share * (mu/beat) * (c_s/c)
most = (0.2 * math.pi) ** 2 / share / (mu / beat)
# second way: the same sum over the waves of a cubic pile of voxels
L = 40
k = 2 * np.pi * (np.arange(L) + 0.5) / L
s2 = 4 * np.sin(k / 2) ** 2
lat = np.mean(1 / np.sqrt(s2[:, None, None] + s2[None, :, None] + s2[None, None, :])) / 2
most2 = (0.2 * math.pi) ** 2 / lat / (mu / beat)
print("count against beat: a voxel weighs under %.1e J, %.1e beats; stray^2 = %.4f (%.4f on a cubic pile) times that times c_s/c; under a tenth of a turn up to c_s = %.1e c (%.1e)" % (mu, mu / beat, share, lat, most, most2))
out["partners"] = dict(mu=mu, mu_beats=mu / beat, share=share, share_pile=float(lat), most=most, most_pile=most2)
save("books.json", out)
