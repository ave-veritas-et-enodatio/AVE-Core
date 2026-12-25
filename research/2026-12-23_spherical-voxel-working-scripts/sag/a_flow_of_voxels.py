"""Added after the lines were fixed: does the gap of Q1712 close if voxels may flow?

The smooth law of Q1714 with no store and no spring of the pace's own (c = 1):
    (F/4) N sqrt(g) [ K_ij K_ij - lam K^2 + curvature ] - N (energy) + (momentum) . (flow)
K_ij: rate of change of lengths less what the flow does by itself. The flow is worked out, not put in.

(1) By letters, for loads that move slowly: what the flow and the swelling add to L, pair by pair.
(2) By numbers: the same 400 parts as in in_motion.py. The inertia with the added part, against the weight.
"""

import numpy as np
import sympy as sp


def by_letters():
    lam, F, ud, S, Sb = sp.symbols("lambda F udot S Sb", real=True)
    # flow along its own gradient, S = div(flow): balance gives F div grad(du/dt) = - d rho/dt = div(momentum),
    # so the gradient part of the momentum is F grad(du/dt), and momentum.flow -> - F (du/dt) S
    L = F / 4 * (3 * (1 - 3 * lam) * ud**2 - 2 * (1 - 3 * lam) * ud * S + (1 - lam) * S**2) - F * ud * S
    s = sp.solve(sp.diff(L, S), S)[0]
    print("(1) flow along its gradient: div(flow) = %s times du/dt, so no voxel is made or lost" % sp.simplify(s / ud))
    print("    what is left in L: %s (du/dt)^2, whatever lam is" % sp.simplify(L.subs(S, s) / ud**2))
    # sideways flow w: (F/8)(grad w)^2 + J.w -> w = -(4/F) J/(k^2), value -(2/F) J^2/k^2
    k, w, J = sp.symbols("k w J", positive=True)
    L = F / 8 * k**2 * w**2 + J * w
    w0 = sp.solve(sp.diff(L, w), w)[0]
    print("    sideways flow: %s, so %s in L" % (w0, sp.simplify(L.subs(w, w0))))
    # the voxels' own motion V round one load: sideways part of 4 u v, and a gradient part that keeps their number
    x = sp.Matrix(sp.symbols("x y z", real=True))
    v = sp.Matrix(sp.symbols("vx vy vz", real=True))
    r = sp.sqrt(x.dot(x))
    u = 1 / r
    V = u * (sp.Rational(7, 2) * v + x * v.dot(x) / (2 * r**2))
    div = sum(sp.diff(V[i], x[i]) for i in range(3))
    grad = sp.Matrix([sp.diff(u, c) for c in x])
    curl = lambda a: sp.Matrix([sp.diff(a[2], x[1]) - sp.diff(a[1], x[2]), sp.diff(a[0], x[2]) - sp.diff(a[2], x[0]), sp.diff(a[1], x[0]) - sp.diff(a[0], x[1])])
    print("    round one load at speed v: V = u (7/2 v + 1/2 (v.n) n), 3.5 u v beside it and 4 u v before and behind it")
    print("      div V + d(3u)/dt = %s, curl(V - 4 u v) = %s" % (sp.simplify(div - 3 * v.dot(grad)), list(sp.simplify(curl(V - 4 * u * v)))))
    # pair by pair, in units G m1 m2 / r. a = v1.v2, b = (v1.n)(v2.n)
    a, b = sp.symbols("v1v2 v1n_v2n")
    # (F/2) int (d_1 u1)(d_2 u2) over a pair -> (1/4)(a - b) for each order of the pair; there are two
    swelling = -3 * 2 * sp.Rational(1, 4) * (a - b)
    sideways = -2 * (a + b)  # -(2/F) J (1 - kk/k^2)/k^2 J, two orders, 1/(4 pi F) = G
    print("    pair term from the flow: ", sp.expand(swelling + sideways))
    print("    the standard law (Einstein, Infeld, Hoffmann) has  -7/2 v1.v2 - 1/2 (v1.n)(v2.n)  and 3/2 (v1^2 + v2^2), the last already in law B")


def by_numbers(n=400, soft=0.01, h=1e-2):
    rng = np.random.default_rng(5)
    x = rng.normal(size=(n, 3))
    d = x[:, None] - x[None]
    r = np.sqrt((d**2).sum(-1) + soft**2)
    np.fill_diagonal(r, np.inf)
    G = 1e-6 / n
    u = (G / r).sum(1)
    W = 0.5 * u.sum()
    pull = -(G * d / r[..., None] ** 3).sum(1)
    w = rng.normal(size=(n, 3))
    w -= w.mean(0)
    val, vec = np.linalg.eigh(w.T @ w)
    w = w @ vec @ np.diag(val**-0.5) @ vec.T * np.sqrt(-(x * pull).sum() / 3)
    nn = np.einsum("ij,ija,ijb->ab", G / r**3, d, d)
    T = 0.25 * (np.eye(3) * (G / r).sum() - nn)
    side = np.eye(3) * (G / r).sum() + nn

    def lag(push, flow):
        v2 = ((w + push) ** 2).sum(1)
        out = (0.5 * v2 + v2**2 / 8 + 1.5 * u * v2).sum()
        if flow:  # only the part that goes with the common push matters here
            out += push @ (-3 * T - side) @ push
        return out

    for name, flow in (("voxels stand still", False), ("voxels may flow", True)):
        m = np.mean([(lag(h * a, flow) + lag(-h * a, flow) - 2 * lag(0 * a, flow)) / h**2 for a in np.eye(3)])
        over = (m - n * (1 + h**2 / 4)) / W
        weight = 0.5 * (w**2).sum() / W - 1
        print("(2) %-20s inertia M0 %+.4f W, weight M0 %+.4f W, gap %+.4f W" % (name + ":", over, weight, over - weight))


if __name__ == "__main__":
    by_letters()
    by_numbers()
    # a spring of the pace's own from light's noise, if a contact does not run at the plain mean of its two voxels
    print("(3) a spring of the pace's own, al, from light's noise (waves_as_a_spring.py): al = 2 sqrt(3) pi k_waves (Planck length/d)^2")
    for rule, kw in (("geometric mean", 0.2155), ("harmonic mean", 0.4311)):
        for name, x in (("Planck length", 1.0), ("3.5e-29 m", 1.616255e-35 / 3.5e-29)):
            al = 2 * np.sqrt(3) * np.pi * kw * x**2
            print("    %-14s d = %-13s al = %.1e, allowed 2.5e-5: %.1e of it" % (rule, name, al, al / 2.5e-5))
    print("    at the Planck length the rule may stray from the plain mean by %.0e of the way to the geometric one" % (2.5e-5 / (2 * np.sqrt(3) * np.pi * 0.2155)))
    print("(4) at the ground 3.5 u v = %.2g m/s for an Earth at 30 km/s and 4 u v = %.2g m/s for one at 370 km/s" % (3.5 * 6.96e-10 * 2.98e4, 4 * 6.96e-10 * 3.7e5))
