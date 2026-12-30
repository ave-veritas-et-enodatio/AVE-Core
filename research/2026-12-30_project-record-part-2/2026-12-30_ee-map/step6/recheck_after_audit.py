"""My own recheck of the audit's new sums for step 6, 2026-12-30. No engine, seconds only."""
import numpy as np
from math import sqrt, pi, cos, log
print('1. a line that only dims light in the magnet and sends nothing back: C and L both times n(w) = 1 - 0.1/(w^2 + i w), w in units of the damping rate')
for w in (1e-3, 1e-2, 1e-1, 1, 10, 100):
    n = 1 - 0.1/(w*w + 1j*w)
    print('   rate %6g of the damping rate: crests at %.3f of the top pace, light left after 10 damping lengths %.3f' % (w, 1/n.real, np.exp(-w*n.imag*10)))
print('2. perfect line pieces (length 1, ohms 1) with a small capacitor to ground at every joint')
def curve(c, wmax=4000*pi, N=8_000_000):
    w = np.linspace(1e-6, wmax, N); f = np.cos(w) - w*c/2*np.sin(w)
    kap = np.where(np.abs(f) > 1, np.arccosh(np.clip(np.abs(f), 1, None)), 0.0)
    return w, kap
for c in (0.10, 0.09):
    w, kap = curve(c); y = kap/w**2; got = 2/pi*np.sum((y[1:]+y[:-1])/2)*(w[1]-w[0])
    tail = 2/pi*(np.log(c*w[-1])+1)/w[-1]     # rough rest of the integral, kap ~ ln(c w |sin|)
    print('   load %.2f: low light at %.4f of the top pace; delay %.5f, from the light sent back alone %.5f (rest beyond the last band under %.5f)' % (c, 1/sqrt(1+c), sqrt(1+c)-1, got, tail))
print('3. cubic net of perfect links, admittances Yx, Yy, Yz: squares of the three paces')
for Y in ((1,1,1),(1,1,1.3),(2,1,.5)):
    v2 = [a/sum(Y) for a in Y]; print('  ', Y, ['%.3f' % sqrt(a) for a in v2], 'sum of squares %.3f' % sum(v2))
print('4. a flat share of its own, CMS and TOTEM 2311.02725: |z1| < 0.073, |z2| < 0.15 per TeV^4, one at a time')
a = 2/137.036**2/45/(0.51099895e-6)**4      # TeV^-4, the electron's (E2-B2)^2 number
for z1, z2 in ((.073, 0), (0, .15)):
    c1, c2 = 4*z1 + 2*z2, 4*z2
    print('   across %.1e of the electron\'s, along %.1e' % (c1/a, c2/(7*a)))
print('5. Brannen\'s full rule for the neutrinos: sqrt(m_n) = m (1 + root2 cos(2 pi n/3 + d + pi/12)), d from the charged ones')
me, mm, mt = 0.51099895, 105.6583755, 1776.93
s = sum(map(sqrt, (me, mm, mt))); mu = s/3
import itertools
d = np.arccos((sqrt(mt)/mu - 1)/sqrt(2)); print('   d = %.5f (2/9 = %.5f)' % (d, 2/9))
for dd in (d, 2/9):
    r = sorted(1 + sqrt(2)*cos(2*pi*n/3 + dd + pi/12) for n in range(3))
    m = [x*x for x in r]; R = (m[1]**2 - m[0]**2)/(m[2]**2 - m[0]**2)
    R0, dR = 7.388/250.9, 7.388/250.9*sqrt((.078/7.388)**2 + (.026/2.509)**2)
    print('   signs', ['%.3f' % x for x in r], 'first spacing over second %.5f, JUNO %.5f +- %.5f, off %.1f' % (R, R0, dR, (R - R0)/dR))
print('6. JUNO: 207.2 live days between 30 Aug 2025 and 18 May 2026. The plan is six years at 43.2 signals a day (2204.13249), it got 34.62 a live day (2609.37895)')
from datetime import date, timedelta
span = (date(2026,5,18) - date(2025,8,30)).days; f = 207.2/span
for what, rate, live in (('first count of mine, live days only (WRONG, it leaves out the rate)', 43.2, f), ('signals, live as in the first year', 34.62, f), ('signals, live 95 %', 34.62, .95)):
    d = 43.2*6*365.25/(rate*live); print('   %-70s six years of data are full on %s' % (what, date(2025,8,30) + timedelta(days=d)))
print('7. sky, steady dark energy: 95 %% under 59.2 meV. If it is half a bell with its top at nought: sigma %.1f, least sum 58.7 at %.1f, six tables 88.4 at %.1f' % (59.2/1.96, 58.7/(59.2/1.96), 88.4/(59.2/1.96)))
