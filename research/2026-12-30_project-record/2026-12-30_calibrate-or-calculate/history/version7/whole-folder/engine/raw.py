"""Where the 26 come from. Known physics written out in full has four tables of ties (up quarks, down quarks, charged ones, neutrinos),
each with a strength and a phase for every pair of copies, and six more settings: three strengths, the trough's width and steepness, dark
energy's level. Most of the ties only give the copies other names. This file counts how many really do something, in two ways:
  rename()   how many directions in the tables are nothing but new names for the copies
  numbers()  the 26 numbers out of the raw tables, and how many of them move by themselves
Color's angle would be one more setting and one more number. It reads nought and stands with the exact ones."""
import numpy as np
from math import pi, sqrt
from engine import software as S

def _gen(n):
    """the ways to rename n copies a little: n*n of them"""
    out = []
    for i in range(n):
        for j in range(n):
            g = np.zeros((n, n), complex)
            if i == j: g[i, i] = 1j
            elif i < j: g[i, j], g[j, i] = 1, -1
            else: g[i, j] = g[j, i] = 1j
            out.append(g)
    return out
def _real(*Y): return np.concatenate([np.concatenate([y.real.ravel(), y.imag.ravel()]) for y in Y])
def _rank(M, tol=1e-9): s = np.linalg.svd(M, compute_uv=False); return int(np.sum(s > tol * s[0]))
def rename(tables, twin=False):
    """tables: up, down, charged, neutrino. twin: the neutrino is its own twin, then its table is alike across the diagonal"""
    u, d, e, v = tables; n = len(u); O = np.zeros((n, n), complex); T = []
    for g in _gen(n):
        T += [_real(-g @ u, -g @ d, O, O), _real(u @ g, O, O, O), _real(O, d @ g, O, O), _real(O, O, -g @ e, g.T @ v + v @ g if twin else -g @ v), _real(O, O, e @ g, O)]
        if not twin: T.append(_real(O, O, O, v @ g))
    return np.array(T)
def tables(n=3, seed=0, twin=False):
    r = np.random.default_rng(seed); Y = [r.normal(size=(n, n)) + 1j * r.normal(size=(n, n)) for _ in range(4)]
    if twin: Y[3] = Y[3] + Y[3].T
    return Y
def count(n=3, twin=False, seed=0):
    """settings, those that only rename, and what is left"""
    settings = 3 * 2 * n * n + (n * (n + 1) if twin else 2 * n * n) + 6
    names = _rank(rename(tables(n, seed, twin), twin)); return dict(copies=n, settings=settings, names=names, left=settings - names)

def numbers(x):
    """the 26 numbers out of the 78 raw settings"""
    Y = _tables(x); g1, g2, g3, width, steep, dark = x[72:]
    U, w = [], []
    for y in Y:
        a, s, _ = np.linalg.svd(y); o = np.argsort(s); U.append(a[:, o]); w.append(s[o] * width / sqrt(2))
    def mix(A, B):
        V = A.conj().T @ B; J = (V[0, 1] * V[1, 2] * V[0, 2].conj() * V[1, 1].conj()).imag
        return [abs(V[0, 1]), abs(V[1, 2]), abs(V[0, 2]), J]
    s2 = g1**2 / (g1**2 + g2**2)
    return np.array([g2**2 * s2 / (4*pi), s2, g3**2 / (4*pi), width / sqrt(2), sqrt(2 * steep) * width, dark, *np.concatenate(w), *mix(U[0], U[1]), *mix(U[2], U[3])])
def measured(seed=0):
    """raw tables that give the measured weights and angles, with random names for the copies"""
    from thelist import BY
    r = np.random.default_rng(seed); q = lambda i: BY[i]['value']; width = q('bias') * sqrt(2)
    rot = lambda: np.linalg.qr(r.normal(size=(3, 3)) + 1j * r.normal(size=(3, 3)))[0]
    def V(a, b, c, t):
        s12, s23, s13 = np.sin([q(a), q(b), q(c)]); c12, c23, c13 = np.cos([q(a), q(b), q(c)]); p = np.exp(1j * q(t))
        return np.array([[c12*c13, s12*c13, s13/p], [-s12*c23 - c12*s23*s13*p, c12*c23 - s12*s23*s13*p, s23*c13], [s12*s23 - c12*c23*s13*p, -c12*s23 - s12*c23*s13*p, c23*c13]])
    D = lambda *k: np.diag([q(i) for i in k]) * sqrt(2) / width; Q, L = rot(), rot()
    Y = [Q @ D('up', 'charm', 'top') @ rot(), Q @ V('q12', 'q23', 'q13', 'qd') @ D('down', 'strange', 'bottom') @ rot(),
         L @ D('me', 'mu', 'tau') @ rot(), L @ V('n12', 'n23', 'n13', 'nd') @ D('nu1', 'nu2', 'nu3') @ rot()]
    e = sqrt(4*pi*q('alpha')); s2 = q('weak'); g2, g1 = e / sqrt(s2), e / sqrt(1 - s2); g3 = sqrt(4*pi*q('color'))
    return np.concatenate([np.concatenate([y.real.ravel() for y in Y]), np.concatenate([y.imag.ravel() for y in Y]), [g1, g2, g3, width, (q('higgs') / width)**2 / 2, 1.0]])
def _tables(x): return (x[:36].reshape(4, 9) + 1j * x[36:72].reshape(4, 9)).reshape(4, 3, 3)
def _sizes(x): return np.abs(_tables(x)).max((1, 2))
def moves(x):
    """how each of the 26 moves when each raw setting is turned: each table by its own size, the rest by their own"""
    size = np.concatenate([np.tile(np.repeat(_sizes(x), 9), 2), np.abs(x[72:])]); f0 = numbers(x); J = np.zeros((26, 78))
    for k in range(78):
        h = 1e-6 * size[k]; a, b = x.copy(), x.copy(); a[k] += h; b[k] -= h; J[:, k] = (numbers(a) - numbers(b)) / 2e-6 / np.abs(f0)
    return J
def check(seeds=3):
    """at random tables and at the measured ones: 26 numbers move by themselves, and new names move none of them"""
    out = []
    pts = [('random', np.concatenate([_split(tables(3, s)), np.random.default_rng(s).random(6) + 0.3])) for s in range(seeds)] + [('measured', measured(1))]
    for what, x in pts:
        J = moves(x); T = rename(_tables(x)); z = _sizes(x)
        T = np.concatenate([T[:, 18*i:18*i+9] / z[i] for i in range(4)] + [T[:, 18*i+9:18*i+18] / z[i] for i in range(4)], 1)
        sv = np.linalg.svd(J / np.linalg.norm(J, axis=1, keepdims=True), compute_uv=False)
        still = np.abs((J[:, :72] / np.linalg.norm(J, axis=1, keepdims=True)) @ T.T).max()
        out.append(dict(at=what, own=int(np.sum(sv > 1e-6)), weakest=float(sv[-1] / sv[0]), names=_rank(T, 1e-12), names_move=float(still)))
    return out
def _split(Y): return np.concatenate([np.concatenate([y.real.ravel() for y in Y]), np.concatenate([y.imag.ravel() for y in Y])])
