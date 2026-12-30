# Numbers for three framings of the walk of 2026-12-25 (9:13 to 9:23 Pacific):
# water's two lengths, ratios against scales, and the energy ledger.
# CODATA 2022 and PDG constants; water at 25 C and one atmosphere. Plain arithmetic, no model of the vacuum.
import math as m

h = 6.62607015e-34
hb = h / (2 * m.pi)
c = 299792458.0
qe = 1.602176634e-19
eps0 = 8.8541878188e-12
G = 6.67430e-11
NA = 6.02214076e23
al = qe * qe / (4 * m.pi * eps0 * hb * c)
me = 9.1093837139e-31
mp = 1.67262192595e-27
MeV = qe * 1e6
me_MeV = me * c * c / MeV
lP = m.sqrt(hb * G / c**3)

print("== WATER")
M, rho, gam, g, cs, eta = 18.015e-3, 997.05, 0.07197, 9.80665, 1496.7, 8.90e-4
mol = M / NA
a = (mol / rho) ** (1 / 3)
Lc = m.sqrt(gam / (rho * g))
print(f"one molecule's share of space: {a*1e9:.3f} nm across")
print(f"tension against gravity: {Lc*1e3:.2f} mm = {Lc/a:.2e} molecules")
print(f"   the same ratio squared: bond gam*a^2 = {gam*a*a:.2e} J over weight times size m*g*a = {mol*g*a:.2e} J = {gam*a*a/(mol*g*a):.2e}")
print("water's own numbers only, no gravity:")
print(f"   tension over stiffness, gam/(rho cs^2) = {gam/(rho*cs*cs)*1e9:.3f} nm = {gam/(rho*cs*cs)/a:.2f} molecules")
print(f"   stickiness over sound, eta/(rho cs)    = {eta/(rho*cs)*1e9:.3f} nm = {eta/(rho*cs)/a:.2f} molecules")
print(f"on the Moon (1.62 m/s2) the long length is {m.sqrt(gam/(rho*1.62))*1e3:.1f} mm")
print(f"superfluid helium's unit of circulation h/m4 = {h/(4.002602*1.66053906892e-27):.3e} m2/s")

print("\n== ELECTRON")
lam = hb / (me * c)
rate = me * c * c / hb
print(f"rest energy {me_MeV:.6f} MeV; coupling rate mc2/hbar {rate:.4e} rad/s; c over it {c/rate:.4e} m; mc2/h {rate/(2*m.pi):.4e} Hz")
print(f"proton's own length hbar/(mp c) = {hb/(mp*c):.4e} m, shorter by {mp/me:.1f}; proton's measured radius 0.841 fm is shorter by {lam/0.841e-15:.0f}")
for name, d in (("3.5e-29 m", 3.5e-29), ("Planck length", lP)):
    print(f"own length over voxel at {name}: {lam/d:.2e}")
pc = m.sqrt(3**2 - 1)
print(f"kinetic energy at a momentum of hbar over the own length: {(m.sqrt(2)-1)*me_MeV:.3f} MeV; pairs need {2*me_MeV:.4f} MeV of it, reached when squeezed {pc:.2f} times tighter, {lam/pc:.2e} m")

print("\n== RATIOS AGAINST SCALES")
v = 174.10e3  # MeV, 246.22/sqrt2
print(f"electron's weight over the bias: {me_MeV/v:.3e} (with 174.0: {me_MeV/174.0e3:.3e}); muon's {105.6583755/v:.2e}; top's {172.6e3/v:.2f}")

print("\n== LEDGER")
mn, mpM = 939.56542194, 938.27208943
print(f"light making a pair: {2*me_MeV:.4f} MeV at least; next to a proton {2*me_MeV*(1+me/mp):.4f}; next to a lone electron {4*me_MeV:.4f}")
print(f"a proton taking an electron in: {mn-mpM-me_MeV:.4f} MeV short")
for name, d in (("3.5e-29 m", 3.5e-29), ("Planck length", lP), ("own length", lam)):
    U = al * hb * c / (2 * d) / (me * c * c)
    print(f"field of one bare charge from {name} outward: {U:.3e} electron weights; with the pairs around it, 3a/2pi ln = {3*al/(2*m.pi)*m.log(lam/d):.3f}")
# where would a bare field alone add up to the whole weight
print(f"the bare field alone makes the whole weight if it starts at {al*lam/2:.3e} m, half the classical radius")

print("\n== GRAVITY'S OWN ENERGY")
ME, RE = 5.9722e24, 6.371e6
print(f"Earth's binding over its rest energy: uniform ball {0.6*G*ME/(RE*c*c):.2e} (measured profile gives about 4.6e-10)")
print("first merger seen: 36 + 29 to 62 suns: out %.1f of %.0f = %.1f percent" % (3.0, 65, 100 * 3.0 / 65))
# scalar-like counting: two lumps fall together; lumps give up 2U, sag stores U, U leaves
print("steady push, linear store: work F*x, stored F*x/2, so half leaves (capacitor from a fixed supply, weight on a spring)")

print("\n== NEW VOXELS")
Mpc = 3.0856775814913673e22
for H in (67.4, 73.0):
    H0 = H * 1e3 / Mpc
    u = 0.685 * 3 * H0**2 / (8 * m.pi * G) * c * c
    print(f"H0 {H}: supply {u:.2e} J/m3; one cubic metre grows {3*H0*365.25*86400:.2e} of itself a year, so {3*H0*365.25*86400*u:.2e} J a year of work")
print(f"over an electron's whole weight: the supply holds one electron weight in {me*c*c/5.3e-10:.2e} m3 = a cube of {(me*c*c/5.3e-10)**(1/3)*1e6:.0f} micrometres")
