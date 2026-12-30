"""Step 6, S2 to S8: the bets on other people's rules, their luck, the ten unwatched parts, and which bets exclude each other. 2026-12-30.
Readings as in step 5 (tests.tsv) and PDG 2026. Frozen list: frozen-list.md."""
import numpy as np
from math import sqrt, erf, pi, cos, sin, log, hypot
from scipy.optimize import brentq
Phi = lambda z: .5*(1+erf(z/sqrt(2)))
def odds(v, dv, now, dnow, plan):
    """truth spread as today's reading; planned reading plan; the rule says v +- dv. Shares of WRONG rules that still stand (within 2) and that get sunk (beyond 3)"""
    s = hypot(plan, dv); t = hypot(dnow, plan)
    P = lambda k: Phi((v+k*s-now)/t)-Phi((v-k*s-now)/t)
    return P(2), 1-P(3)
print('--- B1, the ring, tau')
me, mm = 0.51099895069, 105.6583755
def tau(me, mm):
    f = lambda t: (me+mm+t)/(sqrt(me)+sqrt(mm)+sqrt(t))**2-2/3; return brentq(f, 1500, 2100)
t = tau(me, mm); dt = hypot(tau(me+1.6e-10, mm)-t, tau(me, mm+2.3e-6)-t)
print('  tau %.4f MeV, told numbers move it by %.5f; now 1776.93 +- 0.09, off %.2f' % (t, dt, (t-1776.93)/.09))
for nm, p in (('Super Tau-Charm, 0.012', .012), ('FCC-ee, 0.02', .02), ('BESIII-like, 0.07', .07)):
    a, b = odds(t, dt, 1776.93, .09, p); print('  %-24s wrong rule still stands %.0f %%, is sunk %.0f %%; it stands between %.3f and %.3f' % (nm, 100*a, 100*b, t-2*p, t+2*p))
print('--- neutrino spacings: JUNO 7.388(78)e-5 and 2.509(26)e-3 eV2 (first and THIRD against the first, usual order)')
d21, s21, d31, s31 = 7.388e-5, .078e-5, 2.509e-3, .026e-3
def ring(d21, d31, sign=-1):
    f = lambda m1: (lambda m2, m3: (m1+m2+m3)/(sign*sqrt(m1)+sqrt(m2)+sqrt(m3))**2-2/3)(sqrt(m1*m1+d21), sqrt(m1*m1+d31))
    m1 = brentq(f, 1e-7, 5e-2); return m1, sqrt(m1*m1+d21), sqrt(m1*m1+d31)
def ringIO(d21, d31a, sign=-1):      # other order: third one lightest, d31a = size of its spacing to the first
    f = lambda m3: (lambda m1, m2: (m1+m2+m3)/(sqrt(m1)+sqrt(m2)+sign*sqrt(m3))**2-2/3)(sqrt(m3*m3+d31a), sqrt(m3*m3+d31a+d21))
    g = np.geomspace(1e-7, .2, 4000); v = [f(x) for x in g]
    out = [brentq(f, g[i], g[i+1]) for i in range(len(g)-1) if v[i]*v[i+1] < 0]; return [(m3, sum((m3, sqrt(m3*m3+d31a), sqrt(m3*m3+d31a+d21)))) for m3 in out]
m = ring(d21, d31); S = sum(m); dS = hypot(sum(ring(d21+s21, d31))-S, sum(ring(d21, d31+s31))-S); dm = hypot(ring(d21+s21, d31)[0]-m[0], ring(d21, d31+s31)[0]-m[0])
floor = sqrt(d21)+sqrt(d31); dfl = hypot(s21/(2*sqrt(d21)), s31/(2*sqrt(d31)))
print('  B2 ring, one root turned: lightest %.5f +- %.5f, middle %.5f, heaviest %.5f, sum %.5f +- %.5f eV; least sum any rule can have %.5f +- %.5f' % (m[0], dm, m[1], m[2], S, dS, floor, dfl))
print('  other order (JUNO 2.482e-3): lightest and sum', [(round(a, 5), round(b, 4)) for a, b in ringIO(d21, 2.482e-3)])
print('  sum minus floor %.2f meV; the sky plans +- 15 meV (2412.04959), so the ring and "lightest one weighs nothing" are %.3f of a planned uncertainty apart' % (1e3*(S-floor), (S-floor)/.015))
x = 3-2*sqrt(2); xn = sqrt(d21/d31); dx = xn*.5*hypot(s21/d21, s31/d31)
print('--- B3 root of 2: x = 3-2*root2 = %.6f; read %.5f +- %.5f, off %.2f; spacing over spacing %.6f, read %.6f +- %.6f' % (x, xn, dx, (x-xn)/dx, x*x, d21/d31, d21/d31*hypot(s21/d21, s31/d31)))
print('  told the second spacing it gives the first %.3f +- %.3f e-5, read 7.388 +- 0.078' % (x*x*d31*1e5, x*x*s31*1e5))
for nm, r21, r31 in (('100 days in JUNO\'s plan', .010, .008), ('6 years', .003, .002), ('20 years', .002, .001)):
    p = x*.5*hypot(r21, r31); a, b = odds(x, 0, xn, dx, p); print('  %-24s x to +- %.5f (%.2f %%): wrong rule still stands %.0f %%, sunk %.0f %%' % (nm, p, 100*p/x, 100*a, 100*b))
s13, ds13 = .02248, .00057; th = 1-2/(3*(1-s13)); dth = 2/3/(1-s13)**2*ds13
print('--- B4 alpha mode: first angle %.4f +- %.4f, read 0.3036 +- 0.0064, off %.2f' % (th, dth, (th-.3036)/hypot(dth, .0064)))
a, b = odds(th, dth, .3036, .0064, .0016); print('  JUNO 6 years +- 0.0016: wrong rule still stands %.0f %%, sunk %.0f %%' % (100*a, 100*b))
need = sqrt(((th-.3036)/3)**2-dth**2); print('  3 off if the middle stays and the reading gets to +- %.4f: %.0f live days if it falls with the root of the time (207 so far)' % (need, 207*(.0064/need)**2))
print('--- B5 whole-number tables (2610.28143): lightest 16.77 to 17.22 meV')
for m1 in (.01677, .01722): print('  lightest %.2f meV: sum %.1f meV' % (1e3*m1, 1e3*(m1+sqrt(m1**2+d21)+sqrt(m1**2+d31))))
S5 = .017+sqrt(.017**2+d21)+sqrt(.017**2+d31)
print('  against the sky, +- 15 meV: %.1f from the least sum; +- 10 would be needed for 3' % ((S5-floor)/.015))
print('--- double decay without neutrinos, effective weight for a lightest of 0, 0.4 (ring) and 17 meV (tables), usual order')
s12 = .3036; c13 = 1-s13
for m1 in (0., m[0], .017):
    A = [m1*(1-s12)*c13, sqrt(m1**2+d21)*s12*c13, sqrt(m1**2+d31)*s13]; hi = sum(A); lo = max(0, 2*max(A)-hi); print('  lightest %.2f meV: %.2f to %.2f meV' % (1e3*m1, 1e3*lo, 1e3*hi))
print('  other order, lightest 0: ', end=''); A = [sqrt(2.482e-3)*(1-s12)*c13, sqrt(2.482e-3+d21)*s12*c13]; print('%.1f to %.1f meV' % (1e3*abs(A[0]-A[1]), 1e3*sum(A)))
print('--- C2 muon into electron: the board through the neutrinos\' weights only')
UmU = sqrt(.47*c13)*sqrt(s13); amp = UmU*d31/(80.369e9)**2; print('  share of muons about %.0e (3 x 1/137 / 32 pi times the square of %.1e)' % (3/137.036/(32*pi)*amp**2, amp))
print('  how much heavier a stage a sharper meter reaches (fourth root): Run-1A 2.5e-14 against 7e-13 %.1f times, full 8.4e-17 %.1f times, COMET first phase 1e-15 %.1f' % ((7e-13/2.5e-14)**.25, (7e-13/8.4e-17)**.25, (7e-13/1e-15)**.25))
print('--- S7 the unwatched parts the board has a number for')
al, mmu = 7.2973525643e-3, 105.6583755; GF = 1.1663788e-5; v = (sqrt(2)*GF)**-.5; mH = 125.20
print('  Higgs-electron tie: root2 x weight over %.2f GeV = %.4e' % (v, sqrt(2)*me*1e-3/v))
print('  Higgs\'s pull on itself: %.4f; the top\'s load on it %.1f %%' % (mH**2/(2*v*v), -100*3*172.6**4/(3*pi**2*v*v*mH**2)))
print('  weak part in the electron\'s magnet: 3.05e-14 in print, one loop here %.2e; reading +- 1.3e-13' % (GF*(me*1e-3)**2/(8*sqrt(2)*pi**2)*5/3*(1+.2*(1-4*.2229)**2)))
print('  light\'s first load on the tau\'s magnet: %.6f, whole 0.00117721(5) in print' % (al/(2*pi)))
print('  corner in the muon\'s own decay: rate up by %.3e' % (.6*(mmu/80369.2)**2))
print('--- A8 the atom of a muon and an antimuon')
E = al**2*mmu*1e6/4; print('  weight %.4f MeV less %.1f eV; split %.3f THz at first order (42.33 in print); life of the long one %.3f ps; width of the ground state %.0f fm' % (2*mmu, E, 7/12*al**4*mmu*1e6/4.135667696e-15/1e12, 6*6.582119569e-16/(al**5*mmu*1e6)*1e12, 2*197.3269804/(al*mmu)))
print('--- S8 who excludes whom')
print('  ring %.1f meV against tables 17 meV: both can\'t be true. Ring and root of 2 together: middle over lightest %.2f, heaviest over middle %.3f, so one weight would fix all three' % (1e3*m[0], ring(x*x, 1.)[1]/ring(x*x, 1.)[0], ring(x*x, 1.)[2]/ring(x*x, 1.)[1]))
