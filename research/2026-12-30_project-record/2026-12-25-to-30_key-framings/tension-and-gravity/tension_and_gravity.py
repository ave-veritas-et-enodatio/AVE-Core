#!/usr/bin/env python3
"""If the pull of the walls were what sets gravity's strength, how large would a voxel be?

By hand, orders of magnitude. Three energies of one voxel of width s:
  light's own noise            N = 11.65 * hbar c / s        (3.7 MJ at 1e-31 m, from the datasheet)
  the film that holds it even  F = 0.85 to 7 times N          (framing 86, the range that passed)
  gravity's stiffness          T = s * c^4 / (8 pi G) * k      k a plain number near 1 from the net
Put F = T and look at s.   python3 -I tension_and_gravity.py
"""
from math import pi, sqrt
c, hb, G = 299792458.0, 1.054571817e-34, 6.67430e-11
LP = sqrt(hb * G / c**3)
stiff = c**4 / (8 * pi * G)                       # newton
print("Planck length %.3e m,  gravity's stiffness c^4/(8 pi G) = %.2e N" % (LP, stiff))
noise = lambda s: 11.65 * hb * c / s
for s in (1e-31, 3.5e-29):
    n, t = noise(s), stiff * s
    print("s = %.1e m (%.0f Planck lengths): noise %.3g J, film %.3g to %.3g J, gravity's stiffness %.3g J = %.2g to %.2g films"
          % (s, s / LP, n, .85 * n, 7 * n, t, t / (7 * n), t / (.85 * n)))
    print("     as a pull along the wall: film %.1e to %.1e N/m, gravity's %.1e N/m" % (.85 * n / s**2, 7 * n / s**2, t / s**2))
for k in (0.3, 1, 3):
    a, b = (sqrt(x * 11.65 * 8 * pi / k) for x in (.85, 7))
    print("k = %.1f: the two are even at %.0f to %.0f Planck lengths = %.1e to %.1e m" % (k, a, b, a * LP, b * LP))
    print("      light's noise there %.2g to %.2g J a voxel" % (noise(b * LP), noise(a * LP)))
print("what we quote is %.0f Planck lengths: %.0f to %.0f times wider than k = 1 gives"
      % (1e-31 / LP, 1e-31 / LP / sqrt(7 * 11.65 * 8 * pi), 1e-31 / LP / sqrt(.85 * 11.65 * 8 * pi)))
print("noise at one Planck length %.2g J" % noise(LP))
# the other way round: with G put to work by the walls at the size we quote, how strong would gravity be?
s = 1e-31
print("at 1e-31 m the film's pull would make gravity %.1e to %.1e times stronger than it is"
      % (stiff * s / (7 * noise(s)), stiff * s / (.85 * noise(s))))
