"""A second way for the numbers of this step. Own cut (scipy's Voronoi cells, no size numbers), own table of rings, light as springs, energies only (no slopes);
and an own fit of the surveys. Nothing is taken from wl_lib or hd_lib.
usage: wl_check.py net | springs | survey"""
import itertools
import os
import sys

os.environ.setdefault('OMP_NUM_THREADS', '1')
import numpy as np
from scipy.spatial import Voronoi

HERE = os.path.dirname(os.path.abspath(__file__))


def net(X, L, r=2):
    """walls (i, j, shift, area, spacing) and seams (three walls with sign and shift, length, triangle) of the cells round X in the box L"""
    n = len(X); sh = np.array(sorted(itertools.product(range(-r, r + 1), repeat=3), key=lambda t: sum(map(abs, t)))); P = np.concatenate([X + t @ L for t in sh]); V = Voronoi(P)
    wall, edge = {}, {}
    for (a, b), vs in zip(V.ridge_points.tolist(), V.ridge_vertices):
        if -1 in vs: continue
        for u, v in zip(vs, vs[1:] + vs[:1]): edge.setdefault((min(u, v), max(u, v)), []).append((a, b))
        if min(a, b) < n and max(a, b) >= 0:
            p = V.vertices[vs]; c = p.mean(0); A = .5 * np.linalg.norm(sum(np.cross(p[k] - c, p[(k + 1) % len(vs)] - c) for k in range(len(vs))))
            for x, y in ((a, b), (b, a)):
                if x < n: wall[(x, y % n, tuple(sh[y // n] - sh[x // n]))] = (A, np.linalg.norm(P[a] - P[b]))
    W = {}; rows = []
    for (i, j, t), v in wall.items():
        if (j, i, tuple(-np.array(t))) not in W: W[(i, j, t)] = len(rows); rows.append(v)
    seams, seen = [], set()
    for (u, v), prs in edge.items():
        cells = sorted({x for p in prs for x in p})
        if len(prs) != 3 or len(cells) != 3 or min(cells) >= n: continue
        idx = [(c % n, sh[c // n]) for c in cells]; name = min(tuple(sorted((i, tuple(t - t0)) for i, t in idx)) for _, t0 in idx)
        if name in seen: continue
        seen.add(name); ring = []
        for k in range(3):
            (i, ti), (j, tj) = idx[k], idx[(k + 1) % 3]; t = tuple(tj - ti)
            ring.append((W[(i, j, t)], 1, ti) if (i, j, t) in W else (W[(j, i, tuple(ti - tj))], -1, tj))
        a, b, c = P[cells]; seams.append((ring, np.linalg.norm(V.vertices[u] - V.vertices[v]), .5 * np.linalg.norm(np.cross(b - a, c - a))))
    A, l = np.array(rows).T; keys = list(W)
    return dict(n=n, A=A, l=l, seams=seams, le=np.array([s[1] for s in seams]), ar=np.array([s[2] for s in seams]), L=L, keys=keys)


def noise(N, m=3, gap=None, tiny=1e-3):
    """half the sum of light's rates; gap: each wall's own share, for its capacitor and a third of each of its seams' coils.
    Walls smaller than `tiny`, where a hair parts what meets at one point, hold no line: they follow the others and have no noise of their own"""
    g = np.ones(len(N['A'])) if gap is None else gap; C = N['A'] / N['l'] / g; G = 2 * np.pi * np.linalg.inv(N['L']).T; E = 0
    K = N['le'] / N['ar'] / np.array([np.mean([g[w] for w, _, _ in s[0]]) for s in N['seams']]); ks = [((np.array(q) + .5) / m) @ G for q in itertools.product(range(m), repeat=3)]
    w = np.array([[r[0] for r in s[0]] for s in N['seams']]); sg = np.array([[r[1] for r in s[0]] for s in N['seams']]); t = np.array([[r[2] for r in s[0]] for s in N['seams']])
    for k in ks:
        B = np.zeros((len(K), len(C)), complex); np.add.at(B, (np.arange(len(K))[:, None], w), sg * np.exp(1j * (t @ N['L']) @ k)); M = B / np.sqrt(C)
        o = N['A'] < tiny
        if o.any():
            T = B.conj().T @ (K[:, None] * B); T = T[np.ix_(~o, ~o)] - T[np.ix_(~o, o)] @ np.linalg.solve(T[np.ix_(o, o)] + 1e-13 * np.eye(o.sum()), T[np.ix_(o, ~o)]); q = 1 / np.sqrt(C[~o]); T = q[:, None] * T * q
        else: T = M.conj().T @ (K[:, None] * M)
        E += .5 * np.sqrt(np.maximum(np.linalg.eigvalsh(T), 0)).sum() / len(ks)
    return E


a0 = 2 ** (1 / 3)


def kelvin(m, f=1.): D = np.array([a0 / f ** .5, a0 / f ** .5, a0 * f]); return np.array([np.add(p, o) for p in itertools.product(range(m), repeat=3) for o in ((0, 0, 0), (.5, .5, .5))]) * D, np.diag(m * D)


def corner(f):
    """drawn by f along the corner line of the cube, with a hair of shear"""
    e = np.ones(3) / 3 ** .5; M = f ** -.5 * np.eye(3) + (f - f ** -.5) * np.outer(e, e); L = np.array([[-.5, .5, .5], [.5, -.5, .5], [.5, .5, -.5]]) * a0 @ M
    h = np.random.default_rng(7).standard_normal((3, 3)); L = L @ (np.eye(3) + 1e-5 * (h + h.T)); return np.zeros((1, 3)), L / abs(np.linalg.det(L)) ** (1 / 3)


def rooms(N):
    """each voxel's room from its walls: pyramids with the middle as their tip"""
    i, j = np.array([k[0] for k in N['keys']]), np.array([k[1] for k in N['keys']]); v = N['A'] * N['l'] / 6; return np.bincount(i, v, N['n']) + np.bincount(j, v, N['n'])


class Bubble:
    """liquid and vapor: a film that pulls with a N0 / A1, and the same share of vapor shut into each voxel (at one temperature)"""
    def __init__(s, a, N0, A1): s.film, s.T, s.b = a * N0 / A1, (2 * a - 1) / 3 * N0, (a + 1) * N0
    def __call__(s, l): return s.film + 0 * l
    def rest(s, N, x=1.): return -s.T * np.log(rooms(N) * x ** 3).sum() - s.b * N['n']


def law_of(N0, A1, K1):
    """the laws by their closed formulas, from this program's own sums over Kelvin's walls"""
    def grip(m, n):
        Sm, Sn = (K1['A'] * K1['l'] ** -m).sum() / 2, (K1['A'] * K1['l'] ** -n).sum() / 2; P, Q = np.linalg.solve([[1, -1], [2 - m, n - 2]], [-N0, N0]); return lambda l: P / Sm * l ** -m - Q / Sn * l ** -n
    def spr(k):
        M = [(K1['A'] * K1['l'] ** j).sum() / 2 for j in range(3)]; c2 = k * N0 / 2 / A1; c0, c1 = np.linalg.solve([[M[0], M[1]], [2 * M[0], 3 * M[1]]], [-N0 - c2 * M[2], N0 - 4 * c2 * M[2]]); return lambda l: c0 + c1 * l + c2 * l * l
    return {'light alone': lambda l: 0 * l, 'grip (8, 6)': grip(8, 6), 'grip (12, 6)': grip(12, 6), 'springy wall k = 5': spr(5.), 'springy wall k = 10': spr(10.), 'springy wall k = 19': spr(19.),
            'liquid and vapor a = 1': Bubble(1., N0, A1), 'liquid and vapor a = 5': Bubble(5., N0, A1)}


def short(L):
    """shorter sides for the same lattice, so that a small range of images is enough"""
    L = L.copy()
    for _ in range(200):
        done = True
        for i in range(3):
            for j in range(3):
                if i != j:
                    q = round((L[i] @ L[j]) / (L[j] @ L[j]))
                    if q and np.linalg.norm(L[i] - q * L[j]) < np.linalg.norm(L[i]) - 1e-12: L[i] -= q * L[j]; done = False
        if done: return L
    return L


if __name__ == '__main__' and sys.argv[1] == 'net':
    out = []; say = lambda *t: (out.append(' '.join(map(str, t))), print(out[-1], flush=True))
    X, L = kelvin(1); K1 = net(X, L); N0 = noise(K1, 8) / 2; A1, L1 = K1['A'].sum() / 2, K1['le'].sum() / 2
    say('Kelvin: walls %.5f, seams %.5f, noise %.4f beats a voxel, %d walls and %d seams a voxel' % (A1, L1, N0, len(K1['A']) / 2, len(K1['le']) / 2))
    # gaps: every pattern that repeats from cube to cube, 14 walls, second differences of the energy alone
    h = .03; m = len(K1['A']); E = lambda v: noise(K1, 5, np.exp(v)); e0 = E(np.zeros(m)); one = np.eye(m) * h; H = np.zeros((m, m))
    for i in range(m):
        for j in range(i, m): H[i, j] = H[j, i] = (E(one[i] + one[j]) - E(one[i] - one[j]) - E(one[j] - one[i]) + E(-one[i] - one[j])) / (4 * h * h)
    ev, U = np.linalg.eigh(H); v = U[:, 0]; say('Q2521 softest pattern of the gaps by energies alone %.4f beats a wall, %.0f J; one wall 10 per cent thicker %.2f J; stiffest %.4f; the pattern: hexagons %s, squares %s'
        % (ev[0], ev[0] * 903.293, -ev[0] * 903.293 * .005, ev[-1], np.round(v[K1['A'] > .3], 2), np.round(v[K1['A'] < .3], 2)))
    # one voxel moved in a box of 54
    X, L = kelvin(3); laws = law_of(N0, A1, K1)
    cost = lambda N, s, ph=None: (N['A'] * s(N['l'])).sum() + ph + (s.rest(N) if isinstance(s, Bubble) else 0)
    d = np.array([.02, 0, 0]); P = [X.copy() for _ in range(3)]; P[1][0] += d; P[2][0] -= d; T = [net(p, L, 1) for p in P]; ph = [noise(t, 1) for t in T]
    for k, s in laws.items(): e = [cost(t, s, q) for t, q in zip(T, ph)]; q = (e[1] + e[2] - 2 * e[0]) / .02 ** 2; say('spring on one voxel moved by 0.02 in a box of 54, %-20s %7.1f beats; strays by %s' % (k, q, '%.3f' % (np.sqrt(1.5 / np.sqrt(q * .91)) / 1.0911) if q > 0 else '-'))
    # small even shears: along the edge and along the corner line, cost a voxel
    say('small even shears of 3 per cent, twice the cost over the strain squared, beats a voxel: along the edge, along the corner line')
    base = {k: cost(K1, s, 2 * N0) / 2 for k, s in laws.items()}
    E1 = {f: net(*kelvin(1, np.exp(f))) for f in (.03, -.03)}; n1 = {f: noise(E1[f], 8) for f in E1}
    def cor(f): x, l = corner(f); l = short(l); return net(x, l, 3)
    E2 = {f: cor(np.exp(f)) for f in (.03, -.03)}; n2 = {f: noise(E2[f], 10) for f in E2}
    for k, s in laws.items(): say('   %-20s %8.2f %8.2f' % (k, sum(cost(E1[f], s, n1[f]) / 2 - base[k] for f in E1) / .03 ** 2, sum(cost(E2[f], s, n2[f]) - base[k] for f in E2) / .03 ** 2))
    # drawn and pressed far
    say('drawn or pressed along the corner line, each at its best size, beats a room (soap film: at one size; liquid and vapor: beats a voxel, the same number of voxels):')
    for f in (.1, .2, 2.5198, 4., 7., 20.):
        N = cor(f); ph = noise(N, 6); row = []
        for k in ('grip (8, 6)', 'springy wall k = 5', 'springy wall k = 10', 'liquid and vapor a = 1'):
            x = np.geomspace(.4, 3.9, 1500); s = laws[k]; e = np.array([((N['A'] * s(N['l'] * z)).sum() * z * z + ph / z + (s.rest(N, z) if isinstance(s, Bubble) else 0)) / (1 if isinstance(s, Bubble) else z ** 3) for z in x]); row.append('%s %+.2f (%.2f)' % (k, e.min(), x[e.argmin()]))
        soap = lambda a, l: N0 * (a * (N['A'].sum() / A1 - 1) + l * (N['le'].sum() / L1 - 1)) + ph - N0
        say('   f %7.4f walls %.4f seams %.4f noise %.3f | seams push %+.2f, walls push %+.2f | ' % (f, N['A'].sum(), N['le'].sum(), ph, soap(2, -3), soap(-4, 0)), '; '.join(row))
    open(os.path.join(HERE, 'out', 'wl_check_net.txt'), 'w').write('\n'.join(out) + '\n')

if __name__ == '__main__' and sys.argv[1] == 'springs':
    # second slopes of all pairs of places in the box of 16, by energies alone; every wave that fits; sizes held. Beside it the same block of the first program's saved table
    out = []; say = lambda *t: (out.append(' '.join(map(str, t))), print(out[-1], flush=True)); X, L = kelvin(1); K1 = net(X, L); laws = law_of(noise(K1, 8) / 2, K1['A'].sum() / 2, K1); X, L = kelvin(2); n = len(X); h = .012; names = list(laws); H = np.zeros((len(names), n, 3, 3))
    def E(j, a, b, s, t): Y = X.copy(); Y[0, a] += s * h; Y[j, b] += t * h; N = net(Y, L, 1); ph = noise(N, 1); return np.array([ph + (N['A'] * laws[k](N['l'])).sum() + (laws[k].rest(N) if isinstance(laws[k], Bubble) else 0) for k in names])
    for j in range(n):
        for a in range(3):
            for b in range(3): H[:, j, a, b] = (E(j, a, b, 1, 1) - E(j, a, b, 1, -1) - E(j, a, b, -1, 1) + E(j, a, b, -1, -1)) / (4 * h * h)
    G = 2 * np.pi * np.linalg.inv(L).T; d = X - X[0]; q = np.array(list(itertools.product(range(4), repeat=3))) @ G; seen = {}
    for v in q: seen.setdefault(tuple(np.round(np.exp(1j * d @ v), 6)), v)
    q = np.array([v for v in seen.values() if np.linalg.norm(v) > 1e-9]); z = np.load(os.path.join(HERE, 'out', 'hess_16.npz')); dz = z['X'] - z['X'][0]
    def low(T, d): D = np.einsum('qn,nab->qab', np.exp(-1j * q @ d.T), T); D = .5 * (D + np.swapaxes(D.conj(), 1, 2)); e = np.linalg.eigvalsh(D); return e[:, 0].min(), e.max()
    say('box of 16, %d waves, sizes held: softest and stiffest spring on places, beats; this program, and the first one' % len(q))
    for i, k in enumerate(names):
        T = z['light'][:, :3, :3].copy(); P = {'grip (8, 6)': (8, 6), 'grip (12, 6)': (12, 6)}.get(k)
        if P: A, l = K1['A'], K1['l']; N0 = noise(K1, 8) / 2; Sm, Sn = [(A * l ** -m).sum() / 2 for m in P]; c = np.linalg.solve([[1, -1], [2 - P[0], P[1] - 2]], [-N0, N0]); T += c[0] / Sm * z['p%d' % P[0]][:, :3, :3] - c[1] / Sn * z['p%d' % P[1]][:, :3, :3]
        elif 'liquid' in k: f = laws[k]; T += f.film * z['skin'][:, :3, :3] + f.T * z['room'][:, :3, :3]
        elif 'springy' in k: f = laws[k]; c0 = f(0.); c2 = (f(1.) + f(-1.)) / 2 - c0; c1 = f(1.) - c0 - c2; T += c0 * z['skin'][:, :3, :3] + c1 * z['p-1'][:, :3, :3] + c2 * z['p-2'][:, :3, :3]
        say('   %-20s %8.2f %8.2f | %8.2f %8.2f' % ((k,) + low(H[i], d) + low(T, dz)))
    open(os.path.join(HERE, 'out', 'wl_check_springs.txt'), 'w').write('\n'.join(out) + '\n')

if __name__ == '__main__' and sys.argv[1] == 'survey':
    from scipy.integrate import quad
    from scipy.optimize import minimize
    out = []; say = lambda *t: (out.append(' '.join(map(str, t))), print(out[-1], flush=True))
    D = [(.510, 13.588, .167, 21.863, .425, -.459), (.706, 17.351, .177, 19.455, .330, -.404), (.934, 21.576, .152, 17.641, .193, -.416), (1.321, 27.601, .318, 14.176, .221, -.434), (1.484, 30.512, .760, 12.817, .516, -.500), (2.330, 38.988, .531, 8.632, .101, -.431)]
    c = 299792.458; Og = 2.4728e-5; Or = Og * (1 + .2271 * 3.046); inv = np.linalg.inv(1e-8 * np.array([[1598.9554, 17112.007, -36.311179], [17112.007, 811208.45, -494.79813], [-36.311179, -494.79813, 2.1242182]]))
    def chi(p, level, fix):
        om, h, wb = p; H = lambda z: 100 * h * np.sqrt(om * (1 + z) ** 3 + Or / h ** 2 * (1 + z) ** 4 + (1 - om - Or / h ** 2) * level(1 + z)); rb = 3 * wb / 4 / Og
        dm = lambda z: quad(lambda y: c / H(np.expm1(y)) * np.exp(y), 0, np.log1p(z), epsrel=1e-8, limit=200)[0]
        rs = lambda z: quad(lambda y: c / H(np.expm1(y)) * np.exp(y) / np.sqrt(3 * (1 + rb * np.exp(-y))), np.log1p(z), np.log(1e9), epsrel=1e-8, limit=400)[0]
        rd = rs(1060.) * fix; q = ((.295 * dm(.295) ** 2 * c / H(.295)) ** (1 / 3) / rd - 7.942) ** 2 / .075 ** 2
        for z, m, s, k, t, r in D: a, b = (dm(z) / rd - m) / s, (c / H(z) / rd - k) / t; q += (a * a + b * b - 2 * r * a * b) / (1 - r * r)
        w = om * h * h; g1 = .0783 * wb ** -.238 / (1 + 39.5 * wb ** .763); g2 = .56 / (1 + 21.1 * wb ** 1.81); zs = 1048 * (1 + .00124 * wb ** -.738) * (1 + g1 * w ** g2)
        v = np.array([np.sqrt(om) * 100 * h * dm(zs) / c, np.pi * dm(zs) / rs(zs), wb]) - (1.74963, 301.80845, .02237); return q + v @ inv @ v
    # the ruler at the end of the drag set to 147.09 Mpc for Planck's own numbers, as in gr_survey.py
    h, wb, om = .6736, .02237, .1430 / .6736 ** 2; H = lambda z: 100 * h * np.sqrt(om * (1 + z) ** 3 + Or / h ** 2 * (1 + z) ** 4 + 1 - om - Or / h ** 2); rb = 3 * wb / 4 / Og
    fix = 147.09 / quad(lambda y: c / H(np.expm1(y)) * np.exp(y) / np.sqrt(3 * (1 + rb * np.exp(-y))), np.log(1061), np.log(1e9), epsrel=1e-9, limit=400)[0]; base = None
    for name, lev in (('steady', lambda y: 1.), ('stretched walls', lambda y: y), ('steady with 7.2 per cent of stretched walls', lambda y: .928 + .072 * y)):
        r = minimize(chi, (.3, .68, .0224), args=(lev, fix), method='Nelder-Mead', options=dict(xatol=1e-7, fatol=1e-5, maxiter=600, initial_simplex=[(.3, .68, .0224), (.34, .68, .0224), (.3, .62, .0224), (.3, .68, .0227)])); base = base or r.fun
        say('%-46s chi2 %.2f, over the steady level by %.2f; matter %.4f, h %.4f' % (name, r.fun, r.fun - base, r.x[0], r.x[1]))
    open(os.path.join(HERE, 'out', 'wl_check_survey.txt'), 'w').write('\n'.join(out) + '\n')
