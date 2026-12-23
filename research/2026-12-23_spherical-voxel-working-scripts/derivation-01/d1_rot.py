import numpy as np, sys, itertools
from math import sqrt, pi
from d1 import *
np.set_printoptions(precision=6, suppress=True, linewidth=220)
D = dirs()
beta = 0.1
def minscan(name, par, n=8):
    """scan a k grid (reduced coords) for the lowest eigenvalue of the rotation-only matrix; return list of k with zero modes"""
    A_, B_ = net(name); N = len(B_); R = rows(bonds(A_, B_), N)
    G = 2 * pi * np.linalg.inv(A_).T          # rows: reciprocal vectors
    zs = []; lo = 1e9; flat = 0; tot = 0
    for c in itertools.product(range(n), repeat=3):
        k = (np.array(c) / n) @ G
        w = np.linalg.eigvalsh(Dk(R, N, k, par, ROT(N)))
        nz = int((w < 1e-9 * max(1, w.max())).sum()); tot += 1
        if nz: zs.append((np.array(c) / n, nz))
        lo = min(lo, w.min())
    return zs, lo, tot, N
print("== variant R (centres fixed). zero modes over an 8x8x8 k grid; par = (kn, kt, kw, kr)")
for name in ('fcc', 'bcc', 'sc', 'diamond', 'srs'):
    for kappa in (0.0, 0.01, 1.0):
        par = (1.0, 1.0, kappa, kappa, beta)
        zs, lo, tot, N = minscan(name, par)
        npts = len(zs); nmodes = sum(z[1] for z in zs)
        ex = [(tuple(np.round(z[0], 3)), z[1]) for z in zs[:6]]
        w0 = np.linalg.eigvalsh(Dk(rows(bonds(*net(name)), N), N, np.zeros(3), par, ROT(N)))
        print(f"{name:8s} kap={kappa:<5} bands={3*N:2d} k-points with zero modes: {npts}/{tot}, total zero modes {nmodes}, lowest eig {lo:.3e}; examples {ex}; gap at Gamma (w^2): {np.round(w0, 4)}")
