"""Reads light on any net of the sweep's bench (parts, links with a capacitor, loops with a coil) finely enough to see
skew (does the pace differ by direction?), split (do light's two straight waves differ?) and hand (do left- and
right-turning light differ?) at each power of ks. Lumped, lossless, small signal; no step in time: only resonances.

waves(net, k) returns the 2x2 table W (transverse polarizations) with W = pace^2 * k^2 on a smooth vacuum.
  mean of its two diagonal terms   -> pace and lag, by direction: skew
  its real part without the mean   -> split of the two straight waves
  its imaginary part               -> hand: the two turning waves run at pace*(1 +- h*ks)
"""
import sys, numpy as np, scipy.sparse as sp, scipy.sparse.linalg as sl
sys.path.insert(0, '/tmp/work/sweep')
from engine import nets as N

class Bench:
    def __init__(s, net, box=None, at=None):
        s.net = net; s.box = np.array(box, float) if box is not None else N._cell(net)
        s.m = len(net.tail); s.n = net.n
        r, c, v, sh = [], [], [], []
        for i, lp in enumerate(net.loops):
            for l, sg, q in lp: r.append(i); c.append(l); v.append(sg); sh.append(q)
        s.r, s.c, s.v, s.sh = np.array(r), np.array(c), np.array(v, float), np.array(sh, float)
        s.iL = 1 / np.asarray(net.L, float); s.C = np.asarray(net.C, float); s.vol = net.volume; s.s = (net.volume / net.n)**(1/3)
        s.x = at if at is not None else (np.zeros((1, 3)) if net.n == 1 else N.places(net))
        s.cap = np.einsum('l,li,li->', s.C, net.vec, net.vec) / s.vol / 3
        s.mid = s.x[net.tail] + net.vec / 2
        s.room = s.vol / s.n; s.lift = None
    def tables(s, k):
        ph = np.exp(1j * (s.sh * s.box) @ k)
        K = sp.csr_matrix((s.v * ph, (s.r, s.c)), shape=(len(s.iL), s.m))
        e = np.exp(1j * (s.net.shift * s.box) @ k); l = np.arange(s.m)
        D = sp.csr_matrix((np.concatenate([-np.ones(s.m), e]), (np.concatenate([l, l]), np.concatenate([s.net.tail, s.net.head]))), shape=(s.m, s.n))
        return K, D
    def pace2(s):
        if s.lift is None:
            # a first guess of pace^2, from a lift that is far too strong
            s.lift = 1.0; k = np.array([1e-2, 0, 0]) / s.box.max(); w, _ = s.low(k, 1e4); s.lift = float(np.mean(w[:2]) / (k @ k))
        return s.lift
    def low(s, k, far=100., want=3):
        """the lowest beats squared and their patterns; patterns that only relabel phases are lifted to `far` times light"""
        K, D = s.tables(k); C = sp.diags(s.C); CD = C @ D
        A = (K.conj().T @ sp.diags(s.iL) @ K + far * (s.lift or 1.) / (s.cap * s.room) * CD @ CD.conj().T).tocsc()
        if s.m <= 900:
            w = np.sqrt(s.C); inv = np.linalg.inv(A.toarray()); B = w[:, None] * inv * w[None]; B = (B + B.conj().T) / 2
            e, V = np.linalg.eigh(B); e, V = e[::-1][:want], V[:, ::-1][:, :want]
        else:
            lu = sl.splu(A, permc_spec='MMD_AT_PLUS_A', diag_pivot_thresh=0.0, options=dict(SymmetricMode=True)); w = np.sqrt(s.C)
            op = sl.LinearOperator((s.m, s.m), matvec=lambda y: w * lu.solve((w * y.ravel()).astype(complex)), dtype=complex)
            v0 = (np.exp(1j * s.mid @ k)[:, None] * s.net.vec).sum(1) * w + 1e-3 * np.random.default_rng(0).normal(size=s.m)
            e, V = sl.eigsh(op, k=want, which='LM', tol=1e-13, v0=v0.astype(complex)); o = np.argsort(-e); e, V = e[o], V[:, o]
        return 1 / e, V / w[:, None]
    def waves(s, u, q):
        """the 2x2 table for direction u (unit vector) at wave number q"""
        u = np.asarray(u, float); u = u / np.linalg.norm(u); k = u * q; w, V = s.low(k); 
        a = np.eye(3)[np.argmin(abs(u))]; e1 = a - (a @ u) * u; e1 /= np.linalg.norm(e1); e2 = np.cross(u, e1)
        Dm = np.einsum('l,lp,li->ip', s.C * np.exp(-1j * s.mid @ k), V[:, :2], s.net.vec) / s.vol
        T = np.array([e1 @ Dm, e2 @ Dm]); U, _, Vh = np.linalg.svd(T); Q = U @ Vh
        return Q @ np.diag(w[:2]) @ Q.conj().T, w

def read(W, q, s):
    """mean, split (straight), hand from the table, each over k^2"""
    W = W / q**2; m = (W[0, 0] + W[1, 1]).real / 2; a = (W[0, 0] - W[1, 1]).real / 2; b = (W[0, 1] + W[1, 0]).real / 2; h = (W[0, 1] - W[1, 0]).imag / 2
    return m, 2 * np.hypot(a, b), h

def dirs(n, seed=5):
    r = np.random.default_rng(seed); u = r.normal(size=(n, 3)); return u / np.linalg.norm(u, axis=1)[:, None]
