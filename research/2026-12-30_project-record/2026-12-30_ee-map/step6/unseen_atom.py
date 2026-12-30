"""Step 6, A8: the atom of a muon and an antimuon, by scaling positronium with the weights' ratio (step 1's law: one tank, another rate). 2026-12-30.
Readings of positronium: split 203.3942(16)(13) GHz (1310.6923), odd twin 7.0401(7) per microsecond (hep-ex/0308031), even twin 7990.9(1.7) per microsecond."""
from math import pi, sqrt
r = 206.7682827; al = 7.2973525643e-3; hbar = 6.582119569e-16; me = 510998.95; mm = 105658375.5
print('split: 203.3942 GHz x ratio = %.3f THz' % (203.3942e9*r/1e12))
print('even twin: %.2f ps over the ratio = %.4f ps' % (1e6/7990.9, 1e6/7990.9/r))
print('odd twin: %.1f ns over the ratio = %.0f ps, if it had no new door' % (1e3/7.0401, 1e6/7.0401/r))
g = al**5*mm/6; print('odd twin into an electron and its mirror, first order: rate alpha^5 m/6, life %.3f ps' % (hbar/(g*sqrt(1-(me/mm)**2)*(1+(me/mm)**2/2))*1e12))
print('first step 1S to 2S: 1233607.2164 GHz x ratio = %.3f PHz = %.1f eV' % (1233607.2164*r/1e6, 1233607.2164e9*r*2*pi*hbar))
print('tie: %.1f eV, positronium 6.8028 eV x ratio = %.1f' % (al**2*mm/4, 6.8028*r))
print('weight: %.4f MeV' % (2*mm/1e6 - al**2*mm/4/1e6))
