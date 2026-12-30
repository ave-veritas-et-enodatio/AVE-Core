"""Step 3, my own rework of the numbers in the audit's check (independent-audit/step3-fewer-settings-2026-12-30/CHECK.md), 2026-12-30, 19:10Z.
Made AFTER the freeze, with all numbers known. Published rules against published readings: no try, no energy moved."""
import numpy as np, itertools, math
from math import sqrt, pi, log, cos, sin, atan, asin, acos, degrees, radians, exp, erf, hypot
from fractions import Fraction as Fr
from scipy.optimize import brentq
me, mm, mt, dt = 0.51099895069, 105.6583755, 1776.93, 0.09
K = lambda *m, s=(1,1,1): sum(m)/sum(a*sqrt(x) for a, x in zip(s, m))**2
dk = abs(K(me, mm, mt+dt)-K(me, mm, mt)); tau = brentq(lambda t: K(me, mm, t)-2/3, 1500, 2000)
Phi = lambda x: .5*(1+erf(x/sqrt(2)))

print("=== 1. light's load, summed up instead of cut at first order")
a0 = 1/137.035999
flav = [(me, 1.), (mm, 1.), (2.2, 4/3), (4.7, 1/3), (93., 1/3), (1273., 4/3), (mt, 1.), (4183., 1/3)]   # rest weight, sum of charge^2 x colors. Light quarks enter at 300 MeV
def inv(mu): return 1/a0-sum(2*q/(3*pi)*log(mu/max(m, 300. if m in (2.2, 4.7, 93.) else m)) for m, q in flav if mu > max(m, 300. if m in (2.2, 4.7, 93.) else m))
def share(M, mu, run):
    """what the load takes off between a pattern's own rate M and mu: m(mu)/M"""
    if not run: return (1-a0/pi)*exp(-1.5*a0/pi*log(mu/M))
    x = np.linspace(log(M), log(mu), 4001); y = np.array([1.5/pi/inv(exp(v)) for v in x]); return (1-1/inv(M)/pi)*exp(-np.trapezoid(y, x))
for run, lab in ((False, "light's strength fixed at 1/137"), (True, "light's strength growing with the rate")):
    for mu, nm in ((mt, 'the tau'), (91188., 'the Z'), (197.327/1e-16, 'a voxel of 1e-31 m')):
        a, b, c = me*share(me, mu, run), mm*share(mm, mu, run), mt*share(mt, mu, run); kk = K(a, b, c)
        t = brentq(lambda t: K(a, b, t)-2/3, c*.8, c*1.2); rest = brentq(lambda M: M*share(M, mu, run)-t, mt*.9, mt*1.1) if mu > mt*1.2 else mt*t/c
        print('   %-38s all read at the rate of %-19s off by %+.3f %%, %.0f uncertainties; a ring set there puts the tau %.1f MeV low' % (lab, nm+':', 100*(kk*1.5-1), (kk-2/3)/dk, mt-rest))
a, b, c = (m*share(m, m, False) for m in (me, mm, mt)); print('   each read at its own rate: ratio %.7f, tau %.2f MeV too %s. The load is then one common factor: the weights at rest, written another way' % (K(a, b, c), abs(brentq(lambda t: K(a, b, t)-2/3, 1500, 2000)/(1-a0/pi)-tau), 'high or low'))
vox = 197.327/1e-16; tot = [m*(1-share(m, vox, r)) for r in (False, True) for m in (me, mm, mt)]
print("   light's part of the 1,883.1 MeV if it's counted from a voxel up: %.0f MeV (fixed strength) to %.0f (growing)" % (sum(tot[:3]), sum(tot[3:])))

print('\n=== 2. what a sharper reading would tell. If the ring is luck, the true tau sits anywhere under today\'s 1,776.93 +- 0.09')
for s in (.09, .03, .02, .012, .01):
    e = hypot(dt, s); print('   tau read to +- %.3f MeV: a lucky ring still lands within two uncertainties %.0f %% of the time' % (s, 100*(Phi((tau+2*s-mt)/e)-Phi((tau-2*s-mt)/e))))
print('   history: ring %.3f against 1,784.2 +- 3.2 (Koide, arXiv 1809.00425): %.1f uncertainties; against 1,784 +- 4: %.1f' % (tau, (1784.2-tau)/3.2, (1784-tau)/4))

print('\n=== 3. dice among formulas as simple as the ring (yardsticks picked AFTER seeing the ring, so they flatter it)')
rng = np.random.default_rng(5); n = 400000
M3 = np.exp(rng.uniform(log(.1), log(1e4), (n, 3))); lt = np.exp(rng.uniform(log(200.), log(2e4), n)); M1 = np.stack([np.full(n, me), np.full(n, mm), lt], 1)
def hits(M, pw, den, signs):
    F = np.array(sorted({float(Fr(x, y)) for y in range(2, den+1) for x in range(1, y)})); P = {p: M**p for p in pw}; h = np.zeros(len(M), bool); nf = 0
    for q, p in itertools.combinations(sorted(pw), 2):
        for s in signs:
            R = P[p].sum(1)**(1/p)/abs((P[q]*np.array(s)).sum(1))**(1/q)
            for v in sorted({1., p, q}):
                x = R**v; nf += 1; h |= np.min(abs(x[:, None]-F[None, :]), 1) < dk
    return h.mean(), nf*len(F)
S1, S4 = [(1,1,1)], [(1,1,1), (-1,1,1), (1,-1,1), (1,1,-1)]
for lab, pw, den, s in (('powers 1/2 1 2, fractions up to thirds, plus signs', (.5, 1, 2), 3, S1), ('the same, fractions up to quarters', (.5, 1, 2), 4, S1), ('powers 1/3 1/2 1 2 3, up to quarters, plus signs', (1/3, .5, 1, 2, 3), 4, S1), ('powers 1/2 1 2, up to twelfths, plus signs', (.5, 1, 2), 12, S1), ('powers 1/2 1 2, up to thirds, one root may be turned', (.5, 1, 2), 3, S4)):
    a, N = hits(M3, pw, den, s); b, _ = hits(M1, pw, den, s); print('   %-55s %4d members: 1 in %5.0f (all three thrown), 1 in %5.0f (the tau alone); questions left %.1f' % (lab, N, 1/max(a, 1e-9), 1/max(b, 1e-9), 15.9-math.log2(N)))

print('\n=== 4. the other order of the neutrinos (third line lowest). counter_cases.py had a typed line "it dies if the third line is the lowest". WRONG')
d21 = 7.388e-5                                                     # JUNO. The larger spacing is taken as in the usual order (NuFIT 6.1), and 1 % less to see if it matters
for d32 in (2.511e-3, 2.486e-3):
    f = lambda x: K(x, sqrt(x*x+d32-d21), sqrt(x*x+d32), s=(-1,1,1))-2/3
    xs = np.geomspace(1e-9, .5, 40000); v = np.array([f(x) for x in xs])
    for i in np.where(np.sign(v[1:]) != np.sign(v[:-1]))[0]:
        if abs(v[i]) < 1: x = brentq(f, xs[i], xs[i+1]); print('   lightest root turned over, larger spacing %.3e: lightest %.2e eV, sum %.4f eV' % (d32, x, x+sqrt(x*x+d32-d21)+sqrt(x*x+d32)))
print('   usual order: sum 0.0591 eV; a weightless lightest one gives 0.0587. Read from the sky: under 0.0592, or under 0.166 if dark energy may change (arXiv 2607.27410)')

print('\n=== 5. the running wave')
A = sum(map(sqrt, (me, mm, tau)))/3; r2 = sqrt(2); d = acos((sqrt(tau)/A-1)/r2); w = lambda dd, sg=1: sorted((A*(1+sg*r2*cos(dd+2*pi*k/3)))**2 for k in range(3))
print('   twist %.4f degrees. Leaving %s MeV; at every second junction, where the same lines point the other way, %s' % (degrees(d), np.round(w(d), 3), np.round(w(d, -1), 0)))
for s in (1, -1): e = w(d+radians(s))[0]; print('   %+d degree: the lightest weighs %.3f MeV, %+.0f %%, %.3f MeV off' % (s, e, 100*(e/me-1), e-me))
print('   one coil goes silent at 15 degrees, so roots taken as sizes hold within 15 of a line, a quarter of all directions (30 of every 120 degrees)')

print('\n=== 6. the passive limit (no root below nought) at each twist')
for t in (0, 12.7324, 15, 30, 60): r = -1/min(cos(radians(t+120*k)) for k in range(3)); print('   twist %7.4f: ratio at most %.4f' % (t, (1+r*r/2)/3))

print('\n=== 7. an exact half and an exact 2/9 of a radian')
v = sorted((1+r2*cos(2/9+2*pi*k/3))**2 for k in range(3)); print('   told the electron, the muon comes out %.5f: off by %.1e, or %.0f uncertainties' % (me*v[1]/v[0], me*v[1]/v[0]/mm-1, (me*v[1]/v[0]-mm)/2.3e-6))

print('\n=== 8. the quark rule: tangent = root of (down / strange), by source')
V, dV = .22431, .00085; T = (1-V*V)/(V*V); dT = T*2*dV/V/(1-V*V); print('   the reading asks for strange over down = %.2f +- %.2f' % (T, dT))
z = 1.645; src = {'tables, 92.9(7) over 4.70(7), 90 %%': (92.9/4.70, 92.9/4.70*hypot(.7/z/92.9, .07/z/4.70)), 'tables, over the two ratios': (27.33*1.462/2, 27.33*1.462/2*hypot(.16/z/27.33, .02/z/1.462)), 'grids, four kinds of quarks (FLAG 2024)': (27.227*1.465/2, 27.227*1.465/2*hypot(.081/27.227, .024/1.465)), 'grids, three kinds': (27.42*1.485/2, 27.42*1.485/2*hypot(.12/27.42, .019/1.485))}
S, Q, dQ = 27.227, 22.1, .7; du = (S*S-1)/(2*Q*Q); src['eta decays, Q = 22.1(7) (arXiv 1807.11937)'] = (S/(1+du/2), S/(1+du/2)*(du*dQ/Q)/(1+du/2))
for k, (x, dx) in src.items(): print('   %-46s %.2f +- %.2f: sine %.4f, %.1f uncertainties off' % (k.replace('%%', '%'), x, dx, sin(atan(1/sqrt(x))), abs(x-T)/hypot(dx, dT)))
s0 = sin(atan(sqrt(4.70/92.9))); print('   sine %.4f against %.4f: %.1f %% low. By door: kaons to a muon %.1f, to a pion %.1f' % (s0, V, 100*(1-s0/V), (.2253-s0)/hypot(.0011, .0005), (.2233-s0)/hypot(.0011, .0005)))
for nm, uc in (('up/charm at the Z\'s rate, 1.38/638', 1.38/638), ('up/charm by the tables at 2 GeV, 2.16/1090', 2.16/1090)):
    b = sin(atan(sqrt(uc))); print('   a second missing spring among the up quarks (%s), turn 90 degrees: first angle %.4f; second over third column reading %.4f against 0.0956 +- 0.0050: %.1f uncertainties' % (nm, sqrt(s0**2*(1-b*b)+(1-s0*s0)*b*b), sqrt(uc), (.0956-sqrt(uc))/.0050))
print('   and |Vtd/Vts| = %.4f against 0.207 +- 0.003: %.1f uncertainties' % (sqrt(4.70/92.9), (sqrt(4.70/92.9)-.207)/hypot(.003, .0011)))

print('\n=== 9. the neutrino rule')
x, th, d12 = 1-2/(3*(1-.02248)), .3036, .0064; a1, a2 = (x-th)/d12, (262.5-212)/hypot(26, 4.3); print('   first angle %.4f, %.2f off; the nearest of its turns %.1f off; both this far out by chance: 1 time in %.0f' % (x, a1, a2, 1/exp(-(a1*a1+a2*a2)/2)))
s = .0016; e = hypot(d12, s); p = Phi((x+2*s-th)/e)-Phi((x-2*s-th)/e); print('   JUNO at +- %.4f: a wrong rule still lands within two uncertainties 1 time in %.0f' % (s, 1/p))

print('\n=== 10. how loose is the down quarks\' inside-out reading?')
n = 200000; sd = rng.normal(27.33, .16/z, n)*(1+rng.normal(.462, .02/z, n))/2; bs = rng.normal(53.94, .12, n); kk = (sd*bs+bs+1)/(np.sqrt(sd*bs)+np.sqrt(bs)+1)**2
print('   %.4f +- %.4f, %.1f uncertainties from 2/3; the leptons\' reading is %.0f times tighter' % (kk.mean(), kk.std(), (kk.mean()-2/3)/kk.std(), kk.std()/dk))

print('\n=== 11. the choke: the most power into a resistor behind a coil')
R = np.linspace(.2, 5, 48001); P = R/(R*R+1); i = P.argmax(); print('   at R = %.3f x the coil\'s ohms, so both carry the same volts and the power factor is %.4f. No fraction typed in' % (R[i], R[i]/hypot(R[i], 1)))
