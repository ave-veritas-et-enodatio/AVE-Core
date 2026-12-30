"""A whole proof, small enough to run: no lattice in three directions is denser than stacked oranges (Gauss 1831), in circuit words.
1. Every lattice is a four-node network of six conductances p >= 0 (Selling 1874, Delaunay): shortest step^2 = weakest of the 7 cuts, room^2 = tree sum T.
2. Scale it so that the weakest cut is 1. The allowed networks fill a region with flat sides: p >= 0 (6 sides) and the seven cuts >= 1.
3. T is a determinant of a table that is linear in p, so its cube root is concave (Minkowski). A concave amount is least at a CORNER of such a region.
4. The corners are finite in number. List them all in exact fractions and take the least T.
Then share <= (pi/6)/sqrt(least T)."""
from fractions import Fraction as F
import itertools
PAIRS = list(itertools.combinations(range(4), 2)); CUTS = [(0,), (1,), (2,), (3,), (0, 1), (0, 2), (0, 3)]
cutrow = [[1 if (i in S) != (j in S) else 0 for i, j in PAIRS] for S in CUTS]
sides = [([1 if k == m else 0 for k in range(6)], 0) for m in range(6)]+[(r, 1) for r in cutrow]
TREES = []
for c in itertools.combinations(range(6), 3):
    comp = {n: n for n in range(4)}; ok = True
    for k in c:
        i, j = PAIRS[k]; a, b = comp[i], comp[j]
        if a == b: ok = False; break
        comp = {n: (a if v == b else v) for n, v in comp.items()}
    if ok: TREES.append(c)
def T(p): return sum(p[a]*p[b]*p[c] for a, b, c in TREES)
def solve(rows):
    M = [[F(x) for x in r]+[F(b)] for r, b in rows]; n = 6
    for i in range(n):
        q = next((r for r in range(i, n) if M[r][i] != 0), None)
        if q is None: return None
        M[i], M[q] = M[q], M[i]; d = M[i][i]; M[i] = [x/d for x in M[i]]
        for r in range(n):
            if r != i and M[r][i] != 0: f = M[r][i]; M[r] = [x-f*y for x, y in zip(M[r], M[i])]
    return tuple(M[i][6] for i in range(n))
corners = {}
for six in itertools.combinations(range(13), 6):
    p = solve([sides[s] for s in six])
    if p is None: continue
    if all(sum(a*x for a, x in zip(r, p)) >= b for r, b in sides): corners[p] = T(p)
from collections import Counter
print('spanning trees of the four-node network:', len(TREES)); print('corners of the region:', len(corners))
kinds = Counter()
for p, t in corners.items(): kinds[(t, tuple(sorted(map(str, p))))] += 1
for (t, p), k in sorted(kinds.items()): print('  tree sum', t, ' conductances', p, ' how many alike:', k)
m = min(corners.values()); print('least tree sum =', m, ' so no share above (pi/6)*sqrt(%s) = pi/sqrt(18) = %.16f' % (1/m, 3.141592653589793/6*float(1/m)**0.5))
assert m == F(1, 2)
