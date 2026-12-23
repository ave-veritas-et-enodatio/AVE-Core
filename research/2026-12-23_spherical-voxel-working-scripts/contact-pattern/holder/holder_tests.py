"""Paper tests for 'what could hold a pattern of the electron's size' (frozen 2026-12-23).
Static algebra, quadrature, root finding and an exact rank only. Nothing is stepped in time.
Units inside: eps0 = c = 1 and the level b = 1 (so beta^2 = 1), unless a line says otherwise."""
import json, random, sys
from fractions import Fraction
import mpmath as mp
mp.mp.dps = 30
out = {}
ALPHA = 1/mp.mpf('137.035999177')

# ---------------- the five laws: L(s, p) ----------------
def L_M(s, p): return s
def L_F(s, p): return (1 - (1 - 2*s)**mp.mpf('1.5'))/3
def L_G1(s, p): return 1 - mp.sqrt(1 - 2*s - p*p)
def L_G2(s, p):
    if s == 0: return mp.mpf(0)
    if s > 0:
        x = mp.sqrt(2*s); return x*mp.asin(x) + mp.sqrt(1 - x*x) - 1
    y = mp.sqrt(-2*s); return -(y*mp.asinh(y) - mp.sqrt(1 + y*y) + 1)
def L_Q(s, p): return s + (4*s*s + 7*p*p)/8
LAWS = {'M': L_M, 'F': L_F, 'G1': L_G1, 'G2': L_G2, 'Q': L_Q}
def in_range(name, s, p):
    if name in ('F', 'G2'): return 2*s < mp.mpf('0.98')
    if name == 'G1': return 1 - 2*s - p*p > mp.mpf('0.02')
    return True

H = mp.mpf(10)**(-10)
def dot(a, b): return sum(x*y for x, y in zip(a, b))
def cross(a, b): return [a[1]*b[2]-a[2]*b[1], a[2]*b[0]-a[0]*b[2], a[0]*b[1]-a[1]*b[0]]
def sp(E, B): return (dot(E, E) - dot(B, B))/2, dot(E, B)
def Lfield(L, E, B):
    s, p = sp(E, B); return L(s, p)
def D_H(L, E, B):
    """D = dL/dE and H = -dL/dB by central differences in the six components."""
    D, Hh = [], []
    for i in range(3):
        Ep = list(E); Em = list(E); Ep[i] += H; Em[i] -= H
        D.append((Lfield(L, Ep, B) - Lfield(L, Em, B))/(2*H))
        Bp = list(B); Bm = list(B); Bp[i] += H; Bm[i] -= H
        Hh.append(-(Lfield(L, E, Bp) - Lfield(L, E, Bm))/(2*H))
    return D, Hh
def slopes(L, s, p):
    return (L(s+H, p) - L(s-H, p))/(2*H), (L(s, p+H) - L(s, p-H))/(2*H)

rng = random.Random(20261223)
def draw():
    return [mp.mpf(rng.uniform(-0.6, 0.6)) for _ in range(3)]

res = {}
for name, L in LAWS.items():
    n = 0; tried = 0
    w = {'T1': mp.mpf(0), 'T2': mp.mpf(0), 'A1': mp.mpf(0), 'Ls_min': mp.inf,
         'theta_min': mp.inf, 'theta_max': -mp.inf, 'n': 0}
    while n < 1000:
        tried += 1
        E, B = draw(), draw()
        s, p = sp(E, B)
        if not in_range(name, s, p): continue
        n += 1
        D, Hh = D_H(L, E, B)
        Lv = L(s, p)
        u = dot(E, D) - Lv
        # stress T_ij = -(E_i D_j + H_i B_j) + delta_ij (B.H + L); Pi = its trace
        Pi = sum(-(E[i]*D[i] + Hh[i]*B[i]) + (dot(B, Hh) + Lv) for i in range(3))
        Ls, Lp = slopes(L, s, p)
        theta = 4*(s*Ls + p*Lp - Lv)
        scale = abs(u) + abs(Pi) + mp.mpf(10)**(-30)
        w['T1'] = max(w['T1'], abs((u - Pi) - theta)/scale)
        S1v = cross(E, Hh); S2v = cross(D, B)
        nrm = mp.sqrt(dot(S1v, S1v)) + mp.sqrt(dot(S2v, S2v)) + mp.mpf(10)**(-30)
        w['T2'] = max(w['T2'], mp.sqrt(sum((a-b)**2 for a, b in zip(S1v, S2v)))/nrm)
        lhs = dot(E, D) + dot(B, Hh); rhs = Ls*(dot(E, E) + dot(B, B))
        w['A1'] = max(w['A1'], abs(lhs - rhs)/(abs(lhs) + abs(rhs) + mp.mpf(10)**(-30)))
        w['Ls_min'] = min(w['Ls_min'], Ls)
        w['theta_min'] = min(w['theta_min'], theta); w['theta_max'] = max(w['theta_max'], theta)
    w['n'] = n; w['tried'] = tried
    res[name] = {k: (float(v) if not isinstance(v, int) else v) for k, v in w.items()}
    print(name, res[name], flush=True)
out['samples'] = res

# ---------------- B2: where the pull is, under G1 ----------------
def Pi_pureE(x):
    E = [x, 0, 0]; B = [mp.mpf(0)]*3
    D, Hh = D_H(L_G1, E, B); Lv = Lfield(L_G1, E, B)
    return -dot(E, D) + 2*dot(B, Hh) + 3*Lv
def Pi_pureB(y):
    B = [y, 0, 0]; E = [mp.mpf(0)]*3
    D, Hh = D_H(L_G1, E, B); Lv = Lfield(L_G1, E, B)
    return -dot(E, D) + 2*dot(B, Hh) + 3*Lv
def bisect(f, a, b, tol=mp.mpf(10)**(-12)):
    fa = f(a)
    while b - a > tol:
        m = (a + b)/2; fm = f(m)
        if (fm > 0) == (fa > 0): a, fa = m, fm
        else: b = m
    return (a + b)/2
rE = bisect(Pi_pureE, mp.mpf('0.5'), mp.mpf('0.99'))
rB = bisect(Pi_pureB, mp.mpf('0.5'), mp.mpf('5'))
out['B2'] = {'rootE': float(rE), 'rootE_minus_exact': float(rE - mp.sqrt(3)/2),
             'rootB': float(rB), 'rootB_minus_exact': float(rB - mp.sqrt(3)),
             'Pi_E_below': float(Pi_pureE(mp.mpf('0.8'))), 'Pi_E_above': float(Pi_pureE(mp.mpf('0.9'))),
             'Pi_B_below': float(Pi_pureB(mp.mpf('1.5'))), 'Pi_B_above': float(Pi_pureB(mp.mpf('2.0'))),
             'Pi_E_small': float(Pi_pureE(mp.mpf('0.1'))), 'Pi_B_small': float(Pi_pureB(mp.mpf('0.1')))}
print('B2', out['B2'], flush=True)

# ---------------- B3: can a length be formed (exact) ----------------
# exponents of (kg, m, s, A)
U = {'b': (1, 1, -3, -1), 'c': (0, 1, -1, 0), 'eps0': (-1, -3, 4, 2), 'hbar': (1, 2, -1, 0), 'e': (0, 0, 1, 1)}
LEN = (0, 1, 0, 0)
def rank(rows):
    M = [[Fraction(x) for x in r] for r in rows]; r = 0
    for col in range(len(M[0])):
        piv = next((i for i in range(r, len(M)) if M[i][col] != 0), None)
        if piv is None: continue
        M[r], M[piv] = M[piv], M[r]
        for i in range(len(M)):
            if i != r and M[i][col] != 0:
                f = M[i][col]/M[r][col]; M[i] = [a - f*b for a, b in zip(M[i], M[r])]
        r += 1
    return r
def solve(names):
    """exponents x with sum x_k U_k = LEN, by exact elimination; None if none or not unique."""
    rows = [U[k] for k in names]
    r0 = rank(rows); r1 = rank(rows + [LEN])
    if r1 > r0: return {'possible': False, 'rank': r0}
    if r0 < len(names): return {'possible': True, 'unique': False, 'rank': r0}
    # unique: solve A^T x = LEN
    n = len(names)
    A = [[Fraction(U[names[k]][j]) for k in range(n)] + [Fraction(LEN[j])] for j in range(4)]
    r = 0; piv_cols = []
    for col in range(n):
        piv = next((i for i in range(r, 4) if A[i][col] != 0), None)
        if piv is None: continue
        A[r], A[piv] = A[piv], A[r]
        A[r] = [a/A[r][col] for a in A[r]]
        for i in range(4):
            if i != r and A[i][col] != 0:
                f = A[i][col]; A[i] = [a - f*b for a, b in zip(A[i], A[r])]
        piv_cols.append(col); r += 1
    x = {names[c]: str(A[i][n]) for i, c in enumerate(piv_cols)}
    return {'possible': True, 'unique': True, 'rank': r0, 'exponents': x}
out['B3'] = {'b_c_eps0': solve(['b', 'c', 'eps0']), 'with_hbar': solve(['b', 'c', 'eps0', 'hbar']),
             'with_e': solve(['b', 'c', 'eps0', 'e'])}
print('B3', out['B3'], flush=True)

# ---------------- W1, W2: small wave crossing a static electric field ----------------
def Ls_Lss_Lpp(L, s):
    h = mp.mpf(10)**(-8)
    Ls = (L(s+h, 0) - L(s-h, 0))/(2*h)
    Lss = (L(s+h, 0) - 2*L(s, 0) + L(s-h, 0))/(h*h)
    Lpp = (L(s, h) - 2*L(s, 0) + L(s, -h))/(h*h)
    return Ls, Lss, Lpp
def v2(L, E0):
    s = E0*E0/2; Ls, Lss, Lpp = Ls_Lss_Lpp(L, s)
    return Ls/(Ls + E0*E0*Lss), (Ls - E0*E0*Lpp)/Ls
grid_lin = [mp.mpf('0.01') + (mp.mpf('0.99') - mp.mpf('0.01'))*k/199 for k in range(200)]
grid_log = [mp.mpf(10)**(-2 + 4*mp.mpf(k)/199) for k in range(200)]
W1 = {}
for name in ('F', 'G1', 'G2', 'Q'):
    grid = grid_log if name == 'Q' else grid_lin
    vals = [(float(E0), float(v2(LAWS[name], E0)[0])) for E0 in grid]
    if name == 'F':
        lo = [v for E0, v in vals if E0 < 2**-0.5]; hi = [v for E0, v in vals if E0 > 2**-0.5]
        W1[name] = {'n_below': len(lo), 'min_below': min(lo), 'max_below': max(lo), 'n_above': len(hi),
                    'max_above': max(hi), 'min_above': min(hi)}
    else:
        W1[name] = {'n': len(vals), 'min': min(v for _, v in vals), 'max': max(v for _, v in vals)}
out['W1'] = W1; print('W1', W1, flush=True)
W2 = {}
for name in ('G1', 'G2', 'F'):
    r = {}
    for lab, A in (('small', mp.mpf('0.01')), ('half', mp.mpf('0.5'))):
        a, c = v2(LAWS[name], A)
        r[lab] = {'along': float(mp.log(a)/2/mp.log(1 - A*A)), 'across': float(mp.log(c)/2/mp.log(1 - A*A)),
                  'v_along': float(mp.sqrt(a)), 'v_across': float(mp.sqrt(c))}
    W2[name] = r
out['W2'] = W2; print('W2', W2, flush=True)
# ratio of the slowing of the two polarisations at small field (for E1)
E1r = {}
for name in ('G1', 'Q'):
    a, c = v2(LAWS[name], mp.mpf('0.001'))
    E1r[name] = float((1 - mp.sqrt(a))/(1 - mp.sqrt(c)))
out['E1_ratio_along_over_across'] = E1r; print('E1 ratio', E1r, flush=True)

# ---------------- C1: the capped charge under G1 ----------------
# sqrt(1+x^4) - x^2 is written as 1/(sqrt(1+x^4) + x^2): the same function, without the cancellation at large x
N1_num = mp.quad(lambda x: 1/(mp.sqrt(1 + x**4) + x*x), [0, 1, 10, mp.inf])
N1_cf = mp.gamma(mp.mpf(1)/4)**2/(6*mp.sqrt(mp.pi))
out['C1'] = {'N1_numeric': str(N1_num), 'N1_closed': str(N1_cf), 'diff': float(N1_num - N1_cf)}
print('C1', out['C1'], flush=True)

# ---------------- C2: the largest flux each law can hold (static electric) ----------------
def D_of_E(L, E, ceiling=None):
    s = E*E/2; h = mp.mpf(10)**(-10)
    if ceiling is not None: h = min(h, (ceiling - s)/100)   # keep the step inside the law's range
    return (L(s+h, 0) - L(s-h, 0))/(2*h)*E
# F: maximise E sqrt(1-E^2) by golden section
def gmax(f, a, b):
    g = (mp.sqrt(5) - 1)/2
    c, d = b - g*(b-a), a + g*(b-a)
    while b - a > mp.mpf(10)**(-14):
        if f(c) > f(d): b = d
        else: a = c
        c, d = b - g*(b-a), a + g*(b-a)
    return (a+b)/2
EF = gmax(lambda E: D_of_E(L_F, E), mp.mpf('0.1'), mp.mpf('0.99'))
DF = D_of_E(L_F, EF)
mp.mp.dps = 60
HALF = mp.mpf(1)/2
DG2 = [float(D_of_E(L_G2, 1 - mp.mpf(10)**(-k), HALF)) for k in (2, 4, 6, 8, 10, 12, 16, 20)]
DG2_lim = mp.asin(1)
DG1 = [float(D_of_E(L_G1, 1 - mp.mpf(10)**(-k), HALF)) for k in (2, 4, 6, 8)]
DQ = [float(D_of_E(L_Q, mp.mpf(10)**k)) for k in (0, 1, 2, 3)]
out['C2'] = {'F_E_at_max': float(EF), 'F_Dmax': float(DF), 'F_Dmax_minus_half': float(DF - mp.mpf('0.5')),
             'G2_D_near_ceiling': DG2, 'G2_bound_pi_over_2': float(DG2_lim),
             'G2_gap_at_1e-20': float(DG2_lim - D_of_E(L_G2, 1 - mp.mpf(10)**(-20), HALF)),
             'G2_gap_formula_sqrt2eps': float(mp.sqrt(2*mp.mpf(10)**(-20))),
             'G1_D_near_ceiling': DG1, 'Q_D_at_1_10_100_1000': DQ,
             'rmin_over_r0_G2': float(mp.sqrt(2/mp.pi)), 'rmin_over_r0_F': float(mp.sqrt(2))}
mp.mp.dps = 30
print('C2', out['C2'], flush=True)

# ---------------- C3: flux rises with field (G1, Q) ----------------
def dDdE(L, E):
    h = mp.mpf(10)**(-6)
    return (D_of_E(L, E+h) - D_of_E(L, E-h))/(2*h)
C3 = {}
for name, grid in (('G1', grid_lin), ('Q', grid_log)):
    d = [float(dDdE(LAWS[name], E0)) for E0 in grid]
    C3[name] = {'n': len(d), 'min_slope': min(d)}
out['C3'] = C3; print('C3', C3, flush=True)

# ---------------- reports ----------------
a = ALPHA
lvl_C4 = 1/(N1_cf**2*a)                       # in E_S
levels = {'E_S': mp.mpf(1), 'sqrt_alpha_E_S': mp.sqrt(a), 'C4_level': lvl_C4}
B4 = {}
C5 = {}
for k, b in levels.items():
    R = (4*mp.pi*a)**mp.mpf('0.25')/mp.sqrt(b)          # in l
    B4[k] = {'b_over_ES': float(b), 'R_over_l': float(R), 'W0_over_mc2': float(1/R)}
    r0 = mp.sqrt(a/b)                                    # in l
    C5[k] = {'r0_over_l': float(r0), 'W_over_mc2': float(N1_cf*a/r0), 'W_over_W0': float(N1_cf*a/r0*R)}
out['B4'] = B4; out['C5'] = C5
ES = mp.mpf('1.3232854777e18')
out['C4_level'] = {'in_E_S': str(lvl_C4), 'V_per_m': float(lvl_C4*ES), 'E_S_V_per_m': float(ES)}
mu = mp.mpf('206.7682827')
out['B5'] = {'J_ratio_needed': float(mu**(mp.mpf(4)/3)), 'Q_ratio_needed': float(mu**(mp.mpf(2)/3)),
             'W_ratio_for_J_2': float(mp.mpf(2)**mp.mpf('0.75')), 'W_ratio_for_J_3': float(mp.mpf(3)**mp.mpf('0.75')),
             'W_ratio_for_Q_2': float(mp.mpf(2)**mp.mpf('1.5'))}
# C6: quartic law, point charge.  D = E + E^3/2 = 1/x^2 ; u = E^2/2 + 3E^4/8
def E_of_x(x):
    D = 1/(x*x)
    # solve E^3/2 + E - D = 0 (one real root), Newton from a good start
    E = min(D, (2*D)**(mp.mpf(1)/3))
    for _ in range(80):
        f = E**3/2 + E - D; E = E - f/(1.5*E*E + 1)
    return E
def integrand(x):
    E = E_of_x(x); return x*x*(E*E/2 + 3*E**4/8)
NQ = mp.quad(integrand, [0, mp.mpf('0.01'), mp.mpf('0.1'), 1, 10, 100, mp.inf])
fac = (45*mp.pi*a/4)**mp.mpf('0.25')
out['C6'] = {'N_Q': str(NQ), 'factor': float(fac), 'W_over_mc2': float(NQ*fac),
             'bQ_over_ES': float(mp.sqrt(45*mp.pi/(4*a))), 'r0Q_over_l': float(mp.sqrt(a/mp.sqrt(45*mp.pi/(4*a))))}
out['E1'] = {'b_first_invariant': float(mp.sqrt(45*mp.pi/(4*a))), 'b_second_invariant': float(mp.sqrt(45*mp.pi/(7*a))),
             'C4_level': float(lvl_C4), 'alpha_inv_where_first_equals_C4': float(45*mp.pi*N1_cf**4/4)}
for k in ('B4', 'C5', 'C4_level', 'B5', 'C6', 'E1'): print(k, out[k], flush=True)
json.dump(out, open(sys.argv[1] if len(sys.argv) > 1 else 'holder_tests.json', 'w'), indent=1)
