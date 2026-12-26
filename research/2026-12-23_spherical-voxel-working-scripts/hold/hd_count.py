"""How many waves of its own (one filled level each, shut in by the walls) must every voxel bring, so that no road leads under the even foam? For each road: the energy of the
known waves from the even foam (from the earlier outputs, or worked here), the level of an own wave in the cells met there, and the greatest of minus one over the other. Usage: hd_count.py small | edge | corner | boxes
Remark of 2026-12-26: 'small' is one voxel alone. Two neighbors that collapse together ask for more, and so do some of the saved states when they are read at every tie: hd_own_ties.py."""
from hd_shrink import *
from hd_own import level, cell
from hd_flat import fell
KIN = [('A', .812), ('A', .5), ('A', .3), ('G', .703), ('G', .5), ('G', .3)]; nm = ['A.81', 'A.5', 'A.3', 'G.70', 'G.5', 'G.3', 'row A', 'row G']
def need(name, own, T, x):
    own, T = np.array(own), np.array(T); g = own > .02 * abs(own).max() if own.max() > 0 else own > 0; r = []
    for c in range(T.shape[1]):
        q = np.where(g, -T[:, c] / np.where(g, own, 1), -np.inf); k = int(np.argmax(q)); r.append('%7.1f at %-5.2g' % (q[k], x[k]) if q[k] > 0 else '   none         ')
    print('%-34s ' % name + ' '.join(r), flush=True)
if __name__ == '__main__':
    part = sys.argv[1]                                       # small | edge | corner | boxes
    e0 = level(*cell(Foam(X0, np.zeros(N), L0)))[0]; print("own wave in Kelvin's cell: %.3f beats" % e0)
    print('%-34s ' % 'own waves needed (at width or f)' + ' '.join('%16s' % v for v in nm))
    if part == 'small':
        # one voxel, neighbors still
        l1 = np.sqrt(3) / 2 * 2 ** (1 / 3); F0 = Foam(X0, np.zeros(N), L0); en = lambda F: [F.lightbest(KS), F.plain(KS)] + [F.sea(KS, k, r) for k, r in KIN] + [F.sea(KS, 'A', row=ROW, nq=4), F.sea(KS, 'G', row=ROW, nq=4)]
        z = en(F0); own, T, x = [], [], []; tab = []
        for t in (.2, .4, .5, .6, .65, .7, .75, .8, .85, .9, .93, .95, .965, .975):
            w = np.zeros(N); w[0] = -t * l1 ** 2; F = Foam(X0, w, L0)
            if F.V[0] <= 0: break
            d = np.subtract(en(F), z); o = level(*cell(F))[0]; wd = F.V[0] ** (1 / 3); s = o - e0 + e0 * (F.V[1:] ** (-1 / 3) - 1).sum(); tab.append((wd, o * wd, s))
            own.append(s); T.append([12 * d[0] + 4 * d[1] + 24 * v for v in d[2:8]] + [12 * d[0] + 4 * d[1] + 672 * v for v in d[8:]]); x.append(wd)
        print('the small voxel: width, level of an own wave times the width, change of all own levels:'); print('  ' + '; '.join('%.3f %.2f %.1f' % q for q in tab))
        print('sums there, rows: ' + '; '.join('%.3f %.0f %.0f' % (a, b[6], b[7]) for a, b in zip(x, T)))
        need('one shrinks, neighbors still', own, T, x)
    # all pressed or drawn: the two neat ways of the foam, and boxes
    for kind in ('edge', 'corner'):
        if kind != part: continue
        o = np.load('out/flat_%s.npy' % kind); i0 = np.argmin(abs(o[:, 0] - 1)); own, T, x = [], [], []
        for r in o:
            if np.isnan(r[1]) or abs(r[0] - 1) < 1e-9: continue
            if kind == 'edge': P, L = bcc(1, r[0]); F = Foam(P + 1e-7 * np.random.default_rng(1).normal(size=P.shape), np.zeros(2), L, rng=(2, 2, 2))
            else: P, L = abc(r[0]); F = Foam(P, np.zeros(1), L, rng=(4, 4, 4))
            d = r[1:12] - o[i0][1:12]; own.append(level(*cell(F), m=26)[0] - e0); T.append([12 * d[1] + 4 * d[2] + 24 * v for v in d[3:9]] + [12 * d[1] + 4 * d[2] + 672 * v for v in d[9:11]]); x.append(r[0])
        need('foam pressed or drawn, by its ' + kind, own, T, x)
    if part == 'boxes':
        from hd_cubes import cube
        own, T, x = [], [], []; E = lambda F, ks: [F.light(ks), F.plain(ks)] + [F.sea(ks, k, r) for k, r in KIN] + [F.sea(ks, 'A', row=ROW, nq=4), F.sea(ks, 'G', row=ROW, nq=4)]
        c0 = cube(); z = E(c0, grid(10, c0.L))
        for c in (.05, .1, .2, .3, .5, .7, .85, 1.2, 1.4, 2, 4, 8, 16):
            F = cube(c ** -.5, c); q = [min(20, max(4, int(9 / v))) for v in (c ** -.5, c ** -.5, c)]; d = np.subtract(E(F, grid(q, F.L)), z); own.append(np.pi * (np.sqrt(2 * c + c ** -2) - 3 ** .5)); T.append([12 * d[0] + 4 * d[1] + 24 * v for v in d[2:8]] + [12 * d[0] + 4 * d[1] + 672 * v for v in d[8:]]); x.append(c)
        need('stacked boxes pressed or drawn', own, T, x)
