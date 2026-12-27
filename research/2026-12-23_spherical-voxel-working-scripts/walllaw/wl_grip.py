"""Q2528, Q2530, Q2531: is Kelvin's foam with a grip (or a favorite room) held against every small change of places and sizes, and how far does a voxel stray?
All voxels of Kelvin's foam are alike by shifts, so the second slopes of one voxel's four numbers (x, y, z, size) give every wave that fits the box.
Boxes of 16 and 54 voxels, and rows of 12 layers along the cube's edge, face diagonal and corner line. Light as springs.
usage: wl_grip.py make BOX   writes out/hess_BOX.npz;   wl_grip.py read"""
from wl_lib import *

a0 = 2 ** (1 / 3); PRIM = np.array([[-.5, .5, .5], [.5, -.5, .5], [.5, .5, -.5]]) * a0
TWO = {'16': (2, 3), '54': (3, 2), '128': (4, 2)}
# a row: two short sides of the lattice at right angles or nearly so, and the third taken 12 times
ROW = {'edge': (np.array([[1, 0, 0], [0, 1, 0]]) * a0, PRIM[0]), 'face': (np.array([[1, -1, 0], [0, 0, 1]]) * a0, PRIM[2]), 'corner': (np.array([[1, -1, 0], [0, 1, -1]]) * a0, PRIM[0])}
POWERS = (-2, -1, 1, 2, 3, 3.5, 4, 4.5, 5, 6, 7, 8, 9, 10, 12, 14)


def box(name):
    if name in TWO:
        m, k = TWO[name]; X, L = hd.bcc(m); return X, L, hd.grid(k, L), 1
    A2, step = ROW[name.rstrip('24')]; n = 24 if name.endswith('24') else 12; L = np.vstack([A2, n * step]); inv = np.linalg.inv(L); pts = []
    for t in itertools.product(range(-26, 27), repeat=3):
        p = np.array(t) @ PRIM; f = p @ inv
        if (f > -1e-9).all() and (f < 1 - 1e-9).all(): pts.append(p)
    return np.array(pts), L, hd.grid((4, 4, 1), L), (2, 2, 1)


def powers(F):
    """walls by powers of the spacing, then skin, seams, rooms' spread"""
    r = {'p%g' % m: slopes(F, EA=F.l ** -m, El=-m * F.A * F.l ** (-m - 1)) for m in POWERS}
    r['skin'] = slopes(F, EA=1.); r['seam'] = slopes(F, Ele=1.); r['room'] = slopes(F, EV=F.V - 1)
    return r


if __name__ == '__main__' and sys.argv[1] == 'make':
    name = sys.argv[2]; X, L, ks, rng = box(name); F = hd.Foam(X, np.zeros(len(X)), L, rng); assert abs(F.V - 1).max() < 1e-9
    H = {'light': column(F, lambda G: G.light(ks, grad=True)[1], rng=rng)}
    for k in powers(F): H[k] = column(F, lambda G: powers(G)[k], rng=rng)
    np.savez(os.path.join(OUT, 'hess_%s.npz' % name), X=X, L=L, **H); print(name, len(X), 'voxels, noise', F.light(ks) / F.n, 'one voxel, light', np.round(np.diag(H['light'][0]), 3))


class Springs:
    """second slopes of all laws on one box, as 4 x 4 tables for every wave that fits it"""
    def __init__(s, name):
        z = np.load(os.path.join(OUT, 'hess_%s.npz' % name)); s.X, s.L = z['X'], z['L']; d = s.X - s.X[0]; G = 2 * np.pi * np.linalg.inv(s.L).T
        q = np.array(list(itertools.product(range(4), range(4), range(48)))) @ G; seen = {}
        for v in q:
            seen.setdefault(tuple(np.round(np.exp(1j * d @ v), 6)), v)
        s.q = np.array(list(seen.values())); keep_ = np.linalg.norm(s.q, axis=1) > 1e-9; s.q = s.q[keep_]; s.n = len(d); s.name = name
        assert len(s.q) == s.n - 1, (name, len(s.q), s.n)
        ph = np.exp(-1j * s.q @ d.T); s.D = {k: np.einsum('qn,nab->qab', ph, z[k]) for k in z.files if k not in 'XL'}; s.H = {k: z[k] for k in z.files if k not in 'XL'}
        nn = np.array(list(itertools.product((-.5, .5), repeat=3))) * a0; s.lap = (1 - np.cos(s.q @ nn.T)).mean(1)

    def total(s, parts, what='D'):
        T = getattr(s, what); return sum(c * T[k] for k, c in parts.items())

    def read(s, parts):
        """lowest value of the 4 x 4 tables' sign, softest spring on places with sizes free (over the lattice's own sum of 1 - cos), spring on one voxel, stray of all"""
        D = s.total(parts); D = .5 * (D + np.swapaxes(D.conj(), 1, 2)); ww = D[:, 3, 3].real
        K = D[:, :3, :3] - np.einsum('qa,qb->qab', D[:, :3, 3], D[:, 3, :3]) / ww[:, None, None]; ev = np.linalg.eigvalsh(K); r = ev[:, 0] / s.lap
        one = s.total(parts, 'H')[0]; b = r.argmin(); follow = np.trace(K.real.sum(0)) / 3 / s.n
        all_ = np.sqrt((1 / (2 * np.sqrt(ev * MASS))).sum() / s.n) / NEAR if ev.min() > 0 and ww.min() > 0 else np.nan
        return dict(size=ww.min(), soft=r.min(), q=s.q[b] * a0 / (2 * np.pi), one=np.trace(one[:3, :3]) / 3, follow=follow, ownsize=one[3, 3], all=all_, ok=ww.min() > 0 and ev.min() > 0)


def grip_parts(m, n):
    g = Grip(m, n); return {'light': 1., 'p%g' % m: g.p, 'p%g' % n: -g.q}


if __name__ == '__main__' and sys.argv[1] == 'read':
    out = []; names = [n for n in ('16', '54', '128', 'edge', 'face', 'corner', 'edge24', 'face24', 'corner24') if os.path.exists(os.path.join(OUT, 'hess_%s.npz' % n))]
    B = {n: Springs(n) for n in names}
    def table(tag, parts):
        r = {n: B[n].read(parts) for n in names}; big = r['54'] if '54' in r else r['16']; low = min(r, key=lambda n: r[n]['soft']); sz = min(x['size'] for x in r.values())
        say(out, '%-26s | %8.1f %8.1f  %8.1f in %-9s q (%.2f %.2f %.2f) | %7.1f %7.1f %7.1f | %5.3f  %5.3f  %5.3f | %s' % (tag, sz, big['soft'], r[low]['soft'], low, *r[low]['q'], big['one'], big['follow'], big['ownsize'], *[stray(big[z]) if big[z] > 0 else np.nan for z in ('one', 'follow')], big['all'],
            'HOLDS' if all(x['ok'] for x in r.values()) else 'gives way in ' + ' '.join(n for n in names if not r[n]['ok'])))
        return r
    say(out, 'boxes:', names)
    say(out, 'law                        | springs: size (low) softest in 54,  softest of all              | one voxel: place, place with sizes free, size | stray: rule, rule with sizes free, all swaying')
    table('light alone', {'light': 1.})
    for m, n in ((4.5, 3.5), (5, 3.5), (5, 4), (6, 4), (8, 4), (7, 5), (8, 5), (8, 6), (9, 6), (10, 6), (9, 7), (12, 6), (12, 7), (12, 8), (14, 8), (14, 9)):
        table('grip (%g, %g) S = %.2f' % (m, n, (m - 3) * (n - 3)), grip_parts(m, n))
    say(out, 'added after the fixed lines: a wall that is a spring with one favorite length and never lets go, sigma = c0 + c1 l + k N l^2 / (2 A1)')
    for k in (0., 2., 5., 10., 15., 20., 30., 40., 60., 100.):
        t = Tether(k); table('springy wall k = %g, S = %.1f' % (k, t.S), {'light': 1., 'skin': t.c[0], 'p-1': t.c[1], 'p-2': t.c[2]})
    for k in (0., 8 / 3, 3., 10., 30., 100., 300.):
        table('favorite room, %.2f N' % k, {'light': 1., 'room': N0 * k})        # the even part of its push, N/3 on every room, does nothing at a given whole room
    for a, l in ((2., -3.), (1.5, -2.), (3., -5.)):
        table('skin %g N, seams %g N' % (a, l), {'light': 1., 'skin': N0 * a / A1, 'seam': N0 * l / L1})
    table('skin -4 N', {'light': 1., 'skin': -4 * N0 / A1})
    keep(out, 'wl_grip.txt')
