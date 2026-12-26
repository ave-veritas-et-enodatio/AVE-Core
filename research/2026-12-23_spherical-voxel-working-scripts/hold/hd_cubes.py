"""Which arrangement do the filled waves like best? Patterns in good order, some with corners or seams where more voxels meet than a foam allows, taken as they are.
Energies of one kind of wave a voxel, in beats; every voxel has the same room. Also: cubes pressed flat and drawn out, and what it costs to open a new wall between cubes."""
from hd_lib import *
KIN = [('A', .812), ('A', .5), ('A', .3), ('G', .703), ('G', .5), ('G', .3)]
class Net:
    """walls (i, j, cell shift, area) and loops of walls round each seam (list of voxels with shifts, seam length); all voxels one unit of room"""
    def __init__(s, X, L, walls, loops):
        s.X, s.L = np.array(X, float), np.array(L, float); s.n = len(X); w = {}; s.wa = []
        for i, j, t, A in walls: w[(i, j, tuple(t))] = len(s.wa); s.wa.append((i, j, tuple(t), A))
        s.m = len(s.wa); s.i, s.j = (np.array([x[k] for x in s.wa]) for k in (0, 1)); s.t = np.array([x[2] for x in s.wa]); s.A = np.array([x[3] for x in s.wa], float)
        d = s.X[s.j] + s.t @ s.L - s.X[s.i]; s.l = np.linalg.norm(d, axis=1); s.u = d / s.l[:, None]; s.lp = []; s.K = []
        for vs, le in loops:
            c = []; p = [s.X[i] + np.array(t) @ s.L for i, t in vs]
            for a in range(len(vs)):
                (i, ti), (j, tj) = vs[a], vs[(a + 1) % len(vs)]; t = tuple(np.subtract(tj, ti)); r = tuple(np.subtract(ti, tj))
                c.append((w[(i, j, t)], 1, ti) if (i, j, t) in w else (w[(j, i, r)], -1, tj))
            ar = .5 * np.linalg.norm(sum(np.cross(p[a] - p[0], p[(a + 1) % len(p)] - p[0]) for a in range(len(p)))); s.lp.append(c); s.K.append(le / ar)
        s.K = np.array(s.K); s.V = np.ones(s.n)
        assert abs((s.A * s.l).sum() / 3 - s.n) < 1e-9, (s.A * s.l).sum() / 3
    def curl(s, k):
        B = np.zeros((len(s.lp), s.m), complex)
        for q, c in enumerate(s.lp):
            for e, sg, t in c: B[q, e] += sg * np.exp(1j * np.array(t) @ s.L @ k)
        return B
    def light(s, ks):
        C = s.A / s.l; E = 0
        for k in ks: B = s.curl(k) / np.sqrt(C); w = np.linalg.eigvalsh(B.conj().T @ (s.K[:, None] * B)); E += .5 * np.sqrt(np.maximum(w, 0)).sum()
        return E / len(ks) / s.n
Net.mat = Foam.mat; Net.sea = Foam.sea; Net.plain = Foam.plain; Net.ph = Foam.ph
def cube(a=1., c=1.):
    L = np.diag([a, a, c]); e = np.eye(3, dtype=int); l = [a, a, c]
    W = [(0, 0, e[k], 1. / l[k]) for k in range(3)]; O = (0, 0, 0)
    return Net([[0, 0, 0]], L, W, [([(0, O), (0, tuple(e[i])), (0, tuple(e[i] + e[j])), (0, tuple(e[j]))], l[k]) for i, j, k in ((0, 1, 2), (1, 2, 0), (0, 2, 1))])
def hexa(h=1.):
    S = 1 / h; a = np.sqrt(S * 2 / np.sqrt(3)); L = np.array([[a, 0, 0], [a / 2, a * np.sqrt(3) / 2, 0], [0, 0, h]]); sd = a / np.sqrt(3); O = (0, 0, 0); T = [(1, 0, 0), (0, 1, 0), (-1, 1, 0)]
    W = [(0, 0, t, sd * h) for t in T] + [(0, 0, (0, 0, 1), S)]
    lp = [([(0, O), (0, (1, 0, 0)), (0, (0, 1, 0))], h), ([(0, O), (0, (0, 1, 0)), (0, (-1, 1, 0))], h)]
    lp += [([(0, O), (0, t), (0, (t[0], t[1], 1)), (0, (0, 0, 1))], sd) for t in T]
    return Net([[0, 0, 0]], L, W, lp)
def fcc():
    a = 4 ** (1 / 3); L = a / 2 * np.array([[1, 1, 0], [1, 0, 1], [0, 1, 1]], float); l = a / np.sqrt(2)
    T = [t for t in itertools.product((-1, 0, 1), repeat=3) if abs(np.linalg.norm(np.array(t) @ L) - l) < 1e-9]; H = [t for t in T if t > tuple(-x for x in t)]
    A = 3 / (6 * l); tri = set()
    for p in T:
        for q in T:
            if p < q and abs(np.linalg.norm(np.subtract(p, q) @ L) - l) < 1e-9:
                f = [(0, 0, 0), p, q]; tri.add(min(tuple(sorted(tuple(np.subtract(x, y)) for x in f)) for y in f))
    return Net([[0, 0, 0]], L, [(0, 0, t, A) for t in H], [([(0, x) for x in f], a * np.sqrt(3) / 4) for f in tri])
nm = ['%s.%s' % (k, str(r)[2:]) for k, r in KIN]
def show(name, F, ks, light):
    e = [light, F.plain(ks) / F.n] + [F.sea(ks, k, r) / F.n for k, r in KIN]; w = [F.sea(ks, 'A', row=ROW) / F.n, F.sea(ks, 'G', row=ROW) / F.n]
    t = [12 * e[0] + 4 * e[1] + 24 * x for x in e[2:]] + [12 * e[0] + 4 * e[1] + 672 * x for x in w]
    print('%-34s %4.1f %7.2f %6.2f %6.2f %6.2f | ' % (name, 2 * F.m / F.n, e[0], e[1], e[2], e[5]) + ' '.join('%8.1f' % x for x in t)); return t
if __name__ == '__main__':
    print('one kind a voxel: light-like, plain, electron-like by area (.81) and by gap (.70); then the sum of 12, 4 and 24 (rows 672)')
    print('%-34s walls  light  plain  A.81   G.70 | ' % 'pattern' + ' '.join('%8s' % x for x in nm + ['row A', 'row G']))
    c = cube(); show('cubes (seams of four)', c, grid(10, c.L), c.light(grid(10, c.L)))
    h = hexa(.9); show('six-sided boxes, stacked', h, grid(10, h.L), h.light(grid(10, h.L)))
    f = fcc(); show('12 walls, balls close packed', f, grid(10, f.L), f.light(grid(10, f.L)))
    X, L = bcc(1); K = Foam(X, np.zeros(2), L, 2); ks = grid(8, L); show("Kelvin's foam", K, ks, K.lightbest(ks) / 2)
    a = 8 ** (1 / 3); P = np.array([[0, 0, 0], [.5, .5, .5], [.25, 0, .5], [.75, 0, .5], [.5, .25, 0], [.5, .75, 0], [0, .5, .25], [0, .5, .75]]) * a
    W = rooms(P, np.zeros(8), np.eye(3) * a, np.ones(8)); ks = grid(4, W.L); show("Weaire and Phelan's foam", W, ks, W.lightbest(ks) / 8)
    print('\ncubes pressed (c<1) or drawn (c>1) along one edge, same room, from the cube; by hand -36/c in the thin limit at A.81')
    r = []
    for x in (.05, .1, .2, .3, .5, .7, 1, 1.4, 2, 4, 8, 16):
        F = cube(x ** -.5, x); q = [max(4, int(8 / z)) for z in (x ** -.5, x ** -.5, x)]; q = [min(v, 40) for v in q]; ks = grid(q, F.L) if np.prod(q) < 9000 else grid([min(v, 20) for v in q], F.L)
        e = [F.light(ks), F.plain(ks)] + [F.sea(ks, k, z) for k, z in KIN]; r.append([x] + [12 * e[0] + 4 * e[1] + 24 * z for z in e[2:]])
    r = np.array(r); r0 = r[r[:, 0] == 1][0]
    print('   c   ' + ' '.join('%9s' % x for x in nm)); [print('%6.2f ' % x[0] + ' '.join('%9.1f' % v for v in (x - r0)[1:])) for x in r]
    print('\ncubes with a new wall at every seam: each voxel thrown off its place by up to d; one light-like kind a voxel, springs and whole lines, and the narrowest wall')
    G = np.array(list(itertools.product(range(2), repeat=3)), float)
    for d in (.3, .1, .03, .01, .003, .001):
        x = G + d * np.random.default_rng(5).uniform(-1, 1, G.shape); F = Foam(x, np.zeros(8), np.eye(3) * 2., 1); ks = grid(2, F.L)
        print('%6.3f  %8.2f %8.2f  %.1e  walls a voxel %.2f' % (d, F.light(ks) / 8, F.lightbest(ks) / 8, F.A.min(), F.m / 8))
