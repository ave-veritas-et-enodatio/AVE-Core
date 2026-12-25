"""Line Q818 (section 9HB): one unit quaternion at every contact of the cubic net of section 9H, turned from rest to once round. Writes out/twist_N.json.
The net: one wave on every voxel, half a turn through every square, so two left and two right two-part waves for each label state.
Levels and hands only, nothing is stepped in time. Run as: python3 gr_twist.py 8 (then 10, 12); the three kinds of lump run side by side."""
import itertools, json, os, sys
from multiprocessing import Pool
import numpy as np
import scipy.linalg as la
import scipy.sparse as sp
HERE = os.path.dirname(os.path.abspath(__file__))
S = [np.array([[0, 1], [1, 0]], complex), np.array([[0, -1j], [1j, 0]]), np.diag([1. + 0j, -1.])]
N = int(sys.argv[1]) if len(sys.argv) > 1 else 8
X = np.stack(np.meshgrid(*[np.arange(N)] * 3, indexing='ij'), -1).reshape(-1, 3)
IDX = lambda p: (p[:, 0] % N) * N * N + (p[:, 1] % N) * N + p[:, 2] % N
M = len(X)


def lump(kind):
    """Unit quaternion (a, b) = a + i b.tau on every voxel: a full half turn in the middle, none at the rim."""
    v = X - (N - 1) / 2
    r = np.linalg.norm(v, axis=1)
    t = np.clip(r / (N / 2), 0, 1)
    f = np.pi * (1 - t * t * (3 - 2 * t))
    n = v / r[:, None]
    if kind == 'folded':                                       # same size and steepness, but it covers half of all turns forth and back
        n = np.column_stack([abs(n[:, 0]), n[:, 1:]])
    if kind == 'other way about':
        n = -n
    return np.cos(f), np.sin(f)[:, None] * n


def matrices(kind, lam):
    a, b = lump(kind)
    T = []
    for j in range(3):
        e = np.zeros(3, int)
        e[j] = 1
        y = IDX(X + e)
        a2, b2 = a[y], -b[y]                                   # the turned-back quaternion of the neighbor
        A = a * a2 - (b * b2).sum(1)
        B = a[:, None] * b2 + a2[:, None] * b - np.cross(b, b2)
        s = np.linalg.norm(B, axis=1)
        ang = np.arctan2(s, A)
        u = B / np.where(s > 1e-14, s, 1)[:, None]
        U = np.cos(lam * ang)[:, None, None] * np.eye(2) + 1j * np.sin(lam * ang)[:, None, None] * sum(u[:, c, None, None] * S[c] for c in range(3))
        U = U * np.where(X[:, j] == N - 1, -1, 1)[:, None, None]     # the wave closes with a minus, so none is at rest
        rows = (2 * np.arange(M)[:, None, None] + np.arange(2)[None, :, None] + np.zeros((1, 1, 2), int))
        cols = (2 * y[:, None, None] + np.arange(2)[None, None, :] + np.zeros((1, 2, 1), int))
        T.append(sp.csr_matrix((U.ravel(), (rows.ravel(), cols.ravel())), (2 * M, 2 * M)))
    two = lambda d: sp.diags(np.repeat(d, 2))
    eta = [np.ones(M), (-1.) ** X[:, 0], (-1.) ** (X[:, 0] + X[:, 1])]
    H = sum(two(eta[j]) @ (-.5j * (T[j] - T[j].conj().T)) for j in range(3))
    C = [(t + t.conj().T) / 2 for t in T]
    G0 = sum(C[p[0]] @ C[p[1]] @ C[p[2]] for p in itertools.permutations(range(3))) / 6
    P = lambda p: np.linalg.matrix_power(S[0], p[0]) @ np.linalg.matrix_power(S[1], p[1]) @ np.linalg.matrix_power(S[2], p[2])
    om = np.zeros(M, complex)
    for p in itertools.product((0, 1), repeat=3):
        m = P(p).conj().T @ P([1 - c for c in p])
        assert np.allclose(m, m[0, 0] * np.eye(2))
        om[(X % 2 == np.array(p)).all(1)] = m[0, 0]
    return H.tocsc(), (two(om) @ G0).tocsc(), max(float(abs(x).max()) for x in (ang,))


def near(H, G, k=8, start=None, extra=12):
    """The k levels nearest the middle, with the hand of each (levels that coincide are sorted by hand). Repeated inverse steps on a block of waves;
    the levels are read from the inverse on the block and its next step together, so that no unsettled wave can pose as a level near the middle and
    levels at plus and minus the same height come apart."""
    n, sh = H.shape[0], 1.234e-4
    lu = la.lu_factor(H.toarray() - sh * np.eye(n), overwrite_a=True, check_finite=False)
    inv = lambda b: la.lu_solve(lu, b, check_finite=False)
    rng = np.random.default_rng(1)
    B = rng.normal(size=(n, k + extra)) + 1j * rng.normal(size=(n, k + extra)) if start is None else start
    for it in range(20):
        for _ in range(4):
            B = np.linalg.qr(inv(B))[0]
        Q = np.linalg.qr(np.hstack([B, inv(B)]))[0]
        Z = inv(Q)
        m, W = np.linalg.eigh((Q.conj().T @ Z + Z.conj().T @ Q) / 2)
        o = np.argsort(-abs(m))[:k + extra]
        B, m = Q @ W[:, o], m[o]
        miss = float(np.linalg.norm(H @ B[:, :k] - B[:, :k] * (sh + 1 / m[:k]), axis=0).max())
        if miss < 1e-7:
            break
    e = sh + 1 / m[:k]
    o = np.argsort(e)
    E, v = e[o], B[:, :k][:, o]
    out, i = [], 0
    while i < k:
        j = i + 1
        while j < k and E[j] - E[j - 1] < 1e-6:
            j += 1
        h = np.linalg.eigvalsh(v[:, i:j].conj().T @ (G @ v[:, i:j]))
        out += [(float(E[i]), float(x)) for x in h]
        i = j
    return out, B, miss


def follow(kind):
    rows, B, worst = [], None, 0.
    for l in LAM:
        H, G, step = matrices(kind, l)
        r, B, miss = near(H, G, start=B)
        rows.append(r)
        worst = max(worst, miss)
    return kind, rows, worst, step


LAM = np.linspace(0, 1, 21 if N == 8 else 11)
if __name__ == '__main__':
    H, G, _ = matrices('once round', 0.)
    res = dict(N=N, lam=LAM.tolist(), H_hermitian=float(abs(H - H.conj().T).max()), G_hermitian=float(abs(G - G.conj().T).max()), G_commutes_at_rest=float(abs(H @ G - G @ H).max()), kinds={}, miss={}, last_step={})
    with Pool(3) as p:
        for kind, rows, worst, step in p.imap(follow, ('once round', 'other way about', 'folded')):
            res['kinds'][kind], res['miss'][kind], res['last_step'][kind] = rows, worst, step
    json.dump(res, open(os.path.join(HERE, 'out', f'twist_{N}.json'), 'w'))
    print({k: v for k, v in res.items() if k not in ('kinds', 'lam')})
    for kind, rows in res['kinds'].items():
        print(kind)
        for l, r in zip(LAM, rows):
            print(f'{l:.2f} ' + ' '.join(f'{e:+.3f}({h:+.2f})' for e, h in r))
