"""Step 4, noise and the count of states, with who pays. Written 2026-12-30."""
import math
h, hb, c, k, e = 6.62607015e-34, 1.054571817e-34, 299792458., 1.380649e-23, 1.602176634e-19; a = 1/137.035999; Mp = 1.220890e19; me = .51099895e-3
print('NOISE')
u = 5.25e-10; nu = (u*c**3/math.pi/h)**.25; print('   light\'s noise, half a beat per way of ringing, summed from nought: it equals dark energy\'s level (%.2e J a cubic meter) at %.2f THz. Everything above that is an open bill' % (u, nu/1e12))
for lab, E in (('the electron', me), ('the W', 80.36), ('the top quark', 172.6)): print('   %-14s beats at %.2e a second' % (lab, E*1e9*e/h))
print('   the Higgs has no charge, so its double flash runs through the noise of the W and the top only: read at %.0e to %.0e beats a second, at 1.10 +- 0.06 of what is expected' % (80.36e9*e/h, 172.6e9*e/h))
print('   the proton without noise: color has no length of its own, so what is left are its quarks, %.1f of %.1f MeV: %.0f %% of ordinary weight is there because the line is noisy' % (2*2.16+4.70, 938.272, 100*(1-(2*2.16+4.70)/938.272)))
B = 1.2e8; print('   the bias gave off %.1e GeV^4 = %.1e J a cubic meter when it switched on: mh^2 v^2/8 with 125.2 and 246.22 GeV = %.2e GeV^4. Against dark energy\'s level: %.0f digits' % (B, B*1.602176634e-10/(1.973269804e-16)**3, 125.2**2*246.22**2/8, math.log10(B*1.602176634e-10/(1.973269804e-16)**3/u)))
print('COUNT: every way a thing can ring carries the same share of heat')
s0 = 2*math.pi**5*k**4/15/c**2/h**3; s, ds = 5.66967e-8, .00076e-8; print('   a black body (Quinn and Martin 1985, as given in arXiv 1612.03199): %.6f of the sum with two sways, so light has %.4f +- %.4f sways that touch walls' % (s/s0, 2*s/s0, 2*ds/s0))
early = (4/7.)*(10.75/106.75)**(4/3); print('   early universe, in kinds of neutrino: one more sway that stays with light %.2f; one that parted with the neutrinos %.2f; one that parted before the top quark did %.3f. Read: 2.990 +- 0.070 against 3.044, so at most 0.107 more (95 %%, 2603.13226)' % (4/7*(11/4)**(4/3), 4/7, early))
T = me; ap = 1.66*math.sqrt(10.75)*T/(Mp*a); print('   how weakly must a third wave grip electrons to stay cold? Under about %.0e (light: %.1e), so %.0e of light\'s strength (by hand, good to a factor of ten)' % (ap, a, ap/a))
print('   the Z counts %.4f +- %.4f kinds of neutrino (1912.02067)' % (2.9963, .0074))
for lab, G, dG in (('its two flashes', 7.802, .117),): t3 = 7.750; print('   the pion, %s: %.3f +- %.3f eV; with three colors and thirds %.2f before small corrections (one color: %.2f)' % (lab, G, dG, a**2*.13497680**3/(64*math.pi**3*.0921**2)*1e9*1, a**2*.13497680**3/(64*math.pi**3*.0921**2)*1e9/9))
print('   what a family counts: %d halves, and %d with a far half for the neutrino' % (2+1+6+3+3, 16)); print('   one plain half-unit particle on plain rows: %d copies with a running clock, %d with time in steps (corners of the net, up to the usual pairing)' % (8, 16))
