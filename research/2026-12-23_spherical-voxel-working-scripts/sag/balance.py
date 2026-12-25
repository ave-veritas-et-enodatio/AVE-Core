"""Q1714, Q1715: a pace that has no store and no spring of its own, but holds a balance at each voxel.

Smooth limit, small disturbances. Energy and motion of the medium per far cubic meter, in units F/4 and c = 1:
    N sqrt(g) [ K_ij K_ij - lam K^2 + (scalar curvature of the net's lengths) + al (grad ln N)^2 ] + si (dN/dt)^2
N: the pace. K_ij: how fast the net's lengths change, less what a flow of voxels does by itself.
lam = 1: a swelling in motion costs what the standard theory says. al: a spring of the pace's own. si: a store of its own.
"""

import sympy as sp

t, z, k, w = sp.symbols("t z k omega", positive=True)
al, lam, si, e = sp.symbols("alpha lambda sigma epsilon", real=True)
phi, B, ze = (sp.Function(n)(t, z) for n in ("phi", "B", "zeta"))


def second_order():
    """Quadratic form for swellings, from the full expression with N = 1 + phi, flow = grad B, lengths e^zeta."""
    N = 1 + e * phi
    a = sp.exp(e * ze)  # lengths along x, y, z all stretched by a
    shift = e * sp.diff(B, z)  # lower index, along z
    g = a**2
    gz = sp.diff(g, z)
    # K_ij = (1/2N)(dg_ij/dt - D_i N_j - D_j N_i); D_z N_z = N_z' - (g'/2g) N_z ; D_x N_x = (g'/2g) N_z
    kzz = (sp.diff(g, t) - 2 * (sp.diff(shift, z) - gz / (2 * g) * shift)) / (2 * N) / g
    kxx = (sp.diff(g, t) - 2 * (gz / (2 * g) * shift)) / (2 * N) / g
    kk = kzz**2 + 2 * kxx**2
    tr = kzz + 2 * kxx
    # curvature of a^2 (dx^2 + dy^2 + dz^2) with a = e^s: -(4 s'' + 2 s'^2)/a^2
    s = e * ze
    R = -(4 * sp.diff(s, z, 2) + 2 * sp.diff(s, z) ** 2) / g
    grad = sp.diff(sp.log(N), z) ** 2 / g
    L = N * a**3 * (kk - lam * tr**2 + R + al * grad) + si * sp.diff(N, t) ** 2
    return sp.expand(sp.series(L, e, 0, 3).removeO().coeff(e, 2))


def sideways():
    """The same expression for a sideways change of shape: lengths e^{h/2} along x, e^{-h/2} along y, pace even."""
    h = sp.Function("h")(t, z)
    X = sp.symbols("x y", real=True) + (z,)
    g = sp.diag(sp.exp(e * h), sp.exp(-e * h), 1)
    gi = g.inv()
    G = [[[sum(gi[i, l] * (sp.diff(g[l, j], X[m]) + sp.diff(g[l, m], X[j]) - sp.diff(g[j, m], X[l])) for l in range(3)) / 2 for m in range(3)] for j in range(3)] for i in range(3)]
    ric = lambda j, m: sum(sp.diff(G[i][j][m], X[i]) - sp.diff(G[i][j][i], X[m]) + sum(G[i][i][l] * G[l][j][m] - G[i][m][l] * G[l][j][i] for l in range(3)) for i in range(3))
    R = sum(gi[j, m] * ric(j, m) for j in range(3) for m in range(3))
    k1, k2 = sp.diff(g[0, 0], t) / (2 * g[0, 0]), sp.diff(g[1, 1], t) / (2 * g[1, 1])
    L = sp.sqrt(sp.simplify(g.det())) * (k1**2 + k2**2 - lam * (k1 + k2) ** 2 + R)
    return sp.simplify(sp.series(sp.simplify(L), e, 0, 3).removeO().coeff(e, 2))


def matrix(L2):
    """Equations of motion for plane waves e^{i(kz - wt)}, as a matrix on (zeta, B, phi)."""
    fields = (ze, B, phi)
    amps = sp.symbols("Z b P")
    wave = sp.exp(sp.I * (k * z - w * t))
    rows = []
    for f in fields:
        eq = sp.S(0)
        for (i, j) in ((0, 0), (1, 0), (0, 1), (1, 1), (2, 0), (0, 2), (1, 2)):
            d = f
            if i:
                d = sp.diff(d, t, i)
            if j:
                d = sp.diff(d, z, j)
            x = sp.Dummy()
            part = sp.diff(L2.subs(d, x), x).subs(x, d)
            if part != 0:
                y = part
                if i:
                    y = sp.diff(y, t, i)
                if j:
                    y = sp.diff(y, z, j)
                eq += (-1) ** (i + j) * y
        for g, a in zip(fields, amps):
            eq = eq.subs(g, a * wave)
        eq = sp.expand(sp.simplify(eq.doit() / wave))
        rows.append([sp.simplify(eq.coeff(a)) for a in amps])
    return sp.Matrix(rows)


def report(M, name, subs):
    m = M.subs(subs)
    det = sp.factor(sp.simplify(m.det()))
    print(f"   {name}\n      determinant: {det}")
    if det == 0:
        return
    x = sp.Symbol("x")
    poly = sp.Poly(sp.expand(sp.numer(sp.together(det)).subs(w, sp.sqrt(x))), x)
    roots = [sp.simplify(r) for r in sp.roots(poly, x)]
    print("      omega^2 =", roots if roots else "no wave at all")


if __name__ == "__main__":
    L2 = second_order()
    M = matrix(L2)
    print("Q1714. swellings of the net with its pace and its flow; waves counted by omega^2")
    report(M, "balance only (al = 0, si = 0), swelling at any cost lam", {al: 0, si: 0})
    report(M, "a spring of the pace's own, swelling at the standard cost (lam = 1, si = 0)", {lam: 1, si: 0})
    report(M, "a spring of its own and another cost of swelling (al, lam)", {si: 0})
    report(M, "a store of its own, no spring of its own (al = 0)", {al: 0})
    M2 = M.extract([0, 2], [0, 2])
    print("   without any flow of voxels (B left out), balance only:")
    report(M2, "", {al: 0, si: 0})
    print("   sideways, lengths e^{h/2} along x and e^{-h/2} along y:", sideways(), " (and once more turned by 45 degrees): two waves at light's speed")

    print("\nQ1715. at rest, with a load rho, in the units of the test note")
    F, r, rho = sp.symbols("F r rho", positive=True)
    Ph, Ps = sp.symbols("Phi Psi")  # amplitudes of slowing and stretch at wave number k
    # E = -(static part) with phi = -Phi, zeta = Psi
    st = L2.subs({phi: -Ph * sp.cos(k * z), ze: Ps * sp.cos(k * z), B: 0}).doit().subs({al: 0, si: 0})
    E = -(F / 4) * sp.integrate(sp.expand(st), (z, 0, 2 * sp.pi / k)) / (2 * sp.pi / k) - rho * Ph / 2
    E = sp.simplify(E)
    sol = sp.solve([sp.diff(E, Ph), sp.diff(E, Ps)], [Ph, Ps], dict=True)[0]
    print("   energy per volume for a load rho cos(kz):", E)
    print("   slowing", sol[Ph], "  stretch", sol[Ps], "  (one over k^2 is one over distance)")
    left = sp.simplify(E.subs(Ps, sp.solve(sp.diff(E, Ps), Ps)[0]))
    print("   with the stretch worked out:", left, "= (F/2)(grad u)^2 - rho u, averaged")
