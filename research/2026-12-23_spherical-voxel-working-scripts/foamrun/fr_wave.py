"""One even wave under the push of the runs, on two small foams, and Dirac's own equation for the same push: what the runs should give.

The wave starts at rest (there it is exact on any foam) with its spin along z, no light on the walls. From it come the way, the speed at the end, the slide to
the side, the share on numbers an electron does not use, the energy and what is left of the even wave. What the cloud's spread of waves changes is taken from
Dirac's equation: cloud on the foam = cloud after Dirac x wave on the foam / wave after Dirac."""
from fr_paper import *

SX = np.array([[[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]]])
AL = np.array([np.block([[np.zeros((2, 2)), m], [m, np.zeros((2, 2))]]) for m in SX])
BE = np.diag([1, 1, -1, -1]).astype(complex)


def dirac(u, mu, c, L=None):
    """way, slide and end speed in units of the electron's length and c. L: the closed box's sides in lengths, for the cloud; None for one wave that starts at rest"""
    F = push(mu, c) * c / mu
    if L is None:
        kk = np.zeros((1, 3)); g = np.ones(1)
    else:
        m = [np.arange(-int(1.5 * q / 2 / np.pi), int(1.5 * q / 2 / np.pi) + 1) for q in L]
        kk = 2 * np.pi * np.stack(np.meshgrid(*m, indexing='ij'), -1).reshape(-1, 3) / L
        kk = kk[(kk ** 2).sum(1) < 1.5 ** 2]; g = np.exp(-(kk ** 2).sum(1) * CLOUD ** 2)
    H = lambda K: np.einsum('ki,iab->kab', K, AL) + BE
    E = np.sqrt(1 + (kk ** 2).sum(1))
    y = ((np.eye(4) + H(kk) / E[:, None, None]) / 2) @ np.array([1, 0, 0, 0], complex) * g[:, None]
    y /= np.sqrt((abs(y) ** 2).sum())
    pos, A, ways = np.zeros(3), 0., [np.zeros(3)]
    for t in range(len(F) - 1):
        A += F[t]
        K = kk + A * u; e = np.sqrt(1 + (K ** 2).sum(1)); h = H(K) / e[:, None, None]
        dt = mu / 4
        G = lambda z, T: np.cos(e * T)[:, None] * z - 1j * np.sin(e * T)[:, None] * np.einsum('kab,kb->ka', h, z)
        for _ in range(4):
            mid = G(y, dt / 2)
            pos = pos + dt * np.array([np.einsum('ka,ab,kb->', mid.conj(), AL[i], mid).real for i in range(3)])
            y = G(y, dt)
        ways.append(pos)
    K = kk + A * u
    en = np.einsum('ka,kab,kb->', y.conj(), H(K), y).real
    return np.array(ways), float(en)


def pushed(r, u, mu, c):
    F = push(mu, c); n = len(F) - 1; tail = round(1 / mu)
    w, _ = plane(r, [0, 0, 0], c)
    v0, w2, wb = w.copy(), np.empty_like(w), np.empty_like(w)
    a, ways, rest, kept = 0., [np.zeros(3)], [], []
    for t in range(n + 1):
        _, sh = r.shares(w)
        rest.append(1 - sh[1] - sh[2])
        a -= F[t]
        r.even[:] = u * a
        r.park(own=False)
        r.electron(w, w2)
        if t < n:
            ways.append(ways[-1] + r.crossed())
        else:
            c1 = -r.overlap(w, w2).imag
            r.electron(w2, wb); c2 = -r.overlap(w, wb).imag
            en = (8 * c1 - c2) / 6 / mu
        w, w2 = w2, w
    n_, sh, ab = r.shares(w, True)                                             # what is left of the even wave: in step and following, weighed by the voxels' roots of surface
    z = (ab[:, 0::2] + 1j * ab[:, 1::2]) * r.f.rS[:, None] * r.f.room[:, None]
    even = (abs(z.sum(0)) ** 2).sum() * r.f.surface.mean() / r.f.room.mean() / np.prod(r.f.L)
    ways = np.array(ways)
    return dict(way=(ways[-1] @ u) * mu / c, speed=((ways[-1] - ways[-1 - tail]) @ u) / tail / c, side=((ways[-1] - (ways[-1] @ u) * u) * mu / c).tolist(), rest_start=rest[0], rest_end=rest[-1], energy=en, even=even)


if __name__ == '__main__':
    P = json.load(open(os.path.join(HERE, 'out', 'paper.json')))
    n = 60000; L = np.full(3, n ** (1 / 3))
    foams = [Foam(thrown(n, L, s), L) for s in (21, 22)]
    out = {}
    for name in ('foam', 'finer'):
        mu, c, lam = (P[name][q] for q in ('mu', 'c', 'lam'))
        box = SIDES * (P[name]['voxels'] / np.prod(SIDES)) ** (1 / 3) / lam
        tail = round(1 / mu)
        for d, u in DIRS.items():
            W1, e1 = dirac(u, mu, c); WC, eC = dirac(u, mu, c, box)
            perp = lambda x: x - (x @ u) * u
            one = [pushed(Run(f, mu, c, light=False), u, mu, c) for f in foams]
            m = {q: np.mean([o[q] for o in one], 0) for q in one[0]}
            s1, sC = np.linalg.norm(perp(W1[-1])), np.linalg.norm(perp(WC[-1]))
            v1, vC = (((W[-1] - W[-1 - tail]) @ u) / tail / mu for W in (W1, WC))
            r = dict(dirac_wave=dict(way=W1[-1] @ u, slide=s1, speed=v1), dirac_cloud=dict(way=WC[-1] @ u, slide=sC, slide_xyz=perp(WC[-1]).tolist(), speed=vC, energy=eC), wave=[{k: v for k, v in o.items()} for o in one],
                     way=m['way'] / (W1[-1] @ u) * (WC[-1] @ u), speed=m['speed'] / v1 * vC, slide=np.linalg.norm(m['side']) / s1 * sC, rest_start=m['rest_start'], rest_end=m['rest_end'], energy=m['energy'], even_left=m['even'])
            out[f'{name} {d}'] = r
            print(name, d, 'way in lengths %.4f (Dirac %.4f, wave %.4f/%.4f)' % (r['way'], WC[-1] @ u, m['way'], W1[-1] @ u), 'end speed %.4f (Dirac %.4f)' % (r['speed'], vC), 'slide %.4f (Dirac %.4f) %s' % (r['slide'], sC, np.round(m['side'], 4)),
                  'unused %.2e to %.4f' % (r['rest_start'], r['rest_end']), 'energy %.4f' % r['energy'], 'even wave left %.4f' % r['even_left'], 'foams differ', np.round([one[0][q] - one[1][q] for q in ('way', 'speed')], 5), flush=True)
    json.dump(out, open(os.path.join(HERE, 'out', 'wave.json'), 'w'), indent=1, default=float)
