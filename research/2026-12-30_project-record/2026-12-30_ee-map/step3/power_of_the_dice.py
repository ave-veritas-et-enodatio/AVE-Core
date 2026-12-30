"""Added after the freeze, on the audit's early word of 18:50Z: could test B of luck.py have told a TRUE ring from a lucky one?
Same family (504 formulas), same dice as luck.py. No try, no energy moved."""
import numpy as np, itertools
from fractions import Fraction
rng = np.random.default_rng(20261231)
me, mm, mt, dt = 0.51099895069, 105.6583755, 1776.93, 0.09
def K(a, b, c): return (a+b+c)/(np.sqrt(a)+np.sqrt(b)+np.sqrt(c))**2
from scipy.optimize import brentq
t0 = brentq(lambda t: K(me, mm, t)-2/3, 1500, 2100)
w_real = max(abs(2/3-K(me, mm, mt)), abs(K(me, mm, mt+dt)-K(me, mm, mt)))
w_true = abs(K(me, mm, t0+dt)-K(me, mm, t0))           # a ring that is exactly true, read as sharply as today
F = np.array(sorted({float(Fraction(a, b)) for b in range(1, 13) for a in range(1, b+1)})); F1 = F[F < 1-1e-9]
def near(x, G):
    i = np.clip(np.searchsorted(G, x), 1, len(G)-1); return np.minimum(abs(x-G[i-1]), abs(x-G[i]))
pw = [0.25, 1/3, 0.5, 2/3, 0.75, 1.0, 1.5, 2.0, 3.0, 4.0]; signs = [(1,1,1), (-1,1,1), (1,-1,1), (1,1,-1)]
def family(M):
    P = {p: M**p for p in pw}
    for q, p in itertools.combinations(pw, 2):
        up = P[p].sum(1)
        for s in signs:
            R = up**(1/p)/abs((P[q]*np.array(s)).sum(1))**(1/q)
            yield s, R
            if p != 1: yield s, R**p
            if q != 1: yield s, R**q
n = 60000
M3 = np.exp(rng.uniform(np.log(0.1), np.log(1e4), (n, 3)))
lt = np.exp(rng.uniform(np.log(200.), np.log(2e4), n)); M1 = np.stack([np.full(n, me), np.full(n, mm), lt], 1)
sharp = [1, 2, 5, 10, 20, 50]
print('closeness of the real ring %.2e, of an exactly true ring read as sharply as today %.2e; its tau %.3f MeV' % (w_real, w_true, t0))
print('share of throws with at least one hit (504 formulas; "plus" = 126 with plus signs only):')
for nm, M in (('all three weights thrown', M3), ('the tau alone thrown', M1)):
    best = {('all', 'with 1'): np.full(n, 9.), ('all', 'without 1'): np.full(n, 9.), ('plus', 'with 1'): np.full(n, 9.), ('plus', 'without 1'): np.full(n, 9.)}
    for s, x in family(M):
        a, b = near(x, F), near(x, F1)
        np.minimum(best['all', 'with 1'], a, out=best['all', 'with 1']); np.minimum(best['all', 'without 1'], b, out=best['all', 'without 1'])
        if s == (1,1,1): np.minimum(best['plus', 'with 1'], a, out=best['plus', 'with 1']); np.minimum(best['plus', 'without 1'], b, out=best['plus', 'without 1'])
    for k, d in best.items():
        ps = [np.mean(d < w_true/f) for f in sharp]
        need = next((f for f in np.geomspace(1, 1e4, 400) if np.mean(d < w_true/f) < 0.01), None)
        print('  %-26s %-4s %-9s real %.3f | true ring, tau read x1, x2, x5, x10, x20, x50 sharper: %s | under 1 in 100 from %s' % (nm, k[0], k[1], np.mean(d < w_real), ', '.join('%.3f' % p for p in ps), 'x%.1f (tau to +- %.3f MeV)' % (need, dt/need) if need else 'never up to x10,000'))
