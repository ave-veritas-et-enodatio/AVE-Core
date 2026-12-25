"""Q2045, Q2048, Q2049. How many electrons live on all parts of a net, which labels are kept by every hop,
and what can lift the second one. Two nets in good order and three foams without order.

Usage: ap_count.py            (some 40 s)
"""
import itertools

import numpy as np
from scipy.sparse import coo_matrix, diags
from scipy.sparse.csgraph import connected_components
from scipy.sparse.linalg import eigsh
from scipy.spatial import Delaunay

import ap_nets as nets

rng = np.random.default_rng(2045)


def grid(n, d):
    x = 2 * np.pi * np.arange(n) / n
    return np.stack(np.meshgrid(*[x] * d, indexing="ij"), -1).reshape(-1, d)[1:]


def labels(size, pairs):
    """How many numbers, one for each part, are the same at both ends of every hop: in a film one set, in the
    sum one for what is taken out and one for what is put in."""
    a, b = np.array(pairs).T
    one = np.ones(len(a))
    film = connected_components(coo_matrix((one, (a, b)), (size, size)), directed=False)[0]
    both = coo_matrix((np.r_[one, one], (np.r_[a, b], np.r_[b, a] + size)), (2 * size, 2 * size))
    return film, connected_components(both, directed=False)[0]


def hands(G, odd=None):
    """Hand of the even waves: the product of the slopes along each direction."""
    n = len(G)
    err = max(np.abs(G[i] @ G[j] + G[j] @ G[i] - 2 * (i == j) * np.eye(len(G[0]))).max() for i in range(n) for j in range(n))
    H = np.linalg.multi_dot(G) if n > 2 else G[0] @ G[1]
    H = H * (1j if n == 3 else 1)
    h = np.linalg.eigvalsh(H)
    out = f"slopes square to one within {err:.0e}; {np.sum(h > 0.5)} right and {np.sum(h < -0.5)} left"
    if odd is not None:
        for name, s in (("even", ~odd), ("odd", odd)):
            h = np.linalg.eigvalsh(H[np.ix_(s, s)])
            out += f"; on {name} parts {np.sum(h > 0.5)} right and {np.sum(h < -0.5)} left"
    return out


def ordered(net, name):
    d, B = net.n, net.basis
    P = net.even_waves()
    zero = np.sort(np.abs(np.linalg.eigvalsh(1j * net.bloch(np.zeros(d)))))
    n0 = np.sum(zero < 1e-9)
    worst = 0
    for _ in range(20):
        u = rng.normal(size=d)
        u *= 0.05 / np.linalg.norm(u) / (np.sqrt(2) if name.startswith("24") else 1)      # 0.05 for one spacing of tied voxels
        lev = np.sort(np.abs(np.linalg.eigvalsh(1j * net.bloch(B @ u))))[:n0]
        worst = max(worst, np.abs(lev / np.linalg.norm(u) - 1).max())
    k = grid(24 if d == 3 else 8, d)
    # the true length of each wave: the least over all names of the same wave
    rec = 2 * np.pi * np.linalg.inv(B).T
    K = k / (2 * np.pi) @ rec
    shifts = np.array(list(itertools.product((-1, 0, 1, 2), repeat=d))) @ rec
    size = np.array([np.linalg.norm(x - shifts, axis=1).min() for x in K])
    low = np.concatenate([np.abs(np.linalg.eigvalsh(1j * net.bloch(c))).min(-1) for c in np.array_split(k, 32)])
    print(f"{name}: {n0} numbers at nought for the wave without end, the next at {zero[n0] if n0 < len(zero) else float('nan'):.2f}; pace of all {n0} at 0.05: one within {worst:.1e};"
          f" lowest level at any of {len(k)} other waves {low.min():.2f}, at least {(low / size).min():.2f} of the wave number")
    pairs = [(c, f) for c, f, *_ in net.hops]
    film, both = labels(net.size, pairs)
    e = 1e-5
    G = [P.T @ (1j * (net.bloch(e * B @ np.eye(d)[i]) - net.bloch(-e * B @ np.eye(d)[i])) / (2 * e)) @ P for i in range(d)]
    odd = np.concatenate([[p % 2 == 1] * m for p, m in enumerate([1, 3, 3, 1] if d == 3 else [1, 4, 6, 4, 1])])
    print(f"   labels kept by every hop: {film} in a film, {both} in the sum; {hands(G, odd if d == 4 else None)}")


def foam(seed, N=100):
    r = np.random.default_rng(seed)
    L = N ** (1 / 3)
    pts = r.random((N, 3)) * L
    P, T, S = [], [], []
    for s in itertools.product((-1, 0, 1), repeat=3):
        p = pts + L * np.array(s)
        ok = np.all((p > -2.6) & (p < L + 2.6), axis=1)
        P.append(p[ok]), T.append(np.nonzero(ok)[0]), S.append(np.tile(s, (ok.sum(), 1)))
    P, T, S = np.vstack(P), np.concatenate(T), np.vstack(S)
    tet = Delaunay(P).simplices
    tet = np.take_along_axis(tet, np.argsort(T[tet], 1), 1)             # one order for all: by the voxel's number
    X = P[tet]
    b = X[:, 1:] - X[:, :1]
    vol = np.linalg.det(b) / 6
    ok = np.abs(vol) > 1e-13
    tet, X, b, vol = tet[ok], X[ok], b[ok], vol[ok]
    cc = X[:, 0] + np.linalg.solve(b, 0.5 * (b * b).sum(-1)[..., None])[..., 0]
    ok = np.all((cc >= 0) & (cc < L), axis=1)
    tet, X, cc, vol = tet[ok], X[ok], cc[ok], vol[ok]
    name = lambda t: tuple((int(T[a]), *(int(x) for x in S[a] - S[t[0]])) for a in t)
    parts = [{} for _ in range(4)]
    store = [{} for _ in range(4)]
    size = {}
    for a in range(N):
        parts[0][((a, 0, 0, 0),)] = a
    hops, blocks = [], []
    for t, x, c, v in zip(tet, X, cc, vol):
        top = name(t)
        store[3][top] = 1 / abs(v)
        for o in range(4):
            f = [i for i in range(4) if i != o]
            A = x[f[0]]
            nn = np.cross(x[f[1]] - A, x[f[2]] - A)
            ar = 0.5 * np.linalg.norm(nn)
            away = nn / (2 * ar) * np.sign((x[o] - A) @ nn)
            h2 = (c - A) @ away
            c3 = c - h2 * away                                          # middle of the three voxels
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
                    a = int(T[t[f[z]]])
                    size[a] = size.get(a, 0) + 0.5 * h1 * h2 * g / 6
    for p in (1, 2, 3):
        for s in store[p]:
            parts[p][s] = len(parts[p])
    count = [len(q) for q in parts]
    start = np.concatenate([[0], np.cumsum(count)])
    w = [np.array([size[a] for a in range(N)])] + [np.array([store[p][s] for s in parts[p]]) for p in (1, 2, 3)]
    place = {a: pts[a] for a in range(N)}
    for p in (1, 2, 3):
        for s, i in parts[p].items():
            for j in range(p + 1):
                rest = s[:j] + s[j + 1:]
                off = rest[0][1:]
                key = tuple((a[0], a[1] - off[0], a[2] - off[1], a[3] - off[2]) for a in rest)
                f = parts[p - 1][key]
                hops.append((start[p] + i, start[p - 1] + f, *off, (-1) ** j * np.sqrt(w[p][i] / w[p - 1][f])))
    hops = np.array(hops)
    row, col, off, val = hops[:, 0].astype(int), hops[:, 1].astype(int), hops[:, 2:5], hops[:, 5]
    M = start[-1]

    def H(k):
        z = 1j * val * np.exp(1j * L * (off @ k))
        A = coo_matrix((z, (row, col)), (M, M)).tocsc()
        return A + A.conj().T

    def low(k, m, sigma=1e-3):
        return np.sort(np.abs(eigsh(H(k), m, sigma=sigma, return_eigenvectors=False)))

    z = low(np.zeros(3), 12)
    n0 = np.sum(z < 1e-7)
    u = rng.normal(size=3)
    u *= 0.05 / np.linalg.norm(u)
    lev = low(u, 8)
    ks = [np.array(n) * 2 * np.pi / L / 3 for n in itertools.product((-1, 0, 1), repeat=3) if n > (0, 0, 0)]
    others = [(low(k, 1, 1e-6)[0], np.linalg.norm(k)) for k in ks]
    print(f"foam {seed}: {N} voxels, {count} parts, stores all above nought: {all(q.min() > 0 for q in w)}, sizes add up to {w[0].sum() / L**3:.9f} of the box;"
          f" {n0} numbers at nought for the wave without end, the next at {z[n0]:.2f}; pace of all 8 at 0.05: one within {np.abs(lev / 0.05 - 1).max():.1e};"
          f" at {len(ks)} other waves the lowest level is at least {min(a / b for a, b in others):.2f} of the wave number")
    # the even waves of a foam, from the forms themselves
    cols = []
    for p in range(4):
        for I in itertools.combinations(range(3), p):
            c = np.zeros(M)
            for s, i in parts[p].items():
                q = [place[a[0]] + L * np.array(a[1:]) for a in s]
                m = np.array([y - q[0] for y in q[1:]])
                c[start[p] + i] = np.sqrt(w[p][i] / L**3) * ((np.linalg.det(m[:, I]) / (1, 1, 2, 6)[p]) if p else 1)
            cols.append(c)
    E = np.array(cols).T
    # slopes with the voxels' true places in the phases: a hop then turns the phase by the step between two places
    mid = np.zeros((M, 3))
    for p in range(4):
        for s, i in parts[p].items():
            mid[start[p] + i] = place[s[0][0]]                          # the part's home voxel
    G = []
    for a in range(3):
        step = mid[col, a] + L * off[:, a] - mid[row, a]
        A = coo_matrix((-val * step, (row, col)), (M, M)).tocsc()       # derivative of i v exp(i k step)
        D = (A + A.conj().T) @ E
        G.append(E.T @ D)
    film, both = labels(M, np.column_stack([row, col]))
    print(f"   even waves complete to {np.abs(E.T @ E - np.eye(8)).max():.0e}; labels kept by every hop: {film} in a film, {both} in the sum; {hands(G)}")


def half_steps():
    """The cubic net in a film: half steps, and a tie that lifts one of the two electrons."""
    net = nets.cubic(3)
    subs = [I for p in range(4) for I in itertools.combinations(range(3), p)]
    where = {I: i for i, I in enumerate(subs)}

    def S(i, k):
        A = np.zeros((8, 8), complex)
        for I in subs:
            s = (-1) ** sum(j > i for j in I)
            J = tuple(sorted(set(I) ^ {i}))
            A[where[I], where[J]] = s * (np.exp(1j * k[i]) if i in I else 1)
        return A

    k = rng.uniform(-np.pi, np.pi, 3)
    H = 1j * net.bloch(k)
    s = [S(i, k) for i in range(3)]
    com = lambda a, b: np.abs(a @ b - b @ a).max()
    print(f"half steps on the cubic net: they leave the hop alone within {max(com(x, H) for x in s):.0e}, any two in turned order differ by a minus within "
          f"{max(np.abs(s[i] @ s[j] + s[j] @ s[i]).max() for i, j in ((0, 1), (0, 2), (1, 2))):.0e}")
    e = 1e-5
    P = net.even_waves()
    G = [P.T @ (1j * (net.bloch(e * np.eye(3)[i]) - net.bloch(-e * np.eye(3)[i])) / (2 * e)) @ P for i in range(3)]
    hand = 1j * G[0] @ G[1] @ G[2]
    s0 = [S(i, np.zeros(3)) for i in range(3)]
    three = 1j * s0[0] @ s0[1] @ s0[2]
    print(f"   three half steps against the hand: {np.abs(three - hand).max():.0e} or, turned round, {np.abs(three + hand).max():.0e}")
    w, v = np.linalg.eigh(hand)
    for name, q in (("left", v[:, w < 0]), ("right", v[:, w > 0])):
        t = [q.conj().T @ x @ q for x in s0]
        z = np.trace(t[0] @ t[1] @ t[2]) / 4
        print(f"   {name} halves: half steps along x, y and z one after the other give {z:.0f}")
    beta = np.diag([(-1) ** len(I) for I in subs]).astype(complex)

    def tie(k):
        a, b = S(0, k), S(1, k)
        t = 0.5j * (a @ b - (a @ b).conj().T) * 0.5
        c, d = S(0, k).conj().T, S(1, k)
        t = t + 0.5j * (c @ d - (c @ d).conj().T) * 0.5                  # both ways round, so that the tie has no side
        return t

    M = 0.3
    lift = lambda k: 1j * net.bloch(k) + M * beta @ (np.eye(8) - tie(k)) / 2
    print(f"   a tie of two half steps at strength {M}: levels at rest {np.round(np.linalg.eigvalsh(lift(np.zeros(3))), 6)}")
    for x in (0.05, 0.4):
        u = x * np.array([1, 2, 2]) / 3
        print(f"   at a wave number of {x}: {np.round(np.linalg.eigvalsh(lift(u)) / x, 5)} times that; light's own rate {2 * np.sqrt((np.sin(u / 2) ** 2).sum()) / x:.5f}")


if __name__ == "__main__":
    ordered(nets.cubic(3), "cubic, a film")
    ordered(nets.layer_of_twentyfour(), "24 grips, the room of one beat, a film")
    ordered(nets.cubic(4), "cubic, the sum")
    ordered(nets.twentyfour(), "24 grips, the sum")
    half_steps()
    for seed in (1, 2, 3):
        foam(seed)
