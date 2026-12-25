"""The electron's wave in a sponge of plus and minus voxels: H = alpha.p + beta M(r), hbar v = 1.

One repeat of the pattern on a grid with an odd number of points a side; momentum by Fourier sums; lowest levels of H^2
by a block method with the free wave as a guide.  Lengths in units of the spacing s of unlike neighbors
(sponge K1, K2: through a six-sided window; D: through a port; G: see below), levels in hbar v / s.
"""
import itertools, sys, time
import numpy as np
import scipy.fft as sf
from scipy.spatial import cKDTree

# ------------------------------------------------------------------ the four sponges: cell vectors, plus voxels, minus voxels
def sponge(name):
    """cell vectors (rows), positions of plus and of minus voxels, all with the point of inversion at the origin; spacing s = 1"""
    if name == 'D':                                                         # four-port net, voxels grown until space is filled
        a = 4/np.sqrt(3)
        A = a*np.array([[0,.5,.5],[.5,0,.5],[.5,.5,0]]); c = a/8*np.ones(3)
        return A, np.array([-c]), np.array([c])
    if name == 'K1':                                                        # Kelvin's foam, unlike through all eight six-sided windows
        a = 2/np.sqrt(3); c = a/4*np.ones(3)
        return a*np.eye(3), np.array([-c]), np.array([c])
    if name == 'K2':                                                        # Kelvin's foam, like neighbors set as the four ports
        a = 2/np.sqrt(3)                                                    # bcc cube; the repeat is a face-centered cell of side 2a
        A = 2*a*np.array([[0,.5,.5],[.5,0,.5],[.5,.5,0]])
        t = a*np.array([.5,.5,.5])
        plus = np.array([0*t, t]); minus = np.array([2*t, 3*t])            # fcc nets at 0, 1/4 (plus) and 1/2, 3/4 (minus) of the body diagonal
        c = 1.5*t                                                           # halfway between voxel 1 (plus) and voxel 2 (minus)
        return A, plus - c, minus - c
    if name == 'G':                                                         # three-port net and its mirror image
        a = 1.0
        A = a/2*np.array([[-1,1,1],[1,-1,1],[1,1,-1]])                      # body-centered cell
        p = a*np.array([(1/8,1/8,1/8),(3/8,7/8,5/8),(7/8,5/8,3/8),(5/8,3/8,7/8)])
        s = np.sqrt(3)/4                                                    # nearest unlike neighbor (1.2247 bonds of the three-port net)
        return A/s, p/s, -p/s
    raise ValueError(name)

def grid(A, N, box=(1,1,1)):
    """points of an odd grid over a box of repeats, centered on the origin"""
    n = [N*b for b in box]
    fr = [sf.fftfreq(m, 1/m)/m*b for m, b in zip(n, box)]
    F = np.stack(np.meshgrid(*fr, indexing='ij'), -1)
    return F @ A

def distances(X, A, sites, box=None, reach=2):
    """distance from each grid point to the nearest of `sites` (repeated)"""
    sh = np.array(list(itertools.product(range(-reach, reach+1), repeat=3))) @ A
    t = cKDTree((sites[:,None] + sh[None]).reshape(-1,3))
    d, _ = t.query(X.reshape(-1,3), workers=2)
    return d.reshape(X.shape[:-1])

def depth_in(A, plus, minus, X):
    """how far inside a plus voxel (or, negative, inside a minus voxel) a point lies, counted straight through a window"""
    return (distances(X, A, minus) - distances(X, A, plus))/2

def signs(A, plus, minus, X, shift=0., thick=0.):
    """+1 in plus voxels, -1 in minus voxels; the wall is `thick` wide (0: sudden) and moved by `shift` into the minus side"""
    x = depth_in(A, plus, minus, X) + shift
    if thick > 0: return np.clip(2*x/thick, -1, 1)
    return np.where(np.abs(x) < 1e-9, 0., np.sign(x))

SX = np.array([[0,1],[1,0]], complex); SY = np.array([[0,-1j],[1j,0]]); SZ = np.diag([1.,-1.]).astype(complex)

class Wave:
    def __init__(self, A, M, k=(0,0,0), box=(1,1,1), dtype=np.complex128):
        self.M = M.astype(np.float64 if dtype == np.complex128 else np.float32); self.shape = M.shape; self.dtype = dtype
        L = A*np.array(box)[:,None]; B = 2*np.pi*np.linalg.inv(L).T
        G = np.stack(np.meshgrid(*[sf.fftfreq(m, 1/m) for m in M.shape], indexing='ij'), -1) @ B
        self.p = (G + np.asarray(k, float)).astype(self.M.dtype); self.p2 = (self.p**2).sum(-1)
        self.n = M.size; self.m0 = np.sqrt((M**2).mean())
    def H(self, u):
        """u: (columns, 4, grid) in momentum space; first two parts run right-handed, last two left-handed"""
        p = self.p; out = np.empty_like(u)
        def sp(a, b): return p[...,2]*a + (p[...,0]-1j*p[...,1])*b, (p[...,0]+1j*p[...,1])*a - p[...,2]*b
        x, y = sp(u[:,0], u[:,1]); z, w = sp(u[:,2], u[:,3])
        r = sf.ifftn(u, axes=(2,3,4), workers=2)*self.M
        m = sf.fftn(r, axes=(2,3,4), workers=2)
        out[:,0] = x + m[:,2]; out[:,1] = y + m[:,3]; out[:,2] = -z + m[:,0]; out[:,3] = -w + m[:,1]
        return out
    def lowest(self, m=8, tol=1e-9, it=200, start=None, seed=0, extra=4, strict=4, loose=1e-4, verbose=False):
        """lowest m levels of H^2 (block method after Knyazev); returns |E| sorted, vectors in momentum space, remainders.
        the first `strict` are followed to `tol`, the others to `loose` (the error of a level goes as the remainder squared)"""
        rng = np.random.default_rng(seed); b = m + extra; sh = (b, 4) + self.shape
        if start is None:
            X = rng.normal(size=sh) + 1j*rng.normal(size=sh); X /= (1 + self.p2)**1.5
            near = np.argsort(self.p2.ravel(), kind='stable')[:b//4 + 1]     # the free wave's lowest levels lead the way
            for j in range(b):
                X[j] *= 0.05/np.sqrt((np.abs(X[j])**2).sum()); X[j, j % 4].reshape(-1)[near[j//4]] += 1
        else:
            X = start
            if len(X) < b:
                more = rng.normal(size=(b-len(X), 4) + self.shape) + 1j*rng.normal(size=(b-len(X), 4) + self.shape)
                X = np.concatenate([X, more/(1 + self.p2)**1.5])
        X = X.reshape(b, -1).astype(self.dtype)
        pre = np.tile((1/(self.p2 + self.m0**2 + 1e-3)).ravel(), 4)
        def HH(Y):
            Y = Y.reshape((len(Y), 4) + self.shape); return self.H(self.H(Y)).reshape(len(Y), -1)
        def orth(Y): return np.linalg.solve(np.linalg.cholesky(Y.conj() @ Y.T).conj(), Y)
        def away(Y, Z): return Y - (Y @ Z.conj().T) @ Z
        lim = np.r_[np.full(strict, tol), np.full(b-strict, loose)]*max(1., self.m0)
        X = orth(X); AX = HH(X); P = None
        for i in range(it):
            K = X.conj() @ AX.T; e, C = np.linalg.eigh((K + K.conj().T)/2); X = C.T @ X; AX = C.T @ AX
            R = AX - e[:,None]*X; res = np.linalg.norm(R, axis=1)
            if verbose and i % 10 == 0: print(i, np.sqrt(np.abs(e[:m])).round(5), res[:m].max())
            if np.all(res[:m] < lim[:m]): break
            act = res > lim                                                  # only what is not yet settled goes on
            D = R[act]*pre
            if P is not None: D = np.vstack([D, P])
            D /= np.linalg.norm(D, axis=1)[:,None]
            for _ in range(2): D = away(D, X)
            g, V = np.linalg.eigh(D.conj() @ D.T); ok = g > 1e-10*g[-1]
            D = (V[:,ok]/np.sqrt(g[ok])).T @ D; D = away(D, X); D /= np.linalg.norm(D, axis=1)[:,None]
            AD = HH(D); S = np.vstack([X, D]); AS = np.vstack([AX, AD])
            K = S.conj() @ AS.T; G = S.conj() @ S.T; w, T = np.linalg.eigh((G + G.conj().T)/2); T = T/np.sqrt(w)
            e, C = np.linalg.eigh(T.conj().T @ ((K + K.conj().T)/2) @ T); C = (T @ C)[:, :b]
            P = (C[b:, act]).T @ D                                           # the last step, for the next round
            X = C.T @ S; AX = C.T @ AS
            if i % 12 == 11: X = orth(X); AX = HH(X)                          # clean up rounding
        self.iterations = i
        return np.sqrt(np.abs(e[:m])), X[:m].reshape((m, 4) + self.shape), res[:m]
    def signed(self, X):
        """levels with their sign inside the space of the given columns"""
        Y = X.reshape(len(X), -1); return np.linalg.eigvalsh(Y.conj() @ self.H(X).reshape(len(X), -1).T)

if __name__ == '__main__':
    for name in ('D','K1','K2','G'):
        A, P, Q = sponge(name)
        V = abs(np.linalg.det(A)); n = len(P)+len(Q)
        d = np.sort([np.linalg.norm(p - q + t@A) for p in P for q in Q for t in map(np.array, itertools.product(range(-2,3), repeat=3))])
        X = grid(A, 21); s = signs(A, P, Q, X); s2 = signs(A, P, Q, -X)
        print(f"{name}: {n} voxels a repeat, room of a voxel {V/n:.4f} s^3, unlike neighbors at {np.unique(d.round(6))[:3]}, plus {np.mean(s>0):.4f} minus {np.mean(s<0):.4f}, turned inside out exactly opposite: {np.abs(s+s2).max()==0}")
    A, P, Q = sponge('D')
    for N in (15, 21, 27):
        X = grid(A, N); W = Wave(A, 6*signs(A, P, Q, X)); t = time.time()
        e, U, r = W.lowest(8, verbose=False)
        print(N, e.round(8), r.max(), W.iterations, f"{time.time()-t:.1f} s")
