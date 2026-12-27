"""Added after the fixed lines: liquid and vapor as a law for the walls. A film round each voxel pulls (a N for the walls of a voxel at rest); the vapor inside pushes. Two kinds of vapor:
sealed          each voxel keeps the same share of vapor whatever happens (class Bubble in wl_other.py)
comes and goes  the vapor turns back into liquid or passes to the neighbors, so it knows only the whole room. That is a soap film law, Soap((1 - 2a)/3, a, 0, (4 + a)/3)
Both are set so that Kelvin's foam with light's noise N rests at level nought. Light with whole lines, but for the springs of `small`.
pool: two voxels become one that keeps both shares of vapor, shape and noise scaled by size alone (rough). Does the price go with the vapor, or with the voxel?
usage: wl_bubble.py small | shapes | dust | pool"""
from wl_other import *


class Free:
    """a film whose vapor comes and goes"""
    def __init__(s, a): s.a, s.B, s.b = a, (1 - 2 * a) / 3, (4 + a) / 3
    def cost(s, F): return NW * (s.B * F.V.sum() + s.a * F.A.sum() / A1 - s.b * F.n)


if __name__ == '__main__':
    out = []; kind = sys.argv[1]; q3 = {0.: 'at one temperature', 1 / 3: 'a trapped wave', 2 / 3: 'a cold gas'}
    if kind == 'small':
        from wl_grip import Springs
        names = ['16', '54', 'edge', 'face', 'corner', 'edge24', 'face24', 'corner24']; B = {n: Springs(n) for n in names}
        say(out, 'film a (kJ a voxel), vapor         | softest size | softest place of all | one voxel in 54: place, place with sizes free, size | stray: rule, sizes free, all swaying, least of all boxes')
        def row(tag, a, room):
            r = {n: B[n].read({'light': 1., 'skin': N0 * a / A1, 'room': N0 * room}) for n in names}; low = min(r, key=lambda n: r[n]['soft']); b = r['54']; ok = all(x['ok'] for x in r.values())
            say(out, '%-34s | %7.1f | %7.1f in %-8s | %7.1f %7.1f %7.1f | %.3f %.3f %.3f %.3f | %s' % (tag, min(x['size'] for x in r.values()), r[low]['soft'], low, b['one'], b['follow'], b['ownsize'], stray(b['one']), stray(max(b['follow'], 1e-9)), b['all'], min(x['all'] for x in r.values()), 'HOLDS' if ok else 'gives way in ' + ' '.join(n for n in names if not r[n]['ok'])))
        for a in (.5, 1., 2., 3., 5., 8., 12.): row('%4.2f (%3.0f) comes and goes' % (a, a * NW * BEAT / 1e3), a, 0.)
        for q, tag in q3.items():
            for a in (.5, .6, .72, .8, 1., 1.5, 2., 3., 5., 6., 7., 8., 10., 12.) if q == 0 else (.6, 1., 2., 5., 7., 8.): row('%4.2f (%3.0f) sealed, %s' % (a, a * NW * BEAT / 1e3, tag), a, (2 * a - 1) / 3 * (1 + q))
    elif kind == 'pool':
        x = np.geomspace(.3, 5, 200001); say(out, 'film a, vapor: two voxels that pool their vapor, cost against the two, beats and J; if the price goes with the vapor, and if it goes with the voxel')
        for q, tag in q3.items():
            for a in (.85, 1., 2., 5., 7.):
                b = Bubble(a, q); e = a * x ** 2 + 2 * b.push(x ** 3 / 2) + 1 / x; i = e.argmin(); c = [NW * (e[i] - n * b.b) for n in (2, 1)]; say(out, '%4.2f %-18s: at %.3f times the width %+7.2f beats, %+7.0f J; and %+7.2f beats, %+7.0f J' % (a, tag, x[i], c[0], c[0] * BEAT, c[1], c[1] * BEAT))
    else:
        laws = {'%g' % a: Bubble(a) for a in (.6, .72, 1., 2., 5., 8.)}; laws.update({'1 wave': Bubble(1., 1 / 3), '2 wave': Bubble(2., 1 / 3), '1 cold': Bubble(1., 2 / 3)})
    if kind == 'shapes':
        xs = np.geomspace(.02, 60, 6000); say(out, 'beats a voxel at its best size, the same number of voxels; sealed vapor, by the film\'s pull a:\nway         stretch     noise |', *['%-10s' % k for k in laws])
        def best_(b, F, phi): return ((NW * (b.a * F.A.sum() / A1 * xs ** 2 + sum(b.push(v * xs ** 3) for v in F.V) - b.b * F.n) + phi / xs) / F.n).min()
        for way, fs in (('corner line', (.002, .01, .05, .2, .5, .8, 1., 1.3, 2., 2.52, 4., 7., 12., 20., 40., 100., 300., 1000.)), ('edge', (.002, .05, .4, .8, 1.2, 1.26, 1.4, 3., 20., 100.))):
            for f in fs:
                if way == 'edge': a, cc = 2 ** (1 / 3) / np.sqrt(f), 2 ** (1 / 3) * f; L = np.array([[a, 0, 0], [0, a, 0], [a / 2, a / 2, cc / 2]])
                else: X, L = hd.abc(f)
                L = L @ (np.eye(3) + 1e-5 * min(1, f / .01) * wr.HAIR); L = L / abs(np.linalg.det(L)) ** (1 / 3)
                for i in range(60):
                    old = L.copy()
                    for c in range(3):
                        for d in range(3):
                            if c != d: L[c] -= round((L[c] @ L[d]) / (L[d] @ L[d])) * L[d]
                    if np.allclose(old, L): break
                F = hd.Foam(np.zeros((1, 3)), np.zeros(1), L, rng=4 if f in (.002, 1000.) else 3); phi = F.lightw(hd.grid(6, L), tol=1e-9)
                say(out, '%-11s %8.3f %9.2f |' % (way, f, phi), *['%+10.2f' % best_(b, F, phi) for b in laws.values()])
        for tag in ('A15', 'C15'):
            X, L, big = tcp(tag); n = len(X); low = {}
            for w in np.linspace(-.15, .15, 13):
                F = hd.Foam(X, np.r_[np.full(big, w), np.zeros(n - big)], L); phi = F.lightw(hd.grid(2, L), tol=1e-8)
                for k, b in laws.items(): low[k] = min(low.get(k, 9e9), best_(b, F, phi))
            say(out, '%-30s |' % tag, *['%+10.2f' % x for x in low.values()])
        class Cube: A, V, n = np.ones(3), np.ones(1), 1
        c = sum(np.sqrt(4 * sum(np.sin(np.array(q) / 2) ** 2)) for q in itertools.product((np.arange(24) + .5) * np.pi / 12, repeat=3)) / 24 ** 3
        say(out, '%-20s %9.2f |' % ('cubes, set apart', c), *['%+10.2f' % best_(b, Cube, c) for b in laws.values()])
    if kind == 'dust':
        laws = {**{'free %g' % a: Free(a) for a in (.5, 1., 2.)}, **laws}
        X, L = hd.bcc(2); F0 = hd.Foam(X, np.zeros(16), L); y = F0.y[np.argmin(np.linalg.norm(F0.y - L.sum(0) / 2, axis=1))]; R2 = min(((F0.P - y) ** 2).sum(1)); n0 = noise(F0, hd.grid(2, L), tol=1e-8)[0]; low, top = np.full(len(laws), 1e9), np.full(len(laws), -1e9)
        say(out, 'a new voxel at a corner, nobody gives way: cost in beats, by the film\'s pull a. free: the vapor comes and goes\n width     noise  |', *['%-9s' % k for k in laws])
        for t in (1e-6, 1e-5, 1e-4, .0003, .001, .002, .003, .005, .007, .009, .012, .016, .02, .025, .03, .035, .04, .047, .055, .065, .075, .087, .1, .125, .15, .175, .2, .225, .25, .27, .3, .32, .35, .375, .4, .45, .5):
            F = hd.Foam(np.vstack([X, y]), np.r_[np.zeros(16), -R2 + t], L); e = noise(F, hd.grid(2, L), tol=1e-7)[0] - n0; c = np.array([e + b.cost(F) - b.cost(F0) for b in laws.values()]); low, top = np.minimum(low, c), np.maximum(top, c)
            say(out, '%.6f %+7.3f |' % (F.V[-1] ** (1 / 3), e), *['%+9.2f' % x for x in c])
        say(out, 'lowest           |', *['%+9.2f' % x for x in low]); say(out, 'in the limit of no width: free %s beats; sealed: no limit' % ', '.join('a = %g: %+.2f' % (b.a, -b.b * NW) for b in laws.values() if isinstance(b, Free)))
    keep(out, 'wl_bubble_%s.txt' % kind)
