# Step 2, last round (2026-12-30): my own sums for the nine wordings that two
# fresh readers asked for. Paper only, known physics' law, no setting of mine.
# Inputs: PDG 2026, FLAG 2024 (2411.04268), the offsets in out_clean_decays.txt.
from math import *
import numpy as np

al = 1/137.036

print('1. Does the barrier\'s corner show in the slow decays?')
print('   Light\'s correction on quark decays holds 2 alpha/pi x ln(corner/proton weight).')
half, ten = 100*2*al/pi*log(2), 100*2*al/pi*log(10)
print('   corner at half its place: -%.3f %% in leak; at ten times: +%.2f %%; no corner: no limit' % (half, ten))
rows = {'kaon to a pion': (-1.8, .64), 'neutron': (.05, .18), '14 nuclei': (-.11, .0657), "pion's step": (-.27, .58)}
for nm, d in (('at half its place', -half), ('at ten times its place', ten)):
    print('  ', nm)
    for k, (v, s) in rows.items():
        off = v - d
        print('      %-15s %+.2f %%, %.1f uncertainties %s' % (k, off, abs(off/s), '<- over the 1 % line' if abs(off) > 1 else ''))

print('2. The neutron with the angle between electron and neutrino as one group reads it (aSPECT):')
print('   888.6 s against 878.3 s measured: %.2f %% off' % (100*(888.6/878.3 - 1)))

print('3. The strange tap on grids with three and four kinds of quarks:')
for nm, (f, df, r, dr) in {'four': (.9698, .0017, 1.1934, .0019), 'three': (.9677, .0027, 1.1916, .0034)}.items():
    x = .27599/r; dx = x*hypot(.00041/.27599, dr/r)
    a, da = x/sqrt(1 + x*x), dx/(1 + x*x)**1.5
    for fv, dfv in ((.21635, .00038), (.21656, .00035)):
        v = fv/f; dv = v*hypot(dfv/fv, df/f)
        print('   %-5s to a muon %.4f +- %.4f, to a pion %.4f +- %.4f: %.2f %% in turns, %.1f uncertainties'
              % (nm, a, da, v, dv, 100*(a/v - 1), (a - v)/hypot(da, dv)))

print('4. A muon that leaves as an electron and light, by swapping neutrinos alone:')
s12, s23, s13, d = .3036, .470, .02248, radians(212)
d21 = 7.388e-5
a, b, c = [asin(sqrt(x)) for x in (s12, s23, s13)]
e = np.exp(-1j*d); c1, s1, c2, s2, c3, s3 = cos(a), sin(a), cos(b), sin(b), cos(c), sin(c)
U = np.array([[c1*c3, s1*c3, s3*e], [-s1*c2 - c1*s2*s3/e, c1*c2 - s1*s2*s3/e, s2*c3]])
for dm31 in (2.511e-3, 2.585e-3):
    amp = (U[1, 1].conjugate()*U[0, 1]*d21 + U[1, 2].conjugate()*U[0, 2]*dm31)/(80.3692e9)**2
    print('   %.1f in 10^55' % (3*al/32/pi*abs(amp)**2*1e55))

print("5. Q of color's doors (weight over width, MeV):")
for k, (m, w) in {'Upsilon': (9460.4, .05402), 'J/psi': (3096.9, .0926), 'D*(2010)': (2010.26, .0834), 'phi': (1019.461, 4.249),
                  'Sigma(1385)+': (1382.83, 36.2), 'K*': (895.55, 47.3), 'Delta': (1232, 117), 'f2': (1275.4, 186.6), 'rho': (775.26, 149.1)}.items():
    print('   %-13s %10.1f' % (k, m/w))

print('6. Swing and leak: 10 and 22 %% in swing are %.0f and %.0f %% in leak' % (100*(1.1**2 - 1), 100*(1.22**2 - 1)))

print('7. Measured leak over the circuit\'s, for the rough kinds (circuit\'s life over the measured one, turned round):')
for k, v in dict(Lambda=.9252, Sigma=.8987, Xi=.8533, D0=1.5243, Dplus=1.5521, B0=1.1226, Bplus=1.1428).items():
    print('   %-7s %.3f' % (k, 1/v))
