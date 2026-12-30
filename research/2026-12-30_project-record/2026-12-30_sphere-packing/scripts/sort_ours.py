"""Our packing numbers against the proof's standard. Only formulas that already stand in the project's record are used, no new one is tried (no try spent)."""
from math import pi, sqrt
inv, sd = 137.035999177, 2.1e-8                    # CODATA 2022
a = 1/inv; rel = sd/inv
print('8 pi alpha = %.12f, known to %.1e of itself' % (8*pi*a, rel))
s = pi*sqrt(2)/24; print('three-port share %.12f: %.4f percent above 8 pi alpha = %.1e times the error of the measurement' % (s, 100*(s/(8*pi*a)-1), (s/(8*pi*a)-1)/rel))
t = 4*pi**3+pi**2+pi; print('4 pi^3 + pi^2 + pi = %.7f: off by %.3e of itself = %.0f times the error of the measurement' % (t, t/inv-1, (t-inv)/sd))
n52 = 138.92; print('52 neighbors: 1/alpha %.2f as the record gives it, off by %.2f percent' % (n52, 100*(n52/inv-1)))
