"""50-digit check of light_on_kelvin.py, and the shadow: D4's 24 links seen without the fourth direction."""
from mpmath import mp, mpf, matrix, eigh, sqrt, expj, identify
import itertools
from fractions import Fraction as F
from collections import Counter
mp.dps = 60
H = F(1, 2)
hexv = [(H, H, H), (H, H, -H), (H, -H, H), (H, -H, -H)]; sqv = [(F(1), F(0), F(0)), (F(0), F(1), F(0)), (F(0), F(0), F(1))]; V = hexv+sqv
neg = lambda d: tuple(-a for a in d); add = lambda a, b: tuple(p+q for p, q in zip(a, b)); O = (F(0),)*3
def link(d): return (V.index(d), 1, O) if d in V else (V.index(neg(d)), -1, d)
loops = []
for ax in range(3):
    e = sqv[ax]
    for s in itertools.product((-H, H), repeat=2):
        v = list(s); v.insert(ax, H); v = tuple(v); lp = []
        for start, d, sg in ((O, v, 1), (v, add(e, neg(v)), 1), (O, e, -1)): i, q, sh = link(d); lp.append((i, sg*q, add(start, sh)))
        loops.append(lp)
def lag(d, r, h=mpf(10)**-9):
    n = sqrt(sum(mpf(a)**2 for a in d)); k = [h*a/n for a in d]; K = matrix(12, 7); C = [mpf(r)]*4+[mpf(1)]*3
    for q, lp in enumerate(loops):
        for i, sg, p in lp: K[q, i] += sg*expj(sum(mpf(a.numerator)/a.denominator*b for a, b in zip(p, k)))/sqrt(C[i])
    w = eigh(K.H*K, eigvals_only=True); c2 = 1/(2*(1+mpf(r))); return [(c2-w[j]/h**2)/h**2/c2 for j in (1, 2)]
for r in (2, 3):
    print(f'six-sided over square = {r}: next-order term over pace^2 (step = edge of the cube)')
    for d in ((1, 0, 0), (1, 1, 0), (1, 1, 1), (1, 2, 3), (2, -3, 7), (5, 1, -4)):
        a, b = lag(d, r); print('  along', d, mp.nstr(a, 16), mp.nstr(b, 16), ' ', [str(F(str(mp.nstr(q, 25))).limit_denominator(5000)) for q in (a, b)] if d in ((1, 0, 0), (1, 1, 0), (1, 1, 1)) or r == 2 else '')
print('D4, 24 links (whole and half quaternions), seen without the fourth direction:')
D4 = [tuple(F(s) if i == j else F(0) for j in range(4)) for i in range(4) for s in (1, -1)]+[tuple(p) for p in itertools.product((H, -H), repeat=4)]
c = Counter(tuple(abs(x) for x in v[:3]) for v in D4); s = Counter(v[:3] for v in D4)
print('  shadows on a six-sided-wall link:', {s[v] for v in s if all(abs(x) == H for x in v)}, 'each; on a square-wall link:', {s[v] for v in s if sorted(map(abs, v)) == [0, 0, 1]}, 'each; straight up and down:', s[O])
D4b = [v for v in itertools.product((-1, 0, 1), repeat=4) if sum(map(abs, v)) == 2]; s = Counter(v[:3] for v in D4b)
print('  the same 24 links seen from the other side: straight links of cubes', {s[v] for v in s if sum(map(abs, v)) == 1}, 'each, face diagonals', {s[v] for v in s if sum(map(abs, v)) == 2}, 'each')
