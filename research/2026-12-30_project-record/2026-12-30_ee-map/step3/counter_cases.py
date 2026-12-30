"""Step 3, the counter-cases a to e of frozen-list.md. No try, no energy moved.
CORRECTED 19:10Z, one printed line under d. Light's load under b is first order only: summed up it's 226 to 228 uncertainties, see after_check.py."""
import numpy as np, math, itertools
from math import sqrt, pi, cos, sin, radians, degrees, log, comb
rng = np.random.default_rng(7)
K = lambda m, s=(1,1,1): sum(m)/sum(a*sqrt(x) for a, x in zip(s, m))**2
print('=== a. "The quarks don\'t obey the ring"')
own = dict(d=4.70, s=92.9, b=4186., u=2.16, c=1272.9, t=172600.); mz = dict(u=1.38, d=2.82, s=57., c=638., b=2860., t=172100.)   # MZ: arXiv 1112.3112
for nm, q in (('own rates', own), ('the Z\'s rate', mz)):
    for tr in ('dsb', 'uct'):
        m = [q[x] for x in tr]; r = {str(s): round(K(m, s), 3) for s in ((1,1,1), (-1,1,1), (1,-1,1), (1,1,-1))}; print('   %-13s %s %s; inside out %.4f' % (nm, tr, r, K([1/x for x in m])))
# inside out, down kinds at one rate, today's light weights: strange/down and bottom/strange (FLAG 2024: 53.94(12) from its page as used on the grid)
n = 200000; sd = rng.normal(27.33, .16/1.645, n)*(1+rng.normal(.462, .02/1.645, n))/2; bs = rng.normal(53.94, 0.12, n)
kk = (sd*bs+bs+1)/(np.sqrt(sd*bs)+np.sqrt(bs)+1)**2     # weights 1/d : 1/s : 1/b = sd*bs : bs : 1
print('   down kinds inside out, from the two ratios strange/down %.2f and bottom/strange 53.94(12): %.5f +- %.5f, so %.1f uncertainties from 2/3 (Rivero, June 2026; found by a search, after the plan page)' % (sd.mean(), kk.mean(), kk.std(), (kk.mean()-2/3)/kk.std()))
def Z(nn, th): return sum(sqrt(comb(nn, j))*np.cos((2*j-nn)/2*th) for j in range(nn+1))/2**(nn/2)
d = np.linspace(0, 120, 120000, endpoint=False); curves = {}
for nn in (2, 4, 6):
    v = np.sort(np.array([Z(nn, np.radians(d+120*k)) for k in range(3)])**2, 0); curves[nn] = (v[0]/v[2], v[1]/v[2])
def best(a, b, nn):
    r1, r2 = curves[nn]; s = np.where(np.sign(r1[1:]-a) != np.sign(r1[:-1]-a))[0]; return min(abs(np.log(r2[s]/b))) if len(s) else 99.
for lab, w in (('down', (mz['d'], mz['s'], mz['b'])), ('up', (mz['u'], mz['c'], mz['t']))): print('   more half turns round the ring, %s kinds: with the lightest right, the middle one is off by' % lab, {nn: '%.0f %%' % (100*(math.exp(best(w[0]/w[2], w[1]/w[2], nn))-1)) for nn in curves})
hit = 0; T = 1500
for _ in range(T):
    ok = False
    for kind in range(2):
        x = np.sort(np.exp(rng.uniform(log(1.), log(2e5), 3))); ok |= any(best(x[0]/x[2], x[1]/x[2], nn) < 0.065 for nn in (2, 4, 6))
    hit += ok
print('   dice with two triples and these three circuits come within 7 %% in %.2f of throws' % (hit/T))
print('\n=== b. "Light\'s load spoils any reason at the grain"')
al = 1/137.036; me, mm, mt, dt = .51099895, 105.6583755, 1776.93, .09
def ld(m, mu, k=1.): return m*(1-(al/pi)*(1+.75*log(mu*mu/m/m))*k)
mu = 197.327/1e-16
for k in (1, .5, .1, .01, .006, 0): kk = K([ld(m, mu, k) for m in (me, mm, mt)]); print('   a bucking coil that takes out %5.1f %% of the load: ratio off 2/3 by %+.1e, %.1f uncertainties of the tau' % (100*(1-k), kk-2/3, (kk-2/3)/5.08e-6))
same = [m*(1-.05) for m in (me, mm, mt)]; print('   a load alike on all three, say 5 %%: ratio %.7f, untouched' % K(same))
print('\n=== c. "Nothing sets the twist"')
dl = np.radians(np.linspace(0, 120, 1201)); 
print('   three alike coils: every energy depends on the twist through cos(3 x twist) only. One such term rests at %s degrees, where two of the three weigh the same' % [0, 60])
for d0 in (0, 60): m = np.sort([(1+sqrt(2)*cos(radians(d0+120*j)))**2 for j in range(3)]); print('      twist %d: %s' % (d0, np.round(m/m.sum(), 4)))
c3 = cos(radians(3*12.7325)); print('   a second term, cos(6 x twist), holds any twist: rest at cos(3 x twist) = -c1/(4 c2). Ours is %.4f, so c1/c2 = %.3f: a dial again' % (c3, -4*c3))
v = [(1+sqrt(2)*cos(2/9+2*pi*k/3))**2 for k in range(3)]; v = np.sort(v); print('   the published 2/9 of a radian: told the electron, it gives the muon %.5f, read 105.6583755(23): %.0f uncertainties' % (me*v[1]/v[0], (me*v[1]/v[0]-mm)/2.3e-6))
print('\n=== d. "Candidate 2 can\'t be tested"')
d21, d31 = 7.388e-5, 2.511e-3; S = lambda x: x+sqrt(x*x+d21)+sqrt(x*x+d31)
print('   sum of the three: ring %.5f, weightless %.5f eV. To tell them apart at two uncertainties a reading must be good to %.5f eV; the best planned aim for 0.01 to 0.02' % (S(3.585e-4), S(0), (S(3.585e-4)-S(0))/2))
from scipy.optimize import brentq
def sol(r):
    f = lambda x: K((x, sqrt(x*x+r), sqrt(x*x+1)), (-1,1,1))-2/3
    try: return brentq(f, 1e-9, .5)
    except ValueError: return None
rs = np.linspace(.005, .99, 198); ok = [r for r in rs if sol(r) is not None]; print('   a lightest weight exists for any ratio of the two spacings from %.3f to %.3f (read: %.4f), so finding one says nothing' % (min(ok), max(ok), d21/d31))
print('   CORRECTED 19:10Z (this line used to say that it dies if the third line is the lowest; typed by me, never summed): in that order ring.py and after_check.py find a solution, lightest 0.0029 eV, 0.10 eV in all.')
print('   So it CAN fail: in the usual order a sum read clearly above 0.06 eV kills it. No reading now planned is fine enough to confirm it')
print('\n=== e. "Three ports, so three families"')
def haar(n):
    a = rng.normal(size=(n, n))+1j*rng.normal(size=(n, n)); q, r = np.linalg.qr(a); return q*(np.diag(r)/abs(np.diag(r)))
print('   two ports, no loss: |there| - |back| at most %.0e in 1,000 random boxes. No one-way door' % max(abs(abs(u[0,1])-abs(u[1,0])) for u in (haar(2) for _ in range(1000))))
print('   three ports, no loss: up to %.2f, and a circulator has 1' % max(abs(abs(u[0,1])-abs(u[1,0])) for u in (haar(3) for _ in range(1000))))
print('   two ports with a resistor inside do it, too: diag loss makes S = [[0, 0], [1, 0]] allowed, the energy goes to heat')
for n in range(1, 7): print('   %d coils, all tied: meshes (Kirchhoff) %d, one-way turns that can\'t be undone (Kobayashi, Maskawa) %d' % (n, n*(n-1)//2-n+1, (n-1)*(n-2)//2))
H = lambda w: np.array([[0, 1, np.exp(1j*w)], [1, 0, 1], [np.exp(-1j*w), 1, 0]])
for w_ in (0, 38.1975): print('   ring of three alike coils with %5.1f degrees of one-way twist in all: modes %s' % (w_, np.round(np.linalg.eigvalsh(H(radians(w_))), 4)))
