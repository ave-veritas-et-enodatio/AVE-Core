"""Closing the loop: the charged waves hold light's line up, and the line's noise decides whether they stay light. What is the least count of waves on each
side of a port at which that holds itself up? Lines Q1347 to Q1351.

The waves are those of ../barrier/ and ../openlanes/: a row of N of them behind each side of a port, `inside` of ../barrier/br_loads.py. A step along the
row is 0.9 S hop for the favored hand and 0.9 S / R for the other, with R = exp(12.739 / N), so that the row gives the electron's weight at every N.
MORE is `ports` (both steps of one sign, the larger part of them through the ports), `plain` (one sign, inside the voxel) or `trial` (opposite signs).
Nothing else is on the lines, and no measured strength goes in.

  the line      K(q, iw) is what one wave of charge one answers to an angle on a contact, from all levels of the endless row. A line of loads has the slow
                noise 1/(N K) less its own value at very fast beats, which is the lane's own trembling and is in the hop already.
  the loads     24 kinds. FEEL and LINES hold what each of the five sorts of half feels of each line, and which halves hold that line, from the known charges
                alone. Q, L are the left quark and lepton on the voxels' net; u, d, e the right ones on the net of the gaps.
  the way back  K is worked again on a block of 54 voxels in a noise that stands still, drawn by chance, X square radians through a ring of six.
  the edge      the X at which the balance of a wave at rest, store less crossing, passes nought at one end of the row's band. Past it the row has no light half.
  motion        first order in the noise with every beat moving and with the push between charges, over the same with a noise that stands still: for the
                balance, and for the line's steady stiffness (from the noise's own energy, 1/2 sum of ln det K, in a weak steady field).

tie MORE S           `tied`, by which light runs as fast as the electron, for nine or so values of R; and the load of one wave
table MORE S N...    the line's answer in noise, for X up to 3.5
edge MORE S N...     how much noise a light half bears
motion MORE S N
least                all of it together: the least counts, the loop's gain, the counts that 1/137 asks for, light's strength
full MORE S N        the loop in full at one N, every sort of half with its own answer in its own noise
dial NAME VALUE...   the main case with every wave's store lowered by VALUE hops (store), or `tied` made 1 + VALUE times as large (tied)
strong N             the line's answer for X far beyond what a light half bears
Writes out/loop_<task>_<...>.json."""
import json, math, os, sys, time
from multiprocessing import Pool

os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np                                           # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
ARGS, sys.argv = sys.argv, sys.argv[:1]                      # the other scripts read sys.argv while they load
sys.path[:0] = [os.path.join(HERE, "..", x) for x in ("barrier", "openlanes", "ohms")]
from oh_load import B, endless, load, long, whole            # noqa: E402
from ol_lanes import R as CELLS, Row, half, ring             # noqa: E402
from ol_draws import TO                                      # noqa: E402
from ol_loads import BEAT, STEP, answer                      # noqa: E402
from br_loads import LINE, LOSS, inside                      # noqa: E402
sys.argv = ARGS

ENDS5 = 5 / (9 * math.pi)                                    # what br_loads.py takes off for the light wave itself
STEEP = {"ports": {.5: (1.4, 1.6, 1.89, 2.217, 2.48, 2.89, 3.575, 4.916, 8.36), .7: (1.7, 1.89, 2.48, 2.89, 3.575, 4.916),
                   .75: (1.7, 1.89, 2.217, 2.48, 2.89, 3.575, 4.916, 8.36),
                   1.: (1.89, 2.217, 2.556, 2.89, 3.575, 4.916, 8.36, 12.78), 1.5: (1.53, 1.89, 2.48, 3.575, 4.916, 8.36, 24.17), 2.: (1.53, 1.89, 2.48, 3.575, 4.916, 8.36, 24.17)},
         "plain": {1.: (1.89, 2.217, 2.48, 2.89, 3.575, 4.916, 8.36)},
         "trial": {.5: (1.35, 1.53, 1.89, 2.48, 2.89, 3.575), 1.: (1.4, 1.53, 1.7, 1.89, 2.099, 2.48, 2.89), 2.: (1.35, 1.482, 1.53, 1.89, 2.48, 3.575, 4.916)}}
COUNTS = {"ports": {.5: (12, 16, 20, 24), .7: (10, 13, 16), .75: (9, 12, 15), 1.: (8, 10, 12, 13.56, 16), 1.5: (7, 9, 12, 15), 2.: (7, 9, 12, 15)},
          "plain": {1.: (8, 10, 12, 15)}, "trial": {.5: (14, 20, 28, 40), 1.: (14, 18, 24, 32), 2.: (10, 14, 20, 32)}}
SORTS = "Q L u d e".split()
LINES = {"strong, voxels": {"Q": 3.}, "weak": {"Q": 4.5, "L": 1.5}, "rest, voxels": {"Q": .5, "L": 1.5},
         "strong, gaps": {"u": 1.5, "d": 1.5}, "rest, gaps": {"u": 4., "d": 1., "e": 3.}}
FEEL = {"Q": {"strong, voxels": 4 / 3, "weak": 3 / 4, "rest, voxels": 1 / 36}, "L": {"weak": 3 / 4, "rest, voxels": 1 / 4},
        "u": {"strong, gaps": 4 / 3, "rest, gaps": 4 / 9}, "d": {"strong, gaps": 4 / 3, "rest, gaps": 1 / 9}, "e": {"rest, gaps": 1.}}
LIGHT = {"Q": 5., "L": 3., "u": 4., "d": 1., "e": 3.}         # charges squared, three families, both nets: 16
XS = (.5, 1., 1.5, 2., 2.5, 3., 3.5)
PULL = (1.28, 1.49)                                          # tr_loopcheck.py print, three real colors: what the noise does to a quark in print over what draws like these do
put = lambda name, x: json.dump(x, open(os.path.join(HERE, "out", "loop_" + name + ".json"), "w"), indent=1, default=float)
get = lambda name: json.load(open(os.path.join(HERE, "out", "loop_" + name + ".json")))


# ---------------------------------------------------------------- the row's settings

def ahead(x, more, s, r):
    kw, q = inside(s, r, x, more), .1 * min(s, 1)
    a = long(load(endless(2 * math.pi * (np.arange(12) + .5) / 12, **{k: y for k, y in kw.items() if k != "j"}), (2 * q, q), 4 * x / 3, m=4, workers=1), (2 * q, q))
    return a["magnetic"] - a["electric"], (a["magnetic"] * a["electric"]) ** .5


def tie(job):
    from scipy.optimize import brentq
    more, s, r = job
    x = brentq(lambda y: ahead(y, more, s, r)[0], 1., 2., xtol=3e-3)
    return r, x, ahead(x, more, s, r)[1]


def settings(more, s, N):
    """The steepness, `tied` and the load of one wave at N waves a side."""
    t = np.array(get(f"tie_{more}_{s:g}"))
    r = math.exp(LOSS / N)
    assert .93 * t[:, 0].min() <= r <= 1.1 * t[:, 0].max(), (more, s, N)
    x, w = (float(np.polyval(np.polyfit(np.log(t[:, 0]), t[:, i], min(5, len(t) - 2)), math.log(r))) for i in (1, 2))
    return r, x, w


def row(more, s, N, store=0., tied=0.):
    r, x, _ = settings(more, s, N)
    kw = {k: y for k, y in inside(s, r, x * (1 + tied), more).items() if k != "j"}
    return kw | {"store": 4. - store}


# ---------------------------------------------------------------- the block of voxels

class Block:
    """2 L^3 voxels, closed on themselves. A matrix U for each cell and port stands for the noise; numbers for a light, matrices for color."""
    def __init__(self, L=3):
        self.L, self.V, self.at = L, L ** 3, np.array(list(np.ndindex(L, L, L)))
        self.to = np.array([[np.ravel_multi_index(tuple((c + np.array(TO[i])) % L), (L,) * 3) for i in range(4)] for c in self.at])
        self.q = [tuple(int(y) for y in q) for q in self.at if any(q) and tuple(q) <= tuple((-q) % L)]
        self.twice = [1 if tuple((-np.array(q)) % L) == q else 2 for q in self.q]
        self.wave = np.exp(2j * math.pi * (np.array(self.q) @ self.at.T) / L)
        self.spots = np.array(list(np.ndindex(2, 2, 2))) / (2 * L) + .5 / (2 * L)
        self.W = [ring(np.array(q) / L @ B) for q in self.q]
        self.across = []
        for W in self.W:                                     # the two waves of light, without the angles that are no field
            s, v = np.linalg.svd(W)[1:]
            self.across.append(v.conj().T[:, :int((s > 1e-9 * s[0]).sum())])

    def still(self, kw):
        """The answer without noise, from ../openlanes/ol_loads.py on a grid twice as fine as the block."""
        r = Row(2 * self.L, 6, kw)
        return np.array([answer(r, tuple(2 * x for x in q)) for q in self.q]), float(np.mean(-r.C))

    def slow(self, K, C, scale=1.):
        """The slow noise 1/K less 1/C for each wave number, and its square through a ring and at a port."""
        S = []
        for P, k in zip(self.across, K):
            s = np.einsum("w,wab->ab", STEP, np.linalg.inv(k)) - STEP.sum() * np.eye(4) / C
            S.append(scale * P @ (P.conj().T @ s @ P) @ P.conj().T)
        through = [np.trace(W @ s @ W.conj().T).real for W, s in zip(self.W, S)]
        return np.array(S), float(np.dot(self.twice, through) / 4 / self.V), float(np.dot(self.twice, [np.trace(s).real for s in S]) / 4 / self.V)

    def roots(self, S):
        R = np.zeros((self.L,) * 3 + (4, 4), complex)
        for q, s in zip(self.q, S):
            w, V = np.linalg.eigh((s + s.conj().T) / 2)
            x = (V * np.sqrt(np.maximum(w, 0))) @ V.conj().T
            R[q], R[tuple((-np.array(q)) % self.L)] = x, x.conj()
        return R

    def draw(self, R, seed):
        x = np.fft.fftn(np.random.default_rng([1344, seed]).normal(size=(self.L,) * 3 + (4,)), axes=(0, 1, 2))
        A = np.fft.ifftn(np.einsum("xyzij,xyzj->xyzi", R, x), axes=(0, 1, 2))
        assert abs(A.imag).max() < 1e-8 * max(1, abs(A).max())
        return A.real.reshape(-1, 4)

    def levels(self, kw, U, t, spot=None):
        """H of the endless row at the angle t from depth to depth: all states of A voxels first, then B's; in a cell band, spin, color."""
        T, c = endless(np.array([t]), **kw)[:, 0], U.shape[-1]
        phase = np.ones(4) if spot is None else np.exp(1j * (self.spots[spot] @ B) @ CELLS.T)
        n, k, one = self.V * 4 * c, 4 * c, np.eye(c)
        H = np.zeros((2 * n, 2 * n), complex)
        hop = np.array([phase[i] * np.einsum("ab,xij->xaibj", T[1 + i][:4, 4:], U[:, i]).reshape(self.V, k, k) for i in range(4)])
        for x in range(self.V):
            H[k * x:k * x + k, k * x:k * x + k], H[n + k * x:n + k * x + k, n + k * x:n + k * x + k] = np.kron(T[0][:4, :4], one), np.kron(T[0][4:, 4:], one)
            for i in range(4):
                b = self.to[x, i]
                H[k * x:k * x + k, n + k * b:n + k * b + k] += hop[i, x]
        H[n:, :n] = H[:n, n:].conj().T
        return H, hop

    def balance(self, kw, U, spread=False):
        """Store less crossing for a wave at rest, all other waves of the block worked in, at t = 0 and pi."""
        c = U.shape[-1]
        n, out = self.V * 4 * c, []
        P = np.zeros((2 * n, 8 * c))
        for s in (0, 1):
            P[s * n:(s + 1) * n, s * 4 * c:(s + 1) * 4 * c] = np.tile(np.eye(4 * c), (self.V, 1)) / self.V ** .5
        like = np.kron(np.full((2, 2), .5), np.kron(np.diag([1., -1.]), np.eye(2)))          # the waves that are alike on both voxels of a cell
        for t in (0., math.pi):
            M = np.linalg.inv(P.T @ np.linalg.solve(self.levels(kw, U, t)[0], P)).reshape(8, c, 8, c)
            out.append(np.trace(like @ np.einsum("iaja->ij", M) / c).real / 4)
        return out

    def answer(self, kw, U, t, spot):
        """K(q, iw) for one draw, one spot in the zone and one t, for a light that all colors feel alike; what the crossings gain; the least gap."""
        H, hop = self.levels(kw, U, t, spot)
        n, k = len(H) // 2, 4 * U.shape[-1]
        e, V = np.linalg.eigh(H)
        X, d = V.reshape(2, self.V, k, 2 * n), (e[n:][:, None] - e[:n][None, :]).ravel()
        g, a, b, C = d / (d * d + BEAT[:, None] ** 2), [], [], np.empty(4)
        for i in range(4):
            low, high = (hop[i] @ X[1][self.to[:, i]][:, :, s] for s in (slice(0, n), slice(n, 2 * n)))
            m = 1j * (X[0][:, :, n:].conj().swapaxes(1, 2) @ low - high.conj().swapaxes(1, 2) @ X[0][:, :, :n])
            a.append(self.wave @ m.reshape(self.V, -1))
            b.append(self.wave.conj() @ m.reshape(self.V, -1))
            C[i] = -2 * np.einsum("cav,cav->", X[0][:, :, :n].conj(), low).real / self.V
        K = np.empty((len(self.q), len(BEAT), 4, 4), complex)
        for q in range(len(self.q)):
            for i in range(4):
                for j in range(i, 4):
                    K[q, :, i, j] = -(g @ (a[i][q].conj() * a[j][q] + b[i][q] * b[j][q].conj())) / self.V
                    K[q, :, j, i] = K[q, :, i, j].conj()
        return (K + np.diag(C)) / U.shape[-1], float(C.mean()) / U.shape[-1], float(e[n] - e[n - 1])

    def light(self, K):
        """The magnetic and the electric load of the block's longest waves: the steady stiffness, and how fast it grows with the beat squared."""
        out = []
        for q, W, P, k in zip(self.q, self.W, self.across, K):
            if sum(x in (1, self.L - 1) for x in q) == 1 and sum(q) in (1, self.L - 1) or q == (1, 1, 1):
                k = [np.trace(P.conj().T @ k[w] @ P).real for w in (0, 2)]
                out.append((k[0] / np.linalg.norm(W @ P) ** 2, (k[1] - k[0]) / (BEAT[2] ** 2 - BEAT[0] ** 2) / 2))
        return np.mean(out, 0)


one = lambda A: np.exp(1j * A)[:, :, None, None]
ANGLES = 2 * math.pi * (np.arange(3) + .5) / 6               # t and -t give the same
BLOCK = Block()


def _answer(job):
    kw, A, t, spot = job
    return BLOCK.answer(kw, one(A), t, spot)


def _balance(job):
    return BLOCK.balance(job[0], one(job[1]))


def noisy(pool, kw, S, draws):
    """The answer in a noise that stands still, averaged over draws, and for each over three t and one spot."""
    R = BLOCK.roots(S)
    r = pool.map(_answer, [(kw, BLOCK.draw(R, s), t, (s * 3 + j) % 8) for s in range(1, draws + 1) for j, t in enumerate(ANGLES)], chunksize=1)
    return sum(x[0] for x in r) / len(r), float(np.mean([x[1] for x in r])), min(x[2] for x in r)


def table(pool, kw, draws=12, xs=XS):
    K, C = BLOCK.still(kw)
    S, r0, port = BLOCK.slow(K, C)
    m0, e0 = BLOCK.light(K)
    out = {"ring for one wave": r0, "port for one wave": port, "X": [0.], "ring out": [r0], "crossing": [C], "magnetic": [1.], "electric": [1.], "least gap": []}
    for X in xs:
        K, C, gap = noisy(pool, kw, S * X / r0, draws)
        m, e = BLOCK.light(K)
        for k, v in (("X", X), ("ring out", BLOCK.slow(K, C)[1]), ("crossing", C), ("magnetic", m / m0), ("electric", e / e0), ("least gap", gap)):
            out[k].append(v)
    return out


def edge(pool, kw, draws=24):
    """The X that a light half bears: where the mean balance passes nought, and where it does so in half of the draws."""
    S, r0, _ = BLOCK.slow(*BLOCK.still(kw))
    R = BLOCK.roots(S)
    A, still = [BLOCK.draw(R, s) for s in range(1, draws + 1)], np.array(BLOCK.balance(kw, one(np.zeros((27, 4)))))
    path = [(0., np.tile(still, (draws, 1)))]
    while path[-1][1].mean(0) @ np.diag(np.sign(still)) @ np.eye(2)[int(np.argmin(path[-1][1].mean(0) * np.sign(still)))] > 0 and path[-1][0] < 8:
        X = path[-1][0] + .25
        path.append((X, np.array(pool.map(_balance, [(kw, a * math.sqrt(X / r0)) for a in A], chunksize=2))))
    end = int(np.argmin(path[-1][1].mean(0) * np.sign(still)))
    x, m = np.array([p[0] for p in path]), np.array([p[1][:, end] for p in path]) * np.sign(still[end])
    zero = lambda y: float(x[0] + np.interp(0, -y, x)) if y.min() < 0 else math.inf
    each = sorted(zero(np.minimum.accumulate(m[:, d])) for d in range(draws))
    return {"room": still.tolist(), "end": ("t = 0", "t = pi")[end], "bears": zero(m.mean(1)), "half of the draws": float(np.median(each)), "each draw": each,
            "balance on the mean": [p[1].mean(0).tolist() for p in path], "X": x.tolist()}


# ---------------------------------------------------------------- motion, first order

def shift(kw, M=6, P=6):
    """What the noise of one wave does to the balance at rest, at t = 0 and pi: carried, blur and push with moving noise; carried and blur standing still."""
    r, ts, out = Row(M, P, kw), (0., math.pi), np.zeros((2, 5))
    T, far = endless(np.array(ts), **kw), 1 / -r.C
    like = np.kron(np.full((2, 2), .5), np.kron(np.diag([1., -1.]), np.eye(2)))
    part = lambda X: np.trace(like @ X).real / 4
    kinds = [np.repeat(x, 4) for x in ([1., 0.], [0., 1.])]
    for q, n in half(M).items():
        K, k = answer(r, q), r.q(q)
        ph, W = np.exp(1j * CELLS @ k), ring(k)
        G, (s, v) = np.stack([np.ones(4), -ph], 1), np.linalg.svd(W)[1:]
        A = v.conj().T[:, :int((s > 1e-9 * s[0]).sum())]
        S = A @ A.conj().T @ (np.einsum("w,wab->ab", STEP, np.linalg.inv(K)) - STEP.sum() * np.diag(far)) @ A @ A.conj().T
        Xf = np.linalg.inv(G.conj().T @ np.diag(1 / far) @ G)
        own = far - np.diag(G @ Xf @ G.conj().T).real
        for i in (0, 1):
            t = T[:, i]
            e, V = np.linalg.eigh(t[0] + np.tensordot(ph, t[1:5], 1) + np.tensordot(ph.conj(), t[5:], 1))
            J = np.array([V.conj().T @ (1j * t[1 + a] - 1j * t[5 + a] * ph[a].conj()) for a in range(4)])
            turn, G2 = np.array([part(t[1 + a] + t[5 + a]) for a in range(4)]), [V.conj().T * x for x in kinds]
            got = np.zeros(5)
            for w, step, Kw in zip(BEAT, STEP, K):
                X, f = np.linalg.inv(G.conj().T @ Kw @ G), e / (e * e + w * w)
                D = np.linalg.inv(Kw) - G @ X @ G.conj().T
                got[0] -= step * part(np.einsum("ab,anu,n,bnv->uv", D.conj(), J.conj(), f, J))
                got[1] -= step / 2 * np.sum((np.diag(D).real - own) * turn)
                got[2] += step * sum(part(G2[a].conj().T @ ((X[b, a] * w * w * f - Xf[b, a] * e)[:, None] * G2[b])) for a in (0, 1) for b in (0, 1))
            got[3], got[4] = -part(np.einsum("ab,anu,n,bnv->uv", S.conj(), J.conj(), 1 / e, J)), -np.sum(np.diag(S).real * turn) / 2
            out[i] += n / M ** 3 * got
    return out


def softening(pool, kw, eps=.05):
    """What the noise takes from the line's steady stiffness for four fields, moving over standing still."""
    mean = lambda A: (lambda r: (sum(x[0] for x in r) / len(r), np.mean([x[1] for x in r])))(pool.map(_answer, [(kw, A, t, s) for s in range(8) for t in ANGLES], chunksize=2))
    K0, C0 = mean(np.zeros((27, 4)))
    S, out = BLOCK.slow(*BLOCK.still(kw))[0], []
    for p in ((1, 0, 0), (1, 1, 0), (1, 2, 0), (1, 1, 1)):
        i = BLOCK.q.index(p)
        P = BLOCK.across[i]
        V = P @ np.linalg.eigh(P.conj().T @ K0[i, 0] @ P)[1]
        for v in V.T:
            K, C = mean(eps * 2 ** .5 * np.real(np.exp(2j * math.pi * (BLOCK.at @ np.array(p)) / 3)[:, None] * v[None, :]))
            moving = sum(n * (np.einsum("w,waa->", STEP, np.linalg.solve(k0, k - k0)).real - STEP.sum() * 4 * (C - C0) / C0) for n, k, k0 in zip(BLOCK.twice, K, K0))
            still = sum(n * np.trace(s @ (k[0] - k0[0])).real for n, s, k, k0 in zip(BLOCK.twice, S, K, K0))
            out.append((moving / eps ** 2, still / eps ** 2))
    return out


# ---------------------------------------------------------------- the loop in numbers

class Between:
    """The tables of one sort of row, read between in 1/N. Each is held as a polynomial of ln(ring out / ring at rest) in X."""
    def __init__(self, more, s, tables=None, edges=None):
        t, e = tables or get(f"table_{more}_{s:g}"), edges or get(f"edge_{more}_{s:g}")
        self.N = [float(n) for n in t]
        x, c = [1 / n for n in self.N], min(2, len(t) - 1)
        fit = lambda y: np.polyfit(x, y, c)
        curve = lambda k, z: np.polyfit(z["X"], np.log(np.array(z[k]) / z[k][0]), 4)
        self.r0, self.bears = fit([z["ring for one wave"] for z in t.values()]), fit([e[n]["bears"] for n in t])
        self.curves = {k: [fit(y) for y in np.array([curve(k, z) for z in t.values()]).T] for k in ("ring out", "magnetic", "electric")}
        self.misfit = max(float(np.max(abs(np.polyval(curve("ring out", z), z["X"]) - np.log(np.array(z["ring out"]) / z["ring out"][0])))) for z in t.values())

    def at(self, k, X, N):
        return math.exp(np.polyval([np.polyval(c, 1 / N) for c in self.curves[k]], X))


def trip(X, N, b, motion=1., pull=1.):
    """Once round the loop: from the noise that each sort of half feels to the one that it then makes. `pull` makes color's part of it larger by hand."""
    soft, r0 = {j: 1 / b.at("ring out", motion * X[j], N) for j in SORTS}, np.polyval(b.r0, 1 / N)
    D = {l: r0 / N / sum(n * soft[j] for j, n in w.items()) for l, w in LINES.items()}
    return {j: sum(c * D[l] * (pull if "strong" in l else 1.) for l, c in FEEL[j].items()) for j in SORTS}


def settle(N, b, motion=1., back=True, pull=1.):
    """The noise that each sort feels once the loop has settled, and the loop's gain; None if it runs away (past the tables)."""
    X = dict.fromkeys(SORTS, 0.)
    if not back:
        return trip(X, N, b, 1., pull), 0.
    for _ in range(4000):
        Z = trip(X, N, b, motion, pull)
        if motion * max(Z.values()) > 3.6:
            return None
        if max(abs(Z[j] - X[j]) for j in SORTS) < 1e-10:
            break
        X = Z
    M = [[(trip(X | {k: X[k] + 1e-5}, N, b, motion, pull)[j] - Z[j]) / 1e-5 for k in SORTS] for j in SORTS]
    return Z, float(max(abs(np.linalg.eigvals(np.array(M)))))


def cut(f, lo, hi, tol=2e-3):
    """The least N from which on f holds; None if not even at `hi`."""
    if not f(hi):
        return None
    while hi - lo > tol:
        m = (lo + hi) / 2
        lo, hi = (lo, m) if f(m) else (m, hi)
    return hi


def keeps(N, b, sorts, line=1., balance=1., back=True, pull=1.):
    r = settle(N, b, line, back, pull)
    return r is not None and all(balance * r[0][j] < np.polyval(b.bears, 1 / N) for j in sorts)


def strength(more, s, N, b, ends, motion=1., quiet=False):
    """One over light's strength at the voxel with N waves a side."""
    w, f = settings(more, s, N)[2], 1.
    if not quiet:
        r = settle(N, b, motion)
        if r is None:
            return None
        f = math.prod(sum(c * b.at(k, motion * r[0][j], N) for j, c in LIGHT.items()) / 16 for k in ("magnetic", "electric")) ** .5
    return 8 * (2 * N * w * f + ends) - 8 * ENDS5


def least():
    out, asked = {}, {"ports": {.75: 12.84, 1.: 13.56}, "plain": {1.: 14.3}, "trial": {.5: 12.46, 1.: 17.25, 2.: 32.8}}       # ../barrier/, ../ohms/
    asked["ports"] |= {float(s): x["waves a side"] for s, x in get("asked").items()}
    for more, sizes in COUNTS.items():
        for s in sizes:
            b, m, n0 = Between(more, s), get(f"motion_{more}_{s:g}"), asked[more][s]
            ends = (LINE + 8 * ENDS5) / 8 - 2 * n0 * settings(more, s, n0)[2]
            top = max(b.N) * 1.25
            z = {"1/137 asks for, quiet waves": n0, "misfit of the curves": b.misfit, "motion, line and balance": (m["line"], m["balance"])}
            for name, line, bal, back in (("no way back, still", 1., 1., False), ("no way back, moving", 1., m["balance"], False), ("closed, still", 1., 1., True), ("closed, moving", m["line"], m["balance"], True)):
                z[name] = {k: cut(lambda N: keeps(N, b, v, line, bal, back), 1.5, top) for k, v in (("all", SORTS), ("left electron", "L"), ("right halves", "ude"))}
                if back:
                    z[name]["all, with color's noise larger by"] = {str(f): cut(lambda N: keeps(N, b, SORTS, line, bal, True, f), 1.5, top) for f in PULL}
                    z[name]["runs away below"] = cut(lambda N: settle(N, b, line) is not None, 1.5, top)
                    z[name]["1/137 asks for"] = cut(lambda N: (strength(more, s, N, b, ends, line) or 0) > LINE, 1.5, top)
                    for at, N in (("at the least count", z[name]["all"]), ("where 1/137 asks, quiet waves", n0), ("where 1/137 asks", z[name]["1/137 asks for"])):
                        r = N and settle(N, b, line)
                        z[name][at] = r and {"N": N, "noise": r[0], "gain": r[1], "bears": float(np.polyval(b.bears, 1 / N)), "one over light's strength": strength(more, s, N, b, ends, line), "the same, quiet waves": strength(more, s, N, b, ends, quiet=True)}
            out[f"{more}_{s:g}"] = z
    return out


def full(pool, more, s, N, rounds=14, draws=8):
    kw = row(more, s, N)
    K0, C0 = BLOCK.still(kw)
    K, C, X = dict.fromkeys(SORTS, K0), dict.fromkeys(SORTS, C0), []
    for i in range(rounds):
        D = {l: BLOCK.slow(sum(n * K[j] for j, n in w.items()), sum(n * C[j] for j, n in w.items()), 1 / N) for l, w in LINES.items()}
        S = {j: sum(c * D[l][0] for l, c in FEEL[j].items()) for j in SORTS}
        X.append({j: sum(c * D[l][1] for l, c in FEEL[j].items()) for j in SORTS})
        if i < rounds - 1:
            jobs = []
            for j in SORTS:
                R = BLOCK.roots(S[j])
                jobs += [(kw, BLOCK.draw(R, d), t, (d * 3 + k) % 8) for d in range(1, draws + 1) for k, t in enumerate(ANGLES)]
            r, n = pool.map(_answer, jobs, chunksize=2), 3 * draws
            for a, j in enumerate(SORTS):
                K[j], C[j] = sum(x[0] for x in r[a * n:a * n + n]) / n, float(np.mean([x[1] for x in r[a * n:a * n + n]]))
    R = BLOCK.roots(S["Q"])
    left = [_balance((kw, BLOCK.draw(R, d)))[0] for d in range(1, 25)]
    light = {n: BLOCK.slow(sum(c * K[j] for j, c in LIGHT.items() if j in w), sum(c * C[j] for j, c in LIGHT.items() if j in w), 1 / N)[1] for n, w in (("voxels' net", "QL"), ("gaps' net", "ude"))}
    step = [X[i + 1]["Q"] - X[i]["Q"] for i in range(rounds - 1)]
    return {"N": N, "noise, round by round": X, "each step over the last": [b / a for a, b in zip(step, step[1:])][:6], "left quark's balance in 24 draws": left, "of them with a light half": sum(x < 0 for x in left),
            "light's own line, square through a ring": light, "what a contact's crossing gives up": {j: 1 - C[j] / C0 for j in SORTS}, "crossing at rest": C0}


if __name__ == "__main__":
    task, a, start = sys.argv[1], sys.argv[2:], time.time()
    if task in ("tie", "table", "edge", "motion"):
        a[1] = "%g" % float(a[1])
    if task == "tie":
        from concurrent.futures import ProcessPoolExecutor  # its workers may start a pool of their own, as load() does
        with ProcessPoolExecutor(4) as p:
            out = list(p.map(tie, [(a[0], float(a[1]), r) for r in STEEP[a[0]][float(a[1])]]))
    elif task == "asked":                                    # the counts of 1/137 that ../barrier/ has not worked: steps through the ports
        out = {}
        for s in map(float, a):
            N = {.5: 11.7, .7: 12.6, 1.5: 14.35, 2.: 14.67}[s]
            for _ in range(2):
                r, x, _w = settings("ports", s, N)
                w = whole(inside(s, r, x, "ports"))
                n = {k: ((LINE + 8 * ENDS5) / 8 - w["ends"][k]) / (2 * w["one"][k]) for k in w["one"]}
                N = sum(n.values()) / 2
            out[s] = {"R": r, "tied": x, "by load": n, "waves a side": N}
        if os.path.exists(os.path.join(HERE, "out", "loop_asked.json")):
            out = get("asked") | {str(k): v for k, v in out.items()}
        a = []
    elif task in ("table", "edge", "motion"):
        more, s = a[0], float(a[1])
        a = a[:2]
        with Pool(4) as p:
            if task == "motion":
                N = {("ports", .5): 15., ("ports", .7): 12.5, ("ports", .75): 12., ("ports", 1.): 10.5, ("ports", 1.5): 8.8, ("ports", 2.): 8., ("plain", 1.): 11., ("trial", .5): 28., ("trial", 1.): 24., ("trial", 2.): 28.}[more, s]
                kw = row(more, s, N)
                x, y = shift(kw), softening(p, kw)
                i = 0 if edge(p, kw, 8)["end"] == "t = 0" else 1
                out = {"N": N, "at t = 0 and pi: carried, blur, push, and carried and blur standing still": x.tolist(), "balance": float(x[i, :3].sum() / x[i, 3:].sum()), "stiffness, moving and still": y, "line": float(np.mean([m / st for m, st in y]))}
            else:
                out = {f"{N:g}": (table if task == "table" else edge)(p, row(more, s, N)) for N in COUNTS[more][s]}
    elif task == "least":
        out = least()
    elif task == "full":
        with Pool(4) as p:
            out = full(p, a[0], float(a[1]), float(a[2]))
    elif task == "dial":
        out = {}
        with Pool(4) as p:
            for v in map(float, a[1:]):
                Ns = (5, 6, 8) if a[0] == "store" and v > .7 else (6, 8, 10) if a[0] == "store" and v > .2 else (8, 10, 13)
                kws = {f"{N:g}": row("ports", 1., N, **{a[0]: v}) for N in Ns}
                b = Between("ports", 1., {N: table(p, kw, 8, (1., 2., 3., 3.6)) for N, kw in kws.items()}, {N: edge(p, kw, 16) for N, kw in kws.items()})
                out[v] = {"all": cut(lambda N: keeps(N, b, SORTS), 3., 30.), "runs away below": cut(lambda N: settle(N, b) is not None, 3., 30.), "ring for one wave at N = 8": float(np.polyval(b.r0, 1 / 8))}
                print(v, out[v], round(time.time() - start), flush=True)
        a = a[:1]
    elif task == "strong":
        with Pool(4) as p:
            out = {N: table(p, row("ports", 1., float(N)), 12, (3., 4., 5., 6., 8.)) for N in a}
        a = []
    if isinstance(out, dict):
        out["seconds"] = round(time.time() - start, 1)
        if task in ("table", "edge", "asked"):
            out.pop("seconds")
    print("_".join(sys.argv[1:]), json.dumps(out, default=float)[:400], round(time.time() - start, 1))
    put("_".join([task] + a), out)
