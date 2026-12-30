"""Step 6, after the audit's note of 22:46Z: what would a medium's own share of light's bend do to the electron's magnet? My own sum, made before I saw theirs. 2026-12-30.
Picture: the electron stands still with its Coulomb field E and its dipole field Bd, a weak field B from outside. The bend law L = a [ (E^2-B^2)^2 + 7 (E.B)^2 ], a = 2 alpha^2/(45 m^4),
gives the electron a little more magnet. Keep what's linear in B and in Bd, average over all directions, stop at r = 1/Lam.
First bracket: -4 E^2 (B.Bd), whose mean over directions is nought. Second: 14 (E.B)(E.Bd), whose mean is 14 E^2 (2/3) mu.B/(4 pi r^3).
Sum over r from 1/Lam: extra magnet / magnet = (7/3) a (alpha/4 pi) Lam^4 = (14/135)(alpha^3/4 pi)(Lam/m)^4."""
from math import pi
import numpy as np
al, m = 1/137.035999, .51099895
k = 14/135*al**3/(4*pi)
print('extra share of the magnet: %.3g times (fade rate / electron\'s rest rate)^4' % k)
# the same by brute force over directions and radius
rng = np.random.default_rng(1); n = rng.normal(size=(400000, 3)); n /= np.linalg.norm(n, axis=1)[:, None]; z = n[:, 2]
one = np.mean(-4*(3*z*z - 1)); two = np.mean(14*z*(2*z))
print('  directions by dice: first bracket %.3f (sum says 0), second %.3f (sum says %.3f)' % (one, two, 28/3))
print('  the electron\'s own four-light loop in print: 0.371 (alpha/pi)^3 = %.3g, which this sum gives at a stop of %.2f rest rates' % (.371*(al/pi)**3, (.371*(al/pi)**3/k)**.25))
for room, what in ((1e-12, 'the two values of 1/137 differ by this much'), (1.3e-13, 'the meter alone')):
    print('  room %.1e (%s): the share has to fade below %.3f rest rates = %.0f keV, a length of %.1e m' % (room, what, (room/k)**.25, 1e3*m*(room/k)**.25, 197.327e-15/(m*(room/k)**.25)))
for L in (.1, 1, 3): print('  fades at %.1f MeV: %.2g, over the room of 1e-12 %.2g times' % (L, k*(L/m)**4, k*(L/m)**4/1e-12))
