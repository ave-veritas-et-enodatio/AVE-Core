"""How large a share of an iron nucleus' push can one hard quantum carry, if the ray flies for 1e15 s?
Rate = 1/137 * (energy to spare) / hbar * (number of quarks with at least that share)."""
import numpy as np
hbar_eVs, hc = 6.582e-16, 1.97327e-7
P, A, mN = 3.2e20, 56, 0.9315e9
mA = A * mN
for name, c in (("8 equal grips, edge", 1/12), ("8 equal grips, body", (4/3)/24), ("foam, smooth time, low", 0.0055), ("foam, smooth time, high", 0.0115)):
    print(name)
    for n in (1, 2, 3, 5, 8, 11, 37.3):
        y = n / A
        a = np.sqrt(mA**2 / (2 * P**4 * c) / (y**2 * (1 - y))) * hc
        # an a one and a half times over the limit leaves this much energy to spare
        spare = (1.5**2 - 1) * mA**2 / (2 * P) * y / (1 - y)
        tries = spare / 137 / hbar_eVs * 1e15
        ns = 3 * A - 1
        share = 3 * A * (1 - y) ** (2 * ns - 1)                       # counting rule
        for slope in (0,):
            exps = [10.0 ** (-s * (n - 1)) for s in (2.0, 3.5)]          # 2 to 3.5 powers of ten for each further nucleon
        print(f"   {n:5.1f} nucleons' push, y = {y:.3f}: voxels under {a:.2e} m = {a/1.616e-35:.2f} Planck lengths; spare {spare:.2e} eV, "
              f"chances in 1e15 s {tries:.1e}; share by counting rule {share:.1e}, by 2 to 3.5 decades a nucleon {exps[0]:.0e} {exps[1]:.0e}")
print("24 grips: least a^4 over y, iron, coefficient of quarks c, of light c/2.67")
s5 = 0.004 / A**4
for y in (1e-4, 1e-3, 1/56, 0.05, 0.2):
    c = 1/240
    den = c * s5 * (1 - (1 - y) ** 5) - (c * 3 / 8) * y**5
    print(f"   y = {y:.4f}:", f"{(mA**2/(2*P**6) * y/(1-y)/den) ** 0.25 * hc:.2e} m" if den > 0 else "not allowed")
