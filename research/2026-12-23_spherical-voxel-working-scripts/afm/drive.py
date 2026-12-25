"""Q1668: can the electron's own filled waves drive a pattern of plus and minus?  200 patterns against one sign everywhere, same mean square.
Proof for any grid: H^2 = p^2 + M^2 + (part without diagonal), and the trace of a square root is largest when nothing stands beside the diagonal."""
import os, sys, time, itertools
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'sponge'))
from sea import H                                                             # noqa: E402

rng = np.random.default_rng(8); N = 5; A = 2/np.sqrt(3)*np.eye(3); t = time.time(); r = np.arange(N)/N
X = np.stack(np.meshgrid(r, r, r, indexing='ij'), -1); hs = [h for h in itertools.product(range(-2, 3), repeat=3) if h > (0, 0, 0)]; out = []
for j in range(200):
    M = sum(rng.normal()*np.cos(2*np.pi*(X @ np.array(hs[i])) + rng.uniform(0, 6.3)) for i in rng.choice(len(hs), rng.integers(1, 12), replace=False))
    if rng.random() < .5: M = np.sign(M)*np.abs(M)**.2
    M = M - rng.integers(0, 2)*M.mean(); m = 10**rng.uniform(-.5, 1.1); M = M/np.sqrt((M**2).mean())*m
    k = rng.uniform(-.5, .5, 3)*2*np.pi/A[0, 0]; h, G = H(A, M, k)
    out.append((m, -np.abs(np.linalg.eigvalsh(h)).sum()/2/2, -2*np.sqrt((G**2).sum(1) + m*m).sum()/2))
Z = np.array(out); gap = Z[:, 1] - Z[:, 2]
print(f"200 patterns, swing {Z[:,0].min():.2f} to {Z[:,0].max():.1f} beats: the pattern lies higher than one sign everywhere in {int((gap > 0).sum())} of 200; by {gap.min():.4f} to {gap.max():.1f} beats a voxel; over the square of the swing {np.min(gap/Z[:,0]**2):.4f} to {np.max(gap/Z[:,0]**2):.3f}   [{time.time()-t:.0f} s]")
