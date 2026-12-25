"""The electron's own field to first order in light's strength, on a cubic net with smooth time or in a smooth vacuum. Used by nz_net.py, nz_magnet.py, nz_check.py and nz_closed.py.

The electron: K(p) = i g4 p4 + sum_j [i g_j sin p_j + r (1 - cos p_j)] + m, hops of length 1, light's speed 1. r = 0 keeps the halves apart, r = 1 turns a whole share of them at each hop.
Light: rates squared sum_j 4 sin^2(k_j/2). Smooth: the same with sin p -> p, no share, no term of second order in the field.
Electron at rest, energy m (the weight at rest, held at the given number). For every wave vector k of light the time part is done in closed form. What comes back is, for each k and per e^2:

  up    part of the energy at rest,                      mu   part of the turning term,            v4   part of the rate term,
  n     - d(energy part)/dE,                             c    part of the first power of a momentum, l    second power of a momentum, upper halves,
  t     what turns the spin in a magnet's field, upper halves.
From these, with the bare weight held fixed (r = 0):  rest energy + up/m,  inertia n - m l - 2 c + mu,  the spin's moment - n + 2 m t + 2 c - mu,  excess 2 m t - m l."""
import numpy as np

S = [np.array([[0, 1], [1, 0]], complex), np.array([[0, -1j], [1j, 0]]), np.array([[1, 0], [0, -1]], complex)]
G4 = np.kron(S[2], np.eye(2)); G = [np.kron(S[1], s) for s in S]; ONE = np.eye(4, dtype=complex)


class Jet:
    """A quantity and its first two derivatives in one number: arrays of scalars or of 4 x 4 matrices."""
    def __init__(s, a, b=0., c=0.): s.f = (a, b, c)
    def __add__(s, o): return Jet(*(x + y for x, y in zip(s.f, o.f)))
    def __matmul__(s, o): a, b = s.f, o.f; m = mul; return Jet(m(a[0], b[0]), m(a[1], b[0]) + m(a[0], b[1]), m(a[2], b[0]) + 2 * m(a[1], b[1]) + m(a[0], b[2]))
    def times(s, o): a, b = s.f, o.f; w = lambda x: x[..., None, None] if np.ndim(x) else x; return Jet(a[0] * w(b[0]), a[1] * w(b[0]) + a[0] * w(b[1]), a[2] * w(b[0]) + 2 * a[1] * w(b[1]) + a[0] * w(b[2]))


def mul(a, b):
    if np.ndim(a) == 0 or np.ndim(b) == 0: return 0. if (np.ndim(a) == 0 and a == 0) or (np.ndim(b) == 0 and b == 0) else a * b
    return a @ b


def mat(x, g): return np.asarray(x)[..., None, None] * g


def through(f, u1, u2, d0, d1, d2):
    """f(u(p)) with u' = u1, u'' = u2 from f, f_u, f_uu."""
    return Jet(d0, d1 * u1, d2 * u1 ** 2 + d1 * u2)


def moving(e, w, E):
    """J0, J1 = integral dk4/2pi (1, k4) / {[(k4 + iE)^2 + e^2] (k4^2 + w^2)} with their first two derivatives in u = e^2, and in E."""
    q = (e + w) ** 2 - E ** 2; j0 = (e + w) / (2 * e * w * q); j1 = -1j * E / (2 * e * q)
    a = e + w; de = lambda g: g / (2 * e)
    # d/de of j0 and j1, then d/du = (1/2e) d/de
    q1 = 2 * a; h0 = a / (e * q); h0e = 1 / (e * q) - a / (e ** 2 * q) - a * q1 / (e * q ** 2)
    h0ee = -2 / (e ** 2 * q) - 2 * q1 / (e * q ** 2) + 2 * a / (e ** 3 * q) + 2 * a * q1 / (e ** 2 * q ** 2) - 2 * a / (e * q ** 2) + 2 * a * q1 ** 2 / (e * q ** 3)
    h1 = 1 / (e * q); h1e = -1 / (e ** 2 * q) - q1 / (e * q ** 2); h1ee = 2 / (e ** 3 * q) + 2 * q1 / (e ** 2 * q ** 2) - 2 / (e * q ** 2) + 2 * q1 ** 2 / (e * q ** 3)
    u = lambda h, he, hee, pre: (pre * h, pre * de(he), pre * (hee / (4 * e ** 2) - he / (4 * e ** 3)))
    j0s = u(h0, h0e, h0ee, 1 / (2 * w)); j1s = u(h1, h1e, h1ee, -1j * E / 2)
    j0E = a / (2 * e * w) * 2 * E / q ** 2; j1E = -1j / (2 * e * q) - 1j * E / (2 * e) * 2 * E / q ** 2
    return j0s, j1s, j0E, j1E


def steady(e, w, E):
    """The same for light's steady part 1/w^2, which acts at once."""
    c = 1 / w ** 2; j0s = (c / (2 * e), -c / (4 * e ** 3), 3 * c / (8 * e ** 5)); j1s = tuple(-1j * E * x for x in j0s)
    return j0s, j1s, np.zeros_like(e), -1j * c / (2 * e)


def densities(k, m, r=0., smooth=False, gauge="F", light=1.):
    """Per e^2 and per wave vector of light, without the measure d^3k/(2 pi)^3. gauge: "F", or "C" (steady and moving part apart).
    light: light's speed when the electron's own top speed is 1, in the way "C" only (added for the check of 2026-12-25)."""
    assert light == 1. or gauge == "C"
    k = np.asarray(k, float); n = len(k); E = m; z = np.zeros(n)
    if smooth:
        sn = lambda x: x; cs = lambda x: np.ones_like(x); w2 = (k ** 2).sum(1); kh = k; r = 0.; M = m + z; dsn2 = lambda x: 0 * x; hs, hc = (lambda x: 0 * x), (lambda x: np.ones_like(x))
    else:
        sn = np.sin; cs = np.cos; kh = 2 * np.sin(k / 2); w2 = (kh ** 2).sum(1); M = m + r * (1 - np.cos(k)).sum(1); dsn2 = lambda x: -np.sin(x); hs, hc = np.sin, np.cos
    w = np.sqrt(w2); s = sn(k); u = (s ** 2).sum(1) + M ** 2; e = np.sqrt(u); rs = (lambda x: 0 * x) if smooth else (lambda x: r * np.sin(x)); rc = (lambda x: 0 * x) if smooth else (lambda x: r * np.cos(x))
    A0 = mat(M, ONE) + mat(E + z, G4) - 1j * sum(mat(s[:, j], G[j]) for j in range(3)); B = -1j * G4
    def A_along(j): return Jet(A0, mat(rs(k[:, j]), ONE) - 1j * mat(cs(k[:, j]), G[j]), mat(rc(k[:, j]), ONE) - 1j * mat(dsn2(k[:, j]), G[j]))
    def u_along(j): return 2 * (s[:, j] * cs(k[:, j]) + M * rs(k[:, j])), 2 * (cs(k[:, j]) ** 2 + s[:, j] * dsn2(k[:, j]) + rs(k[:, j]) ** 2 + M * rc(k[:, j]))
    def V(j, along):
        """The place where light takes hold, K_j at the middle momentum, with derivatives along one direction."""
        if j == 3: return Jet(mat(np.ones(n), 1j * G4))
        h = k[:, j] / 2; a = 1j * mat(hc(h), G[j]) + mat(rs(h), ONE); b = -1j * mat(hs(h), G[j]) + mat(rc(h), ONE)
        return Jet(a, b, -a if not smooth else 0.) if j == along else Jet(a)
    def Vxx(j): h = k[:, j] / 2; return -1j * mat(hs(h), G[j]) + mat(rc(h), ONE)
    out = {}
    if gauge == "F": parts = {"all": ([(a, a, np.ones(n)) for a in range(4)], moving)}
    else:
        tr = [(a, b, (a == b) - kh[:, a] * kh[:, b] / w2) for a in range(3) for b in range(3)]
        parts = {"steady": ([(3, 3, np.ones(n))], steady), "moving": (tr, moving)}
    for name, (pairs, J) in parts.items():
        wl = w * light if J is moving else w; j0, j1, j0E, j1E = J(e, wl, E); X, Z = 0, 2; ux = u_along(X); Ax = A_along(X)
        J0, J1 = through(None, *ux, *j0), through(None, *ux, *j1); Num = Ax.times(J0) + Jet(mat(np.ones(n), B)).times(J1)
        if J is moving: I0, I1, I2 = -j0[1], -j1[1], 1 / (4 * e ** 3) - wl ** 2 * -j0[1]
        else: I0, I1, I2 = 1 / (4 * e ** 3 * w2), -1j * E / (4 * e ** 3 * w2), (1 / (4 * e) - E ** 2 / (4 * e ** 3)) / w2
        Sg = np.zeros((3, n, 4, 4), complex); SE = np.zeros((n, 4, 4), complex); F = np.zeros((n, 4, 4), complex)
        A, Az = A0, A_along(Z).f[1]; Kx = 1j * mat(cs(k[:, X]), G[X]) + mat(rs(k[:, X]), ONE); one = lambda x, g: np.asarray(x)[:, None, None] * g
        dNum_E = mat(j0[0], G4) + mat(j0E, ONE) @ A0 + mat(j1E, B)
        for a, b, wt in pairs:
            L, R = V(a, X), V(b, X); q = L @ Num @ R
            for i in range(3): Sg[i] -= one(wt, q.f[i])
            SE -= one(wt, L.f[0] @ dNum_E @ R.f[0])
            Lz, Rz = V(a, Z), V(b, Z); l0, l1 = Lz.f[0], Lz.f[1]; r0, r1 = Rz.f[0], Rz.f[1]
            # first power of the field's wave number q, along z, field along x: left factor at +q/2, right factor at -q/2
            def pair(P0, P1, Q0, Q1): return one(I0, P0 @ Kx @ Q0) + one(I1, P1 @ Kx @ Q0 + P0 @ Kx @ Q1) + one(I2, P1 @ Kx @ Q1)
            La, Lb = l0 @ A, l0 @ B; Ra, Rb = A @ r0, B @ r0
            dLa, dLb = mul(l1, A) + l0 @ Az, mul(l1, np.broadcast_to(B, A.shape)); dRa, dRb = mul(A, r1) + Az @ r0, mul(np.broadcast_to(B, A.shape), r1)
            fix = lambda y: y if np.ndim(y) else np.zeros_like(A)
            F += one(wt, .5 * (pair(fix(dLa), fix(dLb), Ra, Rb) - pair(La, Lb, fix(dRa), fix(dRb))))
            if not smooth:
                # light and the outer field on the same link; the derivative of J0, J1 along z is needed here
                uz = u_along(Z)[0]; N0 = one(j0[0], A) + one(j1[0], B); Nz = one(j0[1] * uz, A) + one(j0[0], Az) + one(j1[1] * uz, B)
                if a == X: F += one(wt, .5 * Vxx(X) @ (Nz @ r0 + mul(N0, r1)))
                if b == X: F -= one(wt, .5 * (l0 @ Nz + mul(l1, N0)) @ Vxx(X))
        if not smooth and name != "steady":
            # two lines of light on one link: half the jitter of that link times the second and third power
            for j in range(3):
                g = (1 if gauge == "F" else 1 - kh[:, j] ** 2 / w2) / (2 * w * light)
                Sg[0] += one(.5 * g * r, ONE)
                if j == X: Sg[1] += one(-.5 * g, 1j * G[X]); Sg[2] += one(-.5 * g * r, ONE)
        up = lambda y: .5 * (y[:, 0, 0] + y[:, 1, 1]); dn = lambda y: .5 * (y[:, 2, 2] + y[:, 3, 3])
        c = .5 * np.einsum("nij,ji->n", Sg[1], np.kron(S[1], S[X])) / 2 / 1j
        res = {"up": up(Sg[0]), "mu": .5 * (up(Sg[0]) + dn(Sg[0])), "v4": -.5 * (up(Sg[0]) - dn(Sg[0])) / E, "n": -up(SE), "c": c, "l": up(Sg[2]), "t": np.einsum("nij,ji->n", F[:, :2, :2], S[1]) / 2j}
        out[name] = {q: x.real for q, x in res.items()}; out[name]["left over"] = max(float(np.abs(x.imag).max()) for x in res.values())
    return out


def read(d, m):
    """Per e^2, with the halves kept apart (r = 0) or in a smooth vacuum: what the own field adds, bare weight held fixed."""
    return {"rest": d["up"] / m, "inertia": d["n"] - m * d["l"] - 2 * d["c"] + d["mu"] / m, "moment": -d["n"] + 2 * m * d["t"] + 2 * d["c"] - d["mu"] / m, "excess": 2 * m * d["t"] - m * d["l"]}


def on_net(d, m, r):
    """Per e^2, on either net, weight at rest held fixed at m. excess: what is added to g/2 over the net's own 1/(1 + r m). speed squared: rest energy over inertia, less the net's own 1 + r m, over it."""
    x, q = 2 * d["c"] - d["v4"], r * m / (1 + r * m)
    return {"excess": 2 * m * d["t"] + x * q - m * d["l"] / (1 + r * m), "speed squared": (x + m * d["l"]) / (1 + r * m) - d["n"]}


def add(parts):
    """All parts of light's field together."""
    out = {}
    for d in parts.values():
        for q, x in d.items(): out[q] = max(out.get(q, 0.), x) if q == "left over" else out.get(q, 0.) + x
    return out


def net_points(m, nx=40, ny=8, whole=False):
    """All of light's wave vectors in the zone, thick round the eight corners where a wave of the net can be slow. Weights include 1/(2 pi)^3.
    Turning round one component of k changes nothing, so one eighth of the surroundings of each corner is enough; whole = True takes all of it, as a check."""
    gx, wx = np.polynomial.legendre.leggauss(nx); gy, wy = np.polynomial.legendre.leggauss(2 * ny if whole else ny); top = np.arcsinh(np.pi / 2 / m); t = (gx + 1) * top / 2; x = m * np.sinh(t); wx = wx * top / 2 * m * np.cosh(t)
    if not whole: gy, wy = (gy + 1) / 2, wy
    X, Y, Z = np.meshgrid(x, gy, gy, indexing="ij"); W = (wx * x ** 2)[:, None, None] * wy[None, :, None] * wy[None, None, :]; base = np.stack([X, X * Y, X * Z], -1).reshape(-1, 3); W = W.reshape(-1) / (2 * np.pi) ** 3; P, Q = [], []
    for corner in np.ndindex(2, 2, 2):
        for ax in range(3):
            for sg in ((1, -1) if whole else (1,)): P.append(np.roll(base * [sg, 1, 1], ax, axis=1) + np.pi * np.array(corner)); Q.append(W if whole else 2 * W)
    return np.concatenate(P), np.concatenate(Q)


def total(k, w, m, r=0., smooth=False, gauge="F", chunk=20000):
    """Sums over the given points."""
    out = {}
    for i in range(0, len(k), chunk):
        for name, d in densities(k[i:i + chunk], m, r, smooth, gauge).items():
            o = out.setdefault(name, {q: 0. for q in d})
            for q, x in d.items(): o[q] = max(o[q], x) if q == "left over" else o[q] + float(w[i:i + chunk] @ x)
    return out


def shell(k, m, gauge="F", na=6, light=1.):
    """Smooth vacuum: what light's waves of one wave number give, summed over directions, per e^2 and per unit of ln k."""
    g, wg = np.polynomial.legendre.leggauss(na); f = (np.arange(2 * na) + .5) * np.pi / na; C, Fi = np.meshgrid(g, f, indexing="ij"); W = (wg[:, None] * np.ones(2 * na) * np.pi / na).ravel(); st = np.sqrt(1 - C ** 2)
    d = np.stack([st * np.cos(Fi), st * np.sin(Fi), C], -1).reshape(-1, 3); return {name: {q: (float(W @ x) * k ** 3 / (2 * np.pi) ** 3 if q != "left over" else x) for q, x in v.items()} for name, v in densities(k * d, m, 0., True, gauge, light).items()}
