"""Counter-case to "one kind of link can't hide which way the rows run in 3 directions": let the one kind of link reach further than the nearest neighbors.
On cubes, centered cubes and stacked oranges only one sum decides at the fourth order: S4 = sum of (x^4+y^4+z^4 - 3/5 r^4) over the links.
1) one length at a time (all links of that length), 2) one length AND one symmetry class at a time (a,b,c with all signs and orders). Exact whole numbers throughout.
3) Kelvin's own two kinds of link: through the 8 six-sided walls and the 6 squares. What ratio hides the directions, and what does area over gap give?"""
from collections import defaultdict
from fractions import Fraction as F
import math
N = 60                                   # longest coordinate looked at
S = {'cubes': defaultdict(lambda: [0, 0]), 'centered cubes': defaultdict(lambda: [0, 0]), 'stacked oranges': defaultdict(lambda: [0, 0])}
cls = []                                 # classes that hide it alone
for a in range(0, N+1):
    for b in range(0, a+1):
        for c in range(0, b+1):
            r2 = a*a+b*b+c*c
            if r2 == 0 or r2 > N*N: continue
            m = (6 if a != b and b != c else 1 if a == b == c else 3)*2**sum(x > 0 for x in (a, b, c))
            s = 5*(a**4+b**4+c**4)-3*r2*r2
            if s == 0: cls.append((a, b, c))
            kinds = ['cubes']
            if (a+b+c) % 2 == 0: kinds.append('stacked oranges')
            if a % 2 == b % 2 == c % 2: kinds.append('centered cubes')
            for k in kinds: S[k][r2][0] += m; S[k][r2][1] += m*s
print('symmetry classes (a,b,c) up to', N, 'that hide the directions alone:', cls if cls else 'none')
for k, d in S.items():
    z = [(r2, v[0]) for r2, v in sorted(d.items()) if v[1] == 0]
    print(f'{k}: {len(d)} lengths up to {N} looked at, lengths squared where all links of that length together hide it: {z[:12] if z else "none"}')
# 3) Kelvin
six, sq = (F(1, 2),)*3, (F(1), F(0), F(0))
g = lambda v: 5*sum(x**4 for x in v)-3*sum(x*x for x in v)**2
need = -F(6)*g(sq)/(F(8)*g(six))
e = 1.0                                  # edge of Kelvin's voxel
A6, A4, g6, g4 = 1.5*math.sqrt(3)*e*e, e*e, math.sqrt(6)*e, 2*math.sqrt(2)*e
print("Kelvin's foam: links through six-sided walls over links through squares must be", need, '; area over gap gives', (A6/g6)/(A4/g4))
import numpy as np, itertools
rng = np.random.default_rng(1); U = rng.normal(size=(40000, 3)); U /= np.linalg.norm(U, axis=1)[:, None]; U = np.vstack([U, np.eye(3), np.ones((1, 3))/3**.5, np.array([[1, 1, 0]])/2**.5])
V6 = np.array(list(itertools.product((-.5, .5), repeat=3))); V4 = np.vstack([np.eye(3), -np.eye(3)])
def spread(w6, w4, p):
    s = w6*(np.abs(U@V6.T)**p).sum(1)+w4*(np.abs(U@V4.T)**p).sum(1); return (s.max()-s.min())/s.mean()
for w in (1, 2, 3): print(f'  ratio {w}: spread at the first step {spread(w, 1, 4):.3f}, at the next {spread(w, 1, 6):.3f}  (order 2 as a check: {spread(w, 1, 2):.1e})')
# 4) same length and same strength, but links that aren't all alike by symmetry: any choice of whole classes of one length whose sums cancel?
from itertools import combinations
def classes(r2, kind):
    out = []
    R = math.isqrt(r2)
    for a in range(0, R+1):
        for b in range(0, a+1):
            c2 = r2-a*a-b*b
            if c2 < 0 or c2 > b*b: continue
            c = math.isqrt(c2)
            if c*c != c2: continue
            if kind == 'stacked oranges' and (a+b+c) % 2: continue
            if kind == 'centered cubes' and not (a % 2 == b % 2 == c % 2): continue
            m = (6 if a != b and b != c else 1 if a == b == c else 3)*2**sum(x > 0 for x in (a, b, c))
            out.append(((a, b, c), m, m*(5*(a**4+b**4+c**4)-3*r2*r2)))
    return out
for k in S:
    hit = None
    for r2 in range(1, 2001):
        C = classes(r2, k)
        for q in range(2, min(4, len(C))+1):
            for pick in combinations(C, q):
                if sum(p[2] for p in pick) == 0: hit = (r2, [p[0] for p in pick], sum(p[1] for p in pick)); break
            if hit: break
        if hit: break
    print(k, '- shortest mix of classes of ONE length, all links equally strong, that hides it:', f'length squared {hit[0]} (length {hit[0]**.5:.2f} in half steps for centered cubes and oranges, steps for cubes), classes {hit[1]}, {hit[2]} links' if hit else 'none up to length squared 2000 with up to four classes')
