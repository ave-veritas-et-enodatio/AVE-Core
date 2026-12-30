# The vacuum full of rings (framing 34), simple numbers worked again after the independent check (R1 to R21,
# ../../independent-audit/full-of-rings-2026-12-26/CHECK.md). Paper sums only. Needs numpy and scipy.
# Tipping point in units of what a wall with a line on it costs; joules at a voxel width of 3.5e-29 m.
import numpy as np
from scipy.optimize import brentq

hbar, c, d = 6.62607015e-34 / (2 * np.pi), 299792458.0, 3.5e-29
unit = hbar * c / d          # a whole unit of turning on one voxel
hop = unit / 2
print(f"whole unit {unit:.1f} J, hop {hop:.1f} J")

# 1. Where rings win over a dark vacuum. Kelvin's foam, per voxel: 3 square and 4 hexagon walls, 12 seams.
SQ, HX, SEAM = 3, 4, 12
assert SQ * 4 + HX * 6 == SEAM * 3
def dark(K): return -SEAM * K**2 / 3                                                  # a ring of three comes and goes
def rings(K): return -SEAM * K + (SQ + HX) / 2 - (SQ * .25 / (8 * K) + HX * .25 / (12 * K))  # every wall lit half of the time
K0 = brentq(lambda K: dark(K) - rings(K), .1, .5)
def lit(f, K, e=1e-4):       # share of lit walls = how the energy grows with a wall's cost
    E = lambda u: u * f(K / u)
    return (E(1 + e) - E(1 - e)) / (2 * e) / (SQ + HX)
print(f"the two sums cross at a hold of {K0:.3f} (check, sampled: 0.252 to 0.256)")
print(f"lit walls there: {100*lit(dark, K0):.0f} in 100 dark, {100*lit(rings, K0):.0f} in 100 with rings, a jump (check: 4 and 27)")

# 2. The ledger's zero. The told figure was 12 seams times the hold, against a dark vacuum.
told_out, told_in = 98837.0, 4805.0 + 2371.0
print(f"hold of one seam {told_out/SEAM:.0f} J = {told_out/SEAM/hop:.1f} hops")
print(f"field energy never under nought: dark {told_out:.0f} J a voxel, with rings {told_in:.0f} J. Less is stored, nothing is paid out")
print(f"idle ripple of the strands' fifteen fields, 27.5 hops each: {27.5*15*hop:.0f} J a voxel, so the table above can't be the vacuum's ledger")

# 3. What does not change: the electron's own sum.
step, mc2 = 193.6, 8.1871057769e-14
print(f"14 steps = {14*step:.0f} J, matched to 1 part in {14*step/mc2:.1e}; at a tenth of the step {1.4*step:.0f} J")
print(f"a lone half unit on a voxel costs {unit*.75/2:.0f} J before it gains anything (check: some 310 J)")
