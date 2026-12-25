"""Q1678, Q1681 to Q1683, Q1685, Q1686: halves in a row, left, right, left, right, ..., each tied to the next by x w(r).
w(r) turns by 120 degrees from the windows along x to those along y to those along z.  Lengths in s, levels in beats hbar v / s.
The waves with wave number zero are kept, all others are taken out exactly (level zero), so weights far under rounding of the full matrix still come out."""
import sys, time
import numpy as np
from scipy.linalg import lu_factor, lu_solve, eigh

a = 2 / np.sqrt(3); om = np.exp(2j * np.pi / 3); sig = np.array([[[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]]], complex)

def pattern(kind, n=48, off=0.):
    """coefficients of w on one cube of Kelvin's foam (two voxels, at the corner and the middle), root mean square 1; `off` puts the second phase wrong by that angle"""
    g = np.arange(n) / n; x, y, z = np.meshgrid(g, g, g, indexing='ij'); ph = [1, om * np.exp(1j * off), om**2]; d = lambda u: ((u + .5) % 1 - .5) * a; c = lambda u: np.cos(2 * np.pi * u)
    if kind == 'smooth': f = [c(y) * c(z), c(x) * c(z), c(x) * c(y)]
    elif kind == 'plus and minus': f = [c(x) + c(y) + c(z), 0, 0]                # plus at the corner, minus in the middle
    elif kind.startswith('windows'):                                          # a bump on every square window: half-width b in the window, c across
        b, t = [float(q) for q in kind.split()[1:]]
        def bump(i, r): 
            q = [d(u) for u in r]; return np.exp(-q[i]**2 / 2 / t**2 - sum(q[j]**2 for j in range(3) if j != i) / 2 / b**2)
        half = lambda i, s: [u - (.5 if (j == i) == s else 0) for j, u in enumerate((x, y, z))]
        f = [bump(i, half(i, True)) + bump(i, half(i, False)) for i in range(3)]
    elif kind == 'inside voxels':                                             # the three axes inside each voxel: x^2, y^2, z^2 over a round bump
        f = [0, 0, 0]
        for s in (0, .5):
            q = [d(u - s) for u in (x, y, z)]; e = np.exp(-sum(v**2 for v in q) / 2 / .2**2)
            for i in range(3): f[i] = f[i] + q[i]**2 * e
    w = sum(p * v for p, v in zip(ph, f)); W = np.fft.fftn(w) / w.size; return W / np.sqrt((np.abs(W)**2).sum()), np.mean(f[0]) / np.sqrt((np.abs(w)**2).mean())

def waves(top, both=False):
    r = np.arange(-8, 9); H = np.stack(np.meshgrid(r, r, r, indexing='ij'), -1).reshape(-1, 3); m = (H**2).sum(1); H = H[(m <= top) & ((H.sum(1) % 2 == 0) | both)]; H = H[np.argsort((H**2).sum(1), kind='stable')]; return H

def row(W, H, halves, x):
    """kept block after all moving waves are taken out, norm, and the push of each half along x, y, z"""
    n = len(H); idx = (H[:, None] - H[None]) ; T = W[tuple(np.moveaxis(idx, -1, 0))] * x; T[np.abs(T) < 1e-17] = 0; G = H * 2 * np.pi / a; N = 2 * n * halves; M = np.zeros((N, N), complex)
    kin = np.einsum('gi,iab->gab', G, sig); at = lambda j: slice(2 * n * j, 2 * n * (j + 1))
    for j in range(halves):
        B = np.zeros((2 * n, 2 * n), complex); k = np.arange(n)
        for p in range(2):
            for q in range(2): B[2 * k + p, 2 * k + q] = kin[:, p, q] * (1 if j % 2 == 0 else -1)
        M[at(j), at(j)] = B
        if j + 1 < halves: M[at(j), at(j + 1)] = np.kron(T, np.eye(2)); M[at(j + 1), at(j)] = M[at(j), at(j + 1)].conj().T
    keep = np.array([2 * n * j + p for j in range(halves) for p in range(2)]); rest = np.setdiff1d(np.arange(N), keep); A = M[np.ix_(rest, keep)]; S = lu_solve(lu_factor(M[np.ix_(rest, rest)]), A)
    F = np.zeros((N, len(keep)), complex); F[keep, np.arange(len(keep))] = 1; F[rest] = -S; push = []
    for i in range(3):
        V = np.concatenate([np.kron(np.eye(n), sig[i] * (1 if j % 2 == 0 else -1)) @ F[at(j)] for j in range(halves)]); push.append(F.conj().T @ V)
    return M[np.ix_(keep, keep)] - A.conj().T @ S, F.conj().T @ F, push

def between(E, N, i, j):
    """tie between halves i and j (counted from 1), each with its own norm"""
    b = E[2 * (i - 1):2 * i, 2 * (j - 1):2 * j]; f = lambda q: np.sqrt(N[2 * q - 2, 2 * q - 2].real); return np.linalg.norm(b, 2) / f(i) / f(j)

if __name__ == '__main__':
    t = time.time(); top = 26; H = waves(top); Hb = waves(12, True)
    print(f"{len(H)} waves for the three-phase patterns, {len(Hb)} for plus and minus")
    W, _ = pattern('plus and minus'); E, N, _ = row(W, Hb, 4, .5)
    print("plus and minus, swing 0.5: ties between halves 1-2 (one step) %.0e, 1-4 (three steps) %.0e" % (between(E, N, 1, 2), between(E, N, 1, 4)))
    for kind in ('smooth', 'inside voxels', 'windows .2 .2', 'windows .2 .1', 'windows .15 .05', 'windows .1 .1'):
        W, mean = pattern(kind); out = []
        for x in (.05, .1, .2, .4, .8, 1.6):
            E, N, V = row(W, H, 4, x); out.append((x, between(E, N, 1, 4), between(E, N, 1, 2), between(E, N, 2, 3), between(E, N, 1, 3))); 
            if x == .4: slow = 1 - np.linalg.norm(V[2][:2, :2], 2) / N[0, 0].real
        o = np.array(out); C = o[:, 1] / o[:, 0]**3
        print(f"{kind}: one step {o[:, 2:4].max():.0e}, two steps {o[:, 4].max():.0e}; three steps / x^3 = " + ", ".join(f"{c:.5f}" for c in C) + f" at x = .05 to 1.6; power between .05 and .1: {np.log(o[1, 1]/o[0, 1])/np.log(2):.4f}; slower by {slow/.16:.4f} x^2; one phase's mean over the swing {mean:.3f}   [{time.time()-t:.0f} s]", flush=True)
