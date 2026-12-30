"""Step 6, after the audit: does hydrogen leave room for a share of a medium's own that fades? 2026-12-30.
Borrowed: the law of 1936 for a pure electric field, L = a E^4 with a = 2 alpha^2 / (45 m^4) (natural units); hydrogen's lowest state.
My own rough sum: the bend shifts the lowest level by (2 alpha^4 / 225 pi m^4) <1/r^5>, and a share that fades above the rate Lam stops at r = 1/Lam.
Point proton, sharp stop, so good to a factor of a few."""
from math import pi, sqrt
al, m, h = 1/137.035999, .51099895e6, 4.135667e-15      # eV, eV s
unit = 4*al**7*m/(225*pi)/h                              # Hz, times (Lam/m)^2
print('shift of the lowest level for a share as big as the electron\'s own: %.0f Hz times (fade rate / electron\'s rest rate)^2' % unit)
for Lam in (.511, 1, 3, 10, 30, 200):
    print('  fades at %6.1f MeV: %.3g kHz' % (Lam, unit*(Lam/.51099895)**2/1e3))
for what, dk in (('a few kHz, today\'s quarrel over the proton\'s radius and the best lines', 3), ('27 kHz, older lines', 27), ('2.7 MHz, the ionization energy alone', 2700)):
    print('  held to %g kHz (%s): room below %.1f MeV' % (dk, what, .51099895*sqrt(dk*1e3/unit)))
