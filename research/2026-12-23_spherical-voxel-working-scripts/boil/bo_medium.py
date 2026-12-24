"""A medium in which each gap is its voxel with time run backward, on a cubic grain much finer than a voxel, on the four-port net. It builds on ../sides/sd_medium.py.
Lengths in grain steps inside the code and in voxel radii in every output; levels in v/R; the dial in v/a.
Usage: bo_medium.py setting <steps> <part> [strength] | flat [strength] | triangle <steps> | legs <steps> | zone <steps> <places> <part> <of> | speed <steps> | count <steps> | sea
<steps> is twice the number of grain steps in a voxel radius and has to be even. The parts of `setting` are 0 for the setting itself and 1 to 3 for the sweep of the dial. Each writes <arguments>.json here; triangle, zone, speed and count read setting_<steps>_0.json."""
import itertools, json, math, os, sys
import numpy as np, scipy.sparse as sp
from scipy.sparse.linalg import LinearOperator, eigsh

HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "..", "sides"))
from sd_medium import Medium, SIGMA, nearest


class Turned(Medium):
    """H = [[m s, D+], [D, -m s]] with D = M + the term that keeps extra electrons away + i spin.sin(p). s is +1 in voxels and -1 in gaps."""

    def __init__(self, steps, strength=.5):
        super().__init__(steps, strength)
        far = self.index(np.array([steps // 2] * 3) * [1, -1, -1] - self.n)                      # turned inside out about the middle between a voxel and a gap
        self.Q = sp.csr_matrix((np.ones(self.N), (np.arange(self.N), far)), (self.N, self.N)); self.Q2 = sp.kron(self.Q, sp.identity(2), format="csr")
        assert np.abs(self.F[far] + self.F).max() < 1e-12

    def side(self, c):
        return -self.state(c)[0] / self.M0

    def D(self, M, k=(0, 0, 0)):
        T = [t * np.exp(1j * q) for t, q in zip(self.step, k)]; W = sp.identity(self.N) * (M + 3.) - sum((t + t.conj().T) / 2 for t in T)
        return (sp.kron(W, sp.identity(2)) + sum(sp.kron((t - t.conj().T) / 2, s) for t, s in zip(T, SIGMA))).tocsr()

    def even(self, M):
        """The levels, with their sign, of the waves at the middle that stay as they are when the medium is turned inside out about the middle between a voxel and a gap. Equal shares only."""
        C = sp.kron(sp.diags(self.M0 * self.side(0.)), sp.identity(2)); K = (C + self.Q2 @ self.D(M)).tocsr(); assert abs(K - K.conj().T).max() < 1e-12
        return K

    def whole(self, M, c=0., k=(0, 0, 0)):
        C = sp.kron(sp.diags(self.M0 * self.side(c)), sp.identity(2)); D = self.D(M, k); return sp.bmat([[C, D.conj().T], [D, -C]], format="csr")

    def least(self, M, c=0., k=(0, 0, 0), want=2, tol=1e-10):
        """The sizes of the lowest levels, any place, any share."""
        H = self.whole(M, c, k); g = np.random.default_rng(0); v0 = g.normal(size=H.shape[0]) + 1j * g.normal(size=H.shape[0])
        e = eigsh(LinearOperator(H.shape, matvec=lambda v: H @ (H @ v), dtype=complex), want, which="SA", ncv=50, v0=v0, tol=tol, maxiter=6000, return_eigenvectors=False)
        return np.sqrt(np.clip(np.sort(e), 0, None)) * self.R


def setting(m, part, strength=.5):
    s = Turned(m, strength); weight = lambda M: float(nearest(s.even(M), 2)[0][0] * s.R)
    if part:                                                                                     # a third of the sweep of the dial
        dial = np.linspace(-.4, .4, 33)[part - 1::3]; return {"dial, v/a": dial.tolist(), "level nearest nought among the even waves, v/R": [weight(M) for M in dial]}
    x = [-.13, -.10]; y = [weight(M) for M in x]
    for _ in range(12):
        x.append(x[-1] - y[-1] * (x[-1] - x[-2]) / (y[-1] - y[-2])); y.append(weight(x[-1]))
        if abs(y[-1]) < 1e-6: break
    M = x[-1]; K = s.even(M); e, u = nearest(K, 6); near = u[:, abs(e) * s.R < .5]; e2, _ = nearest(K, 4, near, 1); at0 = weight(0.); d = .02
    # the other half of the waves has the same levels with the other sign
    C = sp.kron(sp.diags(s.M0 * s.side(0.)), sp.identity(2)); odd, _ = nearest((C - s.Q2 @ s.D(M)).tocsr(), 4)
    return {"radius in grains": s.R, "strength": strength, "share": s.state(0.)[1], "setting of the dial, v/a": M, "dials tried": x, "weights there, v/R": y, "levels of the even waves nearest nought, v/R": (e * s.R).tolist(), "a second search at right angles to those found": (e2 * s.R).tolist(),
            "levels of the odd waves nearest nought, v/R": (odd * s.R).tolist(), "weight with the dial at nought, v/R": at0, "the same in v/a": at0 / s.R, "weight for each unit of the dial": (weight(M + d) - weight(M - d)) / (2 * d * s.R)}


def flat(strength=.5):
    """A ring of 64 planes with two flat walls, for waves that run square to the wall: walls along a cube face, a face diagonal and a body diagonal, set at eight places between two planes.
    The size of the wall's level falls to nought at the setting and grows again on the other side."""
    out = {}; n = 64; T = np.roll(np.eye(n), 1, 1); j = np.arange(n)
    for name, q in (("cube face", 1), ("face diagonal", 2), ("body diagonal", 3)):
        B = math.sqrt(q) * (T - T.T) / 2j

        def level(M, x0):
            near, far = (np.clip((j - x0 - c) / math.sqrt(q) * 2, -1, 1) for c in (n / 4, 3 * n / 4)); C = np.diag(strength * np.where(j < n / 2, near, -far)); A = M * np.eye(n) + q * (np.eye(n) - (T + T.T) / 2)
            return np.sort(abs(np.linalg.eigvalsh(np.block([[C, A - 1j * B], [A + 1j * B, -C]]))))
        size = lambda M, x0: float(level(M, x0)[:2].mean()); found = []
        for x0 in np.arange(8) / 8:
            grid = np.linspace(-1.2, .1, 53) * strength; i = int(np.argmin([size(M, x0) for M in grid])); a, b = grid[max(i - 1, 0)], grid[min(i + 1, 52)]
            for _ in range(28):
                p, r = a + (b - a) * .382, a + (b - a) * .618
                if size(p, x0) < size(r, x0): b = r
                else: a = p
            found.append(float(a + b) / 2)
        d = .02 * strength; out[name] = {"setting, v/a, mean over the wall's place": float(np.mean(found)), "at each place of the wall, eighths of a step": found, "level left there, wall's place 0": size(found[0], 0.), "the next levels": level(found[0], 0.)[4:8].tolist(), "level for each unit of the dial": (size(found[0] + d, 0.) + size(found[0] - d, 0.)) / 2 / d}
    return out


def start(m): return json.load(open(os.path.join(HERE, "setting_%d_0.json" % m)))["setting of the dial, v/a"]


def triangle(m):
    s = Turned(m); M = start(m); size = lambda d, c: float(s.least(M + d, c)[:2].mean()); c = {x: s.at_share(x) for x in (.47, .45)}; dial = {d: size(d, 0.) for d in (-.02, -.01, .01, .02)}; share = {x: size(0., c[x]) for x in c}; rows = []
    for x in c:
        for d in dial: w = size(d, c[x]); rows.append({"share": s.state(c[x])[1], "dial off by": d, "weight": w, "from the share alone": share[x], "from the dial alone": dial[d], "square over sum of squares": w * w / (share[x] ** 2 + dial[d] ** 2)})
    return {"radius in grains": s.R, "rows": rows, "weight for each unit of share": {str(x): share[x] / (.5 - s.state(c[x])[1]) for x in c}}


def legs(m):
    """Found after the lines were fixed: at each share the square of the weight against the dial. A parabola with the same width at every share is a right triangle whose second leg is read from the setting at that share."""
    s = Turned(m); M = start(m); d = np.array([-.02, -.01, 0., .01, .02]); out = []
    for x in (.5, .47, .45):
        c = s.at_share(x) if x != .5 else 0.; w = np.array([float(s.least(M + q, c)[:2].mean()) for q in d]); f = np.polyfit(d, w * w, 2); low = -f[1] / 2 / f[0]; least = float(np.polyval(f, low)); off = .5 - s.state(c)[1]
        out.append({"share": s.state(c)[1], "weights": w.tolist(), "setting moves by, v/a": float(low), "that over the square of the offset": float(low / off ** 2) if off > 1e-6 else None, "least weight, the leg from the share": math.sqrt(max(least, 0)), "the same for each unit of share": math.sqrt(max(least, 0)) / off if off > 1e-6 else None,
                    "weight for each unit of the dial": math.sqrt(f[0]) / s.R, "largest miss of the parabola over the square": float(max(abs(np.polyval(f, d) - w * w) / np.maximum(w * w, 1e-3)))})
    return {"radius in grains": s.R, "by share": out}


def zone(m, q, part, of):
    """The lowest level on a grid of q x q x q places further than 0.4/R from the middle, at equal shares and at the setting."""
    s = Turned(m); M = start(m); A = m * np.array([[1, 1, 0], [1, 0, 1], [0, 1, 1.]]); B = 2 * math.pi * np.linalg.inv(A).T; sh = np.array(list(itertools.product((-2, -1, 0, 1, 2), repeat=3))) @ B; seen, out = set(), []
    for v in itertools.product(range(q), repeat=3):
        if tuple((-x) % q for x in v) in seen: continue                                          # a place and its opposite have the same levels
        seen.add(v); k = (np.array(v) / q) @ B; far = float(np.sqrt(((k - sh) ** 2).sum(1)).min()) * s.R
        if far > .4: out.append((k, far, v))
    low = [[float(s.least(M, 0., k, tol=1e-6)[0]), far, list(v)] for k, far, v in out[part::of]]; return {"radius in grains": s.R, "places": len(low), "least": sorted(low)[:6]}


def speed(m):
    s = Turned(m); M = start(m); return {"radius in grains": s.R, "top speed along cube axis, face diagonal, body diagonal, over v": [float(s.least(M, 0., .1 / s.R * np.array(d) / np.linalg.norm(d))[0] / .1) for d in ([1, 0, 0], [1, 1, 0], [1, 1, 1])]}


def count(m):
    """All levels of the even waves at both ends of the sweep: how many lie below nought. Small sizes only."""
    s = Turned(m); n = {str(M): int((np.linalg.eigvalsh(s.even(M).toarray()) < 0).sum()) for M in (-.4, .4)}; return {"radius in grains": s.R, "even waves": 2 * s.N, "below nought at the two ends of the dial": n}


def sea():
    """The energy of the half-full sea of a voxel's state, which is the gap's too, for each cell of the grain, against the dial; and its slope at the setting."""
    out = {}; n = 96; p = (np.arange(n) + .5) * 2 * math.pi / n; x, y, z = np.meshgrid(p, p, p, indexing="ij"); s2 = np.sin(x) ** 2 + np.sin(y) ** 2 + np.sin(z) ** 2; w = 3 - np.cos(x) - np.cos(y) - np.cos(z)
    E = lambda M, m: float(-2 * np.sqrt(s2 + (w + M) ** 2 + m * m).mean())
    for name, m in (("voxel or gap, strength one half", .5), ("no states at all", 0.)): out[name] = {"dial": [-.4, -.3, -.2, -.13, -.1, 0., .1, .2], "energy, v/a": [E(M, m) for M in (-.4, -.3, -.2, -.13, -.1, 0., .1, .2)], "slope at -0.13": (E(-.12, m) - E(-.14, m)) / .02}
    out["voxel less gap"] = E(-.13, .5) - E(-.13, -.5); return out


if __name__ == "__main__":
    a = sys.argv[1:]; r = globals()[a[0]](*[float(x) if "." in x else int(x) for x in a[1:]])
    json.dump(r, open(os.path.join(HERE, "_".join(a) + ".json"), "w"), indent=1); print("_".join(a), json.dumps(r)[:1800])
