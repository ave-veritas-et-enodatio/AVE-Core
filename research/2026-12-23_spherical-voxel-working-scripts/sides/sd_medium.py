"""A medium with two states, one inside voxels and the other in gaps, on a cubic grain much finer than a voxel, on the four-port net.
Lengths in grain steps inside the code and in voxel radii in every output; levels in v/R.
Usage: sd_medium.py middle <steps> [strength] | weight <steps> <share> | speed <steps> <share> <weight there> <0, 1 or 2> | gather <steps> | zone <steps> <places> <part> <of> | voltage <steps> | sea | flat
For the finest grain `middle` takes minutes; `weight` and `speed` are its parts, a half minute each, and `gather` puts them together.
<steps> is twice the number of grain steps in a voxel radius and has to be even. Each writes <arguments>.json here."""
import itertools, json, math, os, sys
import numpy as np, scipy.sparse as sp
from scipy.sparse.linalg import LinearOperator, eigsh

SIGMA = [np.array(s, complex) for s in ([[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]])]
HERE = os.path.dirname(os.path.abspath(__file__))


def nearest(K, want, avoid=None, seed=0):
    """The levels of K nearest nought and their waves, by Lanczos on its square; with avoid, only waves at right angles to those given."""
    if avoid is None: f = lambda v: K @ (K @ v)
    else: f = lambda v: K @ (K @ v) + 50 * (avoid @ (avoid.conj().T @ v))
    n = K.shape[0]; g = np.random.default_rng(seed); v0 = g.normal(size=n) + 1j * g.normal(size=n)
    _, u = eigsh(LinearOperator(K.shape, matvec=f, dtype=complex), want, which="SA", ncv=60, v0=v0, tol=1e-9, maxiter=6000)
    q, _ = np.linalg.qr(u); e, w = np.linalg.eigh(q.conj().T @ (K @ q)); o = np.argsort(abs(e))
    return e[o], (q @ w)[:, o]


class Medium:
    """One repeat of the four-port net: 2 m^3 grain points, m steps to half the period of the formula, R = m/2 steps."""

    def __init__(self, m, strength=.5):
        assert m % 2 == 0
        self.m, self.M0, self.R = m, strength, m / 2
        i, j, l = np.meshgrid(np.arange(2 * m), np.arange(m), np.arange(m), indexing="ij")
        self.n = np.c_[i.ravel(), j.ravel(), l.ravel()]
        self.N = len(self.n)
        self.step = [sp.csr_matrix((np.ones(self.N), (np.arange(self.N), self.index(self.n + e))), (self.N, self.N)) for e in np.eye(3, dtype=int)]
        x = self.n * math.pi / m
        c, s = np.cos(x), np.sin(x)
        self.F = c.prod(1) - s.prod(1)
        g = np.stack([-s[:, a] * c[:, (a + 1) % 3] * c[:, (a + 2) % 3] - c[:, a] * s[:, (a + 1) % 3] * s[:, (a + 2) % 3] for a in range(3)], 1)
        self.slope = np.linalg.norm(g, axis=1) * math.pi / m                                    # change of the formula over one step
        turn = self.index(-m // 2 - self.n)                                                      # turned inside out about the neck between two voxels
        assert np.array_equal(self.F[turn].round(12), self.F.round(12))
        self.turn = sp.kron(sp.csr_matrix((np.ones(self.N), (np.arange(self.N), turn)), (self.N, self.N)), sp.identity(2), format="csr")

    def index(self, n):
        """The place of a grain point inside the repeat (m,m,0), (m,0,m), (0,m,m)."""
        m, i, j, l = self.m, n[:, 0].copy(), n[:, 1].copy(), n[:, 2].copy()
        q = l // m; l -= q * m; j -= q * m
        q = j // m; j -= q * m; i -= q * m
        return ((i % (2 * m)) * m + j) * m + l

    def state(self, c):
        """-M0 inside voxels, +M0 in gaps, evenly over one step at the wall; and the share in the first state."""
        f = np.clip((self.F - c) / np.maximum(self.slope, 1e-9) * 2, -1, 1)
        return -self.M0 * f, float((1 + f.mean()) / 2)

    def at_share(self, share):
        lo, hi = -.9, .9
        for _ in range(60):
            c = (lo + hi) / 2
            lo, hi = (c, hi) if self.state(c)[1] > share else (lo, c)
        return c

    def rate(self, c, k=(0, 0, 0)):
        """D = (M + the term that keeps extra electrons away) + i spin.sin(p). The levels are plus and minus its singular values."""
        M, _ = self.state(c)
        T = [t * np.exp(1j * q) for t, q in zip(self.step, k)]
        W = sp.diags(M + 3.) - sum((t + t.conj().T) / 2 for t in T)
        return (sp.kron(W, sp.identity(2)) + sum(sp.kron((t - t.conj().T) / 2, s) for t, s in zip(T, SIGMA))).tocsc()

    def signed(self, c, want=2, twice=False):
        """The levels nearest nought at the middle, with their sign: those of the rate turned inside out, which is its own mirror. Each stands for one level up and one down.
        Lanczos can pass over a copy of a level it has found, so for a count a second search is made at right angles to the first."""
        K = (self.turn @ self.rate(c)).tocsr(); e, u = nearest(K, want)
        if not twice: return e * self.R
        low = u[:, abs(e) * self.R < .5]; e2, _ = nearest(K, 4, low, 1)
        return e[abs(e) * self.R < .5] * self.R, e2 * self.R

    def lowest(self, c, k, want=2):
        """The lowest levels at a place away from the middle."""
        D = self.rate(c, k).tocsr(); B = D.conj().T.tocsr(); g = np.random.default_rng(0); v0 = g.normal(size=D.shape[0]) + 1j * g.normal(size=D.shape[0])
        e = eigsh(LinearOperator(D.shape, matvec=lambda v: B @ (D @ v), dtype=complex), want, which="SA", ncv=50, v0=v0, tol=1e-10, maxiter=6000, return_eigenvectors=False)
        return np.sqrt(np.clip(np.sort(e), 0, None)) * self.R


def middle(m, strength=.5):
    """The levels at the middle at the balanced share; the share where the weight is nought; how the weight grows with the share; the top speed."""
    s = Medium(m, strength); R = s.R; e, far = s.signed(0., 6, True); w = [float(e[0])]; share = [s.state(0.)[1]]
    want = .5 - .45 / R
    for _ in range(5):
        c = s.at_share(want); share.append(s.state(c)[1]); w.append(float(s.signed(c)[0]))
        if abs(w[-1]) < 1e-6: break
        want = share[-1] - w[-1] * (share[-1] - share[-2]) / (w[-1] - w[-2])
    zero = share[-1] - w[-1] * (share[-1] - share[-2]) / (w[-1] - w[-2])
    near = [zero - .02, zero + .02]; at = [s.at_share(x) for x in near]; g = [float(s.signed(c)[0]) for c in at]; slope = (g[1] - g[0]) / (s.state(at[1])[1] - s.state(at[0])[1]); c0 = s.at_share(zero); w0 = float(s.signed(c0)[0]); top = []
    for d in ([1, 0, 0], [1, 1, 0], [1, 1, 1]):
        k = .1 / R * np.array(d) / np.linalg.norm(d); top.append(float(math.sqrt(max(0, s.lowest(c0, k)[0] ** 2 - w0 ** 2)) / .1))
    return {"radius in grains": R, "strength of the two states": strength, "levels nearest nought at the balanced share, each up and down": e.tolist(), "the next ones": far.tolist(), "share tried": share, "weight there": w, "share without weight": zero, "offset times radius over grain": (zero - .5) * R, "weight for each unit of share": slope, "top speed": top, "weight for each unit of share, over one and a half top speeds": slope / 1.5 / float(np.mean(top)), "weight left": w0}


def weight(m, share):
    """One point of the curve of weight against share; at one half also the count."""
    s = Medium(m); c = s.at_share(share); out = {"radius in grains": s.R, "share": s.state(c)[1]}
    if share == .5: e, far = s.signed(0., 4, True); return dict(out, **{"weight": float(e[0]), "levels nearest nought at the balanced share, each up and down": e.tolist(), "the next ones": far.tolist()})
    return dict(out, weight=float(s.signed(c)[0]))


def speed(m, share, left, which):
    s = Medium(m); d = np.array(([1, 0, 0], [1, 1, 0], [1, 1, 1])[which]); return {"top speed": float(math.sqrt(s.lowest(s.at_share(share), .1 / s.R * d / np.linalg.norm(d))[0] ** 2 - left ** 2) / .1)}


def gather(m):
    """The figures of `middle`, from the parts."""
    import glob
    p = sorted((json.load(open(f)) for f in glob.glob(os.path.join(HERE, "weight_%d_*.json" % m))), key=lambda x: x["share"]); x = np.array([a["share"] for a in p]); y = np.array([a["weight"] for a in p]); R = m / 2; o = np.argsort(abs(y))
    i, j = sorted(o[:2]); zero = float(x[i] - y[i] * (x[j] - x[i]) / (y[j] - y[i])); near = [int(np.argmin(abs(x - zero - d))) for d in (-.02, .02)]; assert all(abs(x[n] - zero - d) < 2e-3 for n, d in zip(near, (-.02, .02))); slope = float((y[near[1]] - y[near[0]]) / (x[near[1]] - x[near[0]]))
    top = [json.load(open(f))["top speed"] for f in sorted(glob.glob(os.path.join(HERE, "speed_%d_*.json" % m)))]; half = [a for a in p if "the next ones" in a][0]
    return {"radius in grains": R, "strength of the two states": .5, "levels nearest nought at the balanced share, each up and down": half["levels nearest nought at the balanced share, each up and down"], "the next ones": half["the next ones"], "share tried": x.tolist(), "weight there": y.tolist(), "share without weight": zero, "offset times radius over grain": (zero - .5) * R, "weight for each unit of share": slope, "top speed": top, "weight for each unit of share, over one and a half top speeds": slope / 1.5 / float(np.mean(top)), "weight left": float(y[o[0]])}


def zone(m, q, part=0, of=1):
    """The lowest level on a grid of q x q x q places further than 0.4/R from the middle, at the balanced share."""
    s = Medium(m); A = m * np.array([[1, 1, 0], [1, 0, 1], [0, 1, 1.]]); B = 2 * math.pi * np.linalg.inv(A).T
    sh = np.array(list(itertools.product((-2, -1, 0, 1, 2), repeat=3))) @ B; seen, out = set(), []
    for v in itertools.product(range(q), repeat=3):
        a = tuple(v); b = tuple((-x) % q for x in v)                                             # a place and its opposite have the same levels
        if a in seen or b in seen: continue
        seen.add(a); k = (np.array(v) / q) @ B; far = float(np.sqrt(((k - sh) ** 2).sum(1)).min()) * s.R
        if far > .4: out.append((k, far, a))
    out = out[part::of]; low = [[float(s.lowest(0., k)[0]), far, list(a)] for k, far, a in out]
    return {"radius in grains": s.R, "places": len(low), "least": sorted(low)[:6]}


def voltage(m):
    """A steady voltage between voxel and gap, at the share where the weight is nought: how far it parts the four levels and how far it moves them together."""
    r = json.load(open(os.path.join(HERE, "middle_%d.json" % m))); s = Medium(m); c = s.at_share(r["share without weight"]); D = s.rate(c); f = -s.state(c)[0] / s.M0; out = {}
    U = sp.kron(sp.diags(f / 2), sp.identity(2))
    # in the basis in which the levels come from D, a voltage is alike on both halves
    for V in (0., .5, 1., 2.):
        H = sp.bmat([[V / s.R * U, D.conj().T], [D, V / s.R * U]], format="csr"); e = np.sort(nearest(H, 4)[0]) * s.R; out[str(V)] = {"four levels": e.tolist(), "parted by": float(e[2:].mean() - e[:2].mean()), "moved together by": float(e.mean())}
    return {"radius in grains": s.R, "share": s.state(c)[1], "voltage in v/R": out}


def sea():
    """The energy of the half-full sea in each state, for each cell of the grain, in v/a: a one-sided push."""
    out = {}
    for M0 in (.5, 1.):
        row = []
        for n in (32, 64, 96):
            p = (np.arange(n) + .5) * 2 * math.pi / n; x, y, z = np.meshgrid(p, p, p, indexing="ij"); s2 = np.sin(x) ** 2 + np.sin(y) ** 2 + np.sin(z) ** 2; w = 3 - np.cos(x) - np.cos(y) - np.cos(z); row.append([float(-2 * np.sqrt(s2 + (w + sign * M0) ** 2).mean()) for sign in (-1, 1)])
        out[str(M0)] = {"turned, plain": row[-1], "turned less plain": row[-1][0] - row[-1][1], "same on a coarser sum": row[0][0] - row[0][1]}
    return out


def flat():
    """Checks with known answers: the medium in one state everywhere, and one flat wall."""
    out = {}
    for m in (6, 10):
        s = Medium(m); s.F = np.full(s.N, 9.); s.slope = np.ones(s.N); k = np.array([.3, .1, .2]); a = s.lowest(0., k)[0] / s.R; q = np.array([v for v in itertools.product(range(-m, m + 1), repeat=3) if len({x % 2 for x in v}) == 1]) * math.pi / m + k; W = 3 - np.cos(q).sum(1); out["turned everywhere, %d" % m] = [float(a), float(np.sqrt((np.sin(q) ** 2).sum(1) + (W - .5) ** 2).min())]
    n = 40; M = np.where(np.arange(n) < n // 2, -.5, .5); T = np.roll(np.eye(n), 1, 1); A = np.diag(M + 1) - (T + T.T) / 2; S = (T - T.T) / 2j
    for ky in (0., .1):
        H = np.kron(np.array([[1, 0], [0, -1]]), np.kron(A + (1 - math.cos(ky)) * np.eye(n), np.eye(2))) + np.kron(np.array([[0, 1], [1, 0]]), np.kron(S, SIGMA[0]) + math.sin(ky) * np.kron(np.eye(n), SIGMA[1])); e, u = np.linalg.eigh(H); low = np.argsort(abs(e))[:4]; out["flat wall, sideways %.1f" % ky] = [float(x) for x in e[low]]
    return out


if __name__ == "__main__":
    a = sys.argv[1:]; r = globals()[a[0]](*[float(x) if "." in x else int(x) for x in a[1:]])
    json.dump(r, open(os.path.join(HERE, "_".join(a) + ".json"), "w"), indent=1); print("_".join(a), json.dumps(r)[:1500])
