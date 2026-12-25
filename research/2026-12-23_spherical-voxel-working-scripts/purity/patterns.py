"""Q1656, Q1663: 200 patterns drawn at random (cubic repeat, plus and minus exchanged by turning inside out about the origin).
For each the two new halves, their three top speeds, purity, and the share of an in-phase offset.  usage: patterns.py [count] [seed]"""
import sys, time, itertools
import numpy as np
import scipy.fft as sf
from halves import Wave, AL, G5, B0, BQ, inside, PAULI

n = int(sys.argv[1]) if len(sys.argv) > 1 else 200; rng = np.random.default_rng(int(sys.argv[2]) if len(sys.argv) > 2 else 5)
a = 2/np.sqrt(3); A = a*np.eye(3); N = 13                                    # odd, so that turning inside out is exact on the grid
F = np.stack(np.meshgrid(*[sf.fftfreq(N, 1/N)/N]*3, indexing='ij'), -1)
odd = [h for h in itertools.product(range(-3, 4), repeat=3) if h > (0, 0, 0)]
rows = []; t = time.time()
for j in range(n):
    keep = rng.choice(len(odd), rng.integers(3, 30), replace=False)
    M = sum(rng.normal()/np.linalg.norm(odd[i])**rng.uniform(0, 2)*np.sin(2*np.pi*F @ np.array(odd[i])) for i in keep)
    if rng.random() < .5: M = np.tanh(3*M/M.std())                            # half of them with flat voxels and steep walls
    m = 10**rng.uniform(-.5, 1.); M = M/M.std()*m
    W = Wave(A, M); e, V, r = W.lowest(4, it=250, tol=1e-9, strict=4)
    lev = np.abs(W.signed(V)).max(); Y = V.reshape(4, 4, -1)
    al = [inside(Y, o) for o in AL]; g5 = inside(Y, G5)
    X = -1j*(al[0] @ al[1] @ al[2]); w, C = np.linalg.eigh((X + X.conj().T)/2)
    R = C[:, 2:]; U = np.array([[np.trace(R.conj().T @ x @ R @ p).real/2 for p in PAULI] for x in al])   # speeds as a 3x3 matrix in some spin frame
    s = np.linalg.svd(U, compute_uv=False); g = np.trace(R.conj().T @ g5 @ R).real/2
    b = np.linalg.svd(C[:, :2].conj().T @ inside(Y, B0) @ R, compute_uv=False); q = np.linalg.svd(C[:, :2].conj().T @ inside(Y, BQ) @ R, compute_uv=False)
    rows.append([m, lev, *s, g, *b, *q])
Z = np.array(rows); u = Z[:, 2:5].mean(1); g = Z[:, 5]
print("four waves at rest, distance from nought: over 1e-6 beat in", int((Z[:,1] > 1e-6).sum()), "patterns, over 1e-3 in", int((Z[:,1] > 1e-3).sum()))
print(f"{n} patterns, strength {Z[:,0].min():.2f} to {Z[:,0].max():.1f} depths, four waves at rest at most {Z[:,1].max():.1e} beat from nought [{time.time()-t:.0f} s]")
print(f"(2 + g)/3 - mean speed: from {((2+g)/3-u).min():.2e} to {((2+g)/3-u).max():.3f}; purity {g.min():.3f} to {g.max():.4f}; mean speed {u.min():.3f} to {u.max():.4f}; slowest direction {Z[:,4].min():.3f}")
print(f"share of an in-phase offset minus purity: at most {np.abs(Z[:,6:8]-g[:,None]).max():.1e}; share of a quarter-turn offset {Z[:,8:].min():.10f} to {Z[:,8:].max():.10f}")
k = np.argsort(g)[::max(1, n//12)]
print("   purity, mean speed, (2+g)/3:", "; ".join(f"{g[i]:.3f} {u[i]:.4f} {(2+g[i])/3:.4f}" for i in k))
