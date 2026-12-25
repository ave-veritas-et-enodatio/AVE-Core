"""What ../traffic/tr_loop.py rests on, tried where the answer is exact or in print. Lines Q1344 to Q1346, and checks added after.

usual            Q1344, Q1345: the usual net of four directions with a clock in steps, and nothing on light's line but light electrons (staggered waves, four
                 kinds to a field). What one field adds to the line's stiffness, the square of the angle through a ring at the published least count of 30
                 kinds, and one over light's strength there for waves four and eight steps long.
exact STORE F... Q1346: a closed ring of four voxels whose lanes hold one line, none or one back at no price, with two groups of F kinds of wave, one with
                 the store +STORE, -STORE on neighboring voxels and one the other way round. Solved exactly: a group's states are the ones that all kinds
                 share alike, a representation of U(4) with two rows of F, in Gelfand and Tsetlin's patterns. The mean of the four lanes' product round
                 the ring, against the rule of tr_loop.py: a quarter, less 1/8 of the slow noise through the ring.
blocks N         the edge and the line's softening on 128 voxels in place of 54, and with the eight colors' noises as matrices that do not commute
back BLOCK       the usual net once more: is a line of staggered waves softened by its own noise, as the main case is?
print BLOCK DRAWS  quarks on the usual net (Wilson's waves) in the noise of a plain line: how far the balance is off, against the critical hop in print, with
                 the noise as large as the mean of a ring in print asks for; for one light and for three real colors.
Writes out/loop_check_<...>.json."""
import itertools, json, math, os, sys, time
from multiprocessing import Pool

os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np                                           # noqa: E402
import scipy.sparse as sp                                    # noqa: E402
from scipy.sparse.linalg import eigsh                        # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [HERE]


# ---------------------------------------------------------------- the usual net

def field(q, L):
    """What one staggered field adds to the line's stiffness at the wave number q, with its own wave numbers half a step off nought on L^4 places."""
    g = 2 * math.pi * (np.arange(L) + .5) / L
    along = lambda x, m: x.reshape([-1 if i == m else 1 for i in range(4)])
    s, s2, c = ([along(f(m), m) for m in range(4)] for f in (lambda m: np.sin(g), lambda m: np.sin(g + q[m]), lambda m: np.cos(g + q[m] / 2)))
    a, b = sum(x * x for x in s), sum(x * x for x in s2)
    dot, K = sum(x * y for x, y in zip(s, s2)), np.zeros((4, 4))
    for m in range(4):
        for n in range(4):
            K[m, n] = 4 * np.mean(c[m] * c[n] * (s[m] * s2[n] + s[n] * s2[m] - (dot if m == n else 0)) / (a * b))
    return (K + np.diag([4 * np.mean(s[m] ** 2 / a) for m in range(4)])) / 4


def usual(M=12, L=24):
    tot = worst = plain = 0.
    for c in itertools.combinations_with_replacement(range(M // 2 + 1), 4):
        if any(c):
            q = [2 * math.pi * x / M for x in c]
            many = len(set(itertools.permutations(c))) * np.prod([1 if x in (0, M // 2) else 2 for x in c])
            h, K, W = 2 * np.sin(np.array(q) / 2), field(q, L), []
            for m, n in itertools.combinations(range(4), 2):
                W.append(np.zeros(4))
                W[-1][n], W[-1][m] = h[m], -h[n]
            W, worst = np.array(W), max(worst, np.max(abs(K @ h)))
            tot += many * np.trace(W @ np.linalg.pinv(K, rcond=1e-6) @ W.T) / 6
            plain += many * np.trace(W @ np.linalg.pinv(h @ h * np.eye(4) - np.outer(h, h), rcond=1e-9) @ W.T) / 6
    eight, four = field([math.pi / 4, 0, 0, 0], 64)[1, 1] / (2 * math.sin(math.pi / 8)) ** 2, field([math.pi / 2, 0, 0, 0], 64)[1, 1] / 2
    n = 30 / 4
    return {"grids": [M, L], "square through a ring, one field": tot / M ** 4, "the same for a plain line of strength one, exact 1/2": plain / M ** 4, "answer to an angle that is no field": worst,
            "at 30 kinds": {"square through a ring": tot / M ** 4 / n, "over the edge of a plain line, 0.4945": tot / M ** 4 / n / .4945, "one over light's strength, wave of eight steps": 4 * math.pi * n * eight, "of four": 4 * math.pi * n * four}}


# ---------------------------------------------------------------- the ring of four, exactly

def shared(f):
    """The states of f kinds of wave on four voxels that all kinds share alike, half filled: the occupations, and the hops from voxel l + 1 to l."""
    P = [[(f, f, 0, 0)]]
    for l in (3, 2, 1):
        P = [p + [r] for p in P for r in itertools.product(*[range(p[-1][i + 1], p[-1][i] + 1) for i in range(l)])]
    at, up = {tuple(p): i for i, p in enumerate(P)}, []
    for l in (1, 2, 3):
        r, c, v = [], [], []
        for i, p in enumerate(P):
            mine, over, under = p[4 - l], p[3 - l], p[5 - l] if l > 1 else ()
            X, Y, Z = ([x[a] - a for a in range(len(x))] for x in (mine, over, under))
            for j in range(l):
                num = math.prod(a - X[j] for a in Y) * math.prod(a - X[j] - 1 for a in Z)
                to = at.get(tuple(p[:4 - l] + [mine[:j] + (mine[j] + 1,) + mine[j + 1:]] + p[5 - l:]))
                if num and to is not None:
                    r.append(to), c.append(i), v.append(math.sqrt(abs(num / math.prod((X[a] - X[j]) * (X[a] - X[j] - 1) for a in range(l) if a != j))))
        up.append(sp.csr_matrix((v, (r, c)), shape=(len(P),) * 2))
    return np.array([[sum(p[4 - l]) - (sum(p[5 - l]) if l > 1 else 0) for l in (1, 2, 3, 4)] for p in P]), up


def exact(store, f):
    w, (e12, e23, e34) = shared(f)
    d = len(w)
    e13 = e12 @ e23 - e23 @ e12
    e14 = e13 @ e34 - e34 @ e13
    e14.data[abs(e14.data) < 1e-11] = 0
    e14.eliminate_zeros()
    up, keys = [e12.tocsc(), e23.tocsc(), e34.tocsc(), e14.T.tocsc()], []
    for a in range(d):                                       # pairs of group states that lanes with at most one line allow
        n = np.cumsum(w[a] + w - f, 1)[:, :3]
        for x in (-1, 0, 1):
            b = np.nonzero((abs(n + x) <= 1).all(1))[0]
            keys.append((a * d + b.astype(np.int64)) * 3 + x + 1)
    key = np.sort(np.concatenate(keys))
    x, b, a = key % 3 - 1, key // 3 % d, key // 3 // d
    rows, cols, vals, m = [], [], [], len(key)
    for l, h in enumerate(up):
        for first in (True, False):
            i = a if first else b
            count, start = np.diff(h.indptr)[i], h.indptr[i]
            src = np.repeat(np.arange(m), count)
            j = np.repeat(start, count) + np.arange(count.sum()) - np.repeat(np.cumsum(count) - count, count)
            y, r = x[src] + (l == 3), h.indices[j].astype(np.int64)
            k = ((r * d + b[src]) if first else (a[src] * d + r)) * 3 + y + 1
            at = np.searchsorted(key, k)
            at[at >= m] = 0
            ok = (abs(y) <= 1) & (key[at] == k)
            rows.append(at[ok]), cols.append(src[ok]), vals.append((-1. if l < 3 else 1.) * h.data[j][ok])
    T = sp.csr_matrix((np.concatenate(vals), (np.concatenate(rows), np.concatenate(cols))), shape=(m, m))
    sign = np.array([1, -1, 1, -1])
    e, V = eigsh((T + T.T + sp.diags(store * ((w[a] @ sign) - (w[b] @ sign)).astype(float))).tocsr(), k=1, which="SA", tol=1e-9, v0=np.ones(m))
    v = V[:, 0]
    lines = np.stack([x + n for n in (0, *np.cumsum(w[a] + w[b] - f, 1)[:, :3].T)], 1)
    ok = (lines < 1).all(1)                                  # one line more round the ring
    return {"kinds": 2 * f, "states": m, "mean of the ring": float(v[np.searchsorted(key, key[ok] + 1)] @ v[ok]), "energy for each kind": float(e[0] / 2 / f)}


def rule(store, hop=2 ** -.5):
    """For many kinds F the ring's mean is 1/4 - (1/8) of the slow noise through the ring, which is this number over F. The mean hop is 1/2^(1/2)."""
    levels, C = [], np.zeros(4)
    for way in (1, -1):
        H, Ts = np.diag([way * store * x for x in (1, -1, 1, -1)]).astype(complex), []
        for l in range(4):
            T = np.zeros((4, 4), complex)
            T[l, (l + 1) % 4] = -hop if l < 3 else hop
            Ts.append(T)
            H += T + T.conj().T
        e, V = np.linalg.eigh(H)
        F, E = V[:, :2], V[:, 2:]
        C += np.array([-np.trace(F.conj().T @ (T + T.conj().T) @ F).real for T in Ts]) / 2
        levels.append((np.array([(E.conj().T @ (1j * T - 1j * T.conj().T) @ F).ravel() for T in Ts]), (e[2:][:, None] - e[:2][None, :]).ravel()))
    x, g = np.polynomial.legendre.leggauss(200)
    tot, u = 0., np.ones(4)
    for w, s in zip(4 * np.tan(math.pi * (x + 1) / 4), g * math.pi / np.cos(math.pi * (x + 1) / 4) ** 2):
        K = np.diag(C) - sum((m.conj() * (d / (d * d + w * w))) @ m.T for m, d in levels).real
        tot += s / math.pi * (u @ np.linalg.inv(K) @ u - np.sum(1 / C))
    return tot


# ---------------------------------------------------------------- larger blocks and real colors

def colors():
    l = np.zeros((8, 3, 3), complex)
    for k, (i, j) in ((0, (0, 1)), (3, (0, 2)), (5, (1, 2))):
        l[k, i, j] = l[k, j, i] = 1
        l[k + 1, i, j], l[k + 1, j, i] = -1j, 1j
    l[2], l[7] = np.diag([1, -1, 0]), np.diag([1, 1, -2]) / 3 ** .5
    return l / 2


def turned(A):
    """exp(i A) for a stack of matrices."""
    w, U = np.linalg.eigh(A)
    return (U * np.exp(1j * w)[..., None, :]) @ U.conj().swapaxes(-1, -2)


def _links(block, R, seed, size, color):
    if not color:
        return np.exp(1j * block.draw(R, seed) * size)[:, :, None, None]
    return turned(np.einsum("acm,aij->cmij", np.array([block.draw(R, 1000 * seed + a) for a in range(8)]), colors()) * size / (4 / 3) ** .5)


def _edge(j):
    return j[0].balance(j[1], _links(j[0], *j[2:]))[0]


def _soft(j):
    K, C, _ = j[0].answer(j[1], _links(j[0], *j[2:6]), *j[6:])
    return K, C


def blocks(N):
    import tr_loop as T
    kw, out = T.row("ports", 1., N), {}
    with Pool(4) as p:
        for name, L, color, many, few in (("54 voxels", 3, False, 24, 24), ("54 voxels, three real colors", 3, True, 12, 6), ("128 voxels", 4, False, 12, 6)):
            b = T.Block(L)
            S, r0, port = b.slow(*b.still(kw))
            R, xs = b.roots(S), (2., 2.25, 2.5, 2.75)
            m = [float(np.mean(p.map(_edge, [(b, kw, R, s, (X / r0) ** .5, color) for s in range(1, many + 1)], chunksize=1))) for X in xs]
            r = p.map(_soft, [(b, kw, R, s, (1.5 / r0) ** .5, color, t, (s * 3 + j) % 8) for s in range(1, few + 1) for j, t in enumerate(T.ANGLES)], chunksize=1)
            back = b.slow(sum(x[0] for x in r) / len(r), np.mean([x[1] for x in r]))[1]
            out[name] = {"ring for one wave": r0, "port for one wave": port, "a light half bears": float(np.interp(0, m, xs)), "balance at " + str(xs): m, "ring out over ring at rest, at 1.5": back / r0}
            print(name, out[name], flush=True)
    return out


# ---------------------------------------------------------------- against print

SIGMA = [np.array(s, complex) for s in ([[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]])]
O, I2 = np.zeros((2, 2)), np.eye(2)
GAMMA = [np.block([[O, -1j * s], [1j * s, O]]) for s in SIGMA] + [np.block([[I2, O], [O, -I2]]) + 0j]
# The mean of a ring (arXiv:hep-lat/9602007, table 4) and how far the balance is off, without quarks in the noise: 1.04(2) and 0.80(2) in table 2 of
# arXiv:hep-lat/9209022, and at 6.2 from the critical hop 0.15328 in equation 29 of arXiv:hep-lat/9307009.
PRINT = {"5.7": (.549214, 1.04), "6.0": (.593678, .80), "6.2": (.613647, 4 - 1 / (2 * .15328))}


class Usual:
    def __init__(self, L):
        self.L, self.at, self.V = L, np.array(list(np.ndindex((L,) * 4))), L ** 4
        self.next = np.array([np.ravel_multi_index(tuple((self.at + np.eye(4, dtype=int)[m]).T % L), (L,) * 4) for m in range(4)]).T

    def draw(self, seed):
        """Angles of a plain line, one square radian through a ring on the mean."""
        d = np.exp(2j * math.pi * self.at / self.L) - 1
        x = np.fft.fftn(np.random.default_rng([1344, seed]).normal(size=(self.L,) * 4 + (4,)), axes=(0, 1, 2, 3)).reshape(self.V, 4)
        g = d[1:] / np.linalg.norm(d[1:], axis=1)[:, None]
        x[1:], x[0] = (x[1:] - g * np.sum(g.conj() * x[1:], 1)[:, None]) / np.linalg.norm(d[1:], axis=1)[:, None], 0
        return np.fft.ifftn(x.reshape((self.L,) * 4 + (4,)), axes=(0, 1, 2, 3)).real.reshape(self.V, 4) / (.5 * (1 - 1 / self.V)) ** .5

    def links(self, seed, X, color):
        if not color:
            return np.exp(1j * self.draw(seed) * X ** .5)[:, :, None, None]
        return turned(np.einsum("axm,aij->xmij", np.array([self.draw(100 * seed + a) for a in range(8)]), colors()) * (X / (4 / 3)) ** .5)

    def mean(self, U):
        s, n, out = lambda A: A.conj().swapaxes(-1, -2), self.next, []
        for m in range(4):
            for l in range(m):
                out.append(np.einsum("xii->", U[:, m] @ U[n[:, m], l] @ s(U[n[:, l], m]) @ s(U[:, l])).real / U.shape[-1] / self.V)
        return float(np.mean(out))

    def left(self, U, stores):
        """Store less crossing for a wave at rest, for several stores in place of the 4 of a quiet net."""
        c, r = U.shape[-1], np.arange(self.V)
        H = np.zeros((self.V, 4 * c, self.V, 4 * c), complex)
        for m in range(4):
            H[r, :, self.next[:, m], :] -= np.einsum("xij,ab->xaibj", U[:, m], (np.eye(4) - GAMMA[m]) / 2).reshape(self.V, 4 * c, 4 * c)
            H[self.next[:, m], :, r, :] -= np.einsum("xji,ab->xaibj", U[:, m].conj(), (np.eye(4) + GAMMA[m]) / 2).reshape(self.V, 4 * c, 4 * c)
        n = self.V * 4 * c
        P = np.tile(np.eye(4 * c), (self.V, 1)) / self.V ** .5
        return [float(np.trace(np.linalg.inv(P.T @ np.linalg.solve(H.reshape(n, n) + s * np.eye(n), P))).real / 4 / c) for s in stores]


def _mean(j):
    return j[0].mean(j[0].links(*j[1:]))


def _left(j):
    return j[0].left(j[0].links(*j[1:4]), j[4])


def in_print(L, draws=8):
    u, out = Usual(L), {}
    with Pool(4) as p:
        for beta, (mean, want) in PRINT.items():
            row = {}
            for name, color in (("one light", False), ("three real colors", True)):
                lo, hi = .5, 3.
                for _ in range(12):
                    X = (lo + hi) / 2
                    lo, hi = (X, hi) if np.mean(p.map(_mean, [(u, s, X, color) for s in range(1, 9)])) > mean else (lo, X)
                stores = (4 - want, 4 - want / 2)
                a, b = np.mean(p.map(_left, [(u, s, X, color, stores) for s in range(1, draws + 1)], chunksize=1), 0)
                row[name] = {"square through a ring": X, "off by": 4 - (stores[0] - a * (stores[1] - stores[0]) / (b - a))}
            out[beta] = {"mean of a ring": mean, "off by, in print": want, "in print over drawn": {k: want / x["off by"] for k, x in row.items()}} | row
            print(beta, out[beta], flush=True)
    return out


# ---------------------------------------------------------------- the way back on the usual net

class Staggered(Usual):
    """One field of staggered waves (four light kinds) on L^4 places, a chance twist at the edges, and what its hops answer to an angle."""
    def answer(self, A, twist):
        sign = np.array([(-1.) ** self.at[:, :m].sum(1) for m in range(4)]).T
        u, r, D = np.exp(1j * (A + twist / self.L)) * sign / 2, np.arange(self.V), np.zeros((self.V,) * 2, complex)
        for m in range(4):
            D[r, self.next[:, m]] += u[:, m]
            D[self.next[:, m], r] -= u[:, m].conj()
        G, a, b, u = np.linalg.inv(D), np.repeat(r, 4), self.next.ravel(), u.ravel()
        aa, ab, ba, bb = G[np.ix_(a, a)], G[np.ix_(a, b)], G[np.ix_(b, a)], G[np.ix_(b, b)]
        K = -((u[:, None] * u) * ba * ba.T + (u[:, None] * u.conj()) * bb * aa.T + (u.conj()[:, None] * u) * aa * bb.T + (u.conj()[:, None] * u.conj()) * ab * ab.T)
        K[np.arange(4 * self.V), np.arange(4 * self.V)] += u * np.diagonal(ba) - u.conj() * np.diagonal(ab)
        f = np.fft.ifftn(np.fft.fftn(K.real.reshape(((self.L,) * 4 + (4,)) * 2), axes=(0, 1, 2, 3)), axes=(5, 6, 7, 8)).reshape(self.V, 4, self.V, 4)
        return np.einsum("qmqn->qmn", f)                     # by wave number, the mean over places

    def noise(self, K):
        """The noise 1/K across each wave number: its root, and its square through a ring."""
        R, ring = np.zeros_like(K), 0.
        for q in range(1, self.V):
            d = np.exp(2j * math.pi * self.at[q] / self.L) - 1
            P = np.linalg.eigh(np.eye(4) - np.outer(d, d.conj()) / np.vdot(d, d))[1][:, 1:]
            e, W = np.linalg.eigh(P.conj().T @ (K[q] + K[q].conj().T) @ P / 2)
            P, e = P @ W, np.maximum(e, 1e-9)
            R[q] = (P / np.sqrt(e)) @ P.conj().T
            for m, l in itertools.combinations(range(4), 2):
                c = np.zeros(4, complex)
                c[m], c[l] = -d[l], d[m]
                ring += np.sum(abs(c @ P) ** 2 / e) / 6 / self.V
        return R, float(ring)


def _staggered(j):
    u, R, seed = j
    rng = np.random.default_rng([1345, seed])
    twist, A = rng.uniform(-math.pi, math.pi, 4), 0.
    if R is not None:
        x = np.fft.fftn(rng.normal(size=(u.L,) * 4 + (4,)), axes=(0, 1, 2, 3)).reshape(u.V, 4)
        A = np.fft.ifftn(np.einsum("qij,qj->qi", R, x).reshape((u.L,) * 4 + (4,)), axes=(0, 1, 2, 3)).real.reshape(u.V, 4)
    return u.answer(A, twist)


def way_back(L, draws=32, xs=(.5, 1., 2., 3., 4.)):
    u, out = Staggered(L), {}
    with Pool(4) as p:
        mean = lambda R: sum(p.map(_staggered, [(u, R, s) for s in range(1, draws + 1)], chunksize=2)) / draws
        K = mean(None)
        out["answer to an angle that is no field"] = float(max(np.max(abs(K[q] @ (np.exp(2j * math.pi * u.at[q] / L) - 1))) for q in range(1, u.V)))
        R, r0 = u.noise(K)
        out |= {"square through a ring, one field": r0, "X": list(xs), "ring out over ring at rest": [u.noise(mean(R * (X / r0) ** .5))[1] / r0 for X in xs]}
    return out


if __name__ == "__main__":
    task, a, start = sys.argv[1], sys.argv[2:], time.time()
    if task == "usual":
        out = usual()
    elif task == "exact":
        out = {"rule, over the number of kinds": rule(float(a[0])) / 8, "solved": [exact(float(a[0]), int(f)) for f in a[1:]]}
        a = a[:1]
    elif task == "blocks":
        out = blocks(float(a[0]))
    elif task == "print":
        out, a = in_print(*map(int, a)), a[:1]
    elif task == "back":
        out = way_back(int(a[0]))
    out["seconds"] = round(time.time() - start, 1)
    print("_".join(sys.argv[1:]), json.dumps(out)[:900])
    json.dump(out, open(os.path.join(HERE, "out", "loop_check_" + "_".join([task] + a) + ".json"), "w"), indent=1)
