"""Where do light's lines tie up? Lines Q1334 to Q1340.

The plain line has a store and a spring of its own and no loads. In units of U, the cost of one field line on a contact:
    H = 1/2 sum over contacts of n^2 - kappa sum over rings of cos(flux),   kappa = K/U.

Tied side: energy of the ground state over small groups of rings that hang together (numerical linked clusters), each group worked exactly.
Free side: the best even jitter (every ring a spring of its own strength, set by its own jitter), and the next order on top of it.
The edge is where the two energies are the same.

nets           the nets, their rings, and the shape factor in 1/alpha = 4 pi sqrt(K/U) x shape
edge NET       both energies and the edge, out/edge_NET.json
steps          the usual cubic net with a clock in steps, against the published 1.011
check          the cubic net with a smooth clock against published energies, and finer sets of waves, out/edge_check.json
sets N         N linked sets on the four-port net, pattern of closest packing, out/edge_sets_N.json
rest           what needs no net: the signs of the links, the line of loads, the odds of an accident, ohms and energies, out/edge_rest.json"""
import itertools, json, math, os, sys, time

os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np                                           # noqa: E402
from scipy.optimize import brentq                            # noqa: E402
from scipy.sparse import csr_matrix                          # noqa: E402
from scipy.sparse.linalg import eigsh                        # noqa: E402
from scipy.special import iv                                 # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))


# ---------------------------------------------------------------- the nets

def contacts_by_distance(cell, sites, lengths, tol=1e-6):
    """All contacts between sites whose distance is one of `lengths`. Each once, as (i, j, cell of j)."""
    out = []
    for i, a in enumerate(sites):
        for j, b in enumerate(sites):
            for n in itertools.product(range(-2, 3), repeat=3):
                v = b + np.array(n) @ cell - a
                r = np.linalg.norm(v)
                if any(abs(r - x) < tol for x in lengths) and (i, j, n) < (j, i, tuple(-x for x in n)):
                    out.append((i, j, n))
    return out


def rings_of(contacts, count, sizes):
    """All closed walks of the given sizes that visit no voxel twice, each once up to a shift by whole cells.
    A ring is a list of (contact, sign, cell in which the contact starts)."""
    leave = {i: [] for i in range(count)}
    for c, (i, j, n) in enumerate(contacts):
        leave[i].append((c, 1, j, n))
        leave[j].append((c, -1, i, tuple(-x for x in n)))
    found = {}
    top = max(sizes)

    def walk(path, seen, spots):
        i, at = spots[-1]
        for c, s, j, n in leave[i]:
            to = tuple(x + y for x, y in zip(at, n))
            start = at if s == 1 else to
            if (j, to) == spots[0]:
                if len(path) + 1 in sizes and len(path) >= 2 and not (path[-1][0] == c and path[-1][2] == start):
                    ring = path + [(c, s, start)]
                    keep(ring)
                continue
            if len(path) + 1 >= top or (j, to) in seen:
                continue
            walk(path + [(c, s, start)], seen | {(j, to)}, spots + [(j, to)])

    def keep(ring):
        best = None
        for shift in {r[2] for r in ring}:
            for turn in (1, -1):
                key = tuple(sorted((c, s * turn, tuple(x - y for x, y in zip(at, shift))) for c, s, at in ring))
                if best is None or key < best:
                    best = key
        found[best] = True

    for i in range(count):
        walk([], {(i, (0, 0, 0))}, [(i, (0, 0, 0))])
    return sorted(found)


def net(name):
    s = math.sqrt
    if name == "cubic":
        cell, sites, lengths, sizes = np.eye(3), np.zeros((1, 3)), [1.], (4,)
    elif name == "four":
        cell, sites, lengths, sizes = np.array([[0, .5, .5], [.5, 0, .5], [.5, .5, 0]]), np.array([[0, 0, 0], [.25, .25, .25]]), [s(3) / 4], (6,)
    elif name == "three":
        cell = np.array([[-.5, .5, .5], [.5, -.5, .5], [.5, .5, -.5]])
        sites, lengths, sizes = np.array([[1, 1, 1], [3, 7, 5], [7, 5, 3], [5, 3, 7]]) / 8, [s(2) / 4], (10,)
    elif name == "twelve":
        cell, sites, lengths, sizes = np.array([[0, .5, .5], [.5, 0, .5], [.5, .5, 0]]), np.zeros((1, 3)), [s(.5)], (3,)
    elif name in ("faces", "faces shaped"):
        cell, sites, lengths, sizes = np.array([[-.5, .5, .5], [.5, -.5, .5], [.5, .5, -.5]]), np.zeros((1, 3)), [s(3) / 2, 1.], (3,)
    elif name in ("seams", "seams shaped"):
        cell = np.array([[-.5, .5, .5], [.5, -.5, .5], [.5, .5, -.5]])
        sites, lengths, sizes = np.array([[2, 1, 0], [2, 3, 0], [0, 2, 1], [0, 2, 3], [1, 0, 2], [3, 0, 2]]) / 4, [s(2) / 4], (4, 6)
    contacts = contacts_by_distance(cell, sites, lengths)
    rings = rings_of(contacts, len(sites), sizes)
    long = np.array([np.linalg.norm(sites[j] + np.array(n) @ cell - sites[i]) for i, j, n in contacts])
    U, K = np.ones(len(contacts)), np.ones(len(rings))
    if name == "faces shaped":                               # store of a contact as face over length, spring of a ring as seam over the triangle it threads
        U = np.where(long < .95, 1., 3.)                     # six-sided faces .3248/.8660, four-sided .125/1: three to one. The seams are all alike
    if name == "seams shaped":                               # the seams are all alike. Spring of a face as the length of the contact through it over its area
        K = np.array([3. if len(r) == 4 else 1. for r in rings])
    ports = np.zeros(len(sites))
    for i, j, _ in contacts:
        ports[i] += 1
        ports[j] += 1
    return dict(name=name, cell=cell, sites=sites, contacts=contacts, rings=rings, long=long, U=U, K=K, ports=ports)


def curl(g, k):
    """Rings by contacts, for wave numbers k (n, 3) in units where a cell shift by n gives the phase k.n."""
    C = np.zeros((len(k), len(g["rings"]), len(g["contacts"])), complex)
    for r, ring in enumerate(g["rings"]):
        for c, s, at in ring:
            C[:, r, c] += s * np.exp(1j * (k @ np.array(at)))
    return C


def grid(n):
    x = 2 * math.pi * (np.arange(n) + .5) / n
    return np.stack(np.meshgrid(x, x, x, indexing="ij"), -1).reshape(-1, 3)


def shape(g, springs=None):
    """1/alpha = 4 pi sqrt(K/U) x shape, for slow long light, with U and K those of the first kind of contact and ring. `springs`: the springs that slow light
    meets, rings by rings, in place of the net's own."""
    V = abs(np.linalg.det(g["cell"]))
    n, U = len(g["contacts"]), g["U"]
    K = np.diag(g["K"]) if springs is None else springs
    # store: the least cost of an even flow D through the net. Flow per contact x, nothing piles up, sum of x r = V D
    R = np.array([g["sites"][j] + np.array(m) @ g["cell"] - g["sites"][i] for i, j, m in g["contacts"]])
    D = np.zeros((len(g["sites"]), n))
    for c, (i, j, m) in enumerate(g["contacts"]):
        D[i, c] += 1
        D[j, c] -= 1
    A = np.vstack([D, R.T])
    cost = []
    for a in range(3):
        b = np.zeros(A.shape[0])
        b[len(D) + a] = V
        # least 1/2 x U x under A x = b
        W = A / U
        x = (W.T @ np.linalg.lstsq(W @ A.T, b, rcond=None)[0])
        assert np.allclose(A @ x, b)
        cost.append((U * x * x).sum() / V)                   # = 1/epsilon
    inv = np.linalg.inv(g["cell"]) * 2 * math.pi
    speed = []
    for d in ((1, 0, 0), (0, 1, 0), (1, 1, 0), (1, 1, 1), (3, 1, 2)):
        d = np.array(d) / np.linalg.norm(d)
        q = 1e-3
        k = (g["cell"] @ (q * d))[None]
        C = curl(g, k)[0]
        M = np.sqrt(U)[:, None] * (C.conj().T @ K @ C) * np.sqrt(U)[None, :]
        e = np.linalg.eigvalsh(M)
        e = e[e > 1e-12]
        speed += [math.sqrt(x) / q for x in e[:2]]
    eps = 1 / np.array(cost)
    assert np.ptp(eps) < 1e-9 * eps[0] and np.ptp(speed) < 1e-4 * speed[0], (eps, speed)
    return float(eps[0] * np.mean(speed)), float(eps[0]), float(np.mean(speed))


# ---------------------------------------------------------------- the free side

class Free:
    """Even jitter with a spring of its own strength for each kind of ring, and the next order."""
    def __init__(self, g, n=8, sets=1):
        self.g, self.n, self.sets = g, n, sets
        self.C = curl(g, grid(n))
        sizes = [len(r) for r in g["rings"]]
        self.kind = np.array([sorted(set(sizes)).index(x) for x in sizes])
        self.lines = {1: 1, 2: 3, 3: 4}[sets]                # cosines in a ring's law, one for each shortest pair of charges
        self.nu = self.lines / sets

    def modes(self, spring):
        """Waves for ring springs `spring` (one for each ring), U as in the net."""
        rU = np.sqrt(self.g["U"])
        CU = self.C * rU[None, None, :]
        M = np.einsum("kra,r,krb->kab", CU.conj(), spring, CU, optimize=True)
        e, v = np.linalg.eigh(M)
        w = np.sqrt(np.maximum(e, 0))
        on = w > 1e-7 * w.max()
        b = np.einsum("kra,kam->krm", CU, v, optimize=True)  # flux through each ring for each wave
        return w, on, b

    def jitter(self, spring):
        w, on, b = self.modes(spring)
        x = np.where(on, 1 / (2 * np.where(on, w, 1)), 0)
        return np.einsum("krm,km->r", abs(b) ** 2, x) / len(w), w, on, b

    def solve(self, kappa):
        """Springs that fit their own jitter. None if there are none."""
        K = kappa * self.g["K"]
        s = self.nu * K * .8
        for _ in range(400):
            G = self.jitter(s)[0]
            new = self.nu * K * np.exp(-G / 2)
            if np.max(abs(new / s - 1)) < 1e-10:
                return new, G
            s = new
            if not np.isfinite(s).all() or (s < .02 * kappa * self.g["K"]).any():
                return None
        return s, G

    def energy(self, kappa, order=2):
        got = self.solve(kappa)
        if got is None:
            return None
        spring, G = got
        G, w, on, b = self.jitter(spring)
        N = self.sets
        kin = N * w.sum() / len(w) / 4                       # half of the zero-point energy sits in the lines
        e1 = kin - (self.lines / self.nu) * spring.sum()     # lines times kappa exp(-G/2) for each ring
        if order == 1:
            return e1, float(G.mean()), spring
        # next order: the pairs of rings, all beats
        cut, weight = np.polynomial.legendre.leggauss(20)
        t = (cut + 1) / 2
        top = w.max()
        tau, dt = 4 * t ** 2 / (1 - t) / top, weight / 2 * 4 * (2 * t * (1 - t) + t ** 2) / (1 - t) ** 2 / top
        n, R = self.n, len(spring)
        add = 0.
        x = np.where(on, 1 / (2 * np.where(on, w, 1)), 0)
        at = (np.arange(n) + n // 2) % n - n // 2            # cells counted from the middle, because the grid sits half a step off nought and far images change sign
        shift = np.exp(1j * math.pi / n * np.add.outer(np.add.outer(at, at), at))
        inside = 1. * np.logical_and.outer(np.logical_and.outer(at > -n / 2, at > -n / 2), at > -n / 2)[..., None, None]
        self.slow = np.diag(spring)
        for a, d in zip(tau, dt):
            g = np.einsum("krm,km,ksm->krs", b, x * np.exp(-w * a) * on, b.conj(), optimize=True).reshape(n, n, n, R, R)
            real = np.fft.ifftn(g, axes=(0, 1, 2)) * shift[..., None, None]
            real = real.real
            if N == 1:
                pair = np.outer(spring, spring) * 2 * d      # both signs of the time between the two. What an even flux through all rings adds to the springs
                self.slow = self.slow + np.diag((pair * (np.cosh(real) - 1 - real ** 2 / 2).sum((0, 1, 2))).sum(1)) - pair * ((np.sinh(real) - real) * inside).sum((0, 1, 2))
                self.slow = (self.slow + self.slow.T) / 2
                f = np.cosh(real) - 1 - real ** 2 / 2
            else:                                            # all pairs of the shortest charges, by the angle between them
                f = sum(m * (np.cosh(c * real) - 1 - (c * real) ** 2 / 2) for c, m in ANGLES[N])
            add -= d * np.einsum("r,s,xyzrs->", spring / self.nu, spring / self.nu, f)
        return e1 + add, float(G.mean()), spring


# cosines of the angles between the shortest charges, for pairs of cosine terms (ordered pairs)
ANGLES = {2: [(1., 3), (.5, 6)], 3: [(1., 4), (1 / 3, 12)]}


# ---------------------------------------------------------------- the tied side

def neighbors(g):
    """For each ring of the cell at nought: the rings (kind, cell) that share a contact with it."""
    by = {}
    for r, ring in enumerate(g["rings"]):
        for c, s, at in ring:
            by.setdefault(c, []).append((r, at, s))
    out = []
    for r, ring in enumerate(g["rings"]):
        near = set()
        for c, s, at in ring:
            for q, bt, _ in by[c]:
                off = tuple(x - y for x, y in zip(at, bt))
                if (q, off) != (r, (0, 0, 0)):
                    near.add((q, off))
        out.append(sorted(near))
    return out


def groups(g, most):
    """All groups of up to `most` rings that hang together, each once up to a shift by whole cells."""
    near = neighbors(g)
    shift = lambda grp, o: tuple(sorted((r, tuple(x - y for x, y in zip(at, o))) for r, at in grp))

    def first(grp):
        return min(shift(grp, at) for _, at in grp)

    level = [{first([(r, (0, 0, 0))]) for r in range(len(g["rings"]))}]
    for _ in range(most - 1):
        new = set()
        for grp in level[-1]:
            have = set(grp)
            for r, at in grp:
                for q, off in near[r]:
                    x = (q, tuple(a + b for a, b in zip(at, off)))
                    if x not in have:
                        new.add(first(list(grp) + [x]))
        level.append(new)
    return level


def rows(g, grp):
    """The group's rings as rows over the contacts they use."""
    where, out = {}, []
    for r, at in grp:
        row = {}
        for c, s, bt in g["rings"][r]:
            key = (c, tuple(x + y for x, y in zip(at, bt)))
            row[where.setdefault(key, len(where))] = s
        out.append(row)
    M = np.zeros((len(grp), len(where)))
    for i, row in enumerate(out):
        for j, s in row.items():
            M[i, j] = s
    U = np.zeros(len(where))
    for (c, _), j in where.items():
        U[j] = g["U"][c]
    return M, U, np.array([g["K"][r] for r, _ in grp])


NAMES = {}


def face(M, U, K):
    """A name that is the same for groups that differ only by order and by the sense in which a ring is run through."""
    G = (M * U) @ M.T
    raw = (G.tobytes(), K.tobytes())
    if raw not in NAMES:
        NAMES[raw] = _face(G, K)
    return NAMES[raw]


def _face(G, K):
    n, best = len(G), None
    for p in itertools.permutations(range(n)):
        H = G[np.ix_(p, p)]
        k = tuple(K[list(p)])
        for signs in itertools.product((1, -1), repeat=n - 1):
            z = np.array((1,) + signs)
            key = (k, tuple(np.round((H * z[:, None] * z[None, :])[np.triu_indices(n)], 9)))
            if best is None or key < best:
                best = key
    return best


class Block:
    """The states of a group of rings with nothing on its contacts to begin with, up to a highest energy. A state says how often each ring was gone round (by which charge).
    Where the rings shut in a pole place, going round all of them does nothing, so the last ring is then kept at nought."""
    def __init__(self, M, U, K, top, charges=None):
        G, steps = (np.eye(1), [np.array([1])]) if charges is None else charges
        dim, n = len(G), len(M)
        gram = np.kron((M * U) @ M.T, G)
        _, sv, vh = np.linalg.svd(M @ M.T)
        null = None
        if sv[-1] < 1e-9:
            assert n < 2 or sv[-2] > 1e-9
            null = vh[-1] / vh[-1][-1]
            assert np.allclose(null, np.round(null)) and np.allclose(abs(null), 1)
            null = np.round(null).astype(int)
        moves, strength = [], []
        for r in range(n):
            for s in steps:
                for sign in (1, -1):
                    m = np.zeros((n, dim), int)
                    m[r] = sign * s
                    if null is not None and r == n - 1:
                        m = -np.outer(null, sign * s)
                        m[r] = 0
                    moves.append(m.ravel())
                    strength.append(K[r])
        moves = np.array(moves)
        base = 25 ** np.arange(n * dim, dtype=np.int64)
        name = lambda x: ((x + 12) * base).sum(-1)
        assert n * dim <= 13
        cost = lambda x: np.einsum("...a,ab,...b->...", x, gram, x, optimize=True) / 2
        states = np.zeros((1, n * dim), np.int64)
        front = states
        keys = name(states)
        while len(front):
            y = (front[:, None, :] + moves[None]).reshape(-1, n * dim)
            y = y[cost(y) <= top + 1e-9]
            k, at = np.unique(name(y), return_index=True)
            fresh = ~np.isin(k, keys)
            front = y[at[fresh]]
            states = np.vstack([states, front])
            keys = np.concatenate([keys, k[fresh]])
        order = np.argsort(keys)
        sortd = keys[order]
        I, J, R = [], [], []
        for m, s in zip(moves, strength):
            y = name(states + m)
            at = np.searchsorted(sortd, y)
            at[at == len(sortd)] = 0
            hit = sortd[at] == y
            I.append(np.nonzero(hit)[0])
            J.append(order[at[hit]])
            R.append(np.full(hit.sum(), s))
        self.e = cost(states)
        self.hop = csr_matrix((-np.concatenate(R) / 2, (np.concatenate(I), np.concatenate(J))), shape=(len(states),) * 2)

    def ground(self, kappa):
        H = kappa * self.hop
        H = H + csr_matrix((self.e, (range(len(self.e)),) * 2), shape=H.shape)
        if H.shape[0] < 400:
            return float(np.linalg.eigvalsh(H.toarray())[0])
        return float(eigsh(H, k=1, which="SA", v0=np.exp(-self.e), tol=1e-10)[0][0])


def tied(g, kappas, most, top=20., charges=None, cap=None, closed=False):
    """Energy of the tied line for one cell, by groups of up to 1, 2, .. `most` rings. With `closed` only those groups of `most` rings are taken that hold a pole place
    shut in on all sides (they are what the last step mainly brings)."""
    level = groups(g, most)
    known, per = {}, []
    ladder = []
    total = np.zeros(len(kappas))
    weight = {}

    def parts(M, U, K):
        """The groups inside this one that hang together, but not itself."""
        n = len(M)
        A = abs(M) @ abs(M).T > 0
        for size in range(1, n):
            for pick in itertools.combinations(range(n), size):
                reach, todo = {pick[0]}, [pick[0]]
                while todo:
                    a = todo.pop()
                    for b in pick:
                        if b not in reach and A[a, b]:
                            reach.add(b)
                            todo.append(b)
                if len(reach) == size:
                    use = abs(M[list(pick)]).sum(0) > 0
                    yield M[list(pick)][:, use], U[use], K[list(pick)]

    for size, grps in enumerate(level, 1):
        tally = {}
        for grp in grps:
            M, U, K = rows(g, grp)
            f = face(M, U, K)
            if f not in tally:
                tally[f] = [0, M, U, K]
            tally[f][0] += 1
        if closed and size == most:
            tally = {f: x for f, x in tally.items() if np.linalg.matrix_rank(x[1]) < size}
        for f, (count, M, U, K) in tally.items():
            block = Block(M, U, K, top if cap is None else cap[size - 1], charges)
            e = np.array([block.ground(x) for x in kappas])
            for m, u, k in parts(M, U, K):
                e = e - weight[face(m, u, k)]
            weight[f] = e
            total = total + count * e
        per.append((size, len(grps), len(tally)))
        ladder.append(total.copy())
    return np.array(ladder), per


def cross(x, a, b):
    """Where two curves on the same points cross, by a smooth fit. The last crossing from b lower to a lower is taken."""
    from scipy.interpolate import CubicSpline
    d = CubicSpline(x, np.array(a) - np.array(b))
    for i in range(len(x) - 1):
        if d(x[i]) * d(x[i + 1]) < 0:
            return float(brentq(d, x[i], x[i + 1]))
    return None


def save(name, out):
    json.dump(out, open(os.path.join(HERE, "out", name + ".json"), "w"), indent=1)


NETS = ("cubic", "four", "three", "twelve", "faces", "faces shaped", "seams", "seams shaped")


def nets():
    out = {}
    for name in NETS:
        g = net(name)
        s = shape(g)
        near = neighbors(g)
        out[name] = {"voxels in a cell": len(g["sites"]), "ports": sorted(set(g["ports"].tolist())), "contacts": len(g["contacts"]), "rings": len(g["rings"]),
                     "ring sizes": sorted({len(r) for r in g["rings"]}), "pole places in a cell": len(g["sites"]) - len(g["contacts"]) + len(g["rings"]),
                     "rings that touch a ring": sorted({len(x) for x in near}), "shape": s[0], "store": s[1], "speed": s[2]}
        print(name, out[name], flush=True)
    save("edge_nets", out)


def edge(name, most=3, n=8, closed=0, lo=.3, hi=1.6, points=27, top=20.):
    clock = time.time()
    g = net(name)
    s = shape(g)[0]
    k = np.linspace(lo, hi, points) ** 2 / g["K"].mean()
    T, per = tied(g, k, most, top, closed=bool(closed))
    f = Free(g, n)
    F1 = [f.energy(x, 1) for x in k]
    F2 = [f.energy(x, 2) for x in k]
    ok = np.array([x is not None for x in F1])
    out = {"net": name, "shape": s, "kappa": k.tolist(), "groups (rings in a group, groups for a cell, kinds)": per, "tied": T.tolist(),
           "free, even jitter": [x and x[0] for x in F1], "free, next order": [x and x[0] for x in F2], "jitter of a ring": [x and x[1] for x in F1]}
    found = {}
    for label, F in (("even jitter", F1), ("next order", F2)):
        y = np.array([x[0] for x in F if x is not None])
        for m in range(1, most + 1):
            c = cross(k[ok], T[m - 1][ok], y)
            found["%s, groups up to %d" % (label, m)] = None if c is None else math.sqrt(c)
    out["edge, sqrt(K/U)"] = found
    last = found["next order, groups up to %d" % most]
    if last:
        spring, G = f.solve(last ** 2)
        out["at the edge"] = {"sqrt(K/U)": last, "1/alpha by small signals": 4 * math.pi * last * s, "jitter with K as given": float(f.jitter(last ** 2 * g["K"])[0].mean()),
                              "jitter, own springs": float(G.mean()), "K left of K": float((spring / (last ** 2 * g["K"])).mean()),
                              "1/alpha with the line's own noise": 4 * math.pi * shape(g, np.diag(spring))[0]}
        f.energy(last ** 2)
        out["at the edge"]["1/alpha with the line's own noise, next order"] = 4 * math.pi * shape(g, f.slow)[0]
    out["end of the free line, sqrt(K/U)"] = float(math.sqrt(k[ok][0])) if (~ok).any() else None
    out["seconds"] = round(time.time() - clock)
    save("edge_" + name.replace(" ", "_"), out)
    print(json.dumps({k: v for k, v in out.items() if k not in ("kappa", "tied", "free, even jitter", "free, next order", "jitter of a ring")}, indent=1), flush=True)


# the shortest charges of N linked sets whose angles repeat in the pattern of closest packing: six in the plane, eight in space, all of length one
CHARGES = {1: None, 2: (np.array([[1, .5], [.5, 1]]), [np.array(x) for x in ((1, 0), (0, 1), (1, -1))]),
           3: (np.eye(3) * 4 / 3 - 1 / 3, [np.array(x) for x in ((1, 0, 0), (0, 1, 0), (0, 0, 1), (1, 1, 1))])}
CAPS = {1: None, 2: [24., 20., 18., 16.], 3: [24., 18., 16., 13.]}                 # highest energy kept, for groups of 1, 2, 3, 4 rings
LIKE = {1: 1., 2: 4., 3: 9.}                                 # |sum of the N shortest repeats at 60 degrees|^2 over (2 pi)^2


def sets(N, name="four", most=2, n=8, closed=0, points=15):
    """N linked sets, all signs alike. The share of the light that moves all sets alike, against one set worked in the same way."""
    clock, g, s = time.time(), net(name), shape(net(name))[0]
    k = np.linspace(.45, 1.05, points) ** 2
    T, per = tied(g, k, most, 20., CHARGES[N], cap=CAPS[N], closed=bool(closed))
    f = Free(g, n, N)
    out = {"sets": N, "net": name, "kappa": k.tolist(), "groups": per, "tied": T.tolist()}
    for order in (1, 2):
        F = [f.energy(x, order) for x in k]
        ok = np.array([x is not None for x in F])
        y = np.array([x[0] for x in F if x is not None])
        out["free, order %d" % order] = [x and x[0] for x in F]
        for m in range(1, most + 1):
            c = cross(k[ok], T[m - 1][ok], y)
            if c is not None:
                stiff = math.sqrt(f.nu * c)
                out["edge, order %d, groups up to %d" % (order, m)] = {"kappa": c, "sqrt(spring/U)": stiff, "1/alpha of the light that moves all alike, small signals": 4 * math.pi * stiff * s * LIKE[N]}
    out["seconds"] = round(time.time() - clock)
    save("edge_sets_%d_%s" % (N, name), out)
    print(json.dumps({a: b for a, b in out.items() if a.startswith("edge") or a in ("sets", "groups", "seconds")}, indent=1), flush=True)


def steps(n=12):
    """The usual cubic net with a clock in steps: four directions alike, exp(b cos f) for every ring. Tied: the growth in tanh-like steps to the order of two cubes that share a ring."""
    x = 2 * math.pi * (np.arange(n) + .5) / n
    k = np.stack(np.meshgrid(x, x, x, x, indexing="ij"), -1).reshape(-1, 4)
    d = np.exp(1j * k) - 1
    k2 = (abs(d) ** 2).sum(1)
    C = np.zeros((len(k), 6, 4), complex)
    for i, (m, v) in enumerate(itertools.combinations(range(4), 2)):
        C[:, i, v] += d[:, m]
        C[:, i, m] -= d[:, v]
    G = np.einsum("kia,kja,k->kij", C, C.conj(), 1 / k2)
    assert np.allclose(G[:, range(6), range(6)].mean(0), .5)
    at = (np.arange(n) + n // 2) % n - n // 2
    line = np.exp(1j * math.pi / n * at)
    ok = 1. * (at > -n / 2)
    four = lambda y: np.einsum("a,b,c,d->abcd", y, y, y, y)[..., None, None]
    Gx = (np.fft.ifftn(G.reshape(n, n, n, n, 6, 6), axes=(0, 1, 2, 3)) * four(line)).real
    lnk = np.log(k2).mean()

    def spring(b):
        s = b * .8
        for _ in range(5000):
            new = b * math.exp(-1 / (4 * s))
            if abs(new / s - 1) < 1e-13:
                return new
            s = new
            if s < .2:
                return None

    def free(b, order=2):
        s = spring(b)
        g = Gx / s
        e = 6 * s - 1.5 * math.log(2 * math.pi) - 1.5 * math.log(s) - lnk + 1.5
        return e + (.5 * s * s * (np.cosh(g) - 1 - g * g / 2).sum() if order == 2 else 0)

    def slow(b):
        s = spring(b)
        g = Gx / s
        return s, s + s * s * (np.cosh(g) - 1 - g * g / 2).sum() / 6 - s * s * np.einsum("abcdii->", (np.sinh(g) - g) * four(ok)) / 6

    def tied(b, order):
        u, u2 = iv(1, b) / iv(0, b), iv(2, b) / iv(0, b)
        return 6 * math.log(iv(0, b)) + (8 * u ** 6 if order >= 6 else 0) + (72 * u ** 10 * (1 + u2) if order >= 10 else 0)

    out = {"published edge": 1.0111331, "published, one over the strength as slow light reads it": 4 * math.pi / 2.31, "grid": n}
    for o in (0, 6, 10):
        for q in (1, 2):
            out["edge, tied to order %d, free to order %d" % (o, q)] = brentq(lambda b: free(b, q) - tied(b, o), .75, 1.4)
    b = out["edge, tied to order 10, free to order 2"]
    s, r = slow(1.0111331)
    out["one over the strength at the published edge: small signals, line's own noise, next order"] = [4 * math.pi * y for y in (1.0111331, s, r)]
    save("edge_steps", out)
    print(json.dumps(out, indent=1), flush=True)


def plain(M, U, K, kappa, top):
    """Energy of a group of rings, by all fillings of its contacts that can be reached from none."""
    M = M.astype(int)
    states, front = {(0,) * M.shape[1]: 0}, [np.zeros(M.shape[1], int)]
    while front:
        new = []
        for x in front:
            for m in np.vstack([M, -M]):
                y = x + m
                if (U * y * y).sum() / 2 <= top and tuple(y) not in states:
                    states[tuple(y)] = len(states)
                    new.append(y)
        front = new
    H = np.zeros((len(states),) * 2)
    for x, i in states.items():
        H[i, i] = (U * np.square(x)).sum() / 2
        for m, k in zip(np.vstack([M, -M]), np.append(K, K)):
            j = states.get(tuple(np.array(x) + m))
            if j is not None:
                H[i, j] -= kappa * k / 2
    return float(np.linalg.eigvalsh(H)[0])


def check():
    """Published energies of the plain line on the cubic net, for each ring, with kappa (1 - cos f) for a ring: table 3 of arXiv:cond-mat/9411012, which takes them over from Hamer and
    Aydin 1991 (sampling) and from Aroca and Fort 1993 (loops)."""
    k = np.array([.2, .4, .6, .8, 1.])
    g = net("cubic")
    T = tied(g, k, 4)[0][-1] / 3 + k
    f = Free(g, 8)
    F = [f.energy(x) for x in k]
    out = {"kappa": k.tolist(), "published, sampling": [.1900, .3600, .5115, .6203, None], "published, loops": [.1900, .360, .51, .62, .71],
           "tied, groups up to 4": T.tolist(), "free, next order": [x and x[0] / 3 + y for x, y in zip(F, k)]}
    for name, top, sizes in (("cubic", .8269, (6, 8, 10, 12)), ("four", .8357, (8, 10, 12)), ("faces", .5717, (6, 8, 10)), ("seams", 1.2493, (6, 8, 10))):
        g = net(name)
        found = []
        for n in sizes:
            f = Free(g, n)
            e = f.energy(top ** 2)
            found.append([n, e[0], e[1], 4 * math.pi * shape(g, f.slow)[0]])
        out["finer sets of waves, " + name + ": waves a side, energy of a cell, jitter, one over the strength with the line's own noise"] = found
    # the groups that shut in a gap, by states named after what is on the contacts instead of after the rings
    far = 0.
    for name, size in (("four", 4), ("three", 3), ("faces", 4)):
        g = net(name)
        for grp in sorted(groups(g, size)[size - 1]):
            M, U, K = rows(g, grp)
            if np.linalg.matrix_rank(M) < size:
                break
        for x in (.5, .8):
            far = max(far, abs(plain(M, U, K, x, 16.) - Block(M, U, K, 16.).ground(x)))
    out["groups that shut in a gap, two ways, largest difference"] = far
    save("edge_check", out)
    print(json.dumps(out, indent=1), flush=True)


def rest():
    out = {}
    # the signs of the links. Three shortest repeats of the closest packing that make the whole pattern, and the square of their sum
    near = [np.array(v) for v in itertools.product((-1, 0, 1), repeat=3) if sum(abs(x) for x in v) == 2]
    tally = {}
    for a, b, c in itertools.combinations(near, 3):
        if abs(round(np.linalg.det(np.array([a, b, c])))) == 2:
            s = a + b + c
            tally[int(s @ s) // 2] = tally.get(int(s @ s) // 2, 0) + 1
    out["three linked sets: square of the sum over the square of one, and in how many choices"] = {str(x): tally[x] for x in sorted(tally)}
    # the line of loads: waves of unit charge at the edge, from the jitter of one wave at all beats (section 9TA) and the jitter a plain line has at its edge on the same net
    four = json.load(open(os.path.join(HERE, "out", "edge_four.json")))["at the edge"]
    mark = four["jitter with K as given"]
    fast = json.load(open(os.path.join(HERE, "out", "fast.json")))
    own = np.array(fast["own store, as a part of what the waves bring"])
    out["mark on four ports with a smooth clock"] = mark
    for part in ("tied part 1", "tied part 1.39"):
        w = np.array(fast[part]["jitter of one wave, all beats"]) / mark
        at = lambda v: float(np.exp(np.interp(math.log(v), np.log(w[::-1]), np.log(own[::-1]))))
        out["loads, " + part] = {"own store": own.tolist(), "waves at the edge": w.tolist(), "0.3 to 10 per cent, factor": float(w[2] / w[5]), "own store with 240 waves at the edge": at(240.),
                                 "waves at the edge with a store of 2 and 5 per cent": [float(np.exp(np.interp(math.log(v), np.log(own), np.log(w)))) for v in (.02, .05)]}
    # the odds of an accident: one over the strength at one set's edge, even on a log scale from 3 to 30
    def odds(low, high, multiples=(1, 3, 6), a=3., b=30.):
        parts = sorted((max(a, low / m), min(b, high / m)) for m in multiples)
        total, end = 0., 0.
        for x, y in parts:
            x = max(x, end)
            if y > x:
                total += math.log(y / x)
                end = y
        return total / math.log(b / a)
    out["odds of an accident, light"] = odds(94., 124.)
    out["odds of an accident, the paper's part of the charge"] = odds(55 * .9, 71 * 1.1)
    # how far it is
    slow = [4 * math.pi / 2.31, 5.0]
    out["ohms at the edge, as slow light reads it"] = [376.730 * 137.036 / x for x in slow]
    out["ohms at the voxel"] = [376.730 * 137.036 / x for x in (113.2, 111., 104.4)]
    out["ours over the edge"] = [[y / x for x in slow] for y in (104.4, 111., 113.2)]
    # what it costs to tie up one voxel's lines, in units of hbar c over the length of a contact
    g = net("four")
    f, s = Free(g, 8), shape(g)
    ratio = 111. / (4 * math.pi)                             # sqrt(K/U)
    long = g["long"][0]
    U = 1 / (s[2] / long * ratio)                            # light's speed sqrt(UK) x s[2] = 1, lengths in contacts
    K = ratio ** 2 * U
    rings, voxels = len(g["rings"]), len(g["sites"])
    noise = f.modes(ratio ** 2 * g["K"])[0]
    zero = U * noise.sum() / len(noise) / 2 / voxels
    out["our line, per voxel, in hbar c over a contact"] = {"U": U, "K": K, "rings": rings / voxels, "its own noise": zero, "all lines still (tied)": K * rings / voxels, "cost": K * rings / voxels - zero}
    joule = 1.054571817e-34 * 299792458.
    out["the same in joules, for contacts of 3.5e-29 m and of Planck's length"] = [out["our line, per voxel, in hbar c over a contact"]["cost"] * joule / x for x in (3.5e-29, 1.616255e-35)]
    # at the edge itself
    r2 = four["sqrt(K/U)"]
    U2 = 1 / (s[2] / long * r2 * math.sqrt(four["K left of K"]))
    e = f.energy(r2 ** 2)[0]
    out["at the edge, per voxel, in hbar c over a contact"] = {"U": U2, "K": r2 ** 2 * U2, "energy of either line above one with no noise": U2 * (e + r2 ** 2 * rings) / voxels,
                                                              "of it in the rings": U2 * r2 ** 2 * rings * (1 - four["K left of K"]) / voxels}
    save("edge_rest", out)
    print(json.dumps(out, indent=1), flush=True)


if __name__ == "__main__":
    task = sys.argv[1]
    if task == "nets":
        nets()
    elif task == "steps":
        steps(*[int(x) for x in sys.argv[2:3]])
    elif task == "check":
        check()
    elif task == "rest":
        rest()
    elif task == "sets":
        sets(int(sys.argv[2]), *sys.argv[3:4], *[int(x) for x in sys.argv[4:7]])
    elif task == "edge":
        edge(sys.argv[2].replace("_", " "), *[int(x) for x in sys.argv[3:6]])
