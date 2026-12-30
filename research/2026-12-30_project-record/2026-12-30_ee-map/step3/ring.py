"""Step 3, candidate 1 and 2: the ring of three alike coils. Readings: PDG 2026, JUNO 2026, NuFIT 6.1. Frozen list: frozen-list.md.
Published relations against published readings: nothing is worked out from a voxel's parts, so this is no try. Energy: comparing moves none."""
import numpy as np, itertools, math
from math import sqrt, pi, cos, acos, degrees, radians, log
from scipy.optimize import brentq
me, mm, mt, dt = 0.51099895069, 105.6583755, 1776.93, 0.09
K = lambda *m, s=(1,1,1): sum(m)/sum(a*sqrt(x) for a, x in zip(s, m))**2
print('=== 1. the match')
k = K(me, mm, mt); dk = abs(K(me, mm, mt+dt)-k)
tau = brentq(lambda t: K(me, mm, t)-2/3, 1500, 2000)
print('ratio %.7f +- %.7f; 2/3 is %.2f uncertainties away' % (k, dk, (2/3-k)/dk))
print('told electron and muon, the ring gives tau %.3f MeV; read %.2f +- %.2f: %.2f uncertainties, %.1f parts in a million' % (tau, mt, dt, (tau-mt)/dt, (tau/mt-1)*1e6))
v = np.sqrt([me, mm, mt]); A = v.mean(); P0 = 3*A*A; P = (v**2).sum(); Pt = P-P0
print('power books (MeV): total %.2f, common part %.2f, twisted part %.2f; angle on the power triangle %.4f deg, power factor %.6f' % (P, P0, Pt, degrees(math.atan2(sqrt(Pt), sqrt(P0))), sqrt(P0/P)))
print('common over twisted differs from 1 by %.1f +- %.1f parts in a million' % ((P0/Pt-1)*1e6, abs((lambda t: (lambda S, Q: Q/3/(S-Q/3))(me+mm+t, (sqrt(me)+sqrt(mm)+sqrt(t))**2))(mt+dt)-P0/Pt)*1e6))
r = sqrt(2*Pt/P0); d = degrees(acos((v[2]/A-1)/r)); print('twist %.4f deg; the ring goes silent on one coil at 15 deg, and the electron sits %.3f deg from that' % (d, 15-d))
for ds in (0, 5, 10, 12.7324, 14, 15, 20, 30):
    m = np.sort([(1+sqrt(2)*cos(radians(ds+120*j)))**2 for j in range(3)]); print('   twist %7.4f: weights in shares of the total %s' % (ds, np.round(m/m.sum(), 5)))
print('\n=== 2. light\'s load. m(at rate mu) = m [1 - (alpha/pi)(1 + 3/4 ln(mu^2/m^2))], first order')
al = 1/137.036
def load(m, mu): return m*(1-(al/pi)*(1+0.75*log(mu*mu/(m*m))))
def unload(target, mu): return brentq(lambda m: load(m, mu)-target, target*0.8, target*1.4)
for name, mu in (('the muon', 105.66), ('the tau', 1776.93), ('the Z', 91188.), ('10^16 GeV', 1e19), ('a voxel of 1e-31 m', 197.327/1e-16)):
    a, b, c = (load(m, mu) for m in (me, mm, mt)); kk = K(a, b, c)
    t0 = brentq(lambda t: K(a, b, t)-2/3, c*0.8, c*1.2); trest = unload(t0, mu)
    print('   read at the rate of %-20s ratio %.6f = 2/3 x %.5f, %4.0f uncertainties; a ring set there would put the tau at rest at %.2f MeV, %.1f MeV off = %.0f uncertainties' % (name, kk, kk*1.5, (kk-2/3)/dk, trest, trest-mt, (trest-mt)/dt))
print('   (first order in light alone; above the Z the weak lines load all three alike)')
print('   ADDED 19:10Z: that the miss grows with the rate comes from stopping at first order. Summed up it is flat above the tau: 0.17 %, 226 to 228 uncertainties, tau 20 MeV low. See after_check.py')
print('\n=== 3. the quarks on the same ring')
MeV_own = dict(u=2.16, d=4.70, s=92.9, c=1272.9, b=4186., t=172600.)
# at the Z's rate, Xing, Zhang, Zhou (arXiv 1112.3112) table, MeV: central values
MeV_MZ = dict(u=1.38, d=2.82, s=57., c=638., b=2860., t=172100.)
for nm, q in (('own rates', MeV_own), ('all at the rate of the Z', MeV_MZ)):
    for tr in ('dsb', 'uct'):
        m = [q[x] for x in tr]; kk = K(*m); print('   %-26s %s: ratio %.4f, %+.0f %% from 2/3; twisted over common %.3f; inside out %.4f' % (nm, tr, kk, 100*(kk*1.5-1), 3*kk-1, K(*[1/x for x in m])))
print('   leptons inside out %.4f' % K(1/me, 1/mm, 1/mt))
print('\n=== 4. the same ring for neutrinos, one root turned over')
d21, dd21, d31, dd31 = 7.388e-5, 0.078e-5, 2.511e-3, 0.021e-3
def nu(m1, s, d21=d21, d31=d31): return K(m1, sqrt(m1*m1+d21), sqrt(m1*m1+d31), s=(s, 1, 1))
def solve(d21=d21, d31=d31): return brentq(lambda x: nu(x, -1, d21, d31)-2/3, 1e-7, 5e-3)
m1 = solve(); hi = abs(solve(d21+dd21)-m1); hj = abs(solve(d21, d31+dd31)-m1); e = math.hypot(hi, hj)
S = lambda x: x+sqrt(x*x+d21)+sqrt(x*x+d31)
print('   all plus: at most %.4f, so it can\'t be 2/3' % max(nu(x, 1) for x in np.geomspace(1e-9, 1, 4000)))
print('   lightest root turned over: lightest %.3e +- %.1e eV, sum %.5f eV; a weightless one gives %.5f; the difference is %.5f' % (m1, e, S(m1), S(0), S(m1)-S(0)))
other = []
for sg in ((1,-1,1), (1,1,-1)):
    xs = np.geomspace(1e-9, 1, 20000); f = np.array([K(x, sqrt(x*x+d21), sqrt(x*x+d31), s=sg)-2/3 for x in xs]); idx = np.where(np.sign(f[1:]) != np.sign(f[:-1]))[0]
    for i in idx:
        if abs(f[i]) < 1: other.append((sg, xs[i], S(xs[i])))
print('   other signs that reach 2/3 too:', [(s, '%.2e eV' % x, 'sum %.4f' % y) for s, x, y in other])
xs = np.geomspace(1e-9, 1, 20000); f = np.array([K(x, sqrt(x*x+d31-d21), sqrt(x*x+d31), s=(-1,1,1))-2/3 for x in xs]); g = np.array([K(x, sqrt(x*x+d31-d21), sqrt(x*x+d31), s=(1,1,1))-2/3 for x in xs])
print('   the other order, third line lowest: lightest root turned over, solutions at', ['%.2e' % xs[i] for i in np.where(np.sign(f[1:]) != np.sign(f[:-1]))[0] if abs(f[i]) < 1], '; all plus at most %.3f' % (g.max()+2/3))
# readings that could tell: beta decay and double beta
s12, s13 = 0.3036, 0.02248; c13 = 1-s13; Ue = np.array([(1-s12)*c13, s12*c13, s13])
for lab, x in (('ring', m1), ('weightless', 0.)):
    M = np.array([x, sqrt(x*x+d21), sqrt(x*x+d31)]); t = Ue*M
    print('   %-10s beta decay reads %.2f meV; two electrons without neutrinos between %.2f and %.2f meV' % (lab, 1e3*sqrt((Ue*M*M).sum()), 1e3*max(0, 2*t.max()-t.sum()), 1e3*t.sum()))
