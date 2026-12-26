"""Added after the independent check: Kelvin's foam drawn out at the same room, one voxel to a box. Along a cube's EDGE past 22 per cent, where hd_flat.py had stopped: at 26 per cent (the cube root
of 2) the middles are those of balls packed closest and each voxel has 12 walls. Along a FACE's diagonal. The sum of 12 light-like waves, 4 plain and 24 electron-like, in beats a voxel, from the
even foam. Light with whole lines (the best state found, an upper limit). Past 26 per cent along the edge four voxels meet along one seam in four. Both cases are given: that seam as one loop of
four walls ('exact order'), and the same a hair off order, so that a very narrow wall opens there and the seam is two loops of three."""
from hd_long import *
from multiprocessing import Pool
def reduced(L):
    """the shortest three steps of the same lattice, so that a voxel's neighbors are one or two steps away"""
    L = L.copy()
    for _ in range(200):
        c = False
        for i in range(3):
            for t in itertools.product((-1, 0, 1), repeat=2):
                j, k = [x for x in range(3) if x != i]; v = L[i] + t[0] * L[j] + t[1] * L[k]
                if v @ v < L[i] @ L[i] - 1e-12: L[i] = v; c = True
        if not c: return L
def shape(way, f, jit=1e-6):
    u = np.array(way, float); u /= np.linalg.norm(u); L = reduced(PRIM @ (np.eye(3) / f ** .5 + np.outer(u, u) * (f - f ** -.5))) @ (np.eye(3) + jit * np.random.default_rng(4).normal(size=(3, 3))); L /= abs(np.linalg.det(L)) ** (1 / 3)
    F = Foam(np.zeros((1, 3)), np.zeros(1), L, rng=3); return F, grid([min(40, max(4, int(np.ceil(12 / v)))) for v in np.linalg.norm(L, axis=1)], L)
def merged(F, ks):
    """the net without the walls that ought to be gone: two loops of three round such a wall become one loop of four. Loops for each wave (rows) over the walls that stay, their coils, the walls' capacitors"""
    gone = np.flatnonzero(F.A < 1e-4); stay = np.flatnonzero(F.A >= 1e-4); lone = [t for t in range(F.nt) if not np.isin(F.tc[t], gone).any()]
    pairs = [(g, [t for t in range(F.nt) if (F.tc[t] == g).any() and F.le[t] > 1e-3]) for g in gone]; pairs = [p for p in pairs if len(p[1]) == 2]
    K = np.r_[F.K[lone], [F.le[p].mean() / F.ar[p].sum() for g, p in pairs]]; C = (F.A / F.l)[stay]; B = F.curls(ks)
    R = np.concatenate([B[:, lone]] + [(B[:, p[0]] / B[:, p[0], g][:, None] - B[:, p[1]] / B[:, p[1], g][:, None])[:, None] for g, p in pairs], 1)[:, :, stay] / np.sqrt(C); return R, K, C, len(pairs)
def exact(F, ks):
    """light with springs in exact order"""
    B, K, C, four = merged(F, ks); w = np.linalg.eigvalsh(np.swapaxes(B.conj(), 1, 2) @ (K[None, :, None] * B)); return .5 * np.sqrt(np.maximum(w[:, 1:], 0)).sum() / len(ks), four
def lines(F, ks, starts=(0., 1., 4., 30.)):
    """light with whole lines in exact order, as Foam.lightw does it, the lowest of several starts"""
    B, K, C, four = merged(F, ks); Bh = np.swapaxes(B.conj(), 1, 2); g = 4 * np.pi * ALPHA; best = np.inf; q = len(ks)
    for f in starts:
        z = np.full(len(K), f / 4); E0 = None
        for n in range(300):
            w2, U = np.linalg.eigh(Bh @ ((K * np.exp(-z / 2))[None, :, None] * B)); w = np.sqrt(np.maximum(w2, 1e-16 * w2[:, -1:])); ok = np.arange(w.shape[1]) >= 1
            th = g * np.einsum('qtn,qn->t', abs(B @ U) ** 2, ok / (2 * w)) / q; E = .25 * (w * ok).sum() / q + (K / g * (1 - np.exp(-th / 2))).sum(); z = .5 * z + .5 * np.minimum(th, 40.)
            if E0 is not None and abs(E - E0) < 1e-9: break
            E0 = E
        best = min(best, E)
    return best
def one(a):
    F, ks = shape(*a); x, four = exact(F, ks); return [a[1], F.lightbest(ks), min(x, lines(F, ks)) if (F.A < 1e-4).any() else x, four, F.plain(ks), *[F.sea(ks, *k) for k in KIN], (F.A > 1e-4).sum() * 2, F.A.min()]
if __name__ == '__main__':
    for way, fs in (((0, 0, 1), [1., 1.05, 1.1, 1.15, 1.2, 1.22, 1.225, 1.23, 1.24, 1.25, 2 ** (1 / 3), 1.27, 1.3, 1.4, 1.6, 2., 3., 5., 10., 20.]), ((1, 1, 0), [1., 1.1, 1.2, 1.4, 1.6, 2., 3., 4., 6., 10., 20., 40.])):
        with Pool(4) as p: o = np.array(p.map(one, [(way, f) for f in fs], chunksize=1))
        S = lambda c: np.array([12 * o[:, c] + 4 * o[:, 4] + 24 * o[:, k] for k in range(5, 11)]).T; T, X = S(1), S(2); e = o[:, 3] > 0
        print("drawn along a cube's edge" if way == (0, 0, 1) else "\ndrawn along a face's diagonal"); print('drawn by   light; from the even foam: ' + ' '.join('%7s' % x for x in nm) + '  walls, the smallest | the same in exact order')
        for x, t, y in zip(o, T - T[0], X - T[0]): print('%7.4f  %8.3f               ' % (x[0], x[1]) + ' '.join('%7.1f' % v for v in t) + '  %4.0f  %.0e' % (x[11], x[12]) + ('            | %8.3f  ' % x[2] + ' '.join('%7.1f' % v for v in y) if x[11] < 13.9 else ''))
