"""arXiv 2007.01111 (2020): warm voxels as small as a Planck length hide weak particles from gravity.
As the universe cools fewer are hidden, and what comes in that way is called dark energy.
Its result (their Eq. 33): Lambda = (2 pi^5/75) g gamma (1+w) T^7 / Tp^5, with 1/G = Tp^2.
Level = Lambda Tp^2 / (8 pi).  Here: gamma = 1, radiation (w = 1/3), g = 106.75 or less when it's colder.
"""
from math import pi
hbarc = 1.973269804e-16          # GeV m
J = 1.602176634e-10              # J in a GeV
Tp = 1.220890e19                 # GeV
seen = 5.25e-10 / J * hbarc**3   # GeV^4
def level(T, g): return (2*pi**5/75) * g * 1.0 * (4/3) * T**7 / Tp**5 * Tp**2 / (8*pi)
print("measured level: %.3e GeV^4" % seen)
for T, g in ((100., 106.75), (100., 100.), (30., 86.25), (20., 86.25), (19.5, 106.75)):
    print("begun at %6.1f GeV, g = %6.2f: %.3g times the measured level" % (T, g, level(T, g)/seen))
for g in (86.25, 100., 106.75):
    print("fits for g = %6.2f if it began at %.1f GeV" % (g, (seen/level(1., g))**(1/7)))
print("five times hotter: %d times more" % 5**7)
