# C2, line 3: a fourth neutral line of 1 eV with LSND's share 0.003 (sin^2 of twice the angle) in the muon-to-electron loop
from math import pi, sqrt
UU = sqrt(.003)/2; amp = UU*1/(80.369e9)**2
print('fourth line, 1 eV: share of muons about %.0e (3/137/32pi times the square of %.1e)' % (3/137.036/(32*pi)*amp**2, amp))
print("the two atoms' quarrel in the electron's magnet: %.2e, over the weak part 3.05e-14: %.0f; color's load 1.70e-12: %.0f" % (.00115965218*(137.035999206-137.035999046)/137.036, .00115965218*(137.035999206-137.035999046)/137.036/3.05e-14, 1.70e-12/3.05e-14))
