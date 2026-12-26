"""A wave that lives in one voxel and has to vanish at its walls: its lowest level, for cells of a given shape, and how many such waves (one filled level each)
a voxel would have to bring so that no way out is left. Levels in beats; a cell is given by its walls (direction, distance from the middle)."""
from hd_lib import *
from scipy.sparse import csr_matrix, diags
from scipy.sparse.linalg import eigsh
from scipy.spatial import HalfspaceIntersection
def level(n, h, m=30, many=1):
    """lowest omega of -laplace u = omega^2 u, u = 0 on the walls; grid of about m points across, walls met at their true distance"""
    n = np.asarray(n, float); h = np.asarray(h, float)
    from scipy.optimize import linprog
    o = linprog([0, 0, 0, -1], A_ub=np.c_[n, np.ones(len(n))], b_ub=h, bounds=[(None, None)] * 3 + [(0, None)]); c = o.x[:3]
    v = HalfspaceIntersection(np.c_[n, -h], c).intersections; lo, hi = v.min(0), v.max(0); d = (np.prod(hi - lo)) ** (1 / 3) / m
    ax = [np.arange(a + .37 * d, b, d) for a, b in zip(lo, hi)]; G = np.stack(np.meshgrid(*ax, indexing='ij'), -1); S = G.shape[:3]
    r = h - G @ n.T; ins = (r > 1e-9 * d).all(-1); idx = -np.ones(S, int); idx[ins] = np.arange(ins.sum()); P = np.argwhere(ins); R = r[ins]
    diag = np.zeros(len(P)); I, J = [], []
    for a in range(3):
        for s in (1, -1):
            q = P.copy(); q[:, a] += s; ok = (q[:, a] >= 0) & (q[:, a] < S[a]); k = np.where(ok, idx[tuple(np.where(ok[:, None], q, 0).T)], -1)
            with np.errstate(divide='ignore'): t = np.where(s * n[:, a] > 1e-12, R / np.maximum(s * n[:, a], 1e-300), np.inf).min(1) / d
            inn = k >= 0; diag += np.where(inn, 1., 1 / np.clip(t, 1e-3, 1.)); I.append(np.arange(len(P))[inn]); J.append(k[inn])
    I, J = np.concatenate(I), np.concatenate(J); M = (diags(diag) - csr_matrix((np.ones(len(I)), (I, J)), shape=(len(P),) * 2)) / d ** 2
    e = np.sqrt(np.sort(eigsh(M.tocsc(), k=many, sigma=0, which='LM')[0]))
    return (e[0], len(P)) if many == 1 else e
def cell(F, i=0):
    a, b = F.i == i, F.j == i; return np.r_[F.u[a], -F.u[b]], np.r_[F.hi[a], F.hj[b]]
if __name__ == '__main__':
    e = np.eye(3); box = lambda a, b, c: (np.r_[e, -e], np.array([a, b, c] * 2) / 2)
    print('check: cube %.4f (pi root 3 = %.4f), flat box .1: %.3f (%.3f)' % (level(*box(1, 1, 1))[0], np.pi * 3 ** .5, level(*box(10 ** .5, 10 ** .5, .1))[0], np.pi * np.sqrt(100 + .2)))
    f = np.random.default_rng(0).normal(size=(400, 3)); f /= np.linalg.norm(f, axis=1)[:, None]; print('check: ball of radius 1, by 400 flat walls: %.4f (pi = %.4f, a little under for the flat walls)' % (level(f, np.ones(400))[0], np.pi))
    T = np.array([[1, 1, 1], [1, -1, -1], [-1, 1, -1], [-1, -1, 1]]) / np.sqrt(3); V = 8 * np.sqrt(3); print('regular tetrahedron of room 1: %.3f' % (level(T, np.ones(4) / V ** (1 / 3) * 1.)[0]))
    O = np.array(list(itertools.product((1, -1), repeat=3))) / np.sqrt(3); V = 4 * np.sqrt(3); print('eight-sided cell of room 1: %.3f' % level(O, np.ones(8) / V ** (1 / 3))[0])
    X, L = bcc(2); K = Foam(X + 1e-6 * np.random.default_rng(1).normal(size=X.shape), np.zeros(16), L); print("Kelvin's cell of room 1: %.3f" % level(*cell(K))[0])
    e = level(*cell(K), many=12); print('its lowest twelve levels: ' + ' '.join('%.2f' % x for x in e))
    print('with four unlike states to a level (spin up or down, plus or minus), beats a voxel for so many waves: ' + ', '.join('%d: %.0f' % (n, sum(e[i // 4] for i in range(n))) for n in (4, 8, 12, 14, 16, 18, 20, 22, 24, 28, 32, 40)))
