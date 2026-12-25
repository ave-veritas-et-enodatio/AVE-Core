"""A second way for each line of Q745 to Q753 that has a figure in it, and for what was added after. Usage: ga_check.py <part>: spin, cube, hand or higgs"""
import itertools, json, math, sys
import numpy as np

HERE = lambda name: json.load(open(name))


def spin():
    """Q746: the pattern on a block of 6 x 6 x 6 grains in real space; the sums by another rule; the strong pull on a ring of four grains, worked exactly."""
    out = {}
    L, s = 6, [np.array([[0, 1], [1, 0]], complex), np.array([[0, -1j], [1j, 0]]), np.diag([1., -1]).astype(complex)]
    at = lambda *p: np.ravel_multi_index([q % L for q in p], (L,) * 3)
    H = np.zeros((2 * L ** 3,) * 2, complex); P = np.zeros_like(H)
    for p in itertools.product(range(L), repeat=3):
        i = at(*p)
        for a in range(3):
            q = list(p); q[a] += 1; j = at(*q)
            H[2 * j:2 * j + 2, 2 * i:2 * i + 2] += s[a] / 2j; H[2 * i:2 * i + 2, 2 * j:2 * j + 2] -= s[a] / 2j
            P[2 * i:2 * i + 2, 2 * i:2 * i + 2] += (-1) ** p[a] * s[a] / math.sqrt(3)
    k = np.sin(2 * math.pi * np.arange(L) / L) ** 2; net = np.add.outer(np.add.outer(k, k), k).ravel()
    out["pattern on a block, largest difference a grain"] = max(abs(np.minimum(np.linalg.eigvalsh(H + J / 4 * P), 0).sum() / L ** 3 + np.sqrt(net + J * J / 16).mean()) for J in (.5, 3., 12.))
    x, w = np.polynomial.legendre.leggauss(40); u = np.sin(math.pi / 4 * (x + 1)) ** 2; w = w / 2
    S2 = np.add.outer(np.add.outer(u, u), u).ravel(); W = np.multiply.outer(np.multiply.outer(w, w), w).ravel()
    V = np.linspace(0, 30, 60001)[1:]
    def equal(J):
        root = lambda c: float(W @ np.sqrt(S2 + c))
        from scipy.optimize import brentq
        f = lambda v: float(W @ (4 * v / np.sqrt(S2 + 4 * v * v))) - 2 * v / (.75 * J)
        v = brentq(f, 1e-3, 3 * J); return (root(4 * v * v) - v * v / (.75 * J) - root(0)) / (root(J * J / 16) - root(0))
    grid = np.linspace(1.5, 5, 71); e = [equal(J) for J in grid]
    out["most kinds for which one alone can come first"] = [max(e), float(grid[int(np.argmax(e))])]
    # one kind on a ring of four, H = sum over links of (1/2i) c+ sz c + h.c. and J S.s on each grain; ends are up or down, half full
    n = 4; modes = 8; states = [b for b in range(1 << modes) if bin(b).count("1") == 4]; place = {b: i for i, b in enumerate(states)}; dim = len(states) * 16
    def hop(b, to, fro):
        if not b >> fro & 1 or (b >> to & 1 and to != fro): return None
        c = b & ~(1 << fro); sign = bin(b & ((1 << fro) - 1)).count("1") + bin(c & ((1 << to) - 1)).count("1"); return c | 1 << to, (-1) ** sign
    K = np.zeros((len(states),) * 2, complex)
    for b, i in place.items():
        for g in range(n):
            for m, z in ((0, 1), (1, -1)):
                r = hop(b, 2 * ((g + 1) % n) + m, 2 * g + m)
                if r: K[place[r[0]], i] += z / 2j * r[1]; K[i, place[r[0]]] += -z / 2j * -1 * -1 * r[1]
    K = (K + K.conj().T) / 2
    pull = np.zeros((dim, dim), complex); half = [m / 2 for m in s]
    for g in range(n):
        for a in range(3):
            E = np.zeros((len(states),) * 2, complex)
            for b, i in place.items():
                for m1, m2 in itertools.product((0, 1), repeat=2):
                    if abs(half[a][m1, m2]) > 0:
                        r = hop(b, 2 * g + m1, 2 * g + m2)
                        if r: E[place[r[0]], i] += half[a][m1, m2] * r[1]
            pull += np.kron(E, np.kron(np.kron(np.eye(2 ** g), half[a]), np.eye(2 ** (n - 1 - g))))
    rows = {}
    for J in (10., 20., 40.):
        e0 = np.linalg.eigvalsh(np.kron(K, np.eye(16)) + J * pull)[0] / n
        rows[J] = [(e0 + .75 * J) * J, -.5 / 3]
    out["strong pull on a ring: J times what the hops gain, exact and - <s^2>/3"] = rows
    return out


def cube():
    """Q747 with ends that have places in a table of modes and signs by their order; Q748 by the ten kinds of states of a cube's double turns."""
    from scipy.sparse import dok_matrix
    links = [(i, i ^ 1 << a) for i in range(8) for a in range(3) if not i >> a & 1]
    out = {}
    def ends(kinds, counts, sign):
        """Every grain holds nothing or one end of some kind; a hop passes over the ends that stand between in the order of modes."""
        words = [w for w in itertools.product(range(kinds + 1), repeat=8) if all(w.count(k + 1) == c for k, c in enumerate(counts))]
        at = {w: i for i, w in enumerate(words)}; H = np.zeros((len(words),) * 2)
        for w, i in at.items():
            for a, b in links + [(b, a) for a, b in links]:
                if w[a] and not w[b]:
                    v = list(w); v[a], v[b] = 0, w[a]; lo, hi = sorted((a, b)); H[at[tuple(v)], i] -= (-1) ** sum(x > 0 for x in w[lo + 1:hi]) if sign < 0 else 1
        assert abs(H - H.T).max() == 0
        return float(np.linalg.eigvalsh(H)[0])
    out["plain, one, two and three kinds"] = [ends(1, [3], 1), ends(2, [2, 1], 1), ends(3, [1, 1, 1], 1)]
    out["twisted, one, two and three kinds"] = [ends(1, [3], -1), ends(2, [2, 1], -1), ends(3, [1, 1, 1], -1)]
    A = np.zeros((8, 8))
    for a, b in links: A[a, b] = A[b, a] = -1
    out["twisted, one kind, from the levels of one end"] = float(np.sort(np.linalg.eigvalsh(A))[:3].sum())
    # the kinds of state of the double turns of a cube: how many turns of each class, and their traces
    r = math.sqrt(2); size = [1, 1, 6, 8, 8, 6, 6, 12]                                                     # 1, -1, half turns about axes, +-120, quarter +-, half about edges
    even = {"A1": [1] * 8, "A2": [1, 1, 1, 1, 1, -1, -1, -1], "E": [2, 2, 2, -1, -1, 0, 0, 0], "T1": [3, 3, -1, 0, 0, 1, 1, -1], "T2": [3, 3, -1, 0, 0, -1, -1, 1]}
    half = [2, -2, 0, 1, -1, r, -r, 0]; count = lambda t, k: round(sum(n * a * b for n, a, b in zip(size, t, k)) / 48, 9)
    twisted = [24, -24, 0, 0, 0, 0, 0, 0]; plain = [24, 24, 0, 0, 0, 0, 0, 0]
    out["how often each kind of state comes: twisted end with a bare twist, plain end"] = {k: [count([a * b for a, b in zip(twisted, half)], t), count(plain, t)] for k, t in even.items()}
    saved = HERE("../minus/instep.json"); out["section 9CE's own run: in step at a cost of 2.9, at 3.1"] = [saved["2.9"]["kind"], saved["3.1"]["kind"]]
    return out


def hand():
    """Q750, Q751 and the top quark on a closed net of 64^3 waves, by differences of the whole energy, with the carriers' part from ../ground/gr_partner.py."""
    import os
    here = os.getcwd(); os.chdir("../ground"); sys.path.insert(0, "."); import gr_partner as g; os.chdir(here)
    k = np.sin(math.pi * (np.arange(64) + .5) / 64) ** 2; w2, often = np.unique((4 * np.add.outer(np.add.outer(k, k), k)).ravel().round(12), return_counts=True); g.OM, g.WT = w2, often / 64 ** 3
    a4, a2 = (HERE("../cable/strengths.json")["Q725"]["and at the second"][i] for i in (2, 1)); s4 = math.sqrt(4 * math.pi / a4); push = np.array([s4] * 15 + [math.sqrt(4 * math.pi / a2)] * 6)
    kind = lambda strand, hand, label: np.eye(16)[4 * strand + 2 * hand + label]
    line = lambda f: np.concatenate([f, 0 * f]); lift = lambda m2: float(g.WT @ (np.sqrt(g.OM + m2) - np.sqrt(g.OM)))
    top = HERE("higgs.json")["at the ground's scale"]["top quark's pull"]; out = {}
    for v in (.3, 1., 3.):
        MX2 = s4 ** 2 * v * v / 2; h = 1e-4; row = {}
        for name, k in (("neutral", (3, 0, 0)), ("phase", (0, 0, 0))):
            f = lambda a: math.sqrt(1 - a) * kind(3, 1, 0) + math.sqrt(a) * kind(*k)
            row[name] = math.sqrt((g.trembling(line(f(h)), push, v, False)[0] - g.trembling(line(f(0)), push, v, False)[0]) / h / v ** 2 / MX2)
        carriers = row["neutral"] ** 2 * MX2 * v * v
        ends = lambda y, parts: -2 * sum(c * (lift(x * (y * v) ** 2 * (1 - h)) + lift(x * (y * v) ** 2 * h) - lift(x * (y * v) ** 2)) for c, x in parts) / h
        from scipy.optimize import brentq
        row["limit for a bare twist, over the strands' strength"] = brentq(lambda y: carriers + ends(y, [(1, 1.)]), .1, 2) / s4
        row["top quark: pull at which the two are equal"] = brentq(lambda y: carriers + ends(y, [(3, 1.), (1, .75)]), .1, 2)
        row["with the top quark, weight squared over M_X^2"] = (carriers + ends(top, [(3, 1.), (1, .75)])) / MX2 / v ** 2
        two = math.sqrt(.5) * (kind(3, 1, 0) + kind(2, 1, 1)); e = lambda f, parts: g.trembling(line(f), push, v, False)[0] - 2 * sum(c * lift(x * (top * v) ** 2) for c, x in parts)
        row["two strands less one, energy a grain"] = e(two, [(7, .5), (1, .25)]) - e(kind(3, 1, 0), [(3, 1.), (1, .75)])
        out[v] = row
    return out


def higgs():
    """Q753 from published fits alone: Dunsky, Hall and Harigaya 2019, equation 37, and Buttazzo and others 2013, section 4.3; and my running put to that fit's own point."""
    import ga_higgs as r
    fit = lambda mt, a, mh: 12.3 + .2 * (-(mt - 172.5) / .1 + (a - .1192) / .0003 + (mh - 125.18) / .18)
    x = math.log10(r.SCALE)
    return {"Higgs particle asked for, GeV, from the fit": 125.18 + .18 * ((x - 12.3) / .2 + (r.MT - 172.5) / .1 - (r.AS - .1192) / .0003), "where the measured push vanishes, from the fit": fit(r.MT, r.AS, r.MH), "at the fit's own point: fit, mine with the last part, mine without": [12.3, r.vanishes(172.5, 125.18, .1192, part=True), r.vanishes(172.5, 125.18, .1192)], "from the 2013 fit, push nought": 9.5 + math.log10(2) + .7 * (r.MH - 125.15) - (r.MT - 173.34) + .3 * (r.AS - .1184) / .0007}


if __name__ == "__main__":
    part = sys.argv[1]
    out = {"spin": spin, "cube": cube, "hand": hand, "higgs": higgs}[part]()
    json.dump(out, open("check_%s.json" % part, "w"), indent=1)
    print(json.dumps(out, indent=1))
