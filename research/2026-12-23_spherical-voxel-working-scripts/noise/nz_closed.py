"""The bands of Q866 and Q867 in closed form, a third working. Smooth vacuum, first order, electron at rest, m = 1. Writes out/closed.json.

x is light's wave number in the electron's own, v = x / sqrt(1 + x^2) the speed, in light's, of an electron that has taken up the push of such a wave. From waves up to x, in units of alpha/2 pi:
  energy at rest  3 arsinh x - P                       P = x (sqrt(1 + x^2) - x) = v/(1 + v)
  inertia         3 arsinh x - P + 2 v/3 - 4 v^3/3
  excess          (2/3) (P + 3 v - 2 v^3)              = 1 for all waves
  moment          excess less inertia
The traces, the mean over directions and the integral are done with symbols and compared with these."""
import json, os
import numpy as np
import sympy as sp
from nz_core import shell, read, add

HERE = os.path.dirname(os.path.abspath(__file__)); k, e, w, E = sp.symbols("k e w E", positive=True); n = sp.symbols("n1 n2 n3", real=True); I = sp.I
s = [sp.Matrix([[0, 1], [1, 0]]), sp.Matrix([[0, -I], [I, 0]]), sp.Matrix([[1, 0], [0, -1]])]; kr = sp.kronecker_product; G4 = kr(s[2], sp.eye(2)); G = [kr(s[1], x) for x in s]; V = [I * G4] + [I * g for g in G]
A = sp.eye(4) + E * G4 - I * k * (G[0] * n[0] + G[1] * n[1] + G[2] * n[2]); B = -I * G4


def share(x):
    """Share of the magnet's excess that comes from waves up to x."""
    r = np.sqrt(1 + np.asarray(x, float) ** 2); v = x / r; return 2 / 3 * (v / (1 + v) + 3 * v - 2 * v ** 3)


def mean(x):
    """Over all directions n."""
    f = lambda m: sp.factorial2(m - 1) if m > 0 else 1
    return sp.expand(sum(c * sp.Integer(f(a) * f(b) * f(d)) / sp.factorial2(a + b + d + 1) for (a, b, d), c in sp.Poly(sp.expand(x), *n).terms() if not (a % 2 or b % 2 or d % 2)))


def plain(x):
    """Put in e^2 = 1 + k^2 and clear the root below the line: returns p, q with x = p + e q."""
    def low(p): return sp.expand(sum(c * (1 + k ** 2) ** (m // 2) * e ** (m % 2) for (m,), c in sp.Poly(sp.expand(p), e).terms()))
    N, D = map(low, sp.fraction(sp.together(x))); D0 = D.subs(e, 0); D1 = sp.expand((D - D0) / e); N = low(N * (D0 - e * D1)); N0 = N.subs(e, 0); Q = sp.expand(D0 ** 2 - (1 + k ** 2) * D1 ** 2); return sp.cancel(N0 / Q), sp.cancel(sp.expand((N - N0) / e) / Q)


if __name__ == "__main__":
    q = (e + w) ** 2 - E ** 2; J0 = (e + w) / (2 * e * w * q); J1 = -I * E / (2 * e * q); du = lambda f: sp.diff(f, e) / (2 * e); a0, a1, a2, b0, b1, b2, aE, bE, i0, i1, i2 = sp.symbols("a0 a1 a2 b0 b1 b2 aE bE i0 i1 i2")
    val = {a0: J0, b0: J1, a1: du(J0), a2: du(du(J0)), b1: du(J1), b2: du(du(J1)), aE: sp.diff(J0, E), bE: sp.diff(J1, E), i0: -du(J0), i1: -du(J1), i2: 1 / (4 * e ** 3) + w ** 2 * du(J0)}
    dress = lambda M: -sum((v * M * v for v in V), sp.zeros(4)); u1, Ap = 2 * k * n[0], -I * G[0]; up = lambda M: (M[0, 0] + M[1, 1]) / 2; dn = lambda M: (M[2, 2] + M[3, 3]) / 2
    S0 = dress(A * a0 + B * b0); S1 = dress(A * a1 * u1 + Ap * a0 + B * b1 * u1); S2 = dress(A * (a2 * u1 ** 2 + 2 * a1) + 2 * Ap * a1 * u1 + B * (b2 * u1 ** 2 + 2 * b1)); SE = dress(G4 * a0 + A * aE + B * bE)
    Az, Kx, Z = -I * G[2], I * G[0], sp.zeros(4); pr = lambda P0, P1, Q0, Q1: P0 * Kx * Q0 * i0 + (P1 * Kx * Q0 + P0 * Kx * Q1) * i1 + P1 * Kx * Q1 * i2; F = sum((v * (pr(Az, Z, A, B) - pr(A, B, Az, Z)) * v / 2 for v in V), sp.zeros(4))
    mu, en, nn, c, l = mean((up(S0) + dn(S0)) / 2), mean(up(S0)), mean(-up(SE)), mean((S1 * G[0]).trace() / (4 * I)), mean(up(S2)); t = mean((F[:2, :2] * s[1]).trace() / (2 * I))
    r = sp.sqrt(1 + k ** 2); v = k / r; P = k * (r - k); run = {"rest": 3 * sp.asinh(k) - P, "inertia": 3 * sp.asinh(k) - P + 2 * v / 3 - 4 * v ** 3 / 3, "excess": sp.Rational(2, 3) * (P + 3 * v - 2 * v ** 3)}; out = {}
    for name, x in (("rest", en), ("inertia", nn - l - 2 * c + mu), ("excess", 2 * t - l)):
        p, q1 = plain((4 * k ** 2 * x).subs(val).subs(E, 1).subs(w, k)); same = sp.simplify(sp.expand(p + q1 * r) - sp.diff(run[name], k)); f = sp.lambdify(k, k * (p + q1 * r)); num = {x0: read(add(shell(x0, 1., "F")), 1.)[name] * 8 * 3.141592653589793 ** 2 for x0 in (.1, 1., 5.)}
        out[name] = {"per unit of wave number": str(sp.factor(p)) + " + sqrt(1+k^2) * (" + str(sp.factor(q1)) + ")", "running sum": str(run[name]), "slope of the running sum less the traces": str(same), "largest difference from nz_core, relative": max(abs(f(x0) / y - 1) for x0, y in num.items())}; print(name, out[name], flush=True); assert same == 0
    X = sp.symbols("X", positive=True); ex = run["excess"]; root = sp.nsolve(1 / (1 + X) ** 2 + 3 - 6 * X ** 2, .75); out["excess"].update({"all waves": str(sp.limit(ex, k, sp.oo)), "up to the own wave number": str(sp.nsimplify(sp.simplify(ex.subs(k, 1)))), "the same in figures": float(ex.subs(k, 1)), "turns at a speed of": float(root), "and a wave number of": float(root / sp.sqrt(1 - root ** 2)), "far tail times x^2": float(sp.limit((ex - 1) * k ** 2, k, sp.oo))})
    print(out["excess"]); json.dump(out, open(os.path.join(HERE, "out", "closed.json"), "w"), indent=1)
