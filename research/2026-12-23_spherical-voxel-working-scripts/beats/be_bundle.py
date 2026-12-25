"""Q2044. If electron and quarks have light's own rate at every wave number, who can still see a net with
equal grips? Light and electron shed or split into nothing (a sum of sines). A bundle of them does: one
hard wave carries push more slowly than many soft ones, so a proton or a nucleus can shed light.
"""
import numpy as np
from scipy.special import beta

HC, ME, MN, PLANCK = 1.973269804e-7, 0.51099895e6, 0.93827209e9, 1.616255e-35
rng = np.random.default_rng(2044)
rate = lambda k: 2 * np.arcsinh(np.sqrt((np.sin(k / 2) ** 2).sum(-1)))   # light on the net with eight equal ties
a, b = rng.uniform(-np.pi / 2, np.pi / 2, (2, 1000000, 3))
print(f"rate of a sum of two waves over the sum of their rates: at most {(rate(a + b) / (rate(a) + rate(b))).max():.6f} in a million draws; so nothing single sheds or splits")

up = 2 * beta(3.7, 4.3) / beta(0.7, 4.3) + beta(3.7, 5.5) / beta(0.7, 5.5)   # quarks' shares of a proton's push, to the third power (simple form)
y = np.linspace(1e-4, 0.9999, 100001)
for ray in (3.2e20, 1e20):
    print(f"a cosmic ray of {ray:.1e} eV (rough):")
    for A, name in ((1, "a proton"), (4, "helium"), (56, "iron")):
        out = []
        for c in (1 / 12, 1 / 18):                                       # along an edge, along the body's diagonal
            gain = c * (y**3 - up / A**2 * (1 - (1 - y) ** 3))
            need = (A * MN) ** 2 / (2 * ray**2) * y / (1 - y)
            ok = gain > 0
            out.append(HC / ray * np.sqrt((need[ok] / gain[ok]).min()))
        print(f"   {name:8s}: tied voxels at most {out[0]:.1e} m along an edge, {out[1]:.1e} m along the body's diagonal ({out[1] / PLANCK:.2g} Planck lengths)")

print("ADDED AFTER, found once the line was fixed: the slow light that these electrons give off in a magnetic field")
for E, what in ((2.3e15, "2.3 PeV, by the mark of section 9PC"),):
    for c, way in ((0.25, "edge"), (1 / 6, "body")):
        d = HC / E * (ME / E) / np.sqrt(2 * c)
        print(f"   an electron of {what}: its top speed falls short of slow light's by as much as its own weight makes it at {d:.1e} m ({way})")
