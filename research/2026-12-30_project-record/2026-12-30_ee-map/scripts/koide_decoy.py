"""How surprising is the ring of three? A decoy test: draw three weights at random, spread like the real ones, and ask how often
SOME simple number of the same kind comes out as close. No try spent: it checks a published relation, it works nothing out from parts.
Relation (Koide 1981): K = (m1+m2+m3)/(sqrt m1+sqrt m2+sqrt m3)^2 = 2/3. Measured: PDG 2026 weights."""
import numpy as np
from fractions import Fraction
rng = np.random.default_rng(20261230)
me, mm, mt, dt = 0.51099895069, 105.6583755, 1776.93, 0.09
def K(a, b, c, p=0.5): return (a+b+c)**(2*p)/(a**p+b**p+c**p)**2 if p != 0.5 else (a+b+c)/(np.sqrt(a)+np.sqrt(b)+np.sqrt(c))**2
k = K(me, mm, mt); dk = abs(K(me, mm, mt+dt)-k)
print('K measured %.7f +- %.7f, 2/3 - K = %.2e, that is %.2f uncertainties' % (k, dk, 2/3-k, (2/3-k)/dk))
# 1. one formula, one target, chosen beforehand: chance of landing within the measured closeness (or the error, whichever is wider)
n = 4_000_000
lo, hi = np.log(0.1), np.log(1e4)
m = np.exp(rng.uniform(lo, hi, (n, 3)))
KK = K(m[:, 0], m[:, 1], m[:, 2]); w = max(dk, abs(2/3-k))
print('1. fixed formula, fixed 2/3: chance per draw %.2e' % np.mean(abs(KK-2/3) < w))
# 2. let the formula look at any simple fraction with a denominator up to 12 between 1/3 and 1
fr = sorted({Fraction(a, b) for b in range(1, 13) for a in range(1, b+1) if Fraction(1, 3) <= Fraction(a, b) <= 1}); F = np.array([float(x) for x in fr])
near = np.min(abs(KK[:400000, None]-F[None, :]), axis=1)
print('2. any of %d simple fractions: %.2e' % (len(F), np.mean(near < w)))
# 3. let the power p roam too: (sum m^2p') style family  R(p) = (sum m^(2p)) / (sum m^p)^2 with p in {1/4,1/3,1/2,2/3,1,3/2,2}
P = [0.25, 1/3, 0.5, 2/3, 1.0, 1.5, 2.0]
mm3 = m[:200000]; hit = np.zeros(len(mm3), bool); real = []
rel = np.array([me, mm, mt])
for p in P:
    R = (mm3**(2*p)).sum(1)/(mm3**p).sum(1)**2
    r = (rel**(2*p)).sum()/(rel**p).sum()**2; rel2 = np.array([me, mm, mt+dt]); e = abs((rel2**(2*p)).sum()/(rel2**p).sum()**2-r)
    real.append((p, r, e, min(abs(r-F))))
    hit |= np.min(abs(R[:, None]-F[None, :]), axis=1) < w
print('3. seven powers x %d fractions: %.2e' % (len(F), hit.mean()))
print('   real weights, each power: p, ratio, its error, distance to nearest simple fraction'); [print('   %.3f %.6f %.1e %.1e' % x) for x in real]
# 4. a wider net: 100 families of formula instead of 7 -> scale
p1 = np.mean(near < w)
for N in (1, 10, 100, 1000, 10000): print('4. if %5d independent formulas had been tried: chance of one such hit %.3f' % (N, 1-(1-p1)**N))
# 5. what it had to survive: in 1981-82 the tau read 1784.2 +- 3.2 MeV
f = lambda t: K(me, mm, t)-2/3
from scipy.optimize import brentq
t = brentq(f, 1500, 2200); print('5. tau from the other two: %.3f MeV; the reading of its day 1784.2 +- 3.2, today 1776.93 +- 0.09' % t)
sig = 3.2; print('   chance that a wrong rule tuned to the old reading (+-3.2, really %.1f off) still fits today within 0.09: some %.3f' % (1784.2-1776.93, 2*0.09/(2*8)))
# 6. the same ring for the neutrinos, with the measured differences (JUNO 2026)
d21, d31 = 7.388e-5, 2.509e-3
def kn(m1, s): a, b, c = m1, np.sqrt(m1*m1+d21), np.sqrt(m1*m1+d31); return (a+b+c)/(s*np.sqrt(a)+np.sqrt(b)+np.sqrt(c))**2
print('6. all roots positive: K is at most %.4f, never 2/3' % max(kn(x, 1) for x in np.geomspace(1e-8, 1, 4000)))
m1 = brentq(lambda x: kn(x, -1)-2/3, 1e-7, 5e-3); s = m1+np.sqrt(m1*m1+d21)+np.sqrt(m1*m1+d31)
print('   lightest root negative: lightest %.2e eV, the three add up to %.4f eV' % (m1, s))
# inverted order
def ki(m3, s): c = m3; a = np.sqrt(m3*m3+2.509e-3-7.388e-5); b = np.sqrt(m3*m3+2.509e-3); return (a+b+c)/(np.sqrt(a)+np.sqrt(b)+s*np.sqrt(c))**2
xs = np.geomspace(1e-8, 1, 4000); print('   other order: K spans %.3f to %.3f' % (min(ki(x, -1) for x in xs), max(ki(x, -1) for x in xs)))
