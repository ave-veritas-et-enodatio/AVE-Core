"""Why a standing foam has exactly two light-like waves, and why they keep one pace in all directions. Checks for two_waves.md, 2026-12-30.
A foam that repeats: the cells around given middles (Voronoi), so each flat wall stands square to the line between two middles. Told: a capacitor
eps0 x area / gap across each wall, a coil mu0 x (area of the triangle of three middles) / (length of the seam) round each seam, nothing lossy, all at rest.
Units: eps0 = mu0 = 1, the repeating box has side 1. Waves with phase exp(i k.x), solved one at a time. Nothing steps in time.
Run: python3 two_waves.py"""
import numpy as np, itertools
from scipy.spatial import Delaunay
SH = np.array(list(itertools.product((-1, 0, 1), repeat=3)))
def foam(P):
    P = np.array(P, float) % 1; n = len(P); X = np.concatenate([P + s for s in SH]); lab = [(i, tuple(s)) for s in SH for i in range(n)]
    where = lambda v: P[v[0]] + np.array(v[1])
    def canon(vs):                                   # same thing up to a shift by whole boxes
        vs = sorted(vs); best = None
        for v0 in vs:
            w = tuple(sorted((i, tuple(np.subtract(s, v0[1]))) for i, s in vs))
            if best is None or w < best: best = w
        return best
    tets = {}
    for t in Delaunay(X).simplices:
        vs = [lab[q] for q in t]
        if any(s == (0, 0, 0) for _, s in vs): tets[canon(vs)] = 1
    tets = list(tets); vol = 0
    def middle(vs):
        Y = np.array([where(v) for v in vs]); return np.linalg.solve(2*(Y[1:] - Y[0]), (Y[1:]**2).sum(1) - (Y[0]**2).sum())
    tri = {}
    for vs in tets:
        Y = np.array([where(v) for v in vs]); vol += abs(np.linalg.det(Y[1:] - Y[0]))/6; c = middle(vs)
        for q in range(4):
            f = [vs[r] for r in range(4) if r != q]; key = canon(f)
            for sft in {tuple(np.subtract(a[1], b[1])) for a in f for b in key}:      # find the shift that takes f onto key
                if sorted((i, tuple(np.subtract(s, sft))) for i, s in f) == list(key):
                    A, B, Cc = (where(v) for v in key); N = np.cross(B - A, Cc - A)/2; c0 = c - np.array(sft); far = where(vs[q]) - np.array(sft)
                    tri.setdefault(key, []).append((np.sign((far - A) @ N), c0)); break
    assert abs(vol - 1) < 1e-9, vol
    links, T = {}, []
    for key, two in tri.items():
        assert len(two) == 2 and {a for a, _ in two} == {1.0, -1.0}
        T.append((key, dict(two)))
    F, S, TA = [], [], []                            # triangles as signed sums of links, seam vectors, triangle areas
    def link(a, b):
        fw = (a[0], b[0], tuple(np.subtract(b[1], a[1]))); bw = (b[0], a[0], tuple(np.subtract(a[1], b[1])))
        if fw in links: return links[fw], 1, a[1]
        if bw in links: return links[bw], -1, b[1]
        links[fw] = len(links); return links[fw], 1, a[1]
    AR = {}
    for key, two in T:
        a, b, c = key; xa, xb, xc = map(where, key); N = np.cross(xb - xa, xc - xa)/2; s = two[1.0] - two[-1.0]
        F.append([link(a, b), link(b, c), link(c, a)]); S.append(s); TA.append(N)
        for (p, q), (l, sg, base) in zip(((a, b), (b, c), (c, a)), F[-1]):            # the wall of link p-q: go round its rim, seam by seam
            m = (where(p) + where(q))/2; AR[l] = AR.get(l, 0) + sg*np.cross(two[-1.0] - m, two[1.0] - m)/2
    E = sorted(links, key=links.get); V = np.array([P[j] + np.array(s) - P[i] for i, j, s in E]); A = np.array([AR[l] for l in range(len(E))])
    return dict(n=n, P=P, E=E, V=V, A=A, F=F, S=np.array(S), T=np.array(TA))
def values(f):
    ell = np.linalg.norm(f['V'], axis=1); t = np.linalg.norm(f['T'], axis=1)
    return (f['A']*f['V']).sum(1)/ell**2, (f['S']*f['T']).sum(1)/t**2                 # capacitors, one over coils
def d(f, k):
    n, m = f['n'], len(f['E']); D0 = np.zeros((m, n), complex); D1 = np.zeros((len(f['F']), m), complex); ph = lambda s: np.exp(1j*(k @ np.array(s)))
    for l, (i, j, s) in enumerate(f['E']): D0[l, i] -= 1; D0[l, j] += ph(s)
    for r, three in enumerate(f['F']):
        for l, sg, base in three: D1[r, l] += sg*ph(base)
    return D0, D1
def waves(f, C, G, k):
    D0, D1 = d(f, k); assert np.abs(D1 @ D0).max() < 1e-12
    r = np.sqrt(C); M = (D1.conj().T*G) @ D1; return np.sqrt(np.abs(np.linalg.eigvalsh(M/r[:, None]/r[None])))
rank = lambda M: np.linalg.matrix_rank(M, tol=1e-9)
rng = np.random.default_rng(5)
A15 = [(0,0,0),(.5,.5,.5),(.25,.5,0),(.75,.5,0),(0,.25,.5),(0,.75,.5),(.5,0,.25),(.5,0,.75)]
bcc = np.array([(x + h, y + h, z + h) for x in (0, .5) for y in (0, .5) for z in (0, .5) for h in (0, .25)])
sets = [("Kelvin's cells", bcc), ('A15 (Weaire and Phelan)', A15), ('24 middles at random', rng.random((24, 3))), ('60 middles at random', rng.random((60, 3))), ('200 middles at random', rng.random((200, 3)))]
nets = [(nm, foam(P)) for nm, P in sets]
print('1. What the shape alone gives (should be 0, 0, 1, 1)')
for nm, f in nets:
    n = f['n']; C, G = values(f); out = np.zeros((n, 3))
    for l, (i, j, s) in enumerate(f['E']): out[i] += f['A'][l]; out[j] -= f['A'][l]
    rim = np.zeros((len(f['E']), 3))
    for r, three in enumerate(f['F']):
        for l, sg, _ in three: rim[l] += sg*f['S'][r]
    I1 = f['A'].T @ f['V']; I2 = f['T'].T @ f['S']
    sq = max(np.linalg.norm(np.cross(f['A'], f['V']), axis=1).max(), np.linalg.norm(np.cross(f['T'], f['S']), axis=1).max())
    print('  %-26s %3d cells, %3d walls, %3d seams | walls of a cell add up to %.0e, seams of a wall to %.0e | sum of wall x link is the volume: off by %.0e, seam x triangle: %.0e | walls square to links: %.0e | smallest value: %.1e, %.1e' % (
        nm, n, len(f['E']), len(f['F']), np.abs(out).max(), np.abs(rim).max(), np.abs(I1 - np.eye(3)).max(), np.abs(I2 - np.eye(3)).max(), sq, C.min(), G.min()))
print('2. Count: patterns of voltage on the links that put none round any coil, less those that are only potentials of the cells')
for nm, f in nets:
    n, m = f['n'], len(f['E']); D0, D1 = d(f, np.zeros(3)); a = m - rank(D1) - rank(D0); D0k, D1k = d(f, np.array([.3, .2, .5])); b = m - rank(D1k) - rank(D0k)
    print('  %-26s standing still: %d   with a wave: %d   one of the three is a slope of potentials once a wave is there, so light-like waves: %d' % (nm, a, b, (m - rank(D1)) - (m - rank(D1k))))
print('3. Pace of the two waves against light\'s, worst of 6 directions; k a = 2 pi x (cell over wave)')
for nm, f in nets:
    n = f['n']; a = n**(-1/3); C, G = values(f); row = []
    for ka in (.8, .4, .2, .1):
        if ka/a > 3.14: row.append('(wave shorter than two boxes)'); continue
        w = 0
        for q in range(6):
            e = np.random.default_rng(q).normal(size=3); e /= np.linalg.norm(e); p = waves(f, C, G, e*ka/a); w = max(w, np.abs(p[n:n+2]/(ka/a) - 1).max()); nxt = p[n+2]*a
        row.append('%.1e' % w)
    print('  %-26s off by' % nm, ' '.join(row), ' at k a = 0.8 0.4 0.2 0.1 | next wave up starts at pitch x cell = %.2f' % nxt)
print('4. Counter-cases on 24 middles at random, k a = 0.02')
f = nets[2][1]; n = f['n']; a = n**(-1/3); C, G = values(f)
def spread(C, G, f=f):
    v = []
    for q in range(12):
        e = np.random.default_rng(q).normal(size=3); e /= np.linalg.norm(e); p = waves(f, C, G, e*.02/a); v += list(p[n:n+2]/(.02/a))
    return min(v), max(v)
print('  values by shape: pace %.5f to %.5f' % spread(C, G))
r = np.random.default_rng(1); print('  each value off by 10 percent at random: %.5f to %.5f. Still two waves, but no longer alike' % spread(C*(1 + .1*r.normal(size=len(C))), G*(1 + .1*r.normal(size=len(G)))))
g = dict(f); mv = r.normal(size=(n, 3))*.1*a; g['V'] = f['V'] + np.array([mv[j] - mv[i] for i, j, s in f['E']]); ell2 = np.linalg.norm(g['V'], axis=1)
print('  middles moved by a tenth of a cell, walls left where they are (no longer square), area over the new gap: %.5f to %.5f' % spread(np.linalg.norm(f['A'], axis=1)/ell2, G))
print('5. The same count on plain cubes: waves that start from nought = coils that a slow wave drives, less those that a standing pattern drives')
def cubes(k, which):
    x, y, z = np.exp(1j*np.array(k)); R = {'xy': [1 - y, x - 1, 0], 'yz': [0, 1 - z, y - 1], 'zx': [z - 1, 0, 1 - x]}
    return np.array([R[w] for w in which], complex)
for which in (('xy', 'yz', 'zx'), ('xy',)):
    a, b = rank(cubes((.3, .2, .5), which)), rank(cubes((0, 0, 0), which)); print('  coils on %-10s squares: %d - %d = %d, patterns that stay still beyond the charges: %d' % ('+'.join(which), a, b, a - b, 3 - a - 1))
