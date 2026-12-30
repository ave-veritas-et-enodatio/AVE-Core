#!/usr/bin/env python3
"""Side checks for the Bullet Cluster review: a gas-rich galaxy, energies, distances, delays, the tabletop coil.
Standalone. AVE-Core's own rotation function gave 60.0 km/s for D631-7 (stars + gas), run in a scratch copy."""
import sys
sys.dont_write_bytecode = True
sys.path.insert(0, __file__.rsplit("/", 1)[0])
import numpy as np
import bullet_check as B

star, gas = 0.5 * 0.196e9, 1.33 * 0.385e9            # D631-7, Lelli et al. 2016, Table 1; measured 57.7 +- 2.7 km/s
ex = lambda g: np.sqrt(g * B.A0) * np.sqrt(max(0, 1 - (g / B.A0) ** 2)) if g < B.A0 else 0
for r in (3.5, 7.0, 15.0):
    gN, gs = B.G * (star + gas) / r**2, B.G * star / r**2
    print(f"D631-7 at {r} kpc: halo from all {np.sqrt(r*(gN+ex(gN))):.1f} km/s, halo from stars only {np.sqrt(r*(gN+ex(gs))):.1f} km/s")
g_, s_, _ = B.build()
for s in ("main_gal", "sub_gal"):
    for R in (100.0, 250.0):
        print(s, R, "kpc, 1e13 Msun:", {c: round(B.aperture_kappa(c, g_, s_, [], B.POS[s], R=R)[1] / 1e13, 2) for c in ("newton", "all", "all_4", "stars")})
Msun, c = 1.98841e30, 299792458.0
mu = 15.11e14 * 1.49e14 / 16.6e14
for v in (2.6e6, 4.74e6):
    print(f"motion at {v/1e3:.0f} km/s: {0.5*mu*Msun*v*v:.2e} J")
lens = 0.87e14 * Msun * c * c
print(f"lens of 0.87e14 Msun: {lens:.2e} J, times the motion: {lens/(0.5*mu*Msun*4.74e6**2):.0f} to {lens/(0.5*mu*Msun*2.6e6**2):.0f}")
h = B.Iso(40.0, 800.0)
f = 0.87e14 / B.aperture_kappa("newton", [((0.0, 0.0), 1e14, h, "x")], [], [], (0.0, 0.0), R=250.0)[1]
r = np.linspace(0.5, 800.0, 6000); g = B.G * 1e14 * f * h.menc(r) / r**2 * B.ACC
cum = np.cumsum(g**2 / (8*np.pi*6.6743e-11) * 4*np.pi*(r*B.KPC)**2) * (r[1]-r[0]) * B.KPC
print(f"g^2/(8 pi G) inside 250 kpc {np.interp(250, r, cum):.1e} J, inside 800 kpc {cum[-1]:.1e} J")
print(f"heat in {g_[0][1]*g_[0][2].menc(1000.):.2e} Msun of gas (inside 1 Mpc) at 14.8 keV: {1.5*g_[0][1]*g_[0][2].menc(1000.)*Msun/(0.6*1.6726e-27)*14.8e3*1.60218e-19:.1e} J")
print(f"X-rays, 2.3e45/h^2 erg/s for 0.15 Gyr: {2.3e45/0.49*1e-7*0.15e9*3.156e7:.1e} J")
print("light in 0.1 and 0.2 Gyr: %.0f and %.0f Mpc" % (100/3.2616, 200/3.2616))
print(f"18 kpc at 2600 km/s: {18*B.KPC/2.6e6/3.156e13:.1f} million years; 0.1 to 0.2 Gyr at 2600 km/s: {2.6e6*0.1e9*3.156e7/B.KPC:.0f} to {2.6e6*0.2e9*3.156e7/B.KPC:.0f} kpc")
print("two halos where they overlap, over their sum, masses 10:1: %.2f" % (np.sqrt(1.1)/(1+np.sqrt(0.1))))
print("ampere-turns at permeability 400 and 3.64: %.1f and %.0f" % tuple(0.044*4*np.pi*0.05**3/(4e-7*np.pi*m)/(np.pi*0.02**2) for m in (400.0, 3.64)))
print("spread by a drag of 8.45e-7 m^2/s in 13.8 Gyr: %.0f km" % (np.sqrt(8.45e-7*13.8e9*3.156e7)/1e3))
