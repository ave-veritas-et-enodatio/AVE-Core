"""Second ways. (1) The estimate used for whole foams in ho_inertia.py (plain springs, and the new
contact put right by itself) against the five bubbles worked whole: level and light's own inertia.
(2) The two ways of ho_five.py at strength 0.5. (3) The spin lane's smallest gap."""
import json

import numpy as np
import scipy.sparse.linalg as spla

import ho_common as h
import ho_five as f

shape = "regular"
nb, g = 5, h.G


def whole(s):
    """The operator of way 2, its lowest state, and dH/ds on it."""
    keep = {}
    real = f.spla.eigsh

    def spy(op, **kw):
        keep["op"] = op
        kw["k"] = 1
        e, v = real(op, **kw)
        keep["v"], keep["e"] = v[:, 0], e[0]
        return np.array([e[0], e[0]]), np.column_stack([v, v])

    f.spla.eigsh = spy
    f.way2(shape, g, s, nb=nb)
    f.spla.eigsh = real
    return keep


print("side: rise over the smallest wall and light's own inertia, five bubbles whole | springs and one contact put right")
base = None
rows = []
for s in (0.03, 0.06, 0.09, 0.12, 0.17, 0.25, 0.4, 0.7):
    k0 = whole(s)
    op, v, e = k0["op"], k0["v"], k0["e"]
    d = 1e-4 * s
    # the frame of way 2 changes with s only through its springs' widths; keep them by hand
    ec, k, en, kn, _ = f.strengths(shape, g, s)
    den, dkn = -2 * en / s, kn / s
    # dH on the state, from the pieces of H that change
    Gm = 2 * f.L @ np.diag(ec) @ f.L.T
    q5 = -2 * np.linalg.solve(Gm, f.L @ (ec * f.W0))
    w = f.W0 + f.L.T @ q5
    ret = (ec * w * w).sum()
    u = f.NEW - q5
    B = (f.OLD.T * k) @ f.OLD
    m = (kn[:, None] * u).sum(0) / kn.sum()
    B = B + 1 / (1 + 30 * en / kn.sum()) * ((u - m).T * kn) @ (u - m)
    ev, R = np.linalg.eigh(Gm)
    Gh = (R * np.sqrt(ev)) @ R.T
    om2, U = np.linalg.eigh(Gh @ B @ Gh)
    T5 = Gh @ U / om2 ** 0.25
    j = np.arange(nb)
    X = np.zeros((nb, nb))
    X[j[1:], j[:-1]] = X[j[:-1], j[1:]] = np.sqrt(j[1:] / 2)
    y = np.linalg.eigh(X)[0]
    ygr = np.meshgrid(*[y] * 5, indexing="ij", sparse=True)
    ang = [sum((uu @ T5)[a] * ygr[a] for a in range(5)) for uu in u]
    nn = len(v) // nb**5
    N = (nn - 1) // 2
    n = np.arange(-N, N + 1)
    p = v.reshape((nn,) + (nb,) * 5)
    dp = (den * n**2 + dkn.sum()).reshape(-1, 1, 1, 1, 1, 1) * p
    step = -0.5 * sum(kk * np.exp(1j * a) for kk, a in zip(dkn, ang))
    dp = dp.copy()
    dp[1:] += step * p[:-1]
    dp[:-1] += step.conj() * p[1:]
    x = dp.ravel()
    x = x - v * np.vdot(v, x)
    M1 = spla.LinearOperator(op.shape, dtype=complex, matvec=lambda z: op.matvec(z) - e * z + 50 * v * np.vdot(v, z))
    a1, _ = spla.cg(M1, x, rtol=1e-8, maxiter=3000)
    a2, _ = spla.cg(M1, a1, rtol=1e-8, maxiter=3000)
    exact = 2 * np.real(np.vdot(a1, a2))
    # springs: ten contacts, nine rings
    A10 = 2 * np.append(ec, en)
    C = np.zeros((10, 9))
    C[:9, :6] = (f.OLD @ f.L).T
    C[:9, 6:] = (f.NEW @ f.L + f.W0).T
    C[9, 6:] = 1
    kk, dkk = np.append(k, kn), np.append(np.zeros(6), dkn)
    D = (np.sqrt(A10)[:, None] * C * kk) @ (np.sqrt(A10)[:, None] * C).T
    w2, uu = np.linalg.eigh(D)
    w2, uu = w2[4:], uu[:, 4:]
    ww = np.sqrt(w2)
    dln = np.append(np.zeros(9), den / en)
    Am = uu.T @ (dln[:, None] * uu) * np.sqrt(np.outer(ww, ww))
    F = C.T @ (np.sqrt(A10)[:, None] * uu)
    Bm = F.T @ (dkk[:, None] * F) / np.sqrt(np.outer(ww, ww))
    M = 0.25 * ((Bm - Am) ** 2 / (ww[:, None] + ww[None, :]) ** 3).sum()
    nn1, e1, v1 = h.one(en, kn.sum(), extra=12)
    dH = den * nn1 * nn1 * v1[:, 0] + dkn.sum() * v1[:, 0]
    dH[1:] -= 0.5 * dkn.sum() * v1[:-1, 0]
    dH[:-1] -= 0.5 * dkn.sum() * v1[1:, 0]
    c = v1[:, 1:].T @ dH
    m1 = 2 * (c**2 / (e1[1:] - e1[0]) ** 3).sum()
    w1 = np.sqrt(2 * en * kn.sum())
    est = M + m1 - (0.5 * (dkn.sum() / kn.sum() - den / en)) ** 2 / (8 * w1)
    lev = 0.5 * ww.sum() + e1[0] - 0.5 * w1
    if base is None:
        base = (e, lev)
    rows.append((s, e - base[0], exact, lev - base[1], est, m1))
    print("  " + "  ".join(f"{q:9.4g}" for q in rows[-1]), flush=True)
h.save("ho_check.json", rows)
gaps = [(x, np.sqrt((0.04 / x**2) ** 2 + (6 * 9.4 * x**2) ** 2)) for x in np.linspace(0.05, 1, 2000)]
print(f"the spin lane's switch, u 0.04, K 9.4, both by the area: least gap {min(q for _, q in gaps):.3f} (sqrt(12 u K) = "
      f"{np.sqrt(12 * .04 * 9.4):.3f}); with the rings by the seam's length, as light has it: "
      f"{min(np.sqrt((0.04 / x**2) ** 2 + (6 * 9.4 * x) ** 2) for x, _ in gaps):.2f}")
