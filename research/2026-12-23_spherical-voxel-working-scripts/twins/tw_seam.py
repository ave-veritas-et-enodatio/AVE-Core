"""Line Q828 (section 9HC): the seam where a labelled coat is joined to a bare one by a unit quaternion U(x) times a grip y at every voxel, the quaternions standing still.
Three sheets on each side; the outer faces are joined in step, so the only light levels are the seam's. N voxels a side, waves closing on themselves.
Everything but the seam is alike from voxel to voxel and is inverted wave number by wave number; the seam is then put back exactly (its places are a sixth of all).
From that inverse the levels nearest nought are found by repeated steps. Writes out/seam_N_KIND.json.
Run as: python3 tw_seam.py N KIND, KIND one of step, 0, 0.2, 0.4, 0.6, 0.8, 0.9 (how far neighboring quaternions agree)."""
import itertools, json, os, sys
import numpy as np
import scipy.linalg as la
import scipy.sparse.linalg as sl
HERE = os.path.dirname(os.path.abspath(__file__))
S = [np.array([[0, 1], [1, 0]], complex), np.array([[0, -1j], [1j, 0]]), np.diag([1. + 0j, -1.])]
NA, GRIPS, SH = 3, (.25, .5, 1., 1.5, 2., 3., 4., 6., 8.), 1.234e-4
NS = 2 * NA


def box(N):
    X = np.array(list(itertools.product(range(N), repeat=3)))
    ix = lambda p: (p[:, 0] % N) * N * N + (p[:, 1] % N) * N + p[:, 2] % N
    return X, [ix(X + np.eye(3, dtype=int)[i]) for i in range(3)]


def agree(U, nb):
    return float(np.mean([(U * U[n]).sum(1).mean() for n in nb]))


def level(U):
    """Take the mean out and keep every quaternion at length one."""
    for _ in range(400):
        U = U - U.mean(0)
        U = U / np.linalg.norm(U, axis=1)[:, None]
        if abs(U.mean(0)).max() < 1e-13:
            break
    return U


def field(N, kind, draw, nb, X):
    """Unit quaternions with no mean and a given agreement between neighbors."""
    rng = np.random.default_rng(1000 * N + draw)
    if kind == 'step':
        U = np.zeros((N**3, 4))
        U[:, 0] = 1
        return U
    want = float(kind)
    if want == .9:                                             # the longest turns that close on the net: along one side; along two at once; three sides at once, a little shaken
        t = 2 * np.pi * X / N
        if draw == 0:
            U = np.column_stack([np.cos(t[:, 0]), np.sin(t[:, 0]), 0 * t[:, 0], 0 * t[:, 0]])
        elif draw == 1:
            U = np.column_stack([np.cos(t[:, 0]), np.sin(t[:, 0]), np.cos(t[:, 1]), np.sin(t[:, 1])]) / np.sqrt(2)
        else:
            w = np.column_stack([np.cos(t[:, 0]), np.sin(t[:, 0]), .5 * np.cos(t[:, 1]), .5 * np.cos(t[:, 2])]) + .03 * rng.normal(size=(N**3, 4))
            U = level(w)
        return U @ np.linalg.qr(rng.normal(size=(4, 4)))[0]
    U0 = level(rng.normal(size=(N**3, 4)))
    if want == 0:
        return U0
    back = [np.argsort(n) for n in nb]
    def smooth(a):
        U = U0
        for _ in range(12):
            U = level(U + a * sum(U[n] + U[b] for n, b in zip(nb, back)))
        return U
    lo, hi = 0., 1.
    for _ in range(40):
        a = (lo + hi) / 2
        lo, hi = (a, hi) if agree(smooth(a), nb) < want else (lo, a)
    return smooth(hi)


def alike(N):
    """H without the seam at every wave number: places (sheet, hand) times spin, hand 0 left and 1 right; the last sheet closes on the first."""
    k = 2 * np.pi * np.array(list(itertools.product(range(N), repeat=3))) / N
    C1, C2 = np.zeros((2 * NS, 2 * NS)), np.zeros((2 * NS, 2 * NS))
    for s in range(NS):
        C1[2 * s, 2 * s + 1] = C1[2 * s + 1, 2 * s] = 1
        if s != NA - 1:
            t = (s + 1) % NS
            C2[2 * s + 1, 2 * t] = C2[2 * t, 2 * s + 1] = 1
    hand = np.diag([-1., 1.] * NS)
    m = (1 - np.cos(k)).sum(1)
    h = np.einsum('ab,kst->kasbt', hand, sum(np.sin(k[:, i])[:, None, None] * S[i] for i in range(3))) + np.einsum('kab,st->kasbt', m[:, None, None] * C1 + C2, np.eye(2))
    return h.reshape(N**3, 4 * NS, 4 * NS)


def real_basis():
    """Spin times label in a basis where both kinds of half turn are real."""
    e = np.linalg.eigh(np.kron(np.array([[0, 1], [-1, 0]]), np.array([[0, 1], [-1, 0]])))
    W = e[1].astype(complex)
    W[:, e[0] < 0] *= 1j
    return W


class Seam:
    R, L = 2 * (NA - 1) + 1, 2 * NA                            # right part of the last labelled sheet, left part of the first bare one

    def __init__(self, N):
        self.N, self.X, self.nb = N, *box(N)
        self.h = alike(N)
        self.G = np.linalg.inv(self.h - SH * np.eye(4 * NS))
        self.W = real_basis()
        # the inverse between the seam's own places, in plain space
        pl = np.array([2 * self.R, 2 * self.R + 1, 2 * self.L, 2 * self.L + 1])
        g = np.fft.ifftn(self.G[:, pl[:, None], pl[None, :]].reshape(N, N, N, 4, 4), axes=(0, 1, 2)).reshape(N**3, 2, 2, 2, 2)
        W4 = self.W.reshape(2, 2, 4)
        g = np.einsum('ste,xasbu,utf->xaebf', W4.conj(), g, W4)
        assert abs(g.imag).max() < 1e-9 * abs(g).max()
        d = (self.X[:, None, :] - self.X[None, :, :]) % N
        d = d[..., 0] * N * N + d[..., 1] * N + d[..., 2]
        self.K0 = g.real[d].transpose(2, 0, 3, 4, 1, 5).reshape(8 * N**3, 8 * N**3)

    def put(self, U, y):
        """Quaternions U and grip y: factor what is left to solve on the seam."""
        N, n = self.N, self.N**3
        M = U[:, 0, None, None] * np.eye(2) + 1j * sum(U[:, i + 1, None, None] * S[i] for i in range(3))   # label from bare
        self.M, self.y = M, y
        b = np.einsum('te,xts,sf->xef', self.W.conj(), np.array([np.kron(np.eye(2), m) for m in M]), self.W)
        assert abs(b.imag).max() < 1e-12
        K = self.K0.copy()
        i = np.arange(n)
        for e in range(4):
            for f in range(4):
                K[4 * i + e, 4 * n + 4 * i + f] += b.real[:, e, f] / y
                K[4 * n + 4 * i + f, 4 * i + e] += b.real[:, e, f] / y
        self.lu = la.lu_factor(K, overwrite_a=True, check_finite=False)

    def free(self, v, A):
        """A matrix of every wave number, applied in plain space; v is voxel, places x spin, label."""
        N = self.N
        f = np.fft.fftn(v.reshape(N, N, N, -1), axes=(0, 1, 2)).reshape(N**3, 4 * NS, 2)
        return np.fft.ifftn((A @ f).reshape(N, N, N, -1), axes=(0, 1, 2)).reshape(N**3, 4 * NS, 2)

    def back(self, v):
        """(H - SH)^-1 v"""
        n = self.N**3
        x = self.free(v.reshape(n, 4 * NS, 2), self.G)
        s = np.stack([x[:, 2 * p:2 * p + 2].reshape(n, 4) @ self.W.conj() for p in (self.R, self.L)])       # to the real basis
        r = s.reshape(-1)
        c = la.lu_solve(self.lu, np.column_stack([r.real, r.imag]), check_finite=False)
        c = (c[:, 0] + 1j * c[:, 1]).reshape(2, n, 4) @ self.W.T
        z = np.zeros((n, 4 * NS, 2), complex)
        for q, p in enumerate((self.R, self.L)):
            z[:, 2 * p:2 * p + 2] = c[q].reshape(n, 2, 2)
        return (x - self.free(z, self.G)).ravel()

    def H(self, v):
        n = self.N**3
        v = v.reshape(n, 4 * NS, 2)
        o = self.free(v, self.h)
        o[:, 2 * self.R:2 * self.R + 2] += self.y * np.einsum('xab,xsb->xsa', self.M, v[:, 2 * self.L:2 * self.L + 2])
        o[:, 2 * self.L:2 * self.L + 2] += self.y * np.einsum('xab,xsa->xsb', self.M.conj(), v[:, 2 * self.R:2 * self.R + 2])
        return o.ravel()

    def low(self, k=6):
        n = 8 * NS * self.N**3
        op = lambda f: sl.LinearOperator((n, n), matvec=f, dtype=complex)
        v0 = np.random.default_rng(0).normal(size=n) + 0j
        e, v = sl.eigsh(op(self.H), k=k, sigma=SH, OPinv=op(self.back), which='LM', ncv=28, tol=1e-9, v0=v0)
        o = np.argsort(abs(e))
        e, v = e[o], v[:, o]
        return e, v, float(np.linalg.norm(self.H(v[:, 0]) - e[0] * v[:, 0]))


if __name__ == '__main__':
    N, kind = int(sys.argv[1]), sys.argv[2]
    q = Seam(N)
    res = dict(N=N, kind=kind, size=8 * NS * N**3, rows=[])
    for draw in range(1 if kind == 'step' else 3):
        U = field(N, kind, draw, q.nb, q.X)
        c = agree(U, q.nb)
        for y in GRIPS:
            q.put(U, y)
            e, v, miss = q.low()
            w = (abs(v[:, 0])**2).reshape(N**3, 2 * NS, 2, 2).sum((0, 2, 3))
            row = dict(draw=draw, agree=c, mean=float(abs(U.mean(0)).max()), grip=y, levels=e.tolist(), on_the_two_seam_sheets=float(w[2 * NA - 2:2 * NA + 2].sum()), miss=miss)
            res['rows'].append(row)
            print(N, kind, draw, f"agree {c:.3f} grip {y:<4} lowest {abs(e[0]):.4f} next {abs(e[1]):.4f} seam weight {row['on_the_two_seam_sheets']:.2f} miss {miss:.0e}", flush=True)
    json.dump(res, open(os.path.join(HERE, 'out', f'seam_{N}_{kind}.json'), 'w'), indent=1)
