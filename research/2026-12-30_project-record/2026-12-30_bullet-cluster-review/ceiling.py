#!/usr/bin/env python3
"""Two hand checks. (1) One galaxy's halo as laid on the map against the textbook formula.
(2) The rule's ceiling: read as a law for the pull at one place it adds sqrt(y)*sqrt(1-y^2)*a0, y = gN/a0.
How much does it add at most, and how much does the measured lens ask for 250 kpc out?"""
import sys
import numpy as np
sys.path.insert(0, __file__.rsplit("/", 1)[0])
import bullet_check as B
import per_galaxy as PG
G, A0, SC = B.G, B.A0, B.SIGMA_C
K, rM = PG.kernel(1e11)
n = K.shape[0] // 2; q = np.arange(-n, n + 1) * PG.D
X, Y = np.meshgrid(q, q); R = np.hypot(X, Y)
on_map = K[R < 100].mean() / SC
by_hand = np.sqrt(1e11 * A0 / G) / (2 * 100) / SC            # mean of A/(4R) inside R is A/(2R)
print(f"(1) halo of one galaxy of 1e11 suns, mean kappa in 100 kpc: map {on_map:.4f}, by hand without the hole {by_hand:.4f}, hole {rM:.1f} kpc")
print(f"    at 500 kpc: map {np.interp(500, q[n:], K[n, n:]) / SC:.5f}, by hand {np.sqrt(1e11 * A0 / G) / (4 * 500) / SC:.5f}")
y = np.linspace(1e-4, 1, 200001); f = np.sqrt(y) * np.sqrt(1 - y * y)
print(f"(2) most the rule can add: {f.max():.3f} a0, where the ordinary pull is {y[f.argmax()]:.3f} a0")
gas, stars, _ = B.build()
for name, spot, M2 in (("big", "main_gal", (1.59e14, 1.67e14)), ("small", "sub_gal", (0.87e14, 0.87e14))):
    # ordinary pull of the visible matter, mean inward component on a ball of 250 kpc round the galaxies
    rng = np.random.default_rng(1); v = rng.normal(size=(20000, 3)); v /= np.linalg.norm(v, axis=1)[:, None]
    c = B.POS[spot]; P = v * 250.0
    gx, gy, gz = [sum(t) for t in zip(*B.field(B.strip(gas + stars), P[:, 0] + c[0], P[:, 1] + c[1], P[:, 2]))]
    vis = -(gx * v[:, 0] + gy * v[:, 1] + gz * v[:, 2]).mean() / A0
    for lab, share in (("isothermal", 2 / np.pi), ("NFW, scale 450 kpc", 0.55)):
        need = [G * m * share / 250 ** 2 / A0 for m in M2]
        print(f"    {name:5s} {lab:18s}: lens asks for {min(need):.2f} to {max(need):.2f} a0 at 250 kpc, visible matter gives {vis:.2f}, so missing {min(need) - vis:.2f} to {max(need) - vis:.2f} a0")
