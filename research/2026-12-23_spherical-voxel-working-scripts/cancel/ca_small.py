"""Q1142 and Q1143. Two voxels, two kinds of wave (x: light's kind, y: the charged kind), each with its partner, solved whole at every strength of the push.

The rule by Witten's recipe: from one number W of the steady pattern, H = 1/2 p^2 + 1/2 |slope of W|^2 + (partners hop by the curvature of W) - 1/2 (sum of the curvature).
W = sum over the two voxels of mu/2 (x^2 + y^2) + g/4 x^2 y^2, minus h_x x1 x2, minus h_y y1 y2. Units: voxel's unit of energy 1, hbar 1. mu = 1.5, h_x = 0.5.
In the modes a, b = (x1 +- x2)/sqrt 2 and c, d = (y1 +- y2)/sqrt 2 the hop is a difference of beats, mu -+ h.
Sector 0: no partner present. Sector 1: one partner present, in one of four places. The rule is exact if the least level is nought and every other level of sector 0 is there again in sector 1.
Basis: all oscillator states of the four modes with up to M quanta, cut only after the powers are taken, so that every level errs upward. Flips of two signs together leave W alone; states are sorted by them.
Second way: the closed lowest state times polynomials. Run: ca_small.py [M], one and a half minutes, writes out/small.json"""
import itertools, json, os, sys
os.environ.setdefault("OMP_NUM_THREADS", "1")                                              # four cases at a time, one thread for each
import numpy as np
import scipy.sparse as sp
import scipy.sparse.linalg as sl

HERE = os.path.dirname(os.path.abspath(__file__)); MU, HX = 1.5, .5
# beats of the oscillators used as a basis, for a, b, c, d; picked by the least lowest level at 12 quanta
BEATS = {(0., 1.): (1., 2., 1., 2.), (.5, 1.): (1.35, 2.66, 1.26, 2.85), (1., 1.): (1.48, 2.86, 1.48, 2.86), (2., 1.): (1.8, 3.27, 1.8, 3.31), (4., 1.): (2.52, 4.03, 2.5, 4.06), (6., 1.): (2.91, 4.54, 2.91, 4.56),
         (2., .5): (1.73, 3.2, 2.09, 3.01), (2., 2.): (2.31, 3.77, 1.23, 4.12), (4., .5): (2.42, 3.98, 2.89, 3.69), (4., 2.): (2.92, 4.54, 1.66, 4.82), (6., .5): (2.8, 4.5, 3.3, 4.2), (6., 2.): (3.4, 5.1, 2., 5.4)}
MARK = lambda n: ((n[..., 0] + n[..., 1]) % 2) * 4 + ((n[..., 2] + n[..., 3]) % 2) * 2 + (n[..., 0] + n[..., 2]) % 2      # what the flips do to a state
FLIP = [5, 4, 3, 2]                                                                                                       # a partner in mode a, b, c, d turns this much of the mark


class Net:
    def __init__(self, g, r, M, beats=None):
        self.g, self.M = g, M; hy = r * HX; self.k = np.array([MU - HX, MU + HX, MU - hy, MU + hy]); big = M + 9; self.x, self.p2 = [], []
        for w in beats or BEATS[g, r]:
            n = np.sqrt(np.arange(1, big)); X = (np.diag(n, 1) + np.diag(n, -1)) / np.sqrt(2 * w); P = np.sqrt(w / 2) * (np.diag(n, 1) - np.diag(n, -1)); self.x.append(X); self.p2.append(-(P @ P))
        n = np.stack(np.meshgrid(*[np.arange(M + 1)] * 4, indexing="ij"), -1).reshape(-1, 4); n = n[n.sum(1) <= M]; self.st = {m: n[MARK(n) == m] for m in range(8)}; self.at = {}
        for m, s in self.st.items(): z = np.full((M + 1,) * 4, -1); z[tuple(s.T)] = np.arange(len(s)); self.at[m] = z
        # g/4 (x1^2 y1^2 + x2^2 y2^2) = g/8 [(a^2 + b^2)(c^2 + d^2) + 4 a b c d]; polynomials are dictionaries {powers: number}
        W = {(2, 0, 2, 0): g / 8, (2, 0, 0, 2): g / 8, (0, 2, 2, 0): g / 8, (0, 2, 0, 2): g / 8, (1, 1, 1, 1): g / 2}
        for i in range(4): e = [0] * 4; e[i] = 2; W[tuple(e)] = self.k[i] / 2
        self.W = {k: v for k, v in W.items() if v}; self.grad = [self.d(self.W, i) for i in range(4)]; self.hess = [[self.d(self.grad[i], j) for j in range(4)] for i in range(4)]; self.V, self.L, self.pw = {}, {}, {}
        for q in self.grad:
            for (a, u), (b, v) in itertools.product(q.items(), q.items()): t = tuple(int(z) for z in np.add(a, b)); self.V[t] = self.V.get(t, 0) + u * v / 2
        for i in range(4):
            for a, u in self.hess[i][i].items(): self.L[a] = self.L.get(a, 0) + u / 2

    @staticmethod
    def d(P, i):
        out = {}
        for a, u in P.items():
            if a[i]: b = list(a); b[i] -= 1; out[tuple(b)] = out.get(tuple(b), 0) + u * a[i]
        return out

    def matrix(self, P, rows, cols, kinetic=False):
        """The polynomial P between the states of two marks, as a sparse matrix; the kinetic part on top if asked for."""
        n, at, M = self.st[rows], self.at[cols], self.M; r_, c_, v_ = [], [], []
        def add(ms, steps, u):
            for o in itertools.product(*steps):
                q = n + np.array(o); ok = (q >= 0).all(1) & (q.sum(1) <= M); a, b = n[ok], q[ok]; r_.append(np.nonzero(ok)[0]); c_.append(at[tuple(b.T)]); v_.append(u * np.prod([ms[i][a[:, i], b[:, i]] for i in range(4)], 0))
        for a, u in P.items():
            for i in range(4):
                if (i, a[i]) not in self.pw: self.pw[i, a[i]] = np.linalg.matrix_power(self.x[i], a[i])
            add([self.pw[i, a[i]] for i in range(4)], [range(-a[i], a[i] + 1, 2) for i in range(4)], u)
        if kinetic:
            one = np.eye(M + 10)
            for i in range(4): add([self.p2[i] if j == i else one for j in range(4)], [(-2, 0, 2) if j == i else (0,) for j in range(4)], .5)
        if not r_: return sp.csr_matrix((len(n), len(self.st[cols])))
        r_, c_, v_ = map(np.concatenate, (r_, c_, v_)); assert c_.min() >= 0; return sp.csr_matrix((v_, (r_, c_)), shape=(len(n), len(self.st[cols])))

    def low(self, H, num): return np.sort(sl.eigsh(H.tocsc(), k=num, sigma=-.05, return_eigenvectors=False))

    def sector0(self, partner=True, num=4, marks=(0, 1)):
        return np.sort(np.concatenate([self.low(self.matrix(self.V, m, m, True) - (self.matrix(self.L, m, m) if partner else 0 * sp.eye(len(self.st[m]))), num) for m in marks]))

    def sector1(self, num=4, marks=(0, 1)):
        out = []
        for m in marks:
            ms = [m ^ f for f in FLIP]; rows = [[self.matrix(self.hess[i][j], ms[i], ms[j]) if self.hess[i][j] else None for j in range(4)] for i in range(4)]
            for i in range(4): rows[i][i] = rows[i][i] + self.matrix(self.V, ms[i], ms[i], True) - self.matrix(self.L, ms[i], ms[i])
            out.append(self.low(sp.bmat(rows, format="csc"), num))
        return np.sort(np.concatenate(out))


def strength(g, r, nq=24):
    """The push against the store in the lowest state exp(-W): mean energy of the push's part of V over that of the springs. By quadrature on the oscillators' points."""
    N = Net(g, r, 2); x, w = np.polynomial.hermite.hermgauss(nq); X = np.meshgrid(*[x / np.sqrt(k) for k in N.k], indexing="ij"); a, b, c, d = X
    we = np.einsum("i,j,k,l->ijkl", w, w, w, w) * np.exp(-g / 4 * ((a * a + b * b) * (c * c + d * d) + 4 * a * b * c * d)); f = lambda P: sum(u * a ** p[0] * b ** p[1] * c ** p[2] * d ** p[3] for p, u in P.items())
    store = sum(k * k / 2 * q * q for k, q in zip(N.k, X)); return float((we * (f(N.V) - store)).sum() / (we * store).sum())


def closed(g, r, deg=10, h=.2, num=4):
    """Second way. Every state is written as the closed lowest state exp(-W) times a polynomial f. Then sector 0 costs 1/2 the mean of |slope of f|^2, sector 1 the same for each of its four parts plus the mean of f_i W_ij f_j.
    The means go with exp(-2W): for fixed a, b that is a plain bell in c, d, which is summed exactly; a and b on even steps h."""
    N = Net(g, r, 2, (1., 1., 1., 1.)); t, v = np.polynomial.hermite.hermgauss(deg + 4 + deg % 2); T0, v0 = t[t > 0], v[t > 0]; x1, x2 = (h * (np.arange(int(6.8 / N.k[i] ** .5 / h) + 1) + .5) for i in (0, 1))
    a, b, p, q = (z.ravel() for z in np.meshgrid(x1, x2, T0, t, indexing="ij")); we = np.einsum("i,j,k,l->ijkl", np.exp(-N.k[0] * x1 ** 2), np.exp(-N.k[1] * x2 ** 2), v0, v).ravel()                                  # the flips let an eighth do
    A, B, C = N.k[2] + g / 4 * (a * a + b * b), N.k[3] + g / 4 * (a * a + b * b), g / 2 * a * b; l1 = A ** .5; l2 = C / l1; l3 = (B - l2 ** 2) ** .5; d = q / l3; c = (p - l2 * d) / l1; we = we / (l1 * l3); X = [a, b, c, d]     # bell in c, d: exp(-A c^2 - 2 C c d - B d^2)
    keep = we > 1e-18 * we.max(); X = [z[keep] for z in X]; we = we[keep]; f = lambda Q: sum(u * X[0] ** p[0] * X[1] ** p[1] * X[2] ** p[2] * X[3] ** p[3] for p, u in Q.items())
    stiff = [(we.sum() / (2 * (we * z * z).sum())) ** .5 for z in X]; P, D = [], []
    for z, s in zip(X, stiff):
        h = np.zeros((deg + 1, len(z))); h[0] = 1.; h[1] = 2 ** .5 * s * z
        for m in range(1, deg): h[m + 1] = (2 / (m + 1)) ** .5 * s * z * h[m] - (m / (m + 1)) ** .5 * h[m - 1]
        P.append(h); D.append(np.vstack([np.zeros(len(z))] + [s * (2 * m) ** .5 * h[m - 1] for m in range(1, deg + 1)]))
    n = np.stack(np.meshgrid(*[np.arange(deg + 1)] * 4, indexing="ij"), -1).reshape(-1, 4); n = n[n.sum(1) <= deg]; n = {m: n[MARK(n) == m] for m in range(8)}
    def table(m, der=None):
        T = np.sqrt(we)[None, :]
        for i in range(4): T = T * (D if der == i else P)[i][n[m][:, i]]
        return T
    T = {m: table(m) for m in range(8)}; S = {m: q @ q.T for m, q in T.items()}; K = {m: sum(q @ q.T for q in (table(m, i) for i in range(4))) / 2 for m in range(8)}; H = [[f(N.hess[i][j]) if N.hess[i][j] else None for j in range(4)] for i in range(4)]
    def solve(K, S):
        s, U = np.linalg.eigh(S); ok = s > 1e-13 * s.max(); Q = U[:, ok] / np.sqrt(s[ok]); return np.linalg.eigvalsh(Q.T @ K @ Q)[:num]
    one = []
    for m in (0, 1):
        ms = [m ^ q for q in FLIP]; KK = [[None] * 4 for _ in range(4)]; SS = [[np.zeros((len(n[ms[i]]), len(n[ms[j]]))) for j in range(4)] for i in range(4)]
        for i in range(4):
            SS[i][i] = S[ms[i]]
            for j in range(i, 4): KK[i][j] = (T[ms[i]] * H[i][j]) @ T[ms[j]].T + (K[ms[i]] if i == j else 0) if H[i][j] is not None else SS[i][j]; KK[j][i] = KK[i][j].T
        one.append(solve(np.block(KK), np.block(SS)))
    return np.sort(np.concatenate([solve(K[m], S[m]) for m in (0, 1)])), np.sort(np.concatenate(one))


def case(q):
    g, r, M = q; nets = {m: Net(g, r, m) for m in (M - 8, M - 4, M)}; low = {m: float(N.sector0(num=1, marks=(0,))[0]) for m, N in nets.items()}; N = nets[M - 4]; a, b = N.sector0(), N.sector1(); w = nets[M].sector0(partner=False, num=1, marks=(0,))
    if low[M] > 5e-5: low[M + 4] = float(Net(g, r, M + 4).sector0(num=1, marks=(0,))[0])
    c, d = closed(g, r); miss = lambda a, b: max(float(min(abs(b - e)) / e) for e in a[1:4])
    return {"push": g, "hop of the one kind over that of the other": r, "push over store in the lowest state": strength(g, r) if g else 0., "least level, by the cut of the basis": low, "least level": low[max(low)], "least level without partners": float(w[0]),
            "levels by oscillators, no partner in": a[:6].tolist(), "levels by oscillators, one partner in": b[:6].tolist(), "worst miss of a pair by oscillators, share": miss(a, b),
            "levels by the closed state, no partner in": c[:6].tolist(), "levels by the closed state, one partner in": d[:6].tolist(), "worst miss of a pair, lowest three, share": miss(c, d)}


if __name__ == "__main__":
    from multiprocessing import Pool
    M = int(sys.argv[1]) if len(sys.argv) > 1 else 24
    with Pool(4) as p: res = p.map(case, [(g, r, M) for g, r in sorted(BEATS, key=lambda q: -q[0])], chunksize=1)
    res.sort(key=lambda c: (c["push"], c["hop of the one kind over that of the other"])); json.dump({"quanta": M, "cases": res}, open(os.path.join(HERE, "out", "small.json"), "w"), indent=1)
    for c in res: print(c["push"], c["hop of the one kind over that of the other"], f"{c['push over store in the lowest state']:.2f}", [f"{v:.1e}" for v in c["least level, by the cut of the basis"].values()], round(c["least level without partners"], 4), "| osc", np.round(c["levels by oscillators, no partner in"][1:4], 4),
                        np.round(c["levels by oscillators, one partner in"][:3], 4), f"{c['worst miss of a pair by oscillators, share']:.0e}", "| closed", np.round(c["levels by the closed state, no partner in"][1:4], 4), np.round(c["levels by the closed state, one partner in"][:3], 4), f"{c['worst miss of a pair, lowest three, share']:.0e}")
