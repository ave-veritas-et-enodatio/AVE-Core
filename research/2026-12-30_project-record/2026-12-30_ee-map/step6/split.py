"""Step 6, S1: how much a magnet splits light's pace in empty space. Borrowed law (one electron line in a magnet, Euler, Kockel and Heisenberg 1935/36),
my own evaluation, two ways. 2026-12-30. Frozen list: frozen-list.md."""
from mpmath import mp, mpf, zeta, log, quad, coth, cot, pi, diff, taylor, inf, exp
mp.dps = 40
hb, c, e, mu0 = mpf('1.054571817e-34'), mpf(299792458), mpf('1.602176634e-19'), mpf('1.25663706127e-6')
al, me = mpf('7.2973525643e-3'), mpf('9.1093837139e-31')                      # CODATA 2022
memev, mmu, mtau, mpi0, mpic, mW = mpf('0.51099895069'), mpf('105.6583755'), mpf('1776.93'), mpf('134.9768'), mpf('139.57039'), mpf('80369.2')
print('--- 1. The size, two ways (natural units, electron weight 1, b = eB/m^2, energy of the filled levels per volume)')
# way A: sum over the levels E_n = sqrt(m^2+p^2+2neB) of the electron's line in a magnet, regularised with the zeta function (Dunne, hep-th/0406216)
def LA(b):
    q = 1/(2*b); return b**2/(2*pi**2)*(zeta(-1, q, 1) + (q**2/2 - q/2 + mpf(1)/12)*(-1)*log(q) + q**2/4 - mpf(1)/12)
# way B: the integral over the line's own time
def LB(b, f=0):       # magnet b along electric f
    g = lambda s: exp(-s)/s**3*((b*s)*coth(b*s)*((f*s)*cot(f*s) if f else 1) - 1 - (b*b-f*f)*s*s/3)
    return -quad(g, [mpf('1e-6'), 1, 5, 20, 80])/(8*pi**2)
for b in (mpf('0.02'), mpf('0.05')):
    a, bb = LA(b), LB(b); print('  b=%.2f: levels %.6e, integral %.6e; share per b^4 times 360 pi^2: %.5f and %.5f (1 for small b)' % (b, a, bb, a*360*pi**2/b**4, bb*360*pi**2/b**4))
# coefficient of (E.B)^2 next to that of (E^2-B^2)^2, from the integral with both fields
s = mpf('0.01'); mixed = (LB(s, s) - LB(s) - (-(quad(lambda t: exp(-t)/t**3*((s*t)*cot(s*t)-1+(s*t)**2/3), [mpf('1e-6'),1,5,20,80]))/(8*pi**2)))
one = LB(s)
print('  both fields alike: L(b,f)-L(b)-L(f) = -2 + q units of the pure one -> q = %.4f (7 expected)' % (mixed/one + 2))
A = 2*al**2*hb**3/(45*mu0*me**4*c**5)
print('A_e = %.5e per T^2' % A)
n4, n7 = 4*A, 7*A
a2, b2 = 4*(1+40*al/(9*pi)), 7*(1+1315*al/(252*pi))
print('slowing, light polarised ACROSS the magnet %.4e, ALONG it %.4e; split first load %.4e' % (n4, n7, n7-n4))
print('with the next load (Ritus 1975, as in 2611.04531 eq. 2): a=%.4f b=%.4f split %.4f A_e = %.4e per T^2 (+%.2f %%)' % (a2, b2, b2-a2, (b2-a2)*A, 100*((b2-a2)/3-1)))
K = (b2-a2)*A
print('size of a load after that, if its number is 10 to 100: %.0e to %.0e of it' % (10*(al/pi)**2, 100*(al/pi)**2))
print('--- 2. In circuit words, per metre of line, magnet B, x = A_e B^2')
print('  across: C down 4x, L up 12x -> pace down 4x, ohms up 8x.  along: C up 10x, L up 4x -> pace down 7x, ohms down 3x')
for B in (2.5, 5.3, 9.5):
    x = A*B**2; print('  %.1f T: split %.3e, one part in %.2e; ohms change %+.1e and %+.1e' % (B, K*B**2, 1/(K*B**2), 376.73*8*x, -376.73*3*x))
print('--- 3. Who else adds')
print('  muon %.1e, tau %.1e, W about %.0e (same power law)' % ((memev/mmu)**4, (memev/mtau)**4, (memev/mW)**4*10))
G = mpf('7.81e-6'); g2 = 64*pi*G/mpi0**3; c2pi = g2/(2*mpi0**2); c2e = 14*al**2/(45*memev**4)       # MeV units, width 7.81 eV
xi = 2*al**2/(45*memev**4)
print('  neutral pion in between: %.1e of the 7; charged pions about %.0e' % (c2pi/c2e, (memev/mpic)**4*mpf(7)/16))
print('  1/137: cesium against rubidium differ by %.1e, the split goes as its square: %.1e' % ((mpf('137.035999206')-mpf('137.035999046'))/137, 2*(mpf('137.035999206')-mpf('137.035999046'))/137))
print('  the electron\'s weight to 3e-10, fourth power: 1.2e-9')
print('  a second light charge of weight m adds (0.511/m)^4: at 5.11 MeV %.0e' % mpf('1e-4'))
print('--- 4. Meters')
print('  PVLAS 2020, 2.5 T: (12 +- 17)e-23 -> %.1f +- %.1f times the number' % (12e-23/float(K)/6.25, 17e-23/float(K)/6.25))
for nm, B2L in (('PVLAS', 10), ('DESY, 24 magnets', 5990)):
    print('  %s: B^2 L = %g T^2 m, one light lags the other by %.3e m (first load %.3e), %.1e of a proton\'s width (1.68e-15 m)' % (nm, B2L, K*B2L, 3*A*B2L, K*B2L/mpf('1.68e-15')))
t3 = 1.6e6; print('  DESY: signal 3 noises after 1.6e6 s = %.1f days, so +-33 %%; five after %.0f days, +-10 %% after %.0f days' % (t3/86400, t3*(5/3)**2/86400, t3*(10/3)**2/86400))
print('  HIBEF 2026: counts at most 7e4 times the expected -> split at most %.0f times; flipped over unflipped (3/11)^2 = %.4f, with next load %.4f' % (7e4**.5, (3/11)**2, float(((b2-a2)/(a2+b2))**2)))
print('--- 5. What other laws give, slowing across : along, split, in units of A_e')
for nm, p, q in (('a light charge with a half unit (the electron)', 1, 7), ('a light charge without a half unit', mpf(7)/16, mpf(4)/16), ('ceiling on both fields together (Born, Infeld)', 1, 4), ('only the first invariant', 1, 0), ('only the second invariant', 0, 7)):
    print('  %-52s %.2f : %.2f   split %+.2f%s' % (nm, 4*p, q, q-4*p, '   (size free, only the pattern counts)' if 'electron' not in nm and 'without' not in nm else ''))
print('--- 6. Could the medium add its own share? Ceiling field of a stuff whose own share equals the known split, slowing = B^2/(2 Bc^2)')
Bc = (1/(2*K))**.5; print('  Bc = %.2e T, Ec = %.2e V/m' % (Bc, Bc*c))
M = mpf(100e3); xiBI = 1/(8*M**4); print('  light on light at ATLAS (Born-Infeld scale over 100 GeV, 1703.08450): a flat share is under %.0e of the electron\'s' % (xiBI/xi))
print('--- 7. Energy')
for B in (5.3,):
    u = mpf(B)**2/(2*mu0); print('  %.1f T stores %.4e J/m3; the bend takes %.1e of it off, %.1e J/m3: the coil needs that much less current for the same B' % (B, u, 2*A*B**2, u*2*A*B**2))
    vol = mpf('212')*pi*mpf('0.0275')**2; print('  in the bore of 24 magnets (212 m, 55 mm wide, by hand): %.1e J in the field, %.1e J the bend\'s' % (u*vol, u*vol*2*A*B**2))
print('  light: in = out. It only arrives later, by %.1e s on the way across, no loss below pair making' % (K*5990/c))
