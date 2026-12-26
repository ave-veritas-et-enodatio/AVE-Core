"""Q979: a foam whose voxels hold nothing.  All of it runs on the lines between neighbors, and a voxel only passes on or turns back.
A voxel passes on what fits a uniform field and turns back the rest, losslessly, in one of three ways: by a chance table, straight back with a chance phase, or straight back and turned over.
What share of the lines' speed do a plain wave, half an electron and light get?"""
import itertools, sys, time
import numpy as np
from scipy.linalg import lu_factor, lu_solve, null_space, polar
from scipy.spatial import Voronoi, ConvexHull
from nl_foam import strewn
sig = np.array([[[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]]], complex)

def foam(n, gap, rng):
    side = n**(1/3); P = strewn(n, gap, rng, side); I = np.array(list(itertools.product((0, 1, -1), repeat=3))); A = (P[None] + I[:, None]*side).reshape(-1, 3); V = Voronoi(A); W = []
    for (i, j), v in zip(V.ridge_points, V.ridge_vertices):
        if i > j: i, j = j, i
        if i >= n or -1 in v: continue
        if j < n or tuple(I[j//n]) > (0, 0, 0):            # each wall once
            d = A[j] - A[i]; L = np.linalg.norm(d); X = V.vertices[v]; B = np.linalg.svd(d[None]/L)[2][1:]; W.append((i, j % n, ConvexHull(X @ B.T).volume, L, *(d/L)))
    return np.array(W), side**3

def spinor(n): th, ph = np.arccos(np.clip(n[2], -1, 1)), np.arctan2(n[1], n[0]); return np.array([np.cos(th/2), np.sin(th/2)*np.exp(1j*ph)])

def fields(kind, n):
    """rows: what a uniform field puts on a line that runs along n (one row a kind of ray)"""
    if kind == 'plain': return np.r_[1, n][None]/2**.5
    if kind == 'half': return spinor(n).conj()[None]
    o = np.array([1., .3, .7]); e1 = np.cross(n, o); e1 *= np.sign(e1[np.argmax(np.abs(e1))]); e1 /= np.linalg.norm(e1); e2 = np.cross(n, e1); e2 *= np.sign(e2[np.argmax(np.abs(e2))])   # the same two directions for both ways along a line
    return np.array([np.r_[x, np.cross(n, x)] for x in (e1, e2)])/2**.5

def build(W, kind, way, rng):
    m = {'plain': 1, 'half': 1, 'light': 2}[kind]; nw = len(W); nv = int(max(W[:, 0].max(), W[:, 1].max())) + 1; N = 2*nw*m; S = np.zeros((N, N), complex); fit = 0
    slot = lambda w, back: slice((2*w + back)*m, (2*w + back)*m + m)      # ray on wall w, running i to j (0) or j to i (1)
    for v in range(nv):
        ends = [(w, 0) for w in range(nw) if W[w, 0] == v] + [(w, 1) for w in range(nw) if W[w, 1] == v]; o, i_, F_in, F_out = [], [], [], []
        for w, side in ends:
            out = W[w, 4:7]*(1 if side == 0 else -1); a = W[w, 2]**.5; o += list(range(*slot(w, side).indices(N))); i_ += list(range(*slot(w, 1-side).indices(N))); F_out.append(a*fields(kind, out)); F_in.append(a*fields(kind, -out))
        A, B = np.vstack(F_in).astype(complex), np.vstack(F_out).astype(complex); G = A.conj().T @ A; fit = max(fit, np.abs(G - B.conj().T @ B).max()/np.abs(G).max()); s0 = B @ np.linalg.inv(G) @ A.conj().T
        a, b = null_space(A.conj().T), null_space(B.conj().T); r = b.conj().T @ np.diag(-np.ones(len(o)) if way == 'back' else np.exp(2j*np.pi*rng.random(len(o)))) @ a if way != 'chance' else np.linalg.qr(rng.normal(size=(a.shape[1],)*2) + 1j*rng.normal(size=(a.shape[1],)*2))[0]
        S[np.ix_(o, i_)] = s0 + b @ polar(r)[0] @ a.conj().T
    n = np.repeat(np.stack([W[:, 4:7], -W[:, 4:7]], 1).reshape(-1, 3), m, axis=0); d = np.repeat(W[:, 3], 2*m); return S, n, d, fit

def slow(S, n, d, k, delay=None):
    """the slowest waves: all w with S exp(i(w delay - k.n d)) a = a, w near nought"""
    delay = d if delay is None else delay; Dk = np.exp(-1j*(n @ k)*d); N = len(d); rng = np.random.default_rng(0)
    def near(w0, many, steps):
        M = S*(Dk*np.exp(1j*w0*delay)); lu = lu_factor(np.eye(N) - M); Y = np.linalg.qr(rng.normal(size=(N, many)) + 0j)[0]
        for _ in range(steps): X = lu_solve(lu, 1j*M @ (delay[:, None]*Y)); T = Y.conj().T @ X; Y = np.linalg.qr(X)[0]
        X = lu_solve(lu, 1j*M @ (delay[:, None]*Y)); return w0 + 1/np.linalg.eigvals(Y.conj().T @ X)
    return near

if __name__ == '__main__':
    t0 = time.time(); n0 = int(sys.argv[1]) if len(sys.argv) > 1 else 24
    want = dict(plain=3**-.5, half=1/3, light=.5); names = dict(chance='by a chance table', phase='straight back, each ray with a chance phase', back='straight back, turned over')
    for seed in (1, 2, 3):
        rng = np.random.default_rng(40+seed); W, room = foam(n0, .8 if seed < 3 else 0., rng); T = np.einsum('w,wa,wb->ab', W[:, 2]*W[:, 3], W[:, 4:7], W[:, 4:7]); lines = (W[:, 2]*W[:, 3]).sum()/W[:, 2].sum()
        print(f"foam {seed}: {n0} voxels, {2*len(W)/n0:.1f} walls each, {'none nearer than 0.8' if seed < 3 else 'pure chance'}; sum of area x length x n n = room to {np.abs(T/room - np.eye(3)).max():.0e}")
        for kind in ('plain', 'half', 'light'):
            for way in ('chance', 'phase', 'back'):
                S, n, d, fit = build(W, kind, way, rng); loss = np.abs(S.conj().T @ S - np.eye(len(S))).max(); still = int((np.abs(np.angle(np.linalg.eigvals(S))) < 1e-9).sum()); got = {1e-4: [], 1e-2: []}
                for kk, dirs in ((1e-4, 4), (1e-2, 2)):
                    for q in range(dirs):
                        u = rng.normal(size=3); u /= np.linalg.norm(u); w = slow(S, n, d, kk*u)(1.13*want[kind]*kk, 8, 5); w = w[np.argsort(np.abs(w - want[kind]*kk))][:2 if kind == 'light' else 1]; got[kk] += [x.real/kk for x in w]
                w = slow(S, n, d, 1e-4*u, np.ones(len(d)))(1.13*want[kind]*lines*1e-4, 8, 5); tick = w[np.argmin(np.abs(w - want[kind]*lines*1e-4))].real/1e-4/lines; m = {'plain': 4, 'half': 2, 'light': 6}[kind]; g = np.array(got[1e-4]); h = np.array(got[1e-2])
                print(f"   {kind:6s} the rest {names[way]:44s} waves that stand still {still:3d} (uniform fields {m}); share at k = 0.0001: {g.min():.6f} to {g.max():.6f}, by hand {want[kind]:.6f}; at k = 0.01 {h.min():.4f} to {h.max():.4f}; one tick a line {tick:.4f}; lossless to {max(loss, fit):.0e}  [{time.time()-t0:.0f} s]", flush=True)
    print("\nany spin: flow over store of a uniform field, lines alike in all directions")
    x, wx = np.polynomial.legendre.leggauss(12); ph = 2*np.pi*np.arange(24)/24
    for s2 in (1, 2, 3, 4):
        s = s2/2; m = np.arange(s, -s-1, -1); Jz = np.diag(m); Jp = np.diag(np.sqrt(s*(s+1) - m[1:]*(m[1:]+1)), 1); Jx, Jy = (Jp + Jp.T)/2, (Jp - Jp.T)/2j; F = np.zeros((s2+1,)*2, complex); G = F.copy()
        for c, w in zip(x, wx):
            for p in ph:
                r = np.array([np.sqrt(1-c*c)*np.cos(p), np.sqrt(1-c*c)*np.sin(p), c]); e, V = np.linalg.eigh(r[0]*Jx + r[1]*Jy + r[2]*Jz); a = V[:, -1:]; F += w*c*(a @ a.conj().T); G += w*(a @ a.conj().T)
        print(f"   spin {s}: {np.linalg.eigvals(np.linalg.solve(G, F)).real.max():.6f}, by hand s/(s+1) = {s/(s+1):.6f}")
