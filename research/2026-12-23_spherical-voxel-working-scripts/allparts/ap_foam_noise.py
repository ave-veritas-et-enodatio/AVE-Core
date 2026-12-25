"""After the lines: does light's noise part the electron's two kinds on a foam without order too? Smooth time.

Same sums as ap_film.py, with one table of levels for each wave of light: with no weight on it the hop has
levels in pairs, plus and minus, so the slopes in the frequency and in the weight can be written down.

Usage: ap_foam_noise.py cubic N          to compare with ap_film.py
       ap_foam_noise.py foam seed voxels N
"""
import itertools
import os
import sys
from multiprocessing import Pool

os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import numpy as np
from scipy.spatial import Delaunay

import ap_nets as nets
from ap_noise import E2, Hops, box, hop_of


def foam_net(seed, N):
    """A foam that fills a box and goes on without end, with all its parts from the blocks of four voxels."""
    r = np.random.default_rng(seed)
    L = N ** (1 / 3)
    pts = r.random((N, 3)) * L
    # keep them apart a little, so that a small box closes on itself without a voxel being its own neighbor
    for _ in range(200):
        d = pts[:, None] - pts[None]
        d -= L * np.round(d / L)
        dist = np.linalg.norm(d, axis=-1) + 10 * np.eye(N)
        push = np.where(dist < 0.8, (0.8 - dist) / dist, 0)[..., None] * d
        pts = (pts + 0.3 * push.sum(1)) % L
    P, T, S = [], [], []
    for s in itertools.product((-1, 0, 1), repeat=3):
        P.append(pts + L * np.array(s)), T.append(np.arange(N)), S.append(np.tile(s, (N, 1)))
    P, T, S = np.vstack(P), np.concatenate(T), np.vstack(S)
    tet = Delaunay(P).simplices
    tet = np.take_along_axis(tet, np.argsort(T[tet], 1), 1)
    X = P[tet]
    b = X[:, 1:] - X[:, :1]
    vol = np.linalg.det(b) / 6
    ok = np.abs(vol) > 1e-13
    tet, X, b, vol = tet[ok], X[ok], b[ok], vol[ok]
    cc = X[:, 0] + np.linalg.solve(b, 0.5 * (b * b).sum(-1)[..., None])[..., 0]
    ok = np.all((cc >= 0) & (cc < L), axis=1)
    tet, X, cc, vol = tet[ok], X[ok], cc[ok], vol[ok]
    assert all(len(set(T[t])) == 4 for t in tet), "box too small"
    name = lambda t: tuple((int(T[a]), *(int(x) for x in S[a] - S[t[0]])) for a in t)
    part = [{((a, 0, 0, 0),): a for a in range(N)}, {}, {}, {}]
    store, size = [{} for _ in range(4)], np.zeros(N)
    for t, x, c, v in zip(tet, X, cc, vol):
        store[3][name(t)] = 1 / abs(v)
        for o in range(4):
            f = [i for i in range(4) if i != o]
            A = x[f[0]]
            nn = np.cross(x[f[1]] - A, x[f[2]] - A)
            ar = 0.5 * np.linalg.norm(nn)
            away = nn / (2 * ar) * np.sign((x[o] - A) @ nn)
            h2 = (c - A) @ away
            c3 = c - h2 * away
            key = name(t[f])
            store[2][key] = store[2].get(key, 0) + h2 / ar
            for i, j, k in ((0, 1, 2), (0, 2, 1), (1, 2, 0)):
                p, q, w = x[f[i]], x[f[j]], x[f[k]]
                e = q - p
                g = np.linalg.norm(e)
                e = e / g
                up = (w - p) - ((w - p) @ e) * e
                h1 = (c3 - 0.5 * (p + q)) @ up / np.linalg.norm(up)
                key = name([t[f[i]], t[f[j]]])
                store[1][key] = store[1].get(key, 0) + 0.5 * h1 * h2 / g
                for z in (i, j):
                    size[int(T[t[f[z]]])] += 0.5 * h1 * h2 * g / 6
    for p in (1, 2, 3):
        for s in store[p]:
            part[p][s] = len(part[p])
    net = nets.Net(3, [[(s, None) for s in q] for q in part], L * np.eye(3))
    net.stores = [size] + [np.array([store[p][s] for s in part[p]]) for p in (1, 2, 3)]
    assert all((w > 0).all() for w in net.stores) and abs(size.sum() / L**3 - 1) < 1e-9
    place = lambda a: pts[a[0]] + L * np.array(a[1:])
    fact = (1, 1, 2, 6)
    net.measure = [[{I: v / fact[p] for I, v in nets.minors([place(a) - place(s[0]) for a in s[1:]], 3).items()} for s in part[p]] for p in range(4)]
    net.hops, net.paths = [], []

    def tie(v, w):
        """The contact between two voxels of a part: which one, its home, and which way it runs."""
        if v[0] < w[0]:
            return part[1][((v[0], 0, 0, 0), (w[0], *(b - a for a, b in zip(v[1:], w[1:]))))], v[1:], 1
        return part[1][((w[0], 0, 0, 0), (v[0], *(a - b for a, b in zip(v[1:], w[1:]))))], w[1:], -1

    for p in (1, 2, 3):
        for s, i in part[p].items():
            for j in range(p + 1):
                rest = s[:j] + s[j + 1:]
                off = rest[0][1:]
                f = part[p - 1][tuple((a[0], *(x - y for x, y in zip(a[1:], off))) for a in rest)]
                net.hops.append((net.start[p] + i, net.start[p - 1] + f, off, (-1) ** j * np.sqrt(net.stores[p][i] / net.stores[p - 1][f])))
                path = []
                for w in rest:
                    a, o, way = tie(w, s[j])
                    path.append((a, o, way / (p * (p + 1))))
                net.paths.append(path)
    net.ties = [None] * len(part[1])
    net.corner = [[(a[0], a[1:]) for a in s] for q in part for s in q]
    return net


def cubic_net():
    net = nets.cubic(3)
    net.corner = [[(0, tuple(c)) for c in s] for cells in net.cells for s, _ in cells]
    return net


def share(job):
    """gauge: light's free phase, "all waves alike" or "sideways", as in ap_film.py."""
    kind, args, N, gauge, part, of = job
    net = cubic_net() if kind == "cubic" else foam_net(*args)
    hop = hop_of(net).with_factor(1j)
    st = net.start
    beta = (-1.0) ** net.degree
    P = net.even_waves().astype(complex)
    push = hop.right(np.zeros(3), P)
    w1, w0 = (np.sqrt(np.broadcast_to(np.asarray(net.stores[p], float), net.count[p])) for p in (1, 0))
    S = C = 0
    q = box(N, 3)
    q = q[q[:, 0] < np.pi + 1e-9][part::of]                              # the other half gives the same, turned round
    for x in q:
        twice = 1 if abs(x[0] - np.pi) < 1e-9 else 2
        K = net.bloch(x)
        up, down = K[st[2]:st[3], st[1]:st[2]], K[st[1]:st[2], st[0]:st[1]]
        ct = lambda a: a.conj().T
        v2, e0 = np.linalg.eigh(ct(down) @ down)
        if gauge == "sideways":                                            # only waves that no turn of the voxels makes
            g = down @ (e0 / np.sqrt(v2))
            full = np.linalg.qr(np.hstack([g, np.eye(len(g))]))[0][:, g.shape[1]:len(g)]
            w2, e = np.linalg.eigh(ct(up @ full) @ (up @ full))
            e = full @ e
        else:
            w2, e = np.linalg.eigh(ct(up) @ up + down @ ct(down))
        om = np.sqrt(w2)
        o0 = np.sqrt(v2)
        eps, u = np.linalg.eigh(1j * net.bloch(-x))
        a = np.abs(eps)
        F = push(-x[None])[0]                                             # contact, part, long wave
        F = np.einsum("aj,acx->jcx", e.conj() / w1[:, None], F, optimize=True)
        rho = np.zeros((net.count[0], net.size), complex)
        for c, cs in enumerate(net.corner):
            for vox, o in cs:
                rho[vox, c] += np.exp(-1j * (x @ np.array(o))) / len(cs) / w0[vox]
        f0 = np.einsum("aj,ac,cx->jcx", e0.conj(), rho, P, optimize=True)
        for G, w, sign in ((F, om, 1), (f0, o0, -1)):
            Gn = np.einsum("cn,jcx->jnx", u.conj(), G, optimize=True)
            Bn = np.einsum("cn,c,jcx->jnx", u.conj(), beta, G, optimize=True)
            slow = 1 / (2 * w[:, None]) / (a + w[:, None]) ** 2
            tied = 1 / (2 * w[:, None]) / (a * (a + w[:, None]))
            if gauge == "sideways" and sign < 0:                          # the charge's own field, at once
                slow, tied = 0 * slow, 1 / (2 * w[:, None] ** 2 * a)
            S = S + sign * twice * np.einsum("jny,jn,jnx->yx", Gn.conj(), slow, Gn, optimize=True)
            C = C - sign * twice * np.einsum("jny,jn,jnx->yx", Bn.conj(), tied, Gn, optimize=True)
    return S, C


if __name__ == "__main__":
    kind = sys.argv[1]
    args = () if kind == "cubic" else (int(sys.argv[2]), int(sys.argv[3]))
    with Pool(4) as pool:
        for N, gauge in itertools.product([int(x) for x in (sys.argv[2:] if kind == "cubic" else sys.argv[4:])], (("all waves alike", "sideways") if kind == "cubic" or args[0] <= 2 else ("sideways",))):
            res = pool.map(share, [(kind, args, N, gauge, i, 8) for i in range(8)], chunksize=1)
            cells = N**3
            S, C = (sum(r[k] for r in res) / cells for k in (0, 1))
            deg = np.array([len(I) for p in range(4) for I in itertools.combinations(range(3), p)])
            bet = (-1.0) ** deg
            H = np.diag(bet) @ C - S
            H = 0.5 * (H + H.conj().T)
            by = [np.linalg.eigvalsh(H[np.ix_(deg == p, deg == p)]) * E2 for p in range(4)]
            net = cubic_net() if kind == "cubic" else foam_net(*args)
            kev = lambda x: f"{x * 510998.95:.0f} eV"
            m = [b.mean() for b in by]
            print(f"{kind}{f' {args[0]}, {args[1]} voxels, parts {net.count}' if args else ''}, box of {N}, light {gauge}: "
                  + "; ".join(f"{k} " + ", ".join(f"{x:+.6f}" for x in b) for k, b in zip(("voxels", "contacts", "seams", "corners"), by))
                  + f". Voxels above seams by {kev(m[0] - m[2])}, contacts above corners by {kev(m[1] - m[3])}", flush=True)
