"""Offsets on Kelvin's foam, where neighbors that want to be out of step can not all have it, and the balanced set on the contacts of the four-port
net, where they never lock. Lines Q954 and Q955.

Voxels at the corners and middles of cubes (cube 1): 8 neighbors through six-sided walls, 6 through square ones. The pull between two of them is the
wall's share times the cosine of the offset. A lock comes where the largest value of the pull, over all wave numbers, reaches a mark; so that value
says how much an arrangement helps.

pull        Q954: the bound, the best offsets from chance starts on repeats of 2 and of 3 cubes a side, and the strip behind the strong edge.
contacts    Q955: the pull's four branches on the four-port net's contacts, and a leftover half that lives on them.
Writes out/foam_<task>.json."""
import itertools, json, math, os, sys, time

import numpy as np
from scipy.optimize import minimize

HERE = os.path.dirname(os.path.abspath(__file__))
NEAR = np.array([*itertools.product((-.5, .5), repeat=3), *np.eye(3), *-np.eye(3)])
SIX = 3 * 3 ** .5 / 2                                        # area of a six-sided wall over a square one
LAWS = {"all walls alike": (1., 1.), "by area": (SIX, 1.), "by area squared": (SIX ** 2, 1.)}
SPACING = 3 ** .5 / 2


class Block:
    """L^3 cubes that repeat: voxels, bonds and the pull's matrix for an offset on each voxel and a wave number q of the repeat."""

    def __init__(self, L, law):
        self.L, self.x = L, np.array([np.array(c) + o for c in itertools.product(range(L), repeat=3) for o in (np.zeros(3), .5 * np.ones(3))])
        find = {tuple(np.round(2 * x).astype(int) % (2 * L)): i for i, x in enumerate(self.x)}
        b = [(i, find[tuple(np.round(2 * (x + d)).astype(int) % (2 * L))], d, law[0] if k < 8 else law[1]) for i, x in enumerate(self.x) for k, d in enumerate(NEAR)]
        self.i, self.j, self.d, self.w = (np.array(c) for c in zip(*b))
        self.n = len(self.x)

    def matrix(self, c, q):
        M = np.zeros((self.n, self.n), complex)
        np.add.at(M, (self.i, self.j), self.w * c * np.exp(1j * self.d @ q))
        return M

    def top(self, c, q):
        return float(np.linalg.eigvalsh(self.matrix(c, q))[-1])


def best(block, rng, starts, qs, sharp=(4., 16.)):
    """Offsets with the smallest largest pull."""
    found = (9e9, None)
    phase = [np.exp(1j * block.d @ q) for q in qs]

    def value(a, beta):
        d = a[block.i] - a[block.j]
        lev, vec, total = [], [], 0.
        for f in phase:
            M = np.zeros((block.n, block.n), complex)
            np.add.at(M, (block.i, block.j), block.w * np.cos(d) * f)
            e, V = np.linalg.eigh(M)
            lev.append(e); vec.append(V)
        e = np.array(lev); m = e.max(); p = np.exp(beta * (e - m)); Z = p.sum(); g = np.zeros(block.n)
        for f, V, r in zip(phase, vec, p):
            keep = r > 1e-9
            rho = (V[:, keep] * r[keep]) @ V[:, keep].conj().T / Z
            t = (-np.sin(d) * block.w * f * rho[block.j, block.i]).real
            np.add.at(g, block.i, t); np.add.at(g, block.j, -t)
        return m + math.log(Z) / beta, g

    for _ in range(starts):
        a = rng.uniform(0, 2 * math.pi, block.n)
        for beta in sharp:
            a = minimize(value, a, args=(beta,), jac=True, method="L-BFGS-B", options={"maxiter": 150}).x
        c = np.cos(a[block.i] - a[block.j])
        t = max(block.top(c, q) for q in qs)
        if t < found[0]:
            found = (t, a)
    return found


def crest(block, c, tries=6, seed=0):
    """The largest pull over all wave numbers and how it bends there: kappa in spacings squared."""
    rng, g = np.random.default_rng(seed), 2 * math.pi / block.L
    q0 = [np.zeros(3), *(g * np.array(x) for x in itertools.product((0, .5), repeat=3)), *(g * rng.random((tries, 3)))]
    r = [minimize(lambda q: -block.top(c, q), q, method="Nelder-Mead", options={"xatol": 1e-4, "fatol": 1e-9}) for q in q0]
    r = min(r, key=lambda x: x.fun)
    h, t = .05, -r.fun
    bend = sum(block.top(c, r.x + h * u) + block.top(c, r.x - h * u) - 2 * t for u in np.eye(3)) / h ** 2 / 6
    return t, r.x, -bend / t / SPACING ** 2


def pull():
    out, rng = {}, np.random.default_rng(9)
    one = Block(1, (1., 1.))
    for name, law in LAWS.items():
        b1 = Block(1, law)
        x = np.stack(np.meshgrid(*[2 * math.pi * np.arange(24) / 24] * 3, indexing="ij"), -1).reshape(-1, 3)
        ones = np.ones(len(b1.i))
        plain = np.array([np.linalg.eigvalsh(b1.matrix(ones, q)) for q in x])
        most, least = float(plain.max()), float(plain.min())
        r = {"pull without offsets": most, "weakest": least, "bound, share left at least": (most + least) / 2 / most}
        arrange = {"no offsets": ones, "90 degrees between corners and middles": np.where(b1.i == b1.j, 1., 0.), "every wall wants the opposite": -ones}
        for a, c in arrange.items():
            t, q, k = crest(b1, c)
            r[a] = {"share left": t / most, "bend, spacings squared": k, "strip at 3 spacings, per cent": 100 * k / 18, "at": q.tolist()}
        for L, starts in ((2, 24), (3, 6)):
            b = Block(L, law)
            qs = [2 * math.pi / L * np.array(q) for q in ([0, 0, 0], [.5, .5, .5], [.5, 0, 0], [.5, .5, 0])] if L == 2 else [np.zeros(3), math.pi / L * np.ones(3)]
            t, a = best(b, rng, starts, qs)
            c = np.cos(a[b.i] - a[b.j])
            t, q, k = crest(b, c, 2)
            r[f"best offsets found, {b.n} voxels a repeat"] = {"share left": t / most, "bend, spacings squared": k, "strip at 3 spacings, per cent": 100 * k / 18, "offsets, degrees": np.round(np.degrees((a - a[0]) % (2 * math.pi)), 1).tolist()}
            print(name, L, r[f"best offsets found, {b.n} voxels a repeat"], flush=True)
        print(name, {k: v for k, v in r.items() if "best" not in k}, flush=True)
        out[name] = r
    return out


def contacts():
    from hd_free import Waves, draw
    import scipy.fft as sf
    N, a = 16, 4
    base = np.array([(0, 0, 0), (1, 1, 0), (1, 0, 1), (0, 1, 1)])
    fcc = np.array([(0, 0, 0), (2, 2, 0), (2, 0, 2), (0, 2, 2)])
    cells = a * np.array(list(itertools.product(range(N // a), repeat=3)))
    at = (cells[:, None, None] + fcc[None, :, None] + base[None, None]).reshape(-1, 3) % N
    find = {tuple(x): i for i, x in enumerate(at)}
    corner = (cells[:, None] + fcc[None]).reshape(-1, 3)
    # the four contacts of a voxel of either sort
    up = np.array([[find[tuple((c + b) % N)] for b in base] for c in corner])
    down = np.array([[find[tuple((c - b) % N)] for b in base] for c in corner])
    four = np.concatenate([up, down])
    assert np.all(np.bincount(four.ravel()) == 2)
    # the pull's branches: minus the sum over a voxel's other contacts
    rng, rows = np.random.default_rng(4), []
    for q in rng.uniform(-math.pi, math.pi, (4000, 3)):
        f = np.exp(1j * base @ q)
        rows.append(np.linalg.eigvalsh(-2 * (np.outer(f, f.conj())).real + 2 * np.eye(4)))
    rows = np.array(rows)
    out = {"branches of the pull, least and most": [[float(x.min()), float(x.max())] for x in rows.T]}
    def lowest(P):
        f = np.zeros((10, N, N, N))
        f[(slice(None), *at.T)] = P.T
        x = np.arange(N); x = np.minimum(x, N - x)
        g = np.exp(-2 * x ** 2 / 2)                           # nearest contacts are 2^(1/2) apart
        w = sf.rfftn(g[:, None, None] * g[None, :, None] * g[None, None])
        one = np.zeros((N, N, N)); one[tuple(at.T)] = 1
        smooth = lambda y: sf.irfftn(sf.rfftn(y, axes=(-3, -2, -1)) * w, s=(N,) * 3, axes=(-3, -2, -1))
        f = smooth(f) / smooth(one)
        return Waves(N, 1., [f]).lowest(rng) + (float(np.sqrt((f ** 2).sum(0).mean())),)
    for name in ("balanced", "by chance", "all alike"):
        P = draw(len(at), rng) if name != "all alike" else np.tile(np.eye(10)[0], (len(at), 1))
        if name == "balanced":
            for turn in range(20000):
                for group in (up, down):
                    P[group] -= P[group].mean(1, keepdims=True)
                P /= np.linalg.norm(P, axis=1)[:, None]
                if turn % 50 == 49 and np.linalg.norm(P[four].sum(1), axis=1).max() < 1e-6:
                    break
        low, steps, size = lowest(P)
        out[name] = {"largest sum round a voxel": float(np.linalg.norm(P[four].sum(1), axis=1).max()), "mean length of the grip that the wave feels": size, "lowest level over D at D = v per hop": low}
        print(name, out[name], steps, flush=True)
    print(out["branches of the pull, least and most"])
    return out


if __name__ == "__main__":
    task, start = sys.argv[1], time.time()
    out = {"found": {"pull": pull, "contacts": contacts}[task](), "seconds": 0}
    out["seconds"] = round(time.time() - start, 1)
    json.dump(out, open(os.path.join(HERE, "out", f"foam_{task}.json"), "w"), indent=1)
    print(out["seconds"], "s")
