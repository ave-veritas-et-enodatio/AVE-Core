"""Do equal top speeds fix 1/137? Usage: eq_work.py nets | rings | matter | sea <short|full> <voxels|gaps> <cost to the side of the balance> <points> [crowding of the points round nought] | speed <grains>
nets: Q260 and Q261; speed: Q262 (the net of the folder onemedium/, om_ends.py); sea: Q263 (the medium of the folder single/, sg_ends.py); rings: Q264; matter: Q265. Writes <arguments>.json here."""
import itertools, json, math, os, sys, time
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [HERE] + [os.path.join(HERE, "..", f) for f in ("onemedium", "single", "supply")]


# ---------------------------------------------------------------- the three nets: places, contacts, smallest rings

def net(name):
    """Cell edge, places in it, contacts (from place, to place, cell step, vector), length of the smallest ring; the contact length is 1."""
    fcc = [(0, 0, 0), (0, .5, .5), (.5, 0, .5), (.5, .5, 0)]
    if name == "cubic": a, P, n = 1., [(0, 0, 0)], 4
    elif name == "four-port": a, P, n = 4 / math.sqrt(3), fcc + [tuple(x + .25 for x in p) for p in fcc], 6
    else: a, n = 2 * math.sqrt(2), 10; P = [(1, 1, 1), (3, 7, 5), (7, 5, 3), (5, 3, 7)]; P = [tuple(x / 8 for x in p) for p in P] + [tuple((x / 8 + .5) % 1 for x in p) for p in P]
    P = np.array(P); C = []
    for i, j in itertools.product(range(len(P)), repeat=2):
        for s in itertools.product((-1, 0, 1), repeat=3):
            v = (P[j] + s - P[i]) * a
            if abs(np.linalg.norm(v) - 1) < 1e-9 and (i, j, s) < (j, i, tuple(-x for x in s)): C.append((i, j, s, v))
    return a, P, C, n


def rings(P, C, n):
    """All closed ways of n contacts that use no place twice, up to a shift by whole cells: lists of (contact, cell, direction)."""
    out = [[] for _ in P]
    for c, (i, j, s, v) in enumerate(C): out[i].append((c, j, s, 1)); out[j].append((c, i, tuple(-x for x in s), -1))
    found = {}
    def go(start, place, cell, way, seen):
        for c, j, s, w in out[place]:
            new = tuple(a + b for a, b in zip(cell, s)); home = cell if w > 0 else new                 # the cell in which the contact starts
            if len(way) == n - 1:
                if (j, new) == (start, (0, 0, 0)) and (c, home) != way[0][:2]:
                    ring = way + [(c, home, w)]; low = min(h for q, h, _ in ring if q == min(r[0] for r in ring))
                    key = frozenset((q, tuple(a - b for a, b in zip(h, low))) for q, h, _ in ring); found.setdefault(key, [(q, tuple(a - b for a, b in zip(h, low)), u) for q, h, u in ring])
            elif (j, new) not in seen and max(map(abs, new)) <= 3: go(start, j, new, way + [(c, home, w)], seen | {(j, new)})
    for p in range(len(P)): go(p, p, (0, 0, 0), [], {(p, (0, 0, 0))})
    return list(found.values())


def run_nets():
    r = {}
    for name, g in (("cubic", 1.), ("four-port", 4 / math.sqrt(3)), ("three-port", 4 * math.sqrt(2))):
        a, P, C, n = net(name); Q = rings(P, C, n); L = 4 if name == "cubic" else 3; cells = list(itertools.product(range(L), repeat=3)); at = {c: i for i, c in enumerate(cells)}; w = lambda c: at[tuple(x % L for x in c)]
        ends = np.zeros((len(P) * len(cells), len(C) * len(cells)), int); ring = np.zeros((len(C) * len(cells), len(Q) * len(cells)), int)
        for x in cells:
            for c, (i, j, s, v) in enumerate(C): ends[w(x) * len(P) + i, w(x) * len(C) + c] -= 1; ends[w(np.add(x, s)) * len(P) + j, w(x) * len(C) + c] += 1
            for q, way in enumerate(Q):
                for c, h, u in way: ring[w(np.add(x, h)) * len(C) + c, w(x) * len(Q) + q] += u
        k = .02 * np.array([.48, .36, .8]); E = np.zeros((len(P), len(C)), complex); Rg = np.zeros((len(C), len(Q)), complex); ph = lambda s: np.exp(1j * a * np.dot(k, s))
        for c, (i, j, s, v) in enumerate(C): E[i, c] -= 1; E[j, c] += ph(s).conj()
        for q, way in enumerate(Q):
            for c, h, u in way: Rg[c, q] += u * ph(h).conj()
        rate = np.sort(np.linalg.eigvalsh(Rg @ Rg.conj().T)); far = np.linalg.inv(E @ E.conj().T).real.diagonal().mean()   # light's rates squared over UJ; twice the energy of a charge wave over U
        two = rate[len(P):len(P) + 2] if name != "cubic" else rate[1:3]; kk = k @ k; speed = np.sqrt(two / kk); store = far * kk * a ** 3
        r[name] = {"places, contacts, rings in a cell": [len(P), len(C), len(Q)], "largest entry of places against rings": int(abs(ends @ ring).max()), "entries of one contact's move": sorted(ends[:, 0][ends[:, 0] != 0].tolist()),
                   "light's two speeds over d sqrt(UJ)": speed.tolist(), "formula": g, "next rate squared over the second": float(rate[len(P) + 2] / two[1]) if len(rate) > len(P) + 2 else None, "4 pi alpha over sqrt(U/J)": float(store / speed.mean())}
    return r


# ---------------------------------------------------------------- once round the smallest ring

def order_sum(n):
    """Sum over all orders of moving the n contacts of a ring of the product of one over the number of open pieces of line on the way."""
    from functools import lru_cache
    @lru_cache(None)
    def f(done):
        if done == (1 << n) - 1: return 1.
        pieces = sum(1 for i in range(n) if done >> i & 1 and not done >> (i - 1) % n & 1)
        return sum(f(done | 1 << i) for i in range(n) if not done >> i & 1) / (pieces if done else 1.)
    return f(0)


def run_rings():
    r = {}
    for name, n, ports, g, u in (("cubic", 4, 6, 1., 2.), ("four-port", 6, 4, 4 / math.sqrt(3), 4 / 3)):
        s = order_sum(n); J = 2 * s / 2 ** (n - 1) / ports ** (n - 1)                                 # each open piece has two ends at V; V = ports * t; the flip comes both ways round
        r[name] = {"sum over orders": s, "stiffness over the move at V = ports t": J, "one over the strength at equal speeds": 4 * math.pi * g * J / u, "for 1/137 the stiffness has to be, over the move": 137.036 * u / (4 * math.pi * g)}
    return r


def run_matter():
    lam = 197.3269804e-18 / 5e-28 / 1e0                                                              # GeV: hbar c over the spacing; hbar c = 0.1973 GeV fm
    kinds = [("electron", .000510999, 1, 1), ("muon", .1056584, 1, 1), ("tau", 1.77693, 1, 1)] + [(q, m, 4 / 9, 3) for q, m in (("up", .3), ("charm", 1.27), ("top", 172.6))] + [(q, m, 1 / 9, 3) for q, m in (("down", .3), ("strange", .5), ("bottom", 4.18))]
    part = {n: 2 / (3 * math.pi) * q2 * c * math.log(lam / m) for n, m, q2, c in kinds}; W = -7 / (2 * math.pi) * math.log(lam / 80.37); s = sum(part.values())
    return {"spacing as an energy, GeV": lam, "each": part, "kinds of whole charge": sum(q2 * c for _, _, q2, c in kinds), "without the W": s, "the W": W, "with the W": s + W}


# ---------------------------------------------------------------- all rings of the grain

def run_sea(keep, side, off, N, fine=0.):
    import sg_ends as sg
    from scipy.optimize import brentq
    B = sg.pieces(sg.PLAIN, keep); n = len(B[(0, 0, 0)]); half = n // 2; c0 = sg.cost_for(sg.PLAIN, 0.)
    if keep == "full": f = lambda c: np.linalg.eigvalsh(sg.at(B, (0, 0, 0), c))[half]; s = np.linspace(c0 - 3, c0 + 3, 1201); c0 = float(s[np.argmin([f(c) for c in s])])  # the balance by a search, since the formula is for the four lowest ways
    cost = c0 + (off if side == "gaps" else -off); th = (np.arange(N) + .5) * 2 * math.pi / N; ks = th - fine * np.sin(th); wt = 1 - fine * np.cos(th); wt = wt * N / wt.sum(); W2 = np.outer(wt, wt).ravel(); Z = np.kron(np.diag([1, -1]), np.eye(half)); out = {"balance at a cost of": c0, "cost": cost}
    ham = lambda K: sum(np.exp(-1j * (K @ np.array(d)))[:, None, None] * M for d, M in B.items()) + cost * Z
    X = {d: M for d, M in B.items() if d[0]}; slope = lambda K: sum((-1j * d[0]) * np.exp(-1j * (K @ np.array(d)))[:, None, None] * M for d, M in X.items()); bend = lambda K: sum(-np.exp(-1j * (K @ np.array(d)))[:, None, None] * M for d, M in X.items())
    qs = (.0, .5 * min(off, .4), 1. * min(off, .4)); push, volt, least = np.zeros(3), np.zeros(3), 9e9
    for kx, wx in zip(ks, wt):
        K = np.array([(kx, y, z) for y in ks for z in ks]); e, u = np.linalg.eigh(ham(K)); v, ev = u[:, :, :half], e[:, :half]; least = min(least, float(e[:, half].min())); J = slope(K); dia = np.einsum("k,kav,kab,kbv->", W2, v.conj(), bend(K), v, optimize=True).real
        assert ev.max() < 0 < e[:, half].min()
        for i, q in enumerate(qs):
            e2, u2 = np.linalg.eigh(ham(K + np.array([0, q, 0]))); c, ec = u2[:, :, half:], e2[:, half:]; ch = c.conj().transpose(0, 2, 1); den = ec[:, :, None] - ev[:, None, :]
            push[i] += wx * (dia - 2 * float(W2 @ (abs(ch @ (J @ v)) ** 2 / den).sum((1, 2)))); volt[i] += wx * 2 * float(W2 @ (abs(ch @ v) ** 2 / den).sum((1, 2)))
    push, volt = push / N ** 3, volt / N ** 3; two = lambda f: [4 * math.pi * (f[i] - f[0]) / qs[i] ** 2 for i in (1, 2)]; m, e = two(push), two(volt); line = lambda t: (4 * t[0] - t[1]) / 3
    out.update({"least level": least, "even push left over": float(push[0]), "store share": line(e), "stiffness share": line(m), "at the two wave numbers": [e, m], "speed of light fed by this sea alone, over v": math.sqrt(line(m) / line(e)) if line(m) > 0 else None})
    return out


def run_speed(R):
    import su_work as su
    at = lambda f, *o: next(p for p in [os.path.join(HERE, "..", x, f) for x in o] if os.path.exists(p)); f = at("a_%d.json" % (R if R in (5, 7) else 5), "onemed", "onemedium"); sh = json.load(open(f))["balance"]["share"]
    x = .025 / {5: 59.0, 6: 49., 7: 41.6}[R]
    if R == 6: x = su.root(R, sh, 0., x, want=.025, tol=2e-4)[0]
    w, l = su.weight(R, sh, stand=x); q = w.electron(); return {"share": sh, "weight, v/R": q["weight"], "top speed over v": q["speed between the four"]}


if __name__ == "__main__":
    t0 = time.time(); what, arg = sys.argv[1], sys.argv[2:]
    r = {"nets": run_nets, "rings": run_rings, "matter": run_matter}[what]() if what in ("nets", "rings", "matter") else run_sea(arg[0], arg[1], float(arg[2]), int(arg[3]), float(arg[4]) if len(arg) > 4 else 0.) if what == "sea" else run_speed(int(arg[0]))
    r["seconds"] = round(time.time() - t0, 1); json.dump(r, open(os.path.join(HERE, "_".join(sys.argv[1:]) + ".json"), "w"), indent=1); print(json.dumps(r))
