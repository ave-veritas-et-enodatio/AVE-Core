"""Lines that change lanes on a contact. Usage: ln_work.py ring <swap rates> | ring | one | endless | over
ring: Q272; one: Q273; endless: Q274 and Q275 (the medium of the folder single/, sg_ends.py; the table weaker.json of the folder crowd/); over: Q276.
Energies in hbar v/a. A contact is told by which lanes are taken at each of its two mouths. Writes <argument>.json here."""
import itertools, json, math, os, sys, time
import numpy as np
from scipy.sparse.linalg import LinearOperator, eigsh
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [HERE, os.path.join(HERE, "..", "single")]
C0 = .733; U0, J0 = 4 * math.pi * C0 / 137.036, C0 * 137.036 / 4 / math.pi


def row(L): A = np.zeros((L, L)); i = np.arange(L - 1); A[i, i + 1] = A[i + 1, i] = -1; return A


def bundle(rings):
    p = [(a, b) for a in range(-rings, rings + 1) for b in range(-rings, rings + 1) if abs(a + b) <= rings]; return -np.array([[float((x[0] - y[0], x[1] - y[1]) in ((1, 0), (-1, 0), (0, 1), (0, -1), (1, -1), (-1, 1))) for y in p] for x in p])


def mouth(A, minus=True):
    """All ways to take n lanes at one mouth: the swaps among them, and what one more line in lane i does; a line that crosses others counts minus once for each."""
    L = len(A); sets = [list(itertools.combinations(range(L), n)) for n in range(L + 1)]; at = [{s: i for i, s in enumerate(q)} for q in sets]; swap, add = [], []
    for n in range(L + 1):
        T = np.zeros((len(sets[n]),) * 2)
        for s in sets[n]:
            for j in s:
                for i in range(L):
                    if A[i, j] and i not in s:
                        rest = [x for x in s if x != j]; sign = (-1) ** (sum(x < i for x in rest) + sum(x < j for x in rest)) if minus else 1; T[at[n][tuple(sorted(rest + [i]))], at[n][s]] += A[i, j] * sign
        swap.append(T)
    for n in range(L):
        P = np.zeros((L, len(sets[n + 1]), len(sets[n])))
        for s in sets[n]:
            for i in range(L):
                if i not in s: P[i, at[n + 1][tuple(sorted(s + (i,)))], at[n][s]] = (-1) ** sum(x < i for x in s) if minus else 1
        add.append(P)
    return swap, add


class Ring:
    """Four contacts round a ring, no ends on it: all hold the same number of lines. J: light's ring move, g: the swap rate, over: ease of going from lane i to lane j."""
    def __init__(self, L, over=None):
        self.L, S = L, L / 2; self.swap, add = mouth(row(L)); M = np.eye(L) if over is None else over; self.sizes = [len(t) for t in self.swap]
        self.top = np.trace(M) / 2 * math.sqrt((S + 1) / S); self.add = [np.einsum("ij,iac,jbd->abcd", M, p, p).reshape(p.shape[1] ** 2, p.shape[2] ** 2) / self.top for p in add]; self.cut = np.cumsum([0] + [z ** 8 for z in self.sizes]); self.size = int(self.cut[-1])

    def move(self, v, up):
        o = np.zeros_like(v)
        for n in range(self.L):
            a, b = (n, n + 1) if up else (n + 1, n); M = self.add[n] if up else self.add[n].T; x = v[self.cut[a]:self.cut[a + 1]]
            for c in range(4): x = np.einsum("ij,ajb->aib", M, x.reshape((self.sizes[b] ** 2) ** c, self.sizes[a] ** 2, (self.sizes[a] ** 2) ** (3 - c)), optimize=True).ravel()
            o[self.cut[b]:self.cut[b + 1]] += x
        return o

    def swaps(self, v):
        o = np.zeros_like(v)
        for n, z in enumerate(self.sizes):
            x = v[self.cut[n]:self.cut[n + 1]]; y = np.zeros_like(x)
            for m in range(8): y += np.einsum("ij,ajb->aib", self.swap[n], x.reshape(z ** m, z, -1), optimize=True).ravel()
            o[self.cut[n]:self.cut[n + 1]] = y
        return o

    def lowest(self, J, g, mu=0., v0=None):
        m = np.concatenate([np.full(z ** 8, n - self.L / 2) for n, z in enumerate(self.sizes)]); f = lambda v: -J / 2 * (self.move(v, 1) + self.move(v, 0)) + (g * self.swaps(v) if g else 0) - mu * m * v
        e, u = eigsh(LinearOperator((self.size,) * 2, matvec=lambda v: f(v.ravel()), dtype=float), 1, which="SA", tol=1e-8, v0=v0, ncv=24); u = u[:, 0]; return float(e[0]), float(u @ self.move(u, 1)), float(u ** 2 @ m), u


def sorted_ring(s, J, mu=0.):
    """The same without swaps, lanes of unequal strength s: each lane is taken or not."""
    L = len(s); S = L / 2; w = [[sum(1 << i for i in c) for c in itertools.combinations(range(L), n)] for n in range(L + 1)]; top = sum(s) / 2 * math.sqrt((S + 1) / S); add = []
    for n in range(L):
        P = np.zeros((len(w[n + 1]), len(w[n])))
        for j, x in enumerate(w[n]):
            for i in range(L):
                if not x >> i & 1: P[w[n + 1].index(x | 1 << i), j] = s[i] / top
        add.append(P)
    sz = [len(x) for x in w]; cut = np.cumsum([0] + [z ** 4 for z in sz]); m = np.concatenate([np.full(z ** 4, n - S) for n, z in enumerate(sz)])
    def f(v):
        v = v.ravel(); o = -mu * m * v
        for n in range(L):
            for a, b, M in ((n, n + 1, add[n]), (n + 1, n, add[n].T)):
                x = v[cut[a]:cut[a + 1]]
                for c in range(4): x = np.einsum("ij,ajb->aib", M, x.reshape(sz[b] ** c, sz[a], -1), optimize=True).ravel()
                o[cut[b]:cut[b + 1]] -= J / 2 * x
        return o
    e, u = eigsh(LinearOperator((cut[-1],) * 2, matvec=f, dtype=float), 1, which="SA", tol=1e-12, ncv=30, v0=np.ones(cut[-1])); return float(e[0]), float(u[:, 0] ** 2 @ m), float(u[:, 0] ** 2 @ m ** 2)


# ---------------------------------------------------------------- the sum: every spread-out lane a switch, pulled by light and biased by swaps

class Contact:
    def __init__(self, A): self.e = np.linalg.eigvalsh(A); self.N = len(A)
    def state(self, g, h):
        """For each pull h: strength s, energy of the swaps for both mouths, and how the number of lines answers a push."""
        h = np.atleast_1d(np.asarray(h, float))[:, None]; lo, hi = np.full(h.shape, -9 * g - 1.), np.full(h.shape, 9 * g + 1.)
        def filled(b): x = 2 * (g * self.e[None] - b); return .5 * (1 - x / np.sqrt(x * x + h * h + 1e-24))
        for _ in range(60): b = (lo + hi) / 2; more = filled(b).sum(1, keepdims=True) < self.N / 2; lo, hi = np.where(more, b, lo), np.where(more, hi, b)
        x = 2 * (g * self.e[None] - b); r = np.sqrt(x * x + h * h + 1e-24); return (h / r).mean(1), 2 * g * filled(b) @ self.e, (h * h / r ** 3).sum(1) / 2
    def curve(self, g, J, l, sea=lambda s: 0., N=None):
        """Least energy over all pulls; N lanes that need not be a whole number: every sum over lanes is taken N/lanes times."""
        k = (N or self.N) / self.N; H = np.concatenate([[0.], np.geomspace(1e-4, 4 * l * J / self.N / k, 1500)]); s, e, c = self.state(g, H); return H, s, k * e - J * s ** l + sea(s), k * c
    def least(self, g, J, l, sea=lambda s: 0., N=None): H, s, E, c = self.curve(g, J, l, sea, N); i = int(np.argmin(E)); return s[i], E[i], H[i], c[i]
    def limit(self, J, l, sea=lambda s: 0., hi=2.):
        lo = 0.
        while hi - lo > 1e-5 * (1 + J): m = (lo + hi) / 2; lo, hi = (m, hi) if self.least(m, J, l, sea)[0] >= .5 else (lo, m)
        return lo


def run_ring(gs=()):
    """One file for each swap rate; without a rate: gathers the files, and the sum for the same ring."""
    import glob
    if gs:
        R = Ring(4); v = np.random.default_rng(1).normal(size=R.size)
        for g in gs: e, x, _, _ = R.lowest(1., g, v0=v); json.dump([g, e, x], open(os.path.join(HERE, "ring_%g.json" % g), "w")); print(g, e, x, flush=True)
        return {}
    q = sorted(json.load(open(f)) for f in glob.glob(os.path.join(HERE, "ring_*.json"))); assert q[0][0] == 0; x = [[g, e, m / q[0][2]] for g, e, m in q]; i = next(i for i, y in enumerate(x) if y[2] < .5)
    return {"energy without swaps": q[0][1], "ring move without swaps": q[0][2], "scan": x, "half at g/J, between": [x[i - 1][0], x[i][0]], "the sum gives way at g/J": Contact(row(4)).limit(-q[0][1] / 4, 4), "the sum, strength to the fourth at": {g: Contact(row(4)).least(g, -q[0][1] / 4, 4)[0] ** 4 for g, _, _ in x if g}}


def run_one(L=8):
    out = {}
    for name, minus in (("minus", True), ("plus", False)):
        swap, add = mouth(row(L), minus); n = L // 2; a, b = np.linalg.eigh(swap[n])[1][:, 0], np.linalg.eigh(swap[n + 1])[1][:, 0]; x = np.einsum("iab,a,b->i", add[n], b, a); out[name] = {"strength of a further line": float(x @ x), "lane by lane": x.tolist(), "energies": [float(np.linalg.eigvalsh(swap[n])[0]), float(np.linalg.eigvalsh(swap[n + 1])[0])]}
    out["all lanes in step"] = math.sqrt(L / 2 * (L / 2 + 1)); return out


def jitter(points=40):
    k = (np.arange(points) + .5) * 2 * math.pi / points; s = 4 * np.sin(k / 2) ** 2; return float(np.sqrt(s[:, None, None] + s[:, None] + s).mean())


def run_endless():
    import sg_ends as sg
    k = jitter(); J = J0 - math.sqrt(U0 * J0) * k / 3; out = {"light's stiffness, and what is left of it": [J0, J], "limits": {}}; row40, b37 = Contact(row(40)), Contact(bundle(3)); q = (np.arange(8) + .5) * math.pi / 4; F = np.linspace(0, 1, 6); seas = {}
    for side, level in (("voxels", -.5), ("gaps", .5)):
        cost = sg.cost_for(sg.PLAIN, level); en = []
        for f in F:
            B = sg.pieces(dict(sg.PLAIN, slide=f, step=(f, f), pair=3. * f), "full"); en.append(np.mean([(lambda e: e[e < 0].sum())(np.linalg.eigvalsh(sg.at(B, np.array(p), cost))) for p in itertools.product(q, repeat=3)]) / 3)
        p = np.polyfit(F, np.array(en) - en[0], 5); seas[side] = p; out["energy of the filled sea for each contact, " + side] = dict(zip([round(float(f), 1) for f in F], (np.array(en) - en[0]).tolist()))
    for name, C in (("row of 40", row40), ("bundle of 37", b37)):
        g = C.limit(J, 4); a = C.least(g * .9995, J, 4); out["limits"][name] = {"alone": g, "strength just before": a[0], "pull just before": a[2], "still there as a state up to": None, "with the sea": {s: C.limit(J, 4, lambda x, p=p: np.polyval(p, x)) for s, p in seas.items()}}
        t = g
        while t < 3:                                                                        # up to where no least value with lanes in step is left
            H, s, E, _ = C.curve(t, J, 4)
            if not ((E[1:-1] < E[:-2]) & (E[1:-1] < E[2:]) & (s[1:-1] > .3)).any(): break
            t += .005
        out["limits"][name]["still there as a state up to"] = t
    out["other nets, row, by the same sum"] = {}
    for net, l, gg, N in (("four-port", 6, 4 / math.sqrt(3), 50), ("three-port", 10, 4 * math.sqrt(2), 64)): JJ = 137.036 / 4 / math.pi * C0 / gg; out["other nets, row, by the same sum"][net] = {"J, v/d": JJ, "lanes": N, "limit, v/d": Contact(row(N)).limit(JJ * J / J0, l)}
    W = json.load(open([p for p in (os.path.join(HERE, "weaker.json"), os.path.join(HERE, "..", "crowd", "weaker.json")) if os.path.exists(p)][0]))["moves weaker by f"]; w = sorted((x["f"], x["margin"]) for x in W); out["part way"] = {}
    for part in (.25, .5, .75, .95):
        g = part * out["limits"]["row of 40"]["alone"]; N, raw = 40., J; s0 = row40.least(g, J, 4)[0]
        for _ in range(80):                                                                 # both dials set anew: the stiffness and the store that long waves see stay those of 1/137
            s, _, h, chi = row40.least(g, raw, 4, N=N); raw *= (1 / s ** 4 * J / raw) ** .5; N *= (1 / chi / (4 * J / 20 ** 2)) ** .5
        out["part way"][str(part)] = {"g": g, "strength": s0, "lanes over those without swaps": N / 40, "stiffness over that without swaps": raw / J, "room before a second wave": float(np.interp(s0, [x[0] for x in w], [x[1] for x in w]))}
    return out


def run_over():
    r = .5; M = lambda L: r ** abs(np.subtract.outer(np.arange(L), np.arange(L))); out = {}
    R = Ring(3, M(3)); a = R.lowest(1., 0., v0=np.random.default_rng(1).normal(size=R.size))[0]; b = sorted_ring(np.linalg.eigvalsh(M(3)), 1.)[0]; out["three lanes: crossing lines, and sorted lanes of unequal strength"] = [a, b]
    for name, s in (("ease one half", np.linalg.eigvalsh(M(6))), ("equal lanes", np.ones(6))):
        d = .02; up, dn = sorted_ring(s, 1., d), sorted_ring(s, 1., -d); u = 1 / (4 * (up[1] - dn[1]) / (2 * d)); f = 4 / (s.sum() * (1 / s).sum()); out[name] = {"strengths": s.tolist(), "store": u, "formula": f, "ratio": u / f, "jitter": math.sqrt(sorted_ring(s, 1.)[2])}
    for L in (40, 50, 64): s = np.linalg.eigvalsh(M(L)); out["%d lanes, by the formula" % L] = {"count as, for 1/137": math.sqrt(s.sum() * (1 / s).sum()), "count as, for a further line": s.sum() ** 2 / (s ** 2).sum()}
    return out


if __name__ == "__main__":
    t0 = time.time(); r = {"ring": run_ring, "one": run_one, "endless": run_endless, "over": run_over}[sys.argv[1]](*[[float(x) for x in sys.argv[2:]]] if sys.argv[2:] else []); r["seconds"] = round(time.time() - t0, 1); sys.argv[2:] and sys.exit(); json.dump(r, open(os.path.join(HERE, sys.argv[1] + ".json"), "w"), indent=1); print(json.dumps(r)[:2500])
