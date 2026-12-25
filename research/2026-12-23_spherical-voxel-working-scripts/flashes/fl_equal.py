"""Q2033 to Q2036. Voxels that last and hold on to their own past as firmly as to their neighbors, on the
net with eight equal ties and on the one with 24. For each wave in room: its levels, the chance of each,
and the mirror test itself on a box of layers in time.

Wave numbers are counted for one layer. On the net with 24 ties the tied voxels are the root of two layers
apart, and a wave k is the same wave as k + (pi, pi, pi) with every second moment turned round.
"""
import itertools

import numpy as np
from scipy.linalg import eig

pi = np.pi
s0, sx, sy, sz = np.eye(2), np.array([[0, 1], [1, 0]]), np.array([[0, -1j], [1j, 0]]), np.diag([1, -1])
g = [np.kron(sx, s0)] + [np.kron(sy, s) for s in (sx, sy, sz)]            # g[0] belongs to time
assert all(np.allclose(g[a] @ g[b] + g[b] @ g[a], 2 * (a == b) * np.eye(4)) for a in range(4) for b in range(4))
roots = [n for n in itertools.product((-1, 0, 1), repeat=4) if sum(map(abs, n)) == 2]
assert len(roots) == 24


def ties(kind):
    """Each tie's step and strength, so that long waves run at the pace of light."""
    if kind == 8:
        return [tuple(s * (i == j) for i in range(4)) for j in range(4) for s in (1, -1)], 1.0, 0.5
    return roots, 1 / 6, 1 / 12


def phase(kind, K0, k):
    ns, a, _ = ties(kind)
    return a * sum(1 - np.cos(n[0] * K0 + k @ np.array(n[1:])) for n in ns)


def electron(kind, K0, k, r=1.0, m=0.0):
    ns, _, b = ties(kind)
    out = m * np.eye(4) + 0j
    out = np.broadcast_to(out, np.broadcast(K0, k[..., 0]).shape + (4, 4)).copy()
    for n in ns:
        th = n[0] * K0 + k @ np.array(n[1:])
        out += b * (r * (1 - np.cos(th))[..., None, None] * np.eye(4) + 1j * np.sin(th)[..., None, None] * sum(n[i] * g[i] for i in range(4)))
    return out


def grid(n):
    x = 2 * pi * np.arange(n) / n
    return np.stack(np.meshgrid(x, x, x, indexing="ij"), -1).reshape(-1, 3)


def mirror(C, ts):
    """Least over greatest eigenvalue of the table C(t_i + t_j), for each wave."""
    H = np.concatenate([np.concatenate([C[ti + tj] for tj in ts], -1) for ti in ts], -2)
    H = 0.5 * (H + np.conj(np.swapaxes(H, -1, -2)))
    e = np.linalg.eigvalsh(H)
    return e[..., 0] / e[..., -1]


def lines_of_phase_and_electron(kind, n, T=32):
    k = grid(n)
    keep = np.ones(len(k), bool)
    keep[0] = False                                                     # the wave without end has no noise of its own
    if kind == 24:
        keep &= ~np.all(np.isclose(k, pi), axis=1)                      # the same wave once more
    K0 = 2 * pi * np.arange(T) / T
    G = np.zeros((T, len(k)))
    G[:, keep] = [1 / phase(kind, x, k[keep]) for x in K0]
    C = {t: (np.cos(K0 * t) @ G)[keep, None, None] / T for t in range(7)}
    print(f"{kind} ties, a phase, {keep.sum()} waves: least chance over greatest {mirror(C, range(4)).min():.1e}")
    K0 = 2 * pi * (np.arange(T) + 0.5) / T
    G = np.stack([np.linalg.inv(electron(kind, np.full(len(k), x), k)) for x in K0])
    C = {t: np.tensordot(np.exp(1j * K0 * t), G, 1) @ g[0] / T for t in range(2, 7)}
    low = mirror(C, range(1, 4))
    bad = low < -1e-9
    print(f"{kind} ties, the electron, {len(k)} waves: least chance over greatest {low.min():.1e}; {bad.sum()} waves with a chance under nought")


def levels(k, r=1.0):
    """The electron's levels on 24 ties: two values of cosh E for each wave, from a quadratic."""
    c, s2 = np.cos(k), np.sin(k) ** 2
    S1, S2 = c.sum(-1), c[..., 0] * c[..., 1] + c[..., 0] * c[..., 2] + c[..., 1] * c[..., 2]
    rest = S1[..., None] - c
    a = (r * r - 1) * S1**2 + s2.sum(-1)
    b = -2 * r * r * (6 - S2) * S1 + 2 * (s2 * rest).sum(-1)
    d = r * r * (6 - S2) ** 2 + S1**2 + (s2 * rest**2).sum(-1)
    return a, b, d, S1


# ---- light on 24 ties: one phase on every tie, and the 32 triangles at a voxel
cross = [n for n in roots if n[0] == 1]
inner = [n for n in roots if n[0] == 0 and next(x for x in n[1:] if x) > 0]
links = cross + inner
col = {n: i for i, n in enumerate(links)}


def edge(x, n):
    """The phase on the tie from x to x + n: which column, its sign, and where that tie starts."""
    if n in col:
        return col[n], 1, x
    m = tuple(-i for i in n)
    return col[m], -1, tuple(a + b for a, b in zip(x, n))


tris = set()
for a, b in itertools.permutations(roots, 2):
    e = tuple(x - y for x, y in zip(b, a))
    if e in roots:
        v = sorted([(0, 0, 0, 0), a, b])
        tris.add(tuple(tuple(x - y for x, y in zip(p, v[0])) for p in v))
tris = sorted(tris)
assert len(links) == 12 and len(tris) == 32


def rims(k):
    """The turn round each triangle, as (part without a step in time, part with one)."""
    B = np.zeros((2,) + k.shape[:-1] + (32, 12), complex)
    for r, (p, q, s) in enumerate(tris):
        for x, y, sign in ((p, q, 1), (q, s, 1), (p, s, -1)):
            c, sg, x0 = edge(x, tuple(j - i for i, j in zip(x, y)))
            B[x0[0], ..., r, c] += sign * sg * np.exp(1j * (k @ np.array(x0[1:])))
    return B


flat = [r for r, t in enumerate(tris) if all(v[0] == 0 for v in t)]
assert len(flat) == 8


def light_mirror(n, T=32):
    k = grid(n)
    k = k[1:][~np.all(np.isclose(k[1:], pi), axis=1)]
    B = rims(k)
    F = B[0][:, flat]
    C = {t: 0 for t in range(7)}
    ranks = []
    for x in 2 * pi * np.arange(T) / T:
        b = B[0] + np.exp(1j * x) * B[1]
        M = np.conj(np.swapaxes(b, -1, -2)) @ b
        gauge = np.stack([np.exp(1j * (n0[0] * x + k @ np.array(n0[1:]))) - 1 for n0 in links], -1)
        gauge /= np.linalg.norm(gauge, axis=-1)[:, None]
        ranks.append((np.linalg.eigvalsh(M)[:, :2]).copy())
        G = np.linalg.inv(M + gauge[:, :, None] * np.conj(gauge[:, None, :]))
        S = F @ G @ np.conj(np.swapaxes(F, -1, -2))
        for t in C:
            C[t] = C[t] + np.exp(1j * x * t) * S / T
    ranks = np.array(ranks)
    print(f"24 ties, light, {len(k)} waves: least chance over greatest {mirror(C, range(4)).min():.1e} (a tie's phase that is only a choice: {ranks[..., 0].max():.0e}, the next level {ranks[..., 1].min():.3f})")


def light_levels(k):
    """All levels of light for one wave: the tie `cross[0]` is set to nought, which is a free choice."""
    b0, b1 = (x[:, 1:] for x in rims(k))
    h = lambda x: x.conj().T
    M0, M1, Mm = h(b0) @ b0 + h(b1) @ b1, h(b0) @ b1, h(b1) @ b0
    n = 11
    A = np.block([[np.zeros((n, n)), np.eye(n)], [-Mm, -M0]])
    D = np.block([[np.eye(n), np.zeros((n, n))], [np.zeros((n, n)), M1]])
    w, v = eig(A, D, homogeneous_eigvals=True)[0], None
    z = w[0][np.abs(w[1]) > 1e-9 * np.abs(w).max(0)] / w[1][np.abs(w[1]) > 1e-9 * np.abs(w).max(0)]
    return z[(np.abs(z) < 1) & (np.abs(z) > 1e-9)]


if __name__ == "__main__":
    lines_of_phase_and_electron(8, 24)
    lines_of_phase_and_electron(24, 16)
    light_mirror(16)

    print("\nPace on 24 ties: (E/k - 1) / k^4 as k goes to nought")
    ways = {"edge": (1, 0, 0), "face": (1, 1, 0), "body": (1, 1, 1)}
    fit = lambda f: np.polynomial.polynomial.polyfit(np.array(ks) ** 2, [f(x) for x in ks], 3)[0]
    ks = [0.2, 0.3, 0.4, 0.5, 0.6]
    S6 = {"edge": 0, "face": 36, "body": 128 / 3}
    for name, u in ways.items():
        u = np.array(u) / np.linalg.norm(u)

        def off(E, x):
            return (E / x - 1) / x**4

        def ph(x):
            c = np.cos(x * u)
            return off(np.arccosh((6 - c[0] * c[1] - c[0] * c[2] - c[1] * c[2]) / c.sum()), x)

        def el(x):
            a, b, d, _ = levels(x * u)
            q = -b + np.sqrt(b * b - 4 * a * d)
            return off(np.arccosh(2 * d / q), x)

        def li(x, which):
            z = light_levels(x * u)
            near = np.sort(-np.log(z[np.abs(z.imag) < 1e-7].real[z[np.abs(z.imag) < 1e-7].real > 0]))
            return off(near[which], x)

        print(f"   {name}: phase {fit(ph):+.6f} (by head {S6[name] / 8640:+.6f}); electron {fit(el):+.6f} (by head {S6[name] / 1440:+.6f});"
              f" light's two waves {fit(lambda x: li(x, 0)):+.6f} {fit(lambda x: li(x, 1)):+.6f}")
    z = light_levels(np.array([1.0, 0.7, 0.4]))
    print("   all of light's levels at one wave (1.0, 0.7, 0.4): exp(-E) =", np.round(z, 5))
    print("   ADDED AFTER. Light's level against twice that of an electron with half the wave number, hop without the doubling term (r = 0):")
    for u in ((0.5, 0, 0), (0.5, 0.5, 0), (0.5, 0.5, 0.5), (1.0, 0.7, 0.4)):
        u = np.array(u)
        a, b, d, _ = levels(u / 2, r=0.0)
        one = [x.real for x in np.roots([a, b, d]) if abs(x.imag) < 1e-12 and x.real > 1]
        z = light_levels(u)
        z = np.sort(z[(np.abs(z.imag) < 1e-7) & (z.real > 0)].real)[-2:]
        eight = 2 * np.arcsinh(np.sqrt((np.sin(u / 2) ** 2).sum()))
        print(f"      wave {u}: light {-np.log(z)}, pair {2 * np.arccosh(min(one)):.8f}; on eight ties both {eight:.8f}")

    print("\nThe simplest electron's second level on 24 ties")
    for n in (16, 48):
        k = grid(n)
        a, b, d, S1 = levels(k)
        disc = b * b - 4 * a * d
        two = (disc >= 0) & (np.abs(a) > 1e-9)
        C1 = np.where(two, (-b - np.sign(S1) * np.sqrt(np.abs(disc))) / (2 * np.where(two, a, 1)), np.nan)
        C2 = np.where(two, (-b + np.sign(S1) * np.sqrt(np.abs(disc))) / (2 * np.where(two, a, 1)), np.nan)
        near, far = np.minimum(np.abs(C1), np.abs(C2)), np.maximum(np.abs(C1), np.abs(C2))
        swing = disc < -1e-9
        zz = np.sqrt((-b[swing] / (2 * a[swing])) ** 2 - disc[swing] / (4 * a[swing] ** 2))
        root = (-b[swing] + 1j * np.sqrt(-disc[swing])) / (2 * a[swing])
        E = np.arccosh(root).real
        size = np.linalg.norm(np.where(k > pi, k - 2 * pi, k), axis=1)
        print(f"   {n}^3 waves: the longest with a merged pair has a wave number of {size[swing].min():.3f} for each layer")
        print(f"   {n}^3 waves: {two.sum()} with two levels, the second no lower than {np.nanmin(np.arccosh(far)):.3f} beats of a layer;"
              f" {swing.sum()} waves where the two have merged into a pair that swings, from {E.min():.3f} beats on; {len(k) - two.sum() - swing.sum()} with one level")
    k = np.array([pi / 2, 0, 0])
    a, b, d, _ = levels(k)
    print("   along an edge at a quarter wave for each layer:", np.round(np.arccosh(np.roots([a, b, d])), 3))
