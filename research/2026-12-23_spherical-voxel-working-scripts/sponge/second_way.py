"""a second way for the count, the speed and the weight: the whole matrix at once, on a small grid, against the block method"""
import numpy as np
from waves import sponge, grid, depth_in, Wave
from sea import H
for name, N in (('D',9),('K1',9),('K2',9)):
    A, P, Q = sponge(name); X = grid(A, N); h = abs(np.linalg.det(A))**(1/3)/N; x = depth_in(A, P, Q, X); f = lambda y: np.clip(2*y/(1.5*h), -1, 1)
    e = np.sort(np.abs(np.linalg.eigvalsh(H(A, 3*f(x), np.zeros(3))[0]))); b = Wave(A, 3*f(x)).lowest(6)[0]
    q = np.array([.02,.03,.05]); v = np.sort(np.abs(np.linalg.eigvalsh(H(A, 3*f(x), q)[0])))[0]/np.linalg.norm(q); vb = Wave(A, 3*f(x), k=q).lowest(4, tol=1e-7)[0][0]/np.linalg.norm(q)
    s = f(x + .03); w = np.sort(np.abs(np.linalg.eigvalsh(H(A, 3*s, np.zeros(3))[0])))[:4]; wb = Wave(A, 3*s).lowest(4, tol=1e-7)[0]
    print(f"{name}, {4*N**3} by {4*N**3}: levels at rest {e[:6].round(6)} against {b.round(6)}; speed {v:.5f} against {vb:.5f}; weight at imbalance {s.mean():.4f}: {w.mean():.6f} against {wb.mean():.6f}", flush=True)
