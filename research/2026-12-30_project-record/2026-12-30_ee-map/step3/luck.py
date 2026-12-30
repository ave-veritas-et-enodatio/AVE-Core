"""Step 3, the luck tests A to F of frozen-list.md. Dice against published relations. No try, no energy moved."""
import numpy as np, itertools, math
from fractions import Fraction
rng = np.random.default_rng(20261230)
me, mm, mt, dt = 0.51099895069, 105.6583755, 1776.93, 0.09
def K(a, b, c, s=(1,1,1)): return (a+b+c)/(s[0]*np.sqrt(a)+s[1]*np.sqrt(b)+s[2]*np.sqrt(c))**2
k = K(me, mm, mt); w = max(abs(2/3-k), abs(K(me, mm, mt+dt)-k))
F = np.array(sorted({float(Fraction(a, b)) for b in range(1, 13) for a in range(1, b+1)}))
def near(x):
    i = np.clip(np.searchsorted(F, x), 1, len(F)-1); return np.minimum(abs(x-F[i-1]), abs(x-F[i]))
print('closeness of the ring: %.2e; %d fractions with denominators up to 12' % (w, len(F)))
# A
n = 2_000_000; m = np.exp(rng.uniform(np.log(0.1), np.log(1e4), (n, 3))); KK = K(*m.T)
G = F[F >= 1/3-1e-12]; p1 = np.mean(np.min(abs(KK[:400000, None]-G[None, :]), 1) < w); p0 = np.mean(abs(KK-2/3) < w)
print('A. one formula and one fraction fixed beforehand: %.1e. One formula, any of %d fractions: %.1e. 1,000 such formulas tried: %.2f' % (p0, len(G), p1, 1-(1-p1)**1000))
# B
pw = [0.25, 1/3, 0.5, 2/3, 0.75, 1.0, 1.5, 2.0, 3.0, 4.0]
signs = [(1,1,1), (-1,1,1), (1,-1,1), (1,1,-1)]
def family(M):
    """all formulas: yields (name, values)"""
    P = {p: M**p for p in pw}
    for q, p in itertools.combinations(pw, 2):
        up = P[p].sum(1)
        for s in signs:
            dn = abs((P[q]*np.array(s)).sum(1)); R = up**(1/p)/dn**(1/q)
            vers = {'1': R}
            if p != 1: vers['p'] = R**p
            if q != 1: vers['q'] = R**q
            for v, x in vers.items(): yield (round(p,3), round(q,3), s, v), x
real = np.array([[me, mm, mt]]); real2 = np.array([[me, mm, mt+dt]])
nf = 0; hits = []; soft = []
vals2 = {n_: x[0] for n_, x in family(real2)}
for name, x in family(real):
    nf += 1; d = near(x)[0]; e = abs(vals2[name]-x[0])
    if d < w: hits.append((name, x[0], F[np.argmin(abs(F-x[0]))], d))
    if d < max(e, 1e-15) and x[0] < 1+1e-9: soft.append((name, x[0], F[np.argmin(abs(F-x[0]))], d, e))
print('B. %d formulas x %d fractions. The real three weights give %d hit(s) as close as the ring:' % (nf, len(F), len(hits)))
for h in hits: print('     powers %s over %s, signs %s, version %s: %.7f near %.5f' % (h[0][0], h[0][1], h[0][2], h[0][3], h[1], h[2]))
print('   within their own reading\'s uncertainty: %d' % len(soft)); [print('     ', s_[0], '%.7f near %.5f, off %.1e, uncertainty %.1e' % s_[1:]) for s_ in soft]
nd = 60000; M = m[:nd]; tot = np.zeros(nd); plain = np.zeros(nd)
for name, x in family(M):
    h = near(x) < w; tot += h
    if name[2] == (1,1,1): plain += h
print('   dice: %.3f hits on average, at least one in %.3f of all throws. Plus signs only (%d formulas): %.3f, at least one in %.3f' % (tot.mean(), np.mean(tot > 0), nf//4, plain.mean(), np.mean(plain > 0)))
# C
own = dict(u=2.16, d=4.70, s=92.9, c=1272.9, b=4186., t=172600.)
mz = dict(u=1.38, d=2.82, s=57., c=638., b=2860., t=172100.)
def count(q, tol=0.01):
    out = []
    for tr in itertools.combinations(sorted(q, key=q.get), 3):
        for s in signs:
            x = K(*[q[a] for a in tr], s=s)
            if abs(x*1.5-1) < tol: out.append((''.join(tr), s, round(float(x), 4)))
    return out
for nm, q in (('own rates', own), ('one common rate, the Z\'s', mz)): c = count(q); print('C. quark triples within 1 %% of 2/3, %s: %d of 80: %s' % (nm, len(c), c))
nd = 20000; Q = np.sort(np.exp(rng.uniform(np.log(1.), np.log(2e5), (nd, 6))), 1); c = np.zeros(nd)
for tr in itertools.combinations(range(6), 3):
    for s in signs: c += abs(K(Q[:, tr[0]], Q[:, tr[1]], Q[:, tr[2]], s=s)*1.5-1) < 0.01
print('   dice with six weights: %.2f on average; as many as the quarks have at their own rates in %.2f of throws' % (c.mean(), np.mean(c >= len(count(own)))))
# D
tau = 1776.969; barut = lambda N: me*(1+1.5*137.036*sum(i**4 for i in range(N+1)))
print('D. Barut 1979: muon %.2f, tau %.1f MeV, today %.0f uncertainties off. In 1982 the tau read 1784.2 +- 3.2: Barut %.1f and the ring %.1f uncertainties off' % (barut(1), barut(2), (barut(2)-mt)/dt, (barut(2)-1784.2)/3.2, (tau-1784.2)/3.2))
one = 0.18/20; print('   a wrong rule spread evenly within 10 MeV of the old reading lands within 0.09 of today\'s: %.4f. 2 such rules: %.3f, 10: %.3f, 100: %.2f' % (one, 1-(1-one)**2, 1-(1-one)**10, 1-(1-one)**100))
# E
ang = dict(first=0.22431, second=0.0407, third=0.00389)
def combos(q):
    for (a, b) in (('d','s'), ('s','b'), ('d','b'), ('u','c'), ('c','t'), ('u','t')):
        r = q[a]/q[b]
        for p in (0.25, 1/3, 0.5, 2/3, 1.0, 1.5):
            x = r**p
            for kind in ('sine', 'tangent'):
                y = x if kind == 'sine' else x/np.sqrt(1+x*x)
                for an, v in ang.items(): yield (a+'/'+b, round(p, 3), kind, an), y/v-1
c3 = dict(combos(own))[('d/s', 0.5, 'tangent', 'first')]; close = abs(c3)
real_h = [(n_, round(100*float(x), 1)) for n_, x in combos(own) if abs(x) <= close+1e-12]
print('E. candidate 3 lands %.1f %% off. As close among the 216: %d: %s' % (100*c3, len(real_h), real_h))
nd = 40000; W = np.exp(rng.uniform(np.log(1.), np.log(2e5), (nd, 6))); D = np.sort(W[:, :3], 1); U = np.sort(W[:, 3:], 1)
q = dict(d=D[:, 0], s=D[:, 1], b=D[:, 2], u=U[:, 0], c=U[:, 1], t=U[:, 2]); cnt = sum((abs(x) <= close).astype(int) for _, x in combos(q))
print('   dice: %.2f on average, at least one in %.2f of throws' % (cnt.mean(), np.mean(cnt > 0)))
# F
s13, ds13 = 0.02248, 0.00057; t1 = 1-2/(3*(1-s13)); off = (t1-0.3036)/0.0064
one = 2*abs(t1-0.3036)/0.25; print('F. candidate 4: %.4f, %.2f uncertainties off. One pattern thrown evenly between 0.25 and 0.5 lands as close: %.3f; one of eight: %.2f' % (t1, off, one, 1-(1-one)**8))
print('\n=== added after the freeze (18:34Z, see after-the-freeze.md) ===')
from scipy.optimize import brentq
def R(t, p, q): v = np.array([me, mm, t]); return (v**p).sum()**(1/p)/(v**q).sum()**(1/q)
t2 = brentq(lambda t: R(t, 3, .75)-6/7, 1500, 2100); print('the second hit: powers 3 and 3/4, fraction 6/7: it gives the tau %.3f MeV, the ring gives %.3f, read %.2f +- %.2f. Nobody proposes it' % (t2, brentq(lambda t: R(t, 1, .5)-2/3, 1500, 2100), mt, dt))
F1 = F[F < 1-1e-9]
def near1(x):
    i = np.clip(np.searchsorted(F1, x), 1, len(F1)-1); return np.minimum(abs(x-F1[i-1]), abs(x-F1[i]))
nd = 60000; tot = np.zeros(nd)
for name, x in family(M):
    if name[2] == (1,1,1): tot += near1(x) < w
print('dice, plus signs only and without the trivial fraction 1: at least one hit in %.3f of throws, average %.2f' % (np.mean(tot > 0), tot.mean()))
lt = np.exp(rng.uniform(np.log(200.), np.log(2e4), nd)); Mt = np.stack([np.full(nd, me), np.full(nd, mm), lt], 1); tot = np.zeros(nd)
for name, x in family(Mt): tot += near1(x) < w
print('dice on the tau alone, electron and muon as they are, tau between 200 MeV and 20 GeV: at least one hit in %.3f of throws' % np.mean(tot > 0))
tot = np.zeros(nd)
for name, x in family(Mt):
    if name[2] == (1,1,1): tot += near1(x) < w
print('   the same, plus signs only: %.3f' % np.mean(tot > 0))
b0 = -math.log2(p0); fam = math.log2(nf*len(F)); print('in yes-or-no questions: knowing the tau this well is worth %.1f; picking one of %d formulas and %d fractions costs %.1f; left over %.1f' % (b0, nf, len(F), fam, b0-fam))
print('simplest corner of the family, powers 1/2, 1, 2, plus signs, fractions 1/3 1/2 2/3 3/4: %d combinations, %.1f questions, left over %.1f' % (8*4, math.log2(32), b0-5))
print('D for more rules:', ', '.join('%d: %.3f' % (n_, 1-(1-0.18/20)**n_) for n_ in (5, 10, 30, 100)))
print('E. candidate 3 with the SINE (another relation, not on the list): %.4f against 0.2243(8)' % math.sqrt(4.70/92.9))
pat = dict(hexagonal=.25, golden=1/(1+((1+5**.5)/2)**2), forty_five_less_the_quark_angle=math.sin(math.radians(45)-math.asin(.22431))**2, alpha_mode=t1, tri_bimaximal=1/3, common_mode=1/(3*(1-s13)), golden_second=1-((1+5**.5)/4)**2, bimaximal=.5)
print('F. eight patterns and how far each is from JUNO, in uncertainties:', {a: (round(b, 4), round((b-.3036)/.0064, 1)) for a, b in pat.items()})
print('ten circuits, eight fractions: at least one lands on 2/3 with a chance of %.2f' % (1-(7/8)**10))
