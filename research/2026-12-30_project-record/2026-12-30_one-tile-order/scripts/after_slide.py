"""After the audit, point 3, the other half: links all alike and coils all alike on the two-brick icosahedral order. How far does an even slide part light's
two straight waves? Electric side as in sliding.py; magnetic side: the least energy of an even field through the bricks' sides (coils on the rhombs), with
the links free to answer. Boxes with unlike fractions hold a known slide. Many cuts, because one box is noisy."""
import sys, json; sys.path.insert(0, '/mnt/project-files/one-tile-order/scripts')
from sliding import *
from scipy.spatial import cKDTree
def both(ps, off):
    X, w, box, S = approximant(ps, off=off); n = len(X); T = cKDTree(np.mod(X + 1e-9, box), boxsize=box); nx = -np.ones((6, n), int)
    for a, e in enumerate(REAL): d, j = T.query(np.mod(X + e + 1e-9, box), distance_upper_bound=1e-5); ok = np.isfinite(d); nx[a, ok] = j[ok]
    li = -np.ones((6, n), int); ok = nx >= 0; m = ok.sum(); li[ok] = np.arange(m); A, I = np.nonzero(ok); J = nx[A, I]; vec = REAL[A]
    D = sp.csr_matrix((np.r_[-np.ones(m), np.ones(m)], (np.r_[np.arange(m), np.arange(m)], np.r_[I, J])), shape=(m, n))
    r, c, v, S2 = [], [], [], []; f = 0
    for a in range(6):
        for b in range(a + 1, 6):
            i = np.nonzero((nx[a] >= 0) & (nx[b] >= 0))[0]; j, k = nx[a, i], nx[b, i]; good = (nx[b, j] >= 0) & (nx[a, k] >= 0); i, j, k = i[good], j[good], k[good]; q = len(i); g = np.arange(f, f + q)
            assert (nx[b, j] == nx[a, k]).all(); r += [g] * 4; c += [li[a, i], li[b, j], li[a, k], li[b, i]]; v += [np.ones(q), np.ones(q), -np.ones(q), -np.ones(q)]; S2.append(np.repeat(np.cross(REAL[a], REAL[b])[None], q, 0)); f += q
    K = sp.csr_matrix((np.concatenate(v), (np.concatenate(r), np.concatenate(c))), shape=(f, m)); S2 = np.concatenate(S2); assert f == 3 * n and m == 3 * n and abs(K @ D).max() < 1e-12
    x = np.column_stack([sl.lsqr(D, vec[:, i], atol=1e-10, btol=1e-10)[0] for i in range(3)]); E = vec - D @ x; eps = E.T @ E / box.prod()
    y = np.column_stack([sl.lsqr(K, S2[:, i], atol=1e-10, btol=1e-10)[0] for i in range(3)]); B = S2 - K @ y; nu = B.T @ B / box.prod(); return eps, nu, n
if __name__ == '__main__':
    seed, cuts = int(sys.argv[1]), int(sys.argv[2]); rg = np.random.default_rng(seed); ps0 = ((2, 1), (3, 2), (3, 2)); s = np.array([slide(*p) for p in ps0]); s = s - s.mean(); R = []
    for _ in range(cuts):
        sh = int(rg.integers(3)); ps = tuple(ps0[(i - sh) % 3] for i in range(3)); e, nu, n = both(ps, rg.uniform(-.5, .5, 3)); mu = np.linalg.inv(nu)
        de = np.roll(np.diag(e), -sh) / np.trace(e) * 3 - 1; dm = np.roll(np.diag(mu), -sh) / np.trace(mu) * 3 - 1; R.append(np.r_[de, dm])
    np.save(f'/tmp/work/after/slide_{seed}.npy', np.array(R)); print('cuts', len(R), 'parts', n, 'slide', s.round(4))
