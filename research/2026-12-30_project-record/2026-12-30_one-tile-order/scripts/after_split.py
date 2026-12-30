"""After the audit, points 5 and 6. (a) The one-shape order when links inside a part are f times as strong as links between parts, coils alike: skew and
split at (ks)^2, averaged over directions the cube's turns make alike. (b) Cubes with four sets of neighbors at 16 : 8 : 2 : 1, a voltage wave: exact."""
import sys, itertools; sys.path.insert(0, '/mnt/project-files/one-tile-order/scripts')
from fractions import Fraction as F
if sys.argv[1] == 'shells':
    sets = [((1, 0, 0), 16), ((1, 1, 0), 8), ((1, 1, 1), 2), ((2, 0, 0), 1)]; V = []
    for a, w in sets: V += [(v, w) for v in {tuple(s * x for s, x in zip(sg, p)) for p in itertools.permutations(a) for sg in itertools.product((1, -1), repeat=3)}]
    m = lambda *e: sum(w * v[0]**e[0] * v[1]**e[1] * v[2]**e[2] for v, w in V)
    print('links a part', len(V), '| x^2:', m(2, 0, 0), '| x^4:', m(4, 0, 0), 'against 3 x^2y^2:', 3 * m(2, 2, 0), '| x^6:', m(6, 0, 0), 'against 5 x^4y^2:', 5 * m(4, 2, 0), 'and 15 x^2y^2z^2:', 15 * m(2, 2, 2), '| x^8:', m(8, 0, 0), 'against 7 x^6y^2:', 7 * m(6, 2, 0))
    print('alike in all directions at (ks)^2 if x^4 = 3 x^2y^2, at (ks)^4 if x^6 = 5 x^4y^2 = 15 x^2y^2z^2. The lag at (ks)^2 stays:', F(m(4, 0, 0), 12 * m(2, 0, 0)))
    sys.exit()
from chair_skew import *
seed, m, f = int(sys.argv[1]), int(sys.argv[2]), float(sys.argv[3]); r = np.random.default_rng(seed); cap = np.ones((7, 6)); coil = np.ones((7, 12)); S = {tuple(c) for c in CELLS}
for i, c in enumerate(CELLS):
    for a, s in enumerate(SIDES):
        if tuple(c + s) in S: cap[i, a] = f
a, p, _ = labels(m, seed_cell=int(r.integers(7)), seed_turn=int(r.integers(24))); b = build(a, p, cap, coil, 'x'); b.pace2(); e = np.eye(3)
ax = [(e[i], e[(i + 1) % 3]) for i in range(3)]; fd = [(e[i] + s * e[j], e[3 - i - j]) for i, j in ((0, 1), (1, 2), (0, 2)) for s in (1, -1)]
bd = [(np.array([1, x, y]), np.array([0, 1, -x * y]) / 2**.5) for x in (1, -1) for y in (1, -1)]; res = {}; qs = (0.05, 0.25)
for nm, D in (('axis', ax), ('face diagonal', fd), ('body diagonal', bd)):
    T = [np.mean([table(b, np.array(u, float), e1, q) for u, e1 in D], 0) for q in qs]; m0 = (T[0][0, 0] + T[0][1, 1]).real / 2
    d = (T[0] - T[1]) / (qs[1]**2 - qs[0]**2) / m0; res[nm] = (float((d[0, 0] + d[1, 1]).real / 2), float((d[0, 0] - d[1, 1]).real))
print(json.dumps(dict(inside_over_between=f, wide=2**m, lag={k: round(v[0], 5) for k, v in res.items()}, split={k: round(v[1], 5) for k, v in res.items()}, skew=round(res['axis'][0] - res['body diagonal'][0], 5))), flush=True)
