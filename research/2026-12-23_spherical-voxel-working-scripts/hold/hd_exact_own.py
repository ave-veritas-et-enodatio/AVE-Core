"""Added after. The states that hd_shrink.py leaves behind (free, back, low, exact; all else at its least energy, without own waves): how many waves of its own each voxel
would have to bring so that the state is no longer under the even foam. The level of an own wave is worked on a grid that is as fine across a wafer as along it."""
from hd_shrink import *
from hd_own import cell
from scipy.sparse import csr_matrix, diags
from scipy.sparse.linalg import eigsh
from scipy.optimize import linprog
from scipy.spatial import HalfspaceIntersection
def flat(n, h, A, m=22):
    """as hd_own.level, in the axes in which the walls face, with a spacing of its own along each"""
    n, h = np.asarray(n, float), np.asarray(h, float); ev, R = np.linalg.eigh((A[:, None] * n).T @ n); n = n @ R
    o = linprog([0, 0, 0, -1], A_ub=np.c_[n, np.ones(len(n))], b_ub=h, bounds=[(None, None)] * 3 + [(0, None)]); c = o.x[:3]
    v = HalfspaceIntersection(np.c_[n, -h], c).intersections; lo, hi = v.min(0), v.max(0); d = (hi - lo) / m
    ax = [np.arange(a + .37 * s, b, s) for a, b, s in zip(lo, hi, d)]; G = np.stack(np.meshgrid(*ax, indexing='ij'), -1); S = G.shape[:3]
    r = h - G @ n.T; ins = (r > 1e-9 * d.min()).all(-1); idx = -np.ones(S, int); idx[ins] = np.arange(ins.sum()); P = np.argwhere(ins); Q = r[ins]; g = np.zeros(len(P)); I, J, W = [], [], []
    for a in range(3):
        for s in (1, -1):
            q = P.copy(); q[:, a] += s; ok = (q[:, a] >= 0) & (q[:, a] < S[a]); k = np.where(ok, idx[tuple(np.where(ok[:, None], q, 0).T)], -1)
            with np.errstate(divide='ignore'): t = np.where(s * n[:, a] > 1e-12, Q / np.maximum(s * n[:, a], 1e-300), np.inf).min(1) / d[a]
            inn = k >= 0; g += np.where(inn, 1., 1 / np.clip(t, 1e-3, 1.)) / d[a] ** 2; I.append(np.arange(len(P))[inn]); J.append(k[inn]); W.append(np.full(inn.sum(), 1 / d[a] ** 2))
    I, J, W = map(np.concatenate, (I, J, W)); M = diags(g) - csr_matrix((W, (I, J)), shape=(len(P),) * 2)
    return np.sqrt(eigsh(M.tocsc(), k=1, sigma=0, which='LM')[0][0])
def own(F, i):
    a, b = F.i == i, F.j == i; return flat(np.r_[F.u[a], -F.u[b]], np.r_[F.hi[a], F.hj[b]], np.r_[F.A[a], F.A[b]])
if __name__ == '__main__':
    import glob
    MENDED = {l.split()[0]: float(l.split()[3]) for l in open('out/states_mended.txt').read().splitlines()[1:] if len(l.split()) == 10}   # energies with the mended part of hd_lib.py
    e = np.eye(3); q = np.r_[e, -e]
    for a in ((1, 1, 1), (10 ** .5, 10 ** .5, .1), (1.1, 1.1, .004)):
        a = np.array(a); print('check, box %s: %.3f (%.3f)' % (a.round(3).tolist(), flat(q, np.r_[a, a] / 2, np.tile(np.prod(a) / a, 2)), np.pi * np.sqrt((1 / a ** 2).sum())))
    F0 = Foam(X0, np.zeros(N), L0); z = [own(F0, i) for i in range(N)]; print('even foam: %.3f a voxel' % np.mean(z)); top = {}
    for f in sorted(sum((glob.glob('out/%s_*.npz' % k) for k in sys.argv[1:] or ('exact', 'path', 'back', 'low')), []), key=lambda f: (f.split('_')[1], -np.load(f)['V'][0])):
        s = np.load(f); en = MENDED[f[4:-4]]
        if s['V'][0] <= 0: continue
        try: F = Foam(s['X'], s['w'], L0); o = np.array([own(F, i) for i in range(N)])
        except Exception as e: print('%s: %s' % (f, str(e)[:60].replace('\n', ' '))); continue
        d = o.sum() - sum(z); n = -en / d if en < 0 else 0.; k = f.split('_')[1]; w = F.V[0] ** (1 / 3)
        if n > top.get(k, (0,))[0]: top[k] = (n, w, f[4:-4])
        print('%-16s width %.3f  known waves %10.1f; own level of the small one %8.1f, of all together %+9.1f; own waves needed %5.1f' % (f[4:-4], w, en, o[0], d, n), flush=True)
    print('the most that any of these states asks for: ' + '; '.join('%s %.1f at %.2f (%s)' % (k, *v) for k, v in sorted(top.items())))
