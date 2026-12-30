"""Exact check of several_voxels.py: fourth-order perturbation theory for the slowest branch, in whole fractions.
lambda(k) = l2 + l4 + ..., l2 and l4 polynomials in k = (x, y, z). Directions are hidden to the next order only if l4 is a multiple of (x^2+y^2+z^2)^2."""
import sympy as sp, itertools
from fractions import Fraction as F
x, y, z = sp.symbols('x y z', real=True); K = (x, y, z)
def net(pts, deg):
    P = [tuple(F(c) % 1 for c in p) for p in pts]; assert len(set(P)) == len(P); best = None; E = {}
    for i, p in enumerate(P):
        for j, q in enumerate(P):
            for s in itertools.product(range(-2, 3), repeat=3):
                d = tuple(q[a]+s[a]-p[a] for a in range(3)); r = sum(c*c for c in d)
                if r: E.setdefault(r, []).append((i, j, d))
    E = E[min(E)]; n = [sum(1 for e in E if e[0] == i) for i in range(len(P))]; assert set(n) == {deg}, n
    return len(P), E
def series(N, E):
    I = sp.I; fact = [1, 1, 2, 6, 24]; L = [sp.zeros(N, N) for _ in range(5)]
    for i, j, d in E:
        kd = sum(sp.Rational(c.numerator, c.denominator)*k for c, k in zip(d, K)); L[0][i, i] += 1
        for n in range(5): L[n][i, j] -= (I*kd)**n/fact[n]
    J = sp.ones(N, N)/N; G = (L[0]+J).inv()-J; e = sp.ones(N, 1); ex = lambda M: M.applyfunc(sp.expand); m = lambda v: sp.expand(sum(v)/N)
    r1 = ex(L[1]*e); assert m(r1) == 0; x1 = ex(-G*r1); r2 = ex(L[2]*e+L[1]*x1); l2 = m(r2); x2 = ex(-G*r2)
    r3 = ex(L[3]*e+L[2]*x1+L[1]*x2-l2*x1); assert m(r3) == 0; x3 = ex(-G*r3); l4 = m(ex(L[4]*e+L[3]*x1+L[2]*x2+L[1]*x3-l2*x2))
    return sp.factor(l2), sp.expand(l4)
H = lambda s: tuple(F(q) for q in s.split())
S = [(0, 0, 0), (0, F(1, 2), F(1, 2)), (F(1, 2), 0, F(1, 2)), (F(1, 2), F(1, 2), 0)]; B = [(0, 0, 0), (F(1, 2),)*3]
tr = lambda T, *g: [tuple(a+b for a, b in zip(H(q), t)) for q in g for t in T]
nets = [('cubes', [(0, 0, 0)], 6), ('centered cubes', tr(B, '0 0 0'), 8), ('stacked oranges', tr(S, '0 0 0'), 12), ('four-port net (diamond)', tr(S, '0 0 0', '1/4 1/4 1/4'), 4),
 ('our three-port net (srs)', tr(B, '1/8 1/8 1/8', '3/8 7/8 5/8', '7/8 5/8 3/8', '5/8 3/8 7/8'), 3), ("corners of Kelvin's foam joined by its seams (sodalite)", tr(B, '1/4 1/2 0', '0 1/4 1/2', '1/2 0 1/4', '3/4 1/2 0', '0 3/4 1/2', '1/2 0 3/4'), 4)]
for name, p, deg in nets:
    N, E = net(p, deg); l2, l4 = series(N, E); q = sp.Poly(l4, *K); a, b = q.coeff_monomial(x**4), q.coeff_monomial(x**2*y**2)
    print(f'{name}: {N} places in the cube, {deg} ports; first order {l2}; next order {sp.factor(l4)}; hides its directions: {b == 2*a and sp.expand(l4-a*(x*x+y*y+z*z)**2) == 0}')
