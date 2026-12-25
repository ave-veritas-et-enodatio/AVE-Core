"""A voxel's facing: can it turn like a ball (Q2114), and can it supply the half turn (Q2115).

python3 mo_facing.py turn | seam | part <0..3> | sum
Rolling: two balls that touch midway and do not slip have (w_i + w_j) x n = 0; spinning on the spot at a wall is allowed.
Lobes: each voxel holds three axes and a phase, E = - sum J g_i(n) g_j(-n) cos(step); g = x x - y y (four lobes) or z (two).
A seam has a half turn left if the product of its three walls' signs is minus.
"""
import ctypes
import sys
import numpy as np
import mo_lib as m
import mo_foam_ids as ids

NAMES = [f'without order {s}, as thrown' for s in (1, 2, 3, 4, 5)] + [f'without order {s}, evened' for s in (11, 12, 13, 14, 15)]


def rolling(N, wi, wj, n):
    """The conditions on all turning rates, as a table."""
    M = np.zeros((3 * len(wi), 3 * N))
    for w, (i, j, u) in enumerate(zip(wi, wj, n)):
        X = np.array([[0, u[2], -u[1]], [-u[2], 0, u[0]], [u[1], -u[0], 0]])   # w -> w x u
        M[3 * w:3 * w + 3, 3 * i:3 * i + 3] += X
        M[3 * w:3 * w + 3, 3 * j:3 * j + 3] += X
    return M


def free(M):
    s = np.linalg.svd(M, compute_uv=False)
    s = np.r_[s, np.zeros(max(0, M.shape[1] - len(s)))]
    return int((s < 1e-9 * s.max()).sum()), float(np.sort(s)[0] / s.max())


def axes(q):
    a, b, c, d = np.moveaxis(q, -1, 0)
    return np.stack([np.stack([a*a + b*b - c*c - d*d, 2*(b*c + a*d), 2*(b*d - a*c)], -1), np.stack([2*(b*c - a*d), a*a - b*b + c*c - d*d, 2*(c*d + a*b)], -1),
                     np.stack([2*(b*d + a*c), 2*(c*d - a*b), a*a - b*b - c*c + d*d], -1)], -2)


def lobes(kind, q, n):
    M = axes(q)
    u = np.einsum('...ab,...b->...a', M, n)
    return u[..., 0] ** 2 - u[..., 1] ** 2 if kind == 4 else u[..., 2]


def left(f, kind, q):
    """Share of seams with a half turn left, and the order of the facings, 1 alike and 0 random."""
    c = lobes(kind, q[f.wi], f.n) * lobes(kind, q[f.wj], -f.n)
    s = np.where(abs(c) < 1e-6, 0, np.sign(c))                     # a wall that holds nothing asks for nothing
    M = axes(q)
    if kind == 4:
        T = np.einsum('ia,ib->iab', M[:, 0], M[:, 0]) - np.einsum('ia,ib->iab', M[:, 1], M[:, 1])
        o = np.linalg.norm(T.mean(0)) / np.sqrt(2)
    else:
        o = np.linalg.norm(M[:, 2].mean(0))
    return float((s[f.seam_w].prod(1) < 0).mean()), float(o)


def alive(f, kind, q, ph):
    """What the half turns do: among seams, those that have one and are even enough to get a hand alone; how far off their
    lowest the walls stand; how much of the wish runs as current; and whether the phases lie along one line (1) or not."""
    c = f.coupling('gap') * lobes(kind, q[f.wi], f.n) * lobes(kind, q[f.wj], -f.n)
    st = ph[f.wj] - ph[f.wi]
    x = 1 / (abs(c[f.seam_w]) + 1e-12)
    even = x.max(1) < x.sum(1) - x.max(1)
    neg = np.sign(c)[f.seam_w].prod(1) < 0
    return dict(even_half_turn=float((neg & even).mean()), even=float(even.mean()), walls_get=float((c * np.cos(st)).sum() / abs(c).sum()),
                current=float((abs(c * np.sin(st))).sum() / abs(c).sum()), one_line=float(abs(np.exp(2j * ph).mean())))


def random_q(rng, N):
    q = rng.normal(size=(N, 4))
    return q / np.linalg.norm(q, axis=1)[:, None]


what = sys.argv[1]
if what == 'turn':
    res = {}
    rng = np.random.default_rng(8)
    print('--- free turns with walls that roll and do not slip')
    t = 2 * np.pi * np.arange(3) / 3
    x = np.c_[np.cos(t), np.sin(t), 0 * t]
    I, J = np.array([0, 1, 2]), np.array([1, 2, 0])
    n = x[J] - x[I]
    n /= np.linalg.norm(n, axis=1)[:, None]
    M = rolling(3, I, J, n)
    k, low = free(M)
    ring = np.cross([0, 0, 1], x).ravel()                          # every ball turns about the ring's own line there
    spin = np.tile([0, 0, 1.0], 3)                                 # flat gears: all about the seam's line
    print('  three alike round a seam: %d ways; like a smoke ring: slip %.0e; all three about the seam itself: slip %.2f' % (k, abs(M @ ring).max(), abs(M @ spin).max()))
    res['seam'] = dict(ways=k, smoke_ring_slip=float(abs(M @ ring).max()), flat_gears_slip=float(abs(M @ spin).max()))
    ways = set()
    for _ in range(200):
        y = rng.normal(size=(3, 3))
        n = y[J] - y[I]
        ways.add(free(rolling(3, I, J, n / np.linalg.norm(n, axis=1)[:, None]))[0])
    res['uneven_seams'] = sorted(ways)
    ways, lows = set(), []
    I4, J4 = np.triu_indices(4, 1)
    for _ in range(500):
        y = rng.normal(size=(4, 3))
        n = y[J4] - y[I4]
        k, low = free(rolling(4, I4, J4, n / np.linalg.norm(n, axis=1)[:, None]))
        ways.add(k)
        lows.append(low)
    res['corners'] = dict(ways=sorted(ways), least=min(lows))
    print('  200 uneven seams: %s ways; 500 corners of any shape: %s ways' % (res['uneven_seams'], sorted(ways)))
    rows = []
    foams = [m.kelvin_box(3), m.weaire_phelan(2)] + [ids.foam(s, 200) for s in NAMES]
    for f in foams:
        k, low = free(rolling(f.N, f.wi, f.wj, f.n))
        rows.append(dict(foam=f.name, voxels=f.N, ways=k, softest=low))
    res['foams'] = rows
    print('  whole foams:', [(r['foam'], r['ways']) for r in rows])
    m.save('facing_turn', res)

if what == 'seam':
    print('--- one seam with facings let go: walkers over the three facings, the phases always at their best')
    res = {}
    t = 2 * np.pi * np.arange(3) / 3
    x = np.c_[np.cos(t), np.sin(t), 0 * t]
    n = np.roll(x, -1, 0) - x
    n /= np.linalg.norm(n, axis=1)[:, None]
    rng = np.random.default_rng(9)

    def best_phases(c):
        """Lowest level of - sum c cos(step) once round, for couplings c of either sign: closed formula, or two walls against one."""
        a = np.sort(abs(c), axis=1) + 1e-300
        half = c.prod(1) < 0
        two = a[:, 2] + a[:, 1] - a[:, 0]
        x = 1 / a
        ring = np.where(x[:, 0] < x[:, 1] + x[:, 2], 0.5 * (a[:, 0] * a[:, 1] / a[:, 2] + a[:, 1] * a[:, 2] / a[:, 0] + a[:, 2] * a[:, 0] / a[:, 1]), two)
        return np.where(half, -ring, -a.sum(1)), half

    for kind, tag in ((4, 'four lobes'), (2, 'two lobes')):
        def c_of(q):
            return lobes(kind, q, n[None]) * lobes(kind, np.roll(q, -1, 1), -n[None])
        for want in (False, True):
            q = rng.normal(size=(6000, 3, 4))
            q /= np.linalg.norm(q, axis=2)[..., None]
            e, h = best_phases(c_of(q))
            q, e = q[h == want], e[h == want]
            for k in range(4000):
                p = q + 0.6 * 0.994 ** k * rng.normal(size=q.shape)
                p /= np.linalg.norm(p, axis=2)[..., None]
                e2, h2 = best_phases(c_of(p))
                ok = (h2 == want) & (e2 < e)
                q[ok], e[ok] = p[ok], e2[ok]
            k = int(np.argmin(e))
            res[tag + (', half turn' if want else ', none')] = dict(level=float(e[k]), couplings=c_of(q[k:k + 1])[0], reached=int((e < e[k] + 1e-6).sum()), walkers=len(e))
            print('  %s, %s: lowest %.5f J, walls hold %s, reached by %d of %d' % (tag, 'with a half turn left' if want else 'without', e[k], c_of(q[k:k + 1])[0].round(4), (e < e[k] + 1e-6).sum(), len(e)))
    m.save('facing_seam', res)

if what == 'part':
    part = int(sys.argv[2])
    lib = m._lib()
    lib.lobed.restype = ctypes.c_double
    rows = []
    jobs = [(nm, k) for k in (4, 2) for nm in NAMES] + [('Kelvin', 4), ('Weaire', 4)]
    for nm, kind in jobs[part::4]:
        f = m.kelvin_box(4) if nm == 'Kelvin' else m.weaire_phelan(2) if nm == 'Weaire' else ids.foam(nm, 200)
        J = f.coupling('gap')
        i, j = np.r_[f.wi, f.wj], np.r_[f.wj, f.wi]
        o = np.argsort(i, kind='stable')
        start = np.searchsorted(i[o], np.arange(f.N + 1)).astype(np.int32)
        nw = len(f.wi)
        place = np.empty(2 * nw, int)
        place[o] = np.arange(2 * nw)
        back = place[(o + nw) % (2 * nw)].astype(np.int32)
        nb, w, dr = j[o].astype(np.int32), np.r_[J, J][o].astype(float), np.r_[f.n, -f.n][o].astype(float)
        rng = np.random.default_rng(100 + part)
        held = np.array([left(f, kind, random_q(rng, f.N))[0] for _ in range(20)])
        same = max((J * lobes(kind, np.repeat(p[None], nw, 0), f.n) ** 2).sum() for p in random_q(rng, 400)) / J.sum()   # all facing alike

        def run(seed, keep, sweeps, hot, kick, q=None, ph=None):
            q = np.zeros((f.N, 4)) if q is None else q.copy()
            ph = np.zeros(f.N) if ph is None else ph.copy()
            e = lib.lobed(ctypes.c_int(f.N), m._p(start, ctypes.c_int), m._p(nb, ctypes.c_int), m._p(w, ctypes.c_double), m._p(dr, ctypes.c_double), m._p(back, ctypes.c_int),
                          ctypes.c_int(kind), m._p(q, ctypes.c_double), m._p(ph, ctypes.c_double), ctypes.c_int(sweeps), ctypes.c_double(hot), ctypes.c_double(kick),
                          ctypes.c_ulonglong(seed), ctypes.c_int(keep))
            return e / J.sum(), q, ph
        rnd = [run(1000 * part + s, 0, 2500, 1.2, 0.6) for s in range(10)]
        frm = []
        for s in range(4):
            p = random_q(rng, 1)
            ph0 = np.zeros(f.N)
            frm.append(run(7000 + 1000 * part + s, 1, 1500, 0.15, 0.3, np.repeat(p, f.N, 0), ph0))
        row = dict(foam=f.name, kind=kind, all_alike=float(same), held_at_random=[held.mean(), held.min(), held.max()])
        for tag, L in (('from_random', rnd), ('from_alike', frm)):
            L = sorted(L, key=lambda t: t[0])
            hv, od = left(f, kind, L[0][1])
            al = alive(f, kind, L[0][1], L[0][2])
            row[tag] = dict(level=L[0][0], all=[t[0] for t in L], half_left=hv, order=od, orders=[left(f, kind, t[1])[1] for t in L], **al)
            if tag == 'from_random':
                row['q'], row['ph'] = L[0][1].round(6), (L[0][2] % (2 * np.pi)).round(6)
        if kind == 4:                                              # facings held at random, only the phases let go
            q = random_q(rng, f.N)
            c = J * lobes(4, q[f.wi], f.n) * lobes(4, q[f.wj], -f.n)
            e, sp, es = m.lowest(f, -c, 2, 40, 2500, seed=900 + part)
            row['held'] = dict(level=e / J.sum(), half_left=left(f, 4, q)[0], order=left(f, 4, q)[1], **alive(f, 4, q, np.arctan2(sp[:, 1], sp[:, 0])))
        rows.append(row)
        print('  %-28s %d lobes: held at random %.3f; let go from random %.4f of the wish, half turn left %.3f, alike %.3f; from alike %.4f, %.3f, %.3f' % (
            f.name, kind, held.mean(), row['from_random']['level'], row['from_random']['half_left'], row['from_random']['order'],
            row['from_alike']['level'], row['from_alike']['half_left'], row['from_alike']['order']), flush=True)
        m.save(f'facing_part{part}', rows)

if what == 'sum':
    rows = sum((m.load(f'facing_part{p}') for p in range(4)), [])
    keys = ('level', 'half_left', 'order', 'even_half_turn', 'even', 'walls_get', 'current', 'one_line')
    for kind in (4, 2):
        r = [y for y in rows if y['kind'] == kind and 'without' in y['foam']]
        print('--- %d lobes, %d foams without order: half turn at %.3f to %.3f of the seams held at random; all alike gives %.3f to %.3f of the wish' % (
            kind, len(r), min(y['held_at_random'][0] for y in r), max(y['held_at_random'][0] for y in r), min(y['all_alike'] for y in r), max(y['all_alike'] for y in r)))
        for tag in ('from_random', 'from_alike') + (('held',) if kind == 4 else ()):
            print('  %s:' % tag, {k: '%.3f to %.3f' % (min(y[tag][k] for y in r), max(y[tag][k] for y in r)) for k in keys})
        print('  the alike start ends lower in %d of %d' % (sum(y['from_alike']['level'] < y['from_random']['level'] - 1e-9 for y in r), len(r)))
    for y in rows:
        if 'without' not in y['foam']:
            print('--- %s: all alike gives %.4f' % (y['foam'], y['all_alike']), {t: {k: round(y[t][k], 4) for k in keys} for t in ('from_random', 'from_alike')})
