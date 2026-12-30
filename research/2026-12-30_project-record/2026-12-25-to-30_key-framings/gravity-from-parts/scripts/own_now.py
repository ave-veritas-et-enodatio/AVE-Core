"""Does the law with one "now" and an extra weight on swelling force swelling to zero, and what does matter with a pace of its own do to it?

Law (smooth space, classical): L = N sqrt(g) (K_ij K^ij - lam K^2 + R) + matter, lam = 1 is Einstein's.
Space with a flat symmetry: a(x)^2 dx^2 + b(x)^2 (dy^2 + dz^2), one plain wave f(x) with pace c (gravity's pace = 1).
Exact algebra. H[N] = integral of N h. If h = 0 is to stay zero in time, {H[N], H[M]} has to vanish for every M.
Claim tested:  {H[N], H[M]} = INT (N M' - M N')/a^2 * [ (momentum rule, gravity + wave) + (c^2-1) * (wave's momentum) - 2 (1-lam)/(3 lam-1) * sqrt(g) (trace/sqrt(g))' ] * sign
Run: python3 -I own_now.py
"""
import sympy as sp
x, lam, c = sp.symbols('x lambda c')
a, b, f, pa, pb, pf, N, M = [sp.Function(n)(x) for n in ('a', 'b', 'f', 'pa', 'pb', 'pf', 'N', 'M')]
D = lambda u: sp.diff(u, x)

def euler(F, u):
    """variational derivative of INT F dx for F with up to second derivatives of u"""
    u0, u1, u2 = sp.symbols('u0 u1 u2')
    G = F.subs(sp.Derivative(u, (x, 2)), u2).subs(sp.Derivative(u, x), u1).subs(u, u0)
    back = lambda e: e.subs({u2: D(D(u)), u1: D(u), u0: u}).doit()
    return back(sp.diff(G, u0)) - D(back(sp.diff(G, u1))) + D(D(back(sp.diff(G, u2))))

rg = a * b**2
mu = lam / (3 * lam - 1)
xx, yy = a * pa / 2, b * pb / 4                      # momenta times the metric, one direction each
trace = xx + 2 * yy
bl = D(b) / a
R = sp.expand(-4 * D(bl) / (a * b) - 2 * bl**2 / b**2)
h_grav = (xx**2 + 2 * yy**2 - mu * trace**2) / rg - rg * R
h_wave = pf**2 / (2 * rg) + c**2 * rg * D(f)**2 / (2 * a**2)

def bracket(h, pairs):
    HN, HM = sp.expand(N * h), sp.expand(M * h)
    return sum(euler(HN, q) * euler(HM, p) - euler(HN, p) * euler(HM, q) for q, p in pairs)

mom_grav = pb * D(b) - a * D(pa)
mom_wave = pf * D(f)
shift = (N * D(M) - M * D(N)) / a**2
swell = D(trace / rg) * rg
pairs = [(a, pa), (b, pb), (f, pf)]
B = bracket(h_grav + h_wave, pairs)

def leftover(target):
    """zero for every M if B and target differ by a total derivative only (both are linear in M)"""
    return sp.simplify(euler(sp.expand(B - target), M))

k = 2 * (1 - lam) / (3 * lam - 1)
found = None
for s1 in (1, -1):
    for s2 in (1, -1):
        t = s1 * shift * (mom_grav + c**2 * mom_wave) + s2 * k * shift * swell
        r = leftover(t)
        print('signs', s1, s2, '-> leftover is zero:', r == 0)
        if r == 0:
            found = (s1, s2)
print('found', found)
print('So with the momentum rule (gravity + wave = 0) what stays is, for every M:')
print('   (N M\' - M N\')/a^2 * [ (c^2-1) * wave momentum  %s  2(1-lam)/(3 lam-1) * sqrt(g) (trace/sqrt(g))\' ] = 0' % ('+' if found and found[0] == found[1] else '-'))
