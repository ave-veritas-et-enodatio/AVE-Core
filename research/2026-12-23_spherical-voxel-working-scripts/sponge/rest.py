"""Q1627 to Q1629, first half of Q1630: what an ordered sponge keeps at rest.  usage: rest.py <sponge> [grid] [strengths]
levels in hbar v/s, s = distance of nearest unlike neighbors; strength M0 s = how many depths go into s"""
import sys, time, itertools
import numpy as np
import scipy.fft as sf
from scipy.spatial import cKDTree
from waves import sponge, grid, signs, distances, Wave, SX, SY, SZ

I2 = np.eye(2); G5 = np.kron(SZ, I2); AL = [np.kron(SZ, q) for q in (SX, SY, SZ)]

def halves(W, U):
    """inside the space of the four waves at rest: speed, the true left/right matrix, and the density of the two halves"""
    Y = U.reshape(4, 4, -1); E = lambda O: np.einsum('iag,ab,jbg->ij', Y.conj(), O, Y)
    a = [E(o) for o in AL]
    v = np.sqrt(np.mean([np.trace(x @ x).real/4 for x in a]))
    even = max(np.abs(x @ y + y @ x - 2*v*v*(i == j)*np.eye(4)).max() for i, x in enumerate(a) for j, y in enumerate(a))
    chi = -1j*a[0] @ a[1] @ a[2]/v**3
    w, C = np.linalg.eigh((chi + chi.conj().T)/2)
    g = np.linalg.eigvalsh(E(G5))
    R = sf.ifftn(U, axes=(2,3,4), workers=2)*np.sqrt(np.prod(W.shape))
    D = []
    for part in (C[:, :2], C[:, 2:]):
        psi = np.einsum('js,jaxyz->saxyz', part, R); D.append((np.abs(psi)**2).sum((0,1)))
    return v, even, w, g, D[0], D[1], chi, C

def windows(A, P, Q, X):
    """for each grid point the kind of window between unlike voxels that lies nearest straight ahead (by distance of the two voxels), and the areas"""
    al = np.vstack([P, Q]); sg = np.r_[np.ones(len(P)), -np.ones(len(Q))]
    sh = np.array(list(itertools.product(range(-2,3), repeat=3))) @ A
    S = (al[:,None] + sh[None]).reshape(-1,3); q = np.repeat(sg, len(sh))
    d, i = cKDTree(S).query(X.reshape(-1,3), k=14, workers=2)
    own = q[i[:,0]]; k = np.argmax(q[i] != own[:,None], 1)                   # nearest voxel of the other sign
    pair = np.linalg.norm(S[i[:,0]] - S[i[np.arange(len(i)), k]], axis=1)
    return pair.round(4).reshape(X.shape[:-1]), ((d[np.arange(len(i)),k]**2 - d[:,0]**2)/(2*pair)).reshape(X.shape[:-1])

if __name__ == '__main__':
    name = sys.argv[1]; A, P, Q = sponge(name)
    N = int(sys.argv[2]) if len(sys.argv) > 2 else {'D':25,'K1':19,'K2':27,'G':33}[name]
    strengths = [float(x) for x in sys.argv[3].split(',')] if len(sys.argv) > 3 else [1,3,6,12]
    X = grid(A, N); s = signs(A, P, Q, X); h = abs(np.linalg.det(A))**(1/3)/N
    pair, away = windows(A, P, Q, X)
    print(f"sponge {name}, grid {N}^3 for one repeat of {len(P)+len(Q)} voxels, step {h:.3f} s")
    U = None
    for m in strengths:
        t = time.time(); W = Wave(A, m*s); e, V, r = W.lowest(8, tol=1e-9, it=150)
        z = W.signed(V[:4]); v, even, w, g, DL, DR, *_ = halves(W, V[:4])
        dens = DL + DR
        out = f"  M0 s = {m:4.1f}: levels {np.round(e,4)}  four at rest at most {np.abs(z).max()/m:.1e} M0; speed {v:.4f} v (even in all directions to {even:.1e}); true left/right matrix {np.round(g,3)}; density of the two halves equal to {np.abs(DL-DR).max()/dens.max():.1e}"
        near = away < max(1.0/m, h)                                          # within a depth of the wall
        kinds = np.unique(pair[near]); tot = dens[near].sum(); ar = near.sum()
        out += "; load per area by kind of window (distance of its two voxels: load over mean) " + ", ".join(f"{k:.3f}: {dens[near & (pair==k)].sum()/tot/((near & (pair==k)).sum()/ar):.2f} of area share {(near & (pair==k)).sum()/ar:.2f}" for k in kinds)
        out += f"; share of the wave within a depth of a wall {dens[near].sum()/dens.sum():.2f} on {near.mean():.2f} of space   [{W.iterations} rounds, {time.time()-t:.0f} s]"
        print(out, flush=True)
