"""Simple numbers of step 4, "What makes a weight", worked again by hand formulas (framings thread, 2026-12-30). Nothing here is new:
every law is borrowed and every reading is typed in. SI units unless named. Consistency only."""
from math import log10, pi
v = 174.104e3                       # the bias, MeV
e, mu, tau = 0.51099895, 105.6583755, 1776.93   # MeV
dB = lambda m: 20*log10(v/m)
print('barriers from the bias down: electron %.2f, muon %.2f, tau %.2f dB; half of them %.1f, %.1f, %.1f' % (dB(e), dB(mu), dB(tau), dB(e)/2, dB(mu)/2, dB(tau)/2))
print('electron over bias %.3e; stages at 5 and at 4 dB: %.1f, %.1f; at 3.07 dB: %.2f, %.2f, %.2f' % (e/v, dB(e)/5, dB(e)/4, dB(e)/3.07, dB(mu)/3.07, dB(tau)/3.07))
W, T = -8.332, 1.835
fl = lambda k: ((W+T+4/3*k)/(W+T))**2
a, s = (1.12+1.03)/2, .09/2**.5
print('double flash with a heavy pair of one unit: %.3f, of three: %.3f; read %.3f +- %.3f, so one unit is %.1f uncertainties off' % (fl(1), fl(3), a, s, (a-fl(1))/s))
hc = 197.3269804e-15                # MeV m
E = hc/2.8e-19
print('a wave held in a ball of 2.8e-19 m: %.0f GeV, %.2f million electrons' % (E/1e3, E/e/1e6))
for M in (2, 5, 7, 10): print('stages of %2d TeV: the W loses %.1e of its grip' % (M, .5*(v/(M*1e6))**2))
h, c = 6.62607015e-34, 299792458.
print("light's noise up to f holds pi h f^4/c^3; it reaches 5.3e-10 J/m3 at %.3f THz" % ((5.3e-10*c**3/(pi*h))**.25/1e12))
mH, vev = 125.2, 246.22             # GeV
u = (mH*vev)**2/8*1.602176634e-10/(1.973269804e-16)**3
print('the bias switching on frees %.3e J/m3, %.1f digits above the level that is left' % (u, log10(u/5.3e-10)))
print('energy of the electron: %.3e J in, stored, and out only when it meets its opposite' % (e*1.602176634e-13))
