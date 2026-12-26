"""A row of waves at a port whose steps answer to their own traffic. Shared by the scripts of this folder. Lines Q2261 to Q2276.

A cubic net, spacing one, levels in beats. At each voxel stand N places, one behind the other, each with a left and a right wave of two spins:

    H(k) = [[ K(k), W(k) ], [ W(k)+, -K(k) ]],   K = sum of sin k_i sigma_i,   W(k) = T(k) + m_n - a_n (left n, right n + 1) - b_n (right n, left n + 1),
    T(k) = t sum of (1 - cos k_i)

so the levels are +-sqrt(S + s_j^2), S = sum of sin^2 k_i, s_j the singular values of W, two spins each. Filled levels to the half.

A step that answers to its traffic: a = a0 + U X, X = sum over both spins of <left+ right>. The same in energy: (a - a0)^2 / U for each step, less the levels."""
import numpy as np

HOP = 0.75 * (2 / np.sqrt(3)) / 1.232
A, B, TIE = 0.9 * HOP, 0.9 / 2.45 * HOP, HOP                                  # the trial's steps, section 9DP
REACH = A + B
dB = lambda x: float(20 * np.log10(x))


def waves(L=24):
    """A shifted grid of L^3 waves folded by the cube's symmetry: S, T, share"""
    k = np.pi * (2 * np.arange(L // 2) + 1) / L
    s2, c = np.sin(k)**2, 1 - np.cos(k)
    S, T, w = [], [], []
    for i in range(len(k)):
        for j in range(i, len(k)):
            for l in range(j, len(k)):
                n = {1: 1, 2: 3, 3: 6}[len({i, j, l})]
                S.append(s2[i] + s2[j] + s2[l])
                T.append(TIE * (c[i] + c[j] + c[l]))
                w.append(n)
    w = np.array(w, float)
    return np.array(S), np.array(T), w / w.sum()


def table(T, a, b, m=0.0):
    """W for all waves; a, b have N - 1 numbers, m one or N"""
    N = len(a) + 1
    W = np.zeros((len(T), N, N))
    i = np.arange(N)
    W[:, i, i] = np.asarray(T)[:, None] + m
    W[:, i[:-1], i[1:]] = -np.asarray(a)
    W[:, i[1:], i[:-1]] = -np.asarray(b)
    return W


def levels(S, T, w, a, b, m=0.0, traffic=True):
    """Energy of the filled levels for a voxel, and the traffic on every a, b and on every place's own tie"""
    W = table(T, a, b, m)
    e, V = np.linalg.eigh(W @ W.transpose(0, 2, 1))
    root = np.sqrt(S[:, None] + np.maximum(e, 0))
    E = -2 * float(w @ root.sum(axis=1))
    if not traffic:
        return E
    G = np.tensordot(w, (V / root[:, None, :]) @ (V.transpose(0, 2, 1) @ W), 1)  # the mean of (S + W W+)^(-1/2) W
    N = len(a) + 1
    i = np.arange(N - 1)
    return E, -G[i, i + 1], -G[i + 1, i], G[np.arange(N), np.arange(N)]


def endless(S, T, w, s, d, count=96, m=0.0, whole=False):
    """The same for a place of an endless even row: a = (s + d)/2, b = (s - d)/2. Energy, then the traffic of a and b"""
    q = 2 * np.pi * (np.arange(count) + 0.5) / count
    re = T[:, None] + m - s * np.cos(q)
    im = d * np.sin(q)
    root = np.sqrt(S[:, None] + re**2 + im**2)
    E = -2 * float(w @ root.mean(axis=1))
    Ps = float(w @ (-re * np.cos(q) / root).mean(axis=1))                     # -1/2 dE/ds
    Pd = float(w @ (im * np.sin(q) / root).mean(axis=1))                      # +: the levels gain by an arrow
    # dE_lev/ds = -2 <re (-cos q)/root> = -2 Ps ; dE_lev/dd = -2 Pd ; a = (s+d)/2, b = (s-d)/2
    # X_a = -1/2 dE/da = Ps + Pd, X_b = Ps - Pd
    return (E, Ps + Pd, Ps - Pd) if not whole else (E, Ps, Pd)


def cost(x, N, U, given, grid, phases=False, m=0.0):
    """Energy of an open row for a voxel, and its slope. x: strong steps, weak steps; with phases, their second parts after them"""
    S, T, w = grid
    z = x.reshape(-1, N - 1)
    if not phases:
        E, Xa, Xb, _ = levels(S, T, w, z[0], z[1], m)
        return ((z - given)**2).sum() / U + E, 2 * np.concatenate([(z[0] - given) / U - Xa, (z[1] - given) / U - Xb])
    a, b = z[0] + 1j * z[2], z[1] + 1j * z[3]
    W = np.zeros((len(T), N, N), complex)
    i = np.arange(N)
    W[:, i, i] = np.asarray(T)[:, None] + m
    W[:, i[:-1], i[1:]] = -a
    W[:, i[1:], i[:-1]] = -b
    e, V = np.linalg.eigh(W @ W.conj().transpose(0, 2, 1))
    root = np.sqrt(S[:, None] + np.maximum(e, 0))
    G = np.tensordot(w, (V / root[:, None, :]) @ (V.conj().transpose(0, 2, 1) @ W), 1)
    ra, rb = 2 * ((a - given) / U + G[i[:-1], i[1:]]), 2 * ((b - given) / U + G[i[1:], i[:-1]])
    return (abs(a - given)**2 + abs(b - given)**2).sum() / U - 2 * float(w @ root.sum(axis=1)), np.concatenate([ra.real, rb.real, ra.imag, rb.imag])


def downhill(N, U, given, grid, start, phases=False, m=0.0, tight=1e-8):
    """From a start to rest"""
    from scipy.optimize import minimize
    r = minimize(cost, start, args=(N, U, given, grid, phases, m), jac=True, method="L-BFGS-B", options=dict(maxiter=3000, maxfun=4000, ftol=1e-16, gtol=tight))
    E, g = cost(r.x, N, U, given, grid, phases, m)
    return float(E), r.x, float(np.abs(g).max())


def low(a, b, m=0.0):
    """Singular values of the row at rest, least first, and where the two end waves sit"""
    W = table(np.zeros(1), a, b, m)[0]
    u, s, vh = np.linalg.svd(W)
    return s[::-1], u[:, ::-1], vh[::-1].T
