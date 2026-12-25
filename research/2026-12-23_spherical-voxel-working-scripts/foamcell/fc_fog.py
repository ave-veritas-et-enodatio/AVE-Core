"""Foams without order, walls all equally thick: how far speed and ohms spread from box to box, and how clear the sky is (Q1919).

Each box is drawn by chance and then solved for the two even fields, nothing more. The spread from box to box times the
number of voxels in a box is the cloudiness g of section 9EE: light is scattered out of its way in 1/l = k^4 d^3 g / (6 pi).
"""
import sys
import time
from multiprocessing import Pool
from fc_lib import LP, Sheets, across, along, disordered, save
import numpy as np
import scipy.sparse as sp
import scipy.sparse.linalg as spla

EV, KPC, HC = 3.3e15, 3.0856775814913673e19, 1.973269804e-7      # 3.3 PeV, a kiloparsec in m, hbar c in eV m
KEDGE = np.array([[.5, .5, 0], [0, .5, .5], [.5, 0, .5]])


def along_fast(f, thick):
    """Even magnetic field along the sheets, all fan triangles at once (six points each): the same as along(Sheets(f, 1))."""
    names, tri, t, P = {}, [], [], []
    less = lambda c, T: (c[0], tuple(x - y for x, y in zip(c[1], T)))

    def name(cells, tag=()):
        T0 = min(cells)[1]
        return tuple(sorted(less(c, T0) for c in cells)) + tuple(tag), T0
    for wi, w in enumerate(f.walls):
        m, c = len(w.poly), w.poly.mean(0)
        cor = [names.setdefault(name(s)[0], len(names)) for s in w.corners]
        ray = [names.setdefault(('r', wi, k), len(names)) for k in range(m)]
        mid = names.setdefault(('m', wi), len(names))
        for k in range(m):
            q = (k + 1) % m
            nm, T0 = name(w.seams[k])
            ends = sorted(tuple(sorted(less(x, T0) for x in w.corners[j])) for j in (k, q))
            s = names.setdefault(('s', nm, tuple(ends)), len(names))
            tri.append((mid, cor[k], cor[q], ray[k], s, ray[q]))
            t.append(thick[wi])
            P.append((c, w.poly[k], w.poly[q]))
    tri, t, P = np.array(tri), np.array(t), np.array(P)
    cr = np.cross(P[:, 1] - P[:, 0], P[:, 2] - P[:, 0])
    A2 = np.linalg.norm(cr, axis=1)
    n = cr / A2[:, None]
    g = np.stack([np.cross(n, P[:, (i + 2) % 3] - P[:, (i + 1) % 3]) / A2[:, None] for i in range(3)], 1)
    K, S = np.zeros((len(t), 6, 6)), np.zeros((len(t), 6, 3))
    for l in KEDGE:
        G = np.stack([(4 * l[i] - 1) * g[:, i] for i in range(3)]
                     + [4 * (l[i] * g[:, j] + l[j] * g[:, i]) for i, j in ((0, 1), (1, 2), (2, 0))], 1)
        K += (A2 / 6)[:, None, None] * np.einsum('tia,tja->tij', G, G)
        S += (A2 / 6)[:, None, None] * G
    M = len(names)
    r = np.repeat(tri, 6, 1).ravel()
    c = np.tile(tri, (1, 6)).ravel()
    KK = sp.csc_matrix(((t[:, None, None] * K).ravel(), (r, c)), shape=(M, M))
    GG = np.zeros((M, 3))
    np.add.at(GG, tri.ravel(), (t[:, None, None] * S).reshape(-1, 3))
    x = np.zeros_like(GG)
    x[1:] = spla.splu(KK[1:, 1:]).solve(-GG[1:])
    T0 = np.einsum('t,tab->ab', t * A2 / 2, np.eye(3) - np.einsum('ta,tb->tab', n, n))
    return (T0 + GG.T @ x) / f.V


def box(job):
    N, even, seed, kind = job
    f = disordered(seed, N, even)
    th = f.share(kind)
    return (N, even, kind), across(f, th), along_fast(f, th)


def summary(e, m, N):
    """e, m: tables of the boxes."""
    E, M = np.einsum('bii->', e) / 3 / len(e), np.einsum('bii->', m) / 3 / len(m)

    def cloud(x, mean):
        dia = np.mean([x[:, i, i].var(ddof=1) for i in range(3)])
        off = np.mean([(x[:, i, j] ** 2).mean() for i, j in ((0, 1), (1, 2), (0, 2))])
        return N * (dia + 2 * off) / mean ** 2
    te, tm = np.einsum('bii->b', e) / 3, np.einsum('bii->b', m) / 3
    ohm, sp_ = 0.5 * np.log(tm / te), -0.5 * np.log(tm * te)
    ge, gm = cloud(e, E), cloud(m, M)
    k = EV / HC
    size = (6 * np.pi / ((ge + gm) * k ** 4 * 8 * KPC)) ** (1 / 3) if ge + gm > 1e-20 else None
    rng = np.random.default_rng(0)
    boot = [(lambda i: cloud(e[i], E) + cloud(m[i], M))(rng.integers(0, len(e), len(e))) for _ in range(200)]
    return dict(boxes=len(e), voxels=N, eps=E, mu=M, square=float((te * tm).mean()), spread_ohms=ohm.std(ddof=1), spread_speed=sp_.std(ddof=1),
                ohms_over_speed=ohm.std(ddof=1) / max(sp_.std(ddof=1), 1e-30), g_across=ge, g_along=gm, g=ge + gm,
                g_error=float(np.std(boot)), largest_voxel_m=size, in_planck_lengths=size / LP if size else None)


if __name__ == '__main__':
    t0 = time.time()
    f = disordered(5)                                             # the fast way against the slow one, on one box
    chk = float(abs(along_fast(f, f.share('equal')) - along(Sheets(f, 1), f.share('equal'))).max())
    print('fast against slow', chk)
    plan = {'thrown20': (20, 0, 200, 'equal'), 'thrown40': (40, 0, 200, 'equal'), 'thrown80': (80, 0, 80, 'equal'),
            'thrown40_more': (40, 0, 900, 'equal'), 'evened20': (20, 3, 160, 'equal'), 'evened40': (40, 3, 120, 'equal'), 'share': (40, 0, 12, 'share')}
    for name in sys.argv[1:] or plan:
        N, ev, n, kind = plan[name]
        with Pool(2 if 'more' in name else 4) as p:
            v = p.map(box, [(N, ev, (5000 if 'more' in name else 1000) + s, kind) for s in range(n)], chunksize=2)
        r = summary(np.array([x[1] for x in v]), np.array([x[2] for x in v]), N)
        save('fog_' + name, dict(fast_against_slow=chk, **r))
        print(name, {a: (float(f'{b:.4g}') if isinstance(b, float) else b) for a, b in r.items()}, round(time.time() - t0, 1), 's',
              flush=True)
