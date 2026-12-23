"""Derivation 1: small-signal waves of a sphere packing with a four-stiffness contact law.
Linear algebra only (Bloch dynamical matrix and exact long-wave perturbation theory).
Units: d = 1 (contact length), m = 1, k_n = 1 unless stated."""
import numpy as np, itertools, sys
from math import sqrt, pi

def net(name):
    """returns lattice vectors A (rows), basis positions (cartesian), with contact length 1"""
    if name == 'fcc':
        A = np.array([[0, 1, 1], [1, 0, 1], [1, 1, 0]]) / sqrt(2); B = [[0, 0, 0]]
    elif name == 'bcc':
        A = np.array([[-1, 1, 1], [1, -1, 1], [1, 1, -1]]) / sqrt(3); B = [[0, 0, 0]]
    elif name == 'sc':
        A = np.eye(3); B = [[0, 0, 0]]
    elif name == 'diamond':
        a = 4 / sqrt(3)
        A = a / 2 * np.array([[0, 1, 1], [1, 0, 1], [1, 1, 0]]); B = [[0, 0, 0], [a / 4] * 3]
    elif name == 'srs':
        a = 2 * sqrt(2)
        A = a / 2 * np.array([[-1, 1, 1], [1, -1, 1], [1, 1, -1]])
        B = a * np.array([[1, 1, 1], [3, 7, 5], [7, 5, 3], [5, 3, 7]]) / 8
    elif name == 'srs8':   # simple-cubic cell of srs, 8 spheres
        a = 2 * sqrt(2)
        A = a * np.eye(3)
        B = a * np.array([[1, 1, 1], [3, 7, 5], [7, 5, 3], [5, 3, 7], [5, 5, 5], [7, 3, 1], [3, 1, 7], [1, 7, 3]]) / 8
    else:
        raise ValueError(name)
    return np.array(A, float), np.array(B, float)

def bonds(A, B, tol=1e-7):
    """all directed contacts (s, s2, b) with |b| = 1"""
    out = []
    for s, rs in enumerate(B):
        for s2, r2 in enumerate(B):
            for c in itertools.product(range(-2, 3), repeat=3):
                b = r2 + np.array(c) @ A - rs
                if abs(np.linalg.norm(b) - 1) < tol:
                    out.append((s, s2, b))
    return out

def perp(n):
    a = np.array([1.0, 0, 0]) if abs(n[0]) < 0.9 else np.array([0, 1.0, 0])
    t1 = np.cross(n, a); t1 /= np.linalg.norm(t1); t2 = np.cross(n, t1)
    return t1, t2

def rows(bl, N):
    """constant parts: list of (row vector on site-s columns, row vector on site-s2 columns, s, s2, b) for 6 rows per bond"""
    R = []
    for s, s2, b in bl:
        n = b / np.linalg.norm(b); t1, t2 = perp(n)
        rs = np.zeros((6, 6)); r2 = np.zeros((6, 6))        # columns: u(3), theta(3)
        rs[0, :3] = -n; r2[0, :3] = n                        # push
        for a, t in enumerate((t1, t2)):                     # slide
            rs[1 + a, :3] = -t; r2[1 + a, :3] = t
            rs[1 + a, 3:] = -0.5 * np.cross(n, t); r2[1 + a, 3:] = -0.5 * np.cross(n, t)
        rs[3, 3:] = -n; r2[3, 3:] = n                        # twist
        for a, t in enumerate((t1, t2)):                     # roll
            rs[4 + a, 3:] = -t; r2[4 + a, 3:] = t
        R.append((rs, r2, s, s2, b))
    return R

def Cmats(R, N, k0, khat):
    """C(k0 + q khat) = C0 + q C1 + q^2 C2"""
    nb = len(R); C0 = np.zeros((6 * nb, 6 * N), complex); C1 = C0.copy(); C2 = C0.copy()
    for i, (rs, r2, s, s2, b) in enumerate(R):
        ph = np.exp(1j * (k0 @ b)); x = khat @ b
        C0[6 * i:6 * i + 6, 6 * s:6 * s + 6] += rs
        C0[6 * i:6 * i + 6, 6 * s2:6 * s2 + 6] += r2 * ph
        C1[6 * i:6 * i + 6, 6 * s2:6 * s2 + 6] += r2 * ph * (1j * x)
        C2[6 * i:6 * i + 6, 6 * s2:6 * s2 + 6] += r2 * ph * (-x * x / 2)
    return C0, C1, C2

def Kdiag(nb, kn, kt, kw, kr):
    return np.tile(np.array([kn, kt, kt, kw, kr, kr]) * 0.5, nb)   # 0.5: each contact listed twice

def Minv_sqrt(N, beta, cols):
    v = np.tile(np.array([1, 1, 1] + [1 / sqrt(beta)] * 3), N)
    return v[cols]

def Dk(R, N, k, par, cols):
    kn, kt, kw, kr, beta = par
    C0, _, _ = Cmats(R, N, k, np.zeros(3)); C0 = C0[:, cols]
    K = Kdiag(len(R), kn, kt, kw, kr); mi = Minv_sqrt(N, beta, cols)
    D = (C0.conj().T * K) @ C0
    return (mi[:, None] * D) * mi[None, :]

def longwave(R, N, k0, khat, par, cols, tol=1e-9):
    """exact leading-order v^2 for all branches that start at zero frequency at k0.
    returns (v2 list, eigvecs in full mass-weighted coords, dim of null space, max |P D1 P|)"""
    kn, kt, kw, kr, beta = par
    C0, C1, C2 = [c[:, cols] for c in Cmats(R, N, k0, khat)]
    K = Kdiag(len(R), kn, kt, kw, kr); mi = Minv_sqrt(N, beta, cols)
    W = lambda X, Y: (mi[:, None] * ((X.conj().T * K) @ Y)) * mi[None, :]
    D0 = W(C0, C0); D1 = W(C1, C0) + W(C0, C1); D2 = W(C2, C0) + W(C1, C1) + W(C0, C2)
    w, V = np.linalg.eigh(D0); scale = max(abs(w).max(), 1.0)
    z = abs(w) < tol * scale
    Pv = V[:, z]; Qv = V[:, ~z]
    G = Qv @ np.diag(1 / w[~z]) @ Qv.conj().T
    Deff = Pv.conj().T @ (D2 - D1 @ G @ D1) @ Pv
    first = abs(Pv.conj().T @ D1 @ Pv).max() if Pv.shape[1] else 0.0
    Deff = (Deff + Deff.conj().T) / 2
    e, U = np.linalg.eigh(Deff)
    return e, Pv @ U, Pv.shape[1], first, w

def describe(vec, N, khat, cols_full):
    """fractions: translational weight, along-k fraction of the cell-mean displacement, along-k fraction of mean rotation"""
    full = np.zeros(6 * N, complex); full[cols_full] = vec
    u = full.reshape(N, 6)[:, :3]; th = full.reshape(N, 6)[:, 3:]
    wu = (abs(u) ** 2).sum(); wt = (abs(th) ** 2).sum()
    um = u.mean(0); tm = th.mean(0)
    lu = abs(um @ khat) ** 2 / max((abs(um) ** 2).sum(), 1e-300)
    lt = abs(tm @ khat) ** 2 / max((abs(tm) ** 2).sum(), 1e-300)
    return wu / (wu + wt), lu, lt

def dirs(nrand=200, seed=7):
    rng = np.random.default_rng(seed)
    D = [np.array([1.0, 0, 0]), np.array([1, 1, 0]) / sqrt(2), np.array([1, 1, 1]) / sqrt(3)]
    X = rng.normal(size=(nrand, 3)); X /= np.linalg.norm(X, axis=1)[:, None]
    return D + list(X)

ALL = lambda N: np.arange(6 * N)
ROT = lambda N: np.array([6 * s + c for s in range(N) for c in (3, 4, 5)])
