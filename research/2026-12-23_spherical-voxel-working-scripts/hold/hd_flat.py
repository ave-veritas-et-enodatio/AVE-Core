"""All voxels pressed flat or drawn out alike at the same room. Three arrangements: Kelvin's lattice pressed or drawn along a cube's edge ('edge') and along its
corner ('corner'), and a foam of 16 voxels as they fell, pressed or drawn as a whole with every room kept ('fell'; 'long' in a leaning box, for long voxels). Energies a voxel, in beats, from the even foam.
Corrected 2026-12-26: by its edge the foam is drawn to 1.22 only and there it still climbs. hd_drawn.py goes on: at 1.26 it is the foam with 12 walls, some 29 beats lower than the even one."""
from hd_lib import *
import sys
from multiprocessing import Pool
KIN = [('A', .812), ('A', .5), ('A', .3), ('G', .703), ('G', .5), ('G', .3)]
def fell(seed=3, lean=0.):
    X, L = dart(16, .78, seed)
    if lean: S = np.array([[1, 0, 0], [lean, 1, 0], [.31 * lean, .47 * lean, 1]]); X, L = X @ S, L @ S      # a leaning box, so that a voxel's own images never sit on a rectangle
    F = rooms(X, np.zeros(16), L, np.ones(16), rng=2 if lean else 1)
    for _ in range(12):                                      # middles to the middles of their cells
        y = F.y; c = np.zeros((16, 3)); a = np.zeros(16)
        t = (F.A * F.hi / 3), (F.A * F.hj / 3); m = np.zeros((F.m, 3)); np.add.at(m, F.pw, y[F.pv]); m /= F.sides[:, None]
        np.add.at(c, F.i, t[0][:, None] * .75 * (m - F.P[F.a])); np.add.at(c, F.j, t[1][:, None] * .75 * (m - F.P[F.c]))
        F = rooms(F.X + c, F.w, L, np.ones(16), rng=2 if lean else 1)
    return F.X, L
def point(a):
    kind, f, base = a
    try:
        if kind == 'edge': P, L = bcc(1, f); F = Foam(P + 1e-7 * np.random.default_rng(1).normal(size=P.shape), np.zeros(2), L, rng=(2, 2, 2)); ks = grid(4, L)
        elif kind == 'corner': P, L = abc(f); F = Foam(P, np.zeros(1), L, rng=(4, 4, 4)); ks = grid(6, L)
        else:
            X, L = base; D = np.diag([f ** -.5, f ** -.5, f]); l = 16 ** (1 / 3)
            r = [max(1, int(np.ceil(.9 * max(f ** -.5, f) / (l * z)))) + (kind == 'long') for z in (f ** -.5, f ** -.5, f)]
            F = rooms(X @ D, np.zeros(16), L @ D, np.ones(16), rng=tuple(r)); ks = grid([max(1, int(round(4.5 / (l * z)))) for z in (f ** -.5, f ** -.5, f)], L @ D)
        n = F.n
        return [f, F.light(ks) / n, F.lightbest(ks) / n, F.plain(ks) / n] + [F.sea(ks, k, r) / n for k, r in KIN] + [F.sea(ks, 'A', row=ROW, nq=4) / n, F.sea(ks, 'G', row=ROW, nq=4) / n, F.m / n, F.A.min()]
    except Exception as e:
        return [f] + [np.nan] * 13
if __name__ == '__main__':
    kind = sys.argv[1]; base = fell() if kind == 'fell' else fell(3, .5) if kind == 'long' else None
    lo, hi = {'edge': (.06, 1.22), 'corner': (.06, 1.55), 'fell': (.1, 7.), 'long': (1., 12.)}[kind]
    fs = np.unique(np.r_[np.geomspace(lo, 1, 18), np.geomspace(1, hi, {'fell': 14, 'long': 14}.get(kind, 5))])
    with Pool(4) as p: o = np.array(p.map(point, [(kind, f, base) for f in fs], chunksize=1))
    np.save('out/flat_%s.npy' % kind, o); i0 = np.argmin(abs(o[:, 0] - 1)); nm = ['%s.%s' % (k, str(r)[2:]) for k, r in KIN]
    print(kind, 'pressed f<1, drawn f>1; first the energies of one kind a voxel')
    print('  f     springs   lines   plain ' + ''.join('%9s' % x for x in nm) + '    row A    row G  walls smallest')
    for x in o: print('%6.3f %8.2f %7.2f %7.2f ' % tuple(x[:4]) + ''.join('%9.2f' % v for v in x[4:12]) + '  %.2f %.4f' % (x[12], x[13]))
    T = np.array([12 * o[:, 2] + 4 * o[:, 3] + (24 if c < 10 else 672) * o[:, c] for c in range(4, 12)]).T
    print('the sum of 12 light-like (whole lines), 4 plain and 24 (rows: 672) electron-like, from the even foam'); print('  f    ' + ''.join('%10s' % x for x in nm + ['row A', 'row G']))
    for x, t in zip(o, T - T[i0]): print('%6.3f ' % x[0] + ''.join('%10.1f' % v for v in t))
    print('the even foam itself ' + ''.join('%9.1f' % v for v in T[i0]))
