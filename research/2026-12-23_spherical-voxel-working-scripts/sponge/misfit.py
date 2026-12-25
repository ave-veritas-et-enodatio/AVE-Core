"""Q1633: one voxel with the wrong sign, and a swapped pair, in boxes of many voxels.  usage: misfit.py <sponge> <strength> <box> [grid a repeat]
weight times room: the weight that one misfit gives the electron of the box, times the room of the box, in beats of a voxel times the room of one voxel"""
import sys, time, itertools
import numpy as np
from scipy.spatial import cKDTree
from waves import sponge, Wave
import scipy.fft as sf

name = sys.argv[1]; m = float(sys.argv[2]); box = tuple(int(c) for c in sys.argv[3].split('x')); N = int(sys.argv[4]) if len(sys.argv) > 4 else 13
A, P, Q = sponge(name); cells = np.prod(box); per = len(P)+len(Q); vox = abs(np.linalg.det(A))/per
n = [N*b if (N*b) % 2 else N*b + 1 for b in box]                             # odd number of points a side
fr = [sf.fftfreq(k, 1/k)/k*b for k, b in zip(n, box)]
X = np.stack(np.meshgrid(*fr, indexing='ij'), -1) @ A
rep = np.array(list(itertools.product(*[range(b) for b in box])))
S = np.concatenate([s + rep @ A for s in np.vstack([P, Q])]); sign = np.repeat(np.r_[np.ones(len(P)), -np.ones(len(Q))], cells)
L = A*np.array(box)[:,None]; sh = np.array(list(itertools.product((-2,-1,0,1,2), repeat=3))) @ L
far = (S[:,None] + sh[None]).reshape(-1,3); own = np.repeat(np.arange(len(S)), len(sh))
c = L.sum(0)*0; keep = np.linalg.norm(far - 0, axis=1) < np.linalg.norm(X.reshape(-1,3), axis=1).max() + 2.5
tree = cKDTree(far[keep]); own = own[keep]
d, i = tree.query(X.reshape(-1,3), k=16, workers=2); near = own[i]
h = (abs(np.linalg.det(L))/np.prod(n))**(1/3)

def bias(sg):
    """bias with a wall one and a half steps thick between nearest voxels of unlike sign"""
    q = sg[near]; best = np.full(len(d), np.inf)
    me = q[:,0]; un = q != me[:,None]; k = np.where(un.any(1), un.argmax(1), 0)
    x = np.where(un.any(1), (d[np.arange(len(d)), k] - d[:,0])/2, 9.)
    return (me*np.clip(2*x/(1.5*h), 0, 1)).reshape(X.shape[:-1])

def weight(sg, start=None):
    W = Wave(L, m*bias(sg)); e, V, r = W.lowest(4, it=150, tol=1e-6, strict=4, start=start, seed=3)
    return W.signed(V), V, W, bias(sg).mean()

t = time.time(); z0, V0, W0, im0 = weight(sign)
print(f"sponge {name}, M0 s = {m:g}, box of {len(S)} voxels, grid {n}, step {h:.3f} s: no misfit: {np.abs(z0).max():.1e}, imbalance {im0:.1e}   [{time.time()-t:.0f} s]", flush=True)
plus0 = 0; minus0 = np.argmin(np.linalg.norm(((S[plus0] - S + (L.sum(0)/2)) @ np.linalg.inv(L) % 1 - .5) @ L, axis=1) + 99*(sign > 0))
room = len(S)
for what, flips in (('one plus voxel made minus', [plus0]), ('one minus voxel made plus', [minus0]), ('these two, neighbors, swapped', [plus0, minus0])):
    t = time.time(); sg = sign.copy(); sg[flips] *= -1
    z, V, W, im = weight(sg, start=V0.copy()); e = np.abs(z)
    b = np.array([1,1,-1,-1])                                                # the sign of the weight: from the bias taken over the four waves at rest without misfit
    Y0 = V0.reshape(4,4,-1); B0 = np.kron(np.array([[0,1],[1,0]]), np.eye(2)); ref = np.einsum('iag,ab,jbg->ij', Y0.conj(), B0, Y0)
    Y = V.reshape(4,-1); over = Y.conj() @ V0.reshape(4,-1).T; hz = Y.conj() @ W.H(V).reshape(4,-1).T
    s = np.sign(np.trace(over.conj().T @ hz @ over @ ref).real)
    print(f"  {what}: weight {s*e.mean():+.5f} (four alike to {np.ptp(e):.0e}), imbalance {im:+.5f}; weight x room = {s*e.mean()*room:+.3f} beats x voxels; per imbalance {e.mean()/abs(im) if abs(im)>1e-9 else float('nan'):.2f}   [{W.iterations} rounds, {time.time()-t:.0f} s]", flush=True)
