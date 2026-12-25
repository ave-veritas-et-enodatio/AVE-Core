"""Are light's field lines the pointer? Whole lines on the four ports of a voxel in place of the pointer of section 9CJ.

Usage: fl_run.py <command> [arguments] <folder for the output>
  pointer                 one voxel: the ways its lines can be odd or even, against the pointers of a right-handed and a left-handed voxel, for every order of the ports (Q1800)
  block                   the closed block of four with lines counted odd or even, against charges that exclude (Q1801)
  jitter <most>           a cage of ten voxels with light at its real strength, no charge moving: how much the number of lines on a contact jitters (Q1802)
  cage <still> <most>     two line ends on the cage beside light, for one choice of the two voxels on which the charges that balance them sit still: with the rule, without it, and charges
                          that exclude (Q1802). still: two numbers of voxels, such as 0,1. most: the most lines on a contact, either way
  light <loads>           light alone on the cage, with the rule in its ring currents and without, for so many random loads of lines from outside (Q1803)
  match <still> <most>    one line end on the cage: rule in the crossings and in light's ring currents, in neither, or in the crossings only (Q1803)
  search <reads> <seed> [charges=n] [light=x] [swap=s] [own=0]   one voxel with its four neighbors and ten charges: the best phases for a crossing, going downhill from random ones.
                          reads: full (the phases may depend on the number of lines at each port) or odd (only on whether it is odd or even) (Q1804, Q1805)
  strength                the same voxel with and without the rule, with the lines' own energy (Q1806)
  both <swap>             the same voxel with both rules, with one of them and with none: the one for crossings that reads the lines, and a voxel's own for two charges on it (added after)
Energies are in plain hops.

Lines. n lines run on a contact from the voxel of the first kind to that of the second. What a charge does that goes to the first voxel is to add one to n. The lines that leave a voxel of
the first kind are as many as its charges, counted from what sits still there; at a voxel of the second kind the same with the other sign.
The rule. A crossing counts minus if the lines at the ports that come before it, in a fixed order of the ports, are odd in number; so at each of the two voxels."""
import functools, itertools, math, os, sys
import numpy as np
import scipy.sparse as sp
from scipy.sparse.linalg import eigsh

HERE = os.path.dirname(os.path.abspath(__file__))
S = os.environ.get("AVE_SCRIPTS", os.path.join(HERE, ".."))
sys.path[:0] = [os.path.join(S, x) for x in ("halfunit", "onekind", "notch")]
from hu_run import STAR, Net, click  # noqa: E402
from nt_voxel import block, excluding, patterns  # noqa: E402
from ok_voxel import save, star_excluding  # noqa: E402

ALPHA = 1 / 137.035999
HOP = 0.5                                                                                           # one hop in units of (Planck's constant / 2 pi) c / d, if the electron's top speed is c: the speed is 2.0 hops times d (section 9CH)
SHAPE = 3 * math.sqrt(3) / 12                                                                       # 0.433, see `strengths`


def strengths(alpha=ALPHA):
    """What light costs on four ports, in hops: U/2 n^2 for n lines on a contact, K (1 - cos) for a phase through a ring of six. From light's speed and its strength: a field that is even
    in space sends 3v/2d lines per unit of field through a contact along it and as much flux through a ring across it, v = 8 d^3 / 3 sqrt(3) being the room of a voxel."""
    v = 8 / (3 * math.sqrt(3))
    lines, ring = 3 * v / 2, 4 / math.sqrt(3)                                                       # both are 2.309 d^2: the net of the rings is again a net of four ports
    assert abs(lines - ring) < 1e-12 and abs(2 * v * 3 / (4 * ring ** 2) - SHAPE) < 1e-12
    e2 = 4 * math.pi * alpha
    return SHAPE * e2 / HOP, SHAPE / e2 / HOP


def low(H, k=1, tol=1e-11, seed=5):
    """The lowest levels; and how far the lowest state found is from a true one."""
    if H.shape[0] <= 1200:
        w, x = np.linalg.eigh(H.toarray())
        return w[:k], x[:, 0]
    rng = np.random.default_rng(seed)
    v = rng.normal(size=H.shape[0]) + (1j * rng.normal(size=H.shape[0]) if np.iscomplexobj(H.data) else 0)
    w, x = eigsh(H, k=k, which="SA", v0=v, tol=tol, ncv=max(40, 4 * k))
    o = np.argsort(w)
    w, x = w[o], x[:, o]
    assert np.linalg.norm(H @ x[:, 0] - w[0] * x[:, 0]) < 1e-6
    return w, x[:, 0]


# ---------------------------------------------------------------- one voxel

def crossing_of_lines(order):
    """For each port the matrix on the sixteen ways in which four lines can be odd (1) or even (0): the port's line changes, with a minus if the lines before it are odd in number."""
    ways, out = list(itertools.product((0, 1), repeat=4)), []
    for k in range(4):
        L = np.zeros((16, 16))
        for i, n in enumerate(ways):
            to = tuple(x ^ (j == k) for j, x in enumerate(n))
            L[ways.index(to), i] = (-1) ** sum(n[j] for j in order[:order.index(k)])
        out.append(L)
    return out, np.array([sum(n) % 2 for n in ways])


def run_pointer(folder):
    """A renaming that takes one set of four matrices into another is found by averaging a random matrix over all products of the four."""
    def pointer(right):
        return [np.block([[np.zeros((4, 4)), click(k, right).T], [click(k, right), np.zeros((4, 4))]]) for k in range(4)]
    both = [np.block([[a, np.zeros((8, 8))], [np.zeros((8, 8)), b]]) for a, b in zip(pointer(True), pointer(False))]
    odd = np.array([0] * 4 + [1] * 4 + [0] * 4 + [1] * 4)
    twice = [np.block([[a, np.zeros((8, 8))], [np.zeros((8, 8)), a]]) for a in pointer(True)]
    subsets = [s for r in range(5) for s in itertools.combinations(range(4), r)]
    product = lambda W, s: functools.reduce(np.matmul, [W[k] for k in s], np.eye(16))
    rng, out = np.random.default_rng(7), {}
    def names(L, parity, G):
        A = rng.normal(size=(16, 16)) * (odd[:, None] == parity[None, :])
        M = sum(product(G, s) @ A @ product(L, s).T for s in subsets)
        u, w, v = np.linalg.svd(M)
        return u @ v, w
    far, wrong = [], []
    for order in itertools.permutations(range(4)):
        L, parity = crossing_of_lines(order)
        assert all((L[a] @ L[b] + L[b] @ L[a] == 0).all() for a, b in itertools.combinations(range(4), 2))
        R, w = names(L, parity, both)
        far.append(max(float(abs(R @ L[k] @ R.T - both[k]).max()) for k in range(4)) + float(abs(R @ np.diag(1 - 2 * parity) @ R.T - np.diag(1 - 2 * odd)).max()))
        _, w = names(L, parity, twice)
        wrong.append(int((w > 1e-9 * w[0]).sum()))
    L, parity = crossing_of_lines((0, 1, 2, 3))
    hand = np.diag(1 - 2 * parity) @ product(L, (0, 1, 2, 3))
    out["orders of the ports"] = len(far)
    out["largest difference between a crossing on the lines and the click on the two pointers, after renaming"] = max(far)
    out["how many of the sixteen ways could be matched with two right-handed pointers instead"] = max(wrong)
    out["ways that belong to one hand and to the other"] = [int(round((abs(np.linalg.eigvals(hand) - s) < 1e-9).sum())) for s in (1, -1)]
    save(folder, "pointer", out)


# ---------------------------------------------------------------- the closed block of four

ORDER = (0, 1, 2, 3)


def minus(lines, contacts, i):
    """The rule for a crossing of contact i, for whole columns of lines: the signs at its two voxels."""
    a, b, k = contacts[i]
    before = [j for j, (x, y, p) in enumerate(contacts) for v in (a, b) if v in (x, y) and ORDER.index(p) < ORDER.index(k)]
    return 1 - 2 * (sum((lines[j] for j in before), 0 * lines[0]) & 1)


def run_block(folder):
    contacts, V = block(4), 4
    C = len(contacts)
    every = np.array(list(itertools.product((0, 1), repeat=C))).T                                   # all ways in which eight lines can be odd or even
    at = np.array([sum(every[j] for j, c in enumerate(contacts) if v in c[:2]) & 1 for v in range(V)])
    weight = 1 << np.arange(C - 1, -1, -1)
    out = {}
    # room for one charge on a voxel, two charges
    for n in (2, 4):
        states = [(c, w) for c in itertools.combinations(range(V), n) for w in range(1 << C) if all(at[v, w] == (v in c) for v in range(V))]
        number, H = {s: i for i, s in enumerate(states)}, np.zeros((len(states),) * 2)
        for i, (a, b, _) in enumerate(contacts):
            sign = minus(every, contacts, i)
            for (c, w), j in number.items():
                if b in c and a not in c:
                    to = number[tuple(sorted(set(c) - {b} | {a})), w ^ int(weight[i])]
                    H[to, j] -= sign[w]
                    H[j, to] -= sign[w]
        other = np.sort(np.concatenate(list(excluding(contacts, V, n).values())))
        e = np.linalg.eigvalsh(H)
        out["room for one, %d charges" % n] = {"levels": len(e), "patterns of half turns": len(list(patterns(contacts, V))), "levels of charges that exclude, over all patterns": len(other), "largest difference": float(abs(e - other).max()) if len(e) == len(other) else None}
    # the voxel of section 9CH, eight charges
    net = Net(contacts, V, 8)
    fits = np.ones((net.size, 1 << C), bool)
    for v in range(V):
        fits &= (net.count[v][:, None] & 1) == at[v][None, :]
    number = np.where(fits.ravel(), np.cumsum(fits.ravel()) - 1, -1).reshape(fits.shape).astype(np.int32)
    size = int(fits.sum())
    rows, cols, data = [], [], []
    for i, p, q, to, f, amp in net.hops:
        sign, flipped = minus(every, contacts, i), np.arange(1 << C) ^ int(weight[i])
        s, w = np.nonzero(fits[f])
        r = number[to[s], flipped[w]]
        assert (r >= 0).all()
        rows.append(r)
        cols.append(number[f[s], w])
        data.append(amp[s] * sign[w])
    H = sp.csr_matrix((np.concatenate(data), (np.concatenate(rows), np.concatenate(cols))), shape=(size, size))
    H = H + H.conj().T + sp.diags(np.repeat(net.rest, fits.sum(1)))
    e, _ = low(H.tocsr(), k=1, tol=1e-9)
    out["the voxel of section 9CH, 8 charges"] = {"states": size, "states of the charges alone": net.size, "lowest level": float(e[0])}
    save(folder, "block", out)


# ---------------------------------------------------------------- the cage

NAMES = ["T%d" % i for i in range(4)] + ["E%d%d" % p for p in itertools.combinations(range(4), 2)]
CAGE = [(i, 4 + list(itertools.combinations(range(4), 2)).index(tuple(sorted((i, j)))), j) for i in range(4) for j in range(4) if j != i]     # voxel T_i leads by its port j to E_ij, and E_ij by its port j back to T_i
WAY_OUT = [(i, i) for i in range(4)] + [(4 + x, k) for x, p in enumerate(itertools.combinations(range(4), 2)) for k in range(4) if k not in p]                                     # voxel and port of the sixteen contacts that lead out


def ring(i, j, k):
    """The ring through T_i, E_ij, T_j, E_jk, T_k, E_ik: its contacts in order, and whether a charge that goes round takes a line off (it leaves a T) or puts one on."""
    e = lambda a, b: CAGE.index((a, 4 + list(itertools.combinations(range(4), 2)).index(tuple(sorted((a, b)))), b))
    return [(e(i, j), -1), (e(j, i), 1), (e(j, k), -1), (e(k, j), 1), (e(k, i), -1), (e(i, k), 1)]


RINGS = [ring(*t) for t in itertools.combinations(range(4), 3)]


def signs_at(lines, i, loads):
    """The rule for a crossing of contact i of the cage; loads: the lines on the contacts that lead out, by voxel and port."""
    a, b, k = CAGE[i]
    total = 0 * lines[0]
    for v in (a, b):
        total = total + sum((lines[j] for j, (x, y, p) in enumerate(CAGE) if v in (x, y) and ORDER.index(p) < ORDER.index(k)), 0 * lines[0])
        total = total + sum(m for (x, p), m in loads.items() if x == v and ORDER.index(p) < ORDER.index(k))
    return 1 - 2 * (total & 1)


class Cage:
    """All ways in which lines can run on the cage with at most so many on a contact, for given charges on its voxels."""

    def __init__(self, most, loads=None):
        self.most, self.loads, self.turn = most, loads or {}, np.zeros((4, 12), int)
        for r, contacts in enumerate(RINGS):
            for e, s in contacts:
                self.turn[r, e] = s
        T = np.zeros((10, 12), int)
        for e, (a, b, _) in enumerate(CAGE):
            T[a, e], T[b, e] = 1, 1
        self.meet = T
        steps = np.arange(2 * most + 1)
        grid = np.stack(np.meshgrid(steps, steps, steps, steps, indexing="ij"), -1).reshape(-1, 4)
        self.free = grid[grid.min(1) == 0] @ self.turn_signs()                                      # the four rings together, each once the same way round, change nothing

    def turn_signs(self):
        """The four rings' changes with the signs for which their sum is nought."""
        for s in itertools.product((1, -1), repeat=3):
            M = np.array([1, *s])[:, None] * self.turn
            if (M.sum(0) == 0).all():
                return M
        raise AssertionError

    def lines(self, begin):
        """All ways for lines that begin at each voxel in the given numbers, one row for each way and one column for each contact."""
        want = np.array([(1 if v < 4 else -1) * begin[v] - sum(m for (x, _), m in self.loads.items() if x == v) for v in range(10)])
        left, n, order, seen, tree = want.copy(), np.zeros(12, int), [0], {0}, []                    # one way, along a tree of the cage
        for v in order:
            for e, (a, b, _) in enumerate(CAGE):
                w = b if v == a else a
                if v in (a, b) and w not in seen:
                    seen.add(w)
                    order.append(w)
                    tree.append((e, v, w))
        for e, v, w in reversed(tree):
            n[e] = left[w]
            left[w] -= n[e]
            left[v] -= n[e]
        assert (left == 0).all() and (self.meet @ n == want).all(), "lines do not add up"
        middle = np.linalg.lstsq(self.meet, want, rcond=None)[0]                                    # then the way with the least lines, as nearly as whole numbers allow, and round the rings from there
        n = n + np.round(np.linalg.lstsq(self.turn[:3].T.astype(float), middle - n, rcond=None)[0]).astype(int) @ self.turn[:3]
        every = n + self.free
        return every[abs(every).max(1) <= self.most]


def whole_set(cage, begin):
    """All members, by going round rings until nothing new is found: a check of `lines`."""
    first = cage.lines(begin)
    seen, todo = {tuple(x) for x in first}, [tuple(x) for x in first]
    while todo:
        x = np.array(todo.pop())
        for r in range(4):
            for s in (1, -1):
                y = tuple(x + s * cage.turn[r])
                if max(map(abs, y)) <= cage.most and y not in seen:
                    seen.add(y)
                    todo.append(y)
    return seen


def code(n, most):
    """One number for a way to run lines."""
    out = np.zeros(n.shape[1], np.int64)
    for row in n:
        out = out * (2 * most + 3) + row + most + 1
    return out


def system(cage, ends, still, crossing_rule, ring_rule, exclude=False, alpha=ALPHA, together=True):
    """The matrix for line ends (numbers of voxels that hold one at the start; at most one on a voxel) beside light. still: where the charges sit that balance them.
    crossing_rule, ring_rule: whether the rule is in the crossings and in light's ring currents. exclude: charges count minus if they change places, which is put in by hand here."""
    U, K = strengths(alpha)
    n_ends = ends
    places = list(itertools.combinations(range(10), n_ends))
    parts, where, begin_at, total = [], {}, [], 0
    for c in places:
        begin = np.zeros(10, int)
        for v in c:
            begin[v] += 1
        for v in still:
            begin[v] -= 1
        L = cage.lines(begin).T
        key = code(L, cage.most)
        o = np.argsort(key)
        parts.append((L[:, o], key[o]))
        begin_at.append(total)
        total += L.shape[1]
    number = {c: i for i, c in enumerate(places)}
    rows, cols, data = [], [], []
    def find(i, L):
        key = code(L, cage.most)
        at = np.searchsorted(parts[i][1], key)
        ok = (abs(L).max(0) <= cage.most)
        at = np.minimum(at, len(parts[i][1]) - 1)
        assert (parts[i][1][at[ok]] == key[ok]).all()
        return ok, at
    rest = []
    for i, c in enumerate(places):
        L = parts[i][0]
        rest.append(U / 2 * (L ** 2).sum(0) + 4 * K)
        for r in RINGS:                                                                             # light's ring currents: what one charge does that goes round the ring
            n, sign = L.copy(), np.ones(L.shape[1])
            for e, s in reversed(r):
                if ring_rule:
                    sign = sign * signs_at(n, e, cage.loads)
                n[e] += s
            ok, at = find(i, n)
            rows.append(begin_at[i] + at[ok])
            cols.append(begin_at[i] + np.flatnonzero(ok))
            data.append(-K / 2 * sign[ok])
        for e, (a, b, _) in enumerate(CAGE):                                                        # a charge goes from the second voxel to the first
            if b in c and a not in c:
                to = tuple(sorted(set(c) - {b} | {a}))
                j = number[to]
                n = L.copy()
                sign = np.ones(L.shape[1])
                if crossing_rule:
                    sign = sign * signs_at(n, e, cage.loads)
                n[e] += 1
                ok, at = find(j, n)
                if exclude:
                    sign = sign * (-1) ** (sum(x < b for x in c) + sum(x < a for x in to))
                rows.append(begin_at[j] + at[ok])
                cols.append(begin_at[i] + np.flatnonzero(ok))
                data.append(-sign[ok])
    M = sp.csr_matrix((np.concatenate(data), (np.concatenate(rows), np.concatenate(cols))), shape=(total, total))
    return (M + M.T + sp.diags(np.concatenate(rest))).tocsr(), parts, begin_at, places


def bare(n_ends, exclude):
    """The same ends on the cage with no lines at all."""
    places = list(itertools.combinations(range(10), n_ends))
    number, H = {c: i for i, c in enumerate(places)}, np.zeros((len(places),) * 2)
    for c, i in number.items():
        for a, b, _ in CAGE:
            if b in c and a not in c:
                to = tuple(sorted(set(c) - {b} | {a}))
                sign = (-1) ** (sum(x < b for x in c) + sum(x < a for x in to)) if exclude else 1
                H[number[to], i] -= sign
                H[i, number[to]] -= sign
    return float(np.linalg.eigvalsh(H)[0])


def run_jitter(most, folder):
    cage = Cage(int(most))
    H, parts, _, _ = system(cage, 0, (), False, False)
    assert len(whole_set(cage, np.zeros(10, int))) == parts[0][0].shape[1]
    e, x = low(H, k=2)
    p = abs(x) ** 2
    lines = (parts[0][0] ** 2 @ p)
    U, K = strengths()
    save(folder, "jitter_" + most, {"a line's store U, in hops": U, "a ring's hold K, in hops": K, "most lines on a contact": int(most), "ways": H.shape[0], "lowest level": float(e[0]), "next": float(e[1]), "jitter by contact": np.sqrt(lines).tolist(),
                                   "by the simple sum for waves": math.sqrt(3 * math.sqrt(8) / 12 * math.sqrt(K / U) / 2)})


def run_cage(still, most, folder):
    cage, at = Cage(int(most)), tuple(map(int, still.split(",")))
    out = {"balancing charges on": [NAMES[v] for v in at], "most lines on a contact": int(most)}
    for name, how in (("plain ends, rule in crossings and rings", dict(crossing_rule=True, ring_rule=True)), ("charges that exclude, no rule", dict(crossing_rule=False, ring_rule=False, exclude=True)), ("plain ends, no rule", dict(crossing_rule=False, ring_rule=False))):
        H, *_ = system(cage, 2, at, **how)
        out["states"] = H.shape[0]
        out[name] = float(low(H)[0][0])
    out["rule against charges that exclude"] = out["plain ends, rule in crossings and rings"] - out["charges that exclude, no rule"]
    out["distance to plain ends"] = out["charges that exclude, no rule"] - out["plain ends, no rule"]
    out["without lines"] = {"exclude": bare(2, True), "plain": bare(2, False), "distance": bare(2, True) - bare(2, False)}
    out["distance with lines over distance without"] = out["distance to plain ends"] / out["without lines"]["distance"]
    save(folder, "cage_%s_%s" % (still.replace(",", "_"), most), out)


def run_light(loads, folder):
    rng, far, sizes, apart, unlike = np.random.default_rng(3), [], [], [], []
    for _ in range(int(loads)):
        while True:
            m = rng.integers(-2, 3, 16)
            if sum(m[:4]) == sum(m[4:]):                                                            # as many lines come in as go out
                break
        cage = Cage(4, dict(zip(WAY_OUT, m.tolist())))
        both = [system(cage, 0, (), False, rule)[0].toarray() for rule in (False, True)]
        levels = [np.linalg.eigvalsh(H) for H in both]
        unlike.append(float((both[0] * both[1] < 0).sum() / ((both[0] != 0).sum() - len(both[0]))))
        far.append(float(abs(levels[0] - levels[1]).max()))
        sizes.append(len(levels[0]))
        apart.append(float(levels[0][1] - levels[0][0]))
    save(folder, "light", {"loads": int(loads), "largest difference of any level": max(far), "share of light's steps that count minus with the rule": unlike, "levels for each load": sizes, "distance of the first two levels": apart})


def run_match(still, most, folder):
    cage, at = Cage(int(most)), (int(still),)
    out = {"balancing charge on": NAMES[at[0]], "most lines on a contact": int(most)}
    for name, a, b in (("rule in both", True, True), ("rule in neither", False, False), ("rule in the crossings only", True, False), ("rule in the rings only", False, True)):
        H, *_ = system(cage, 1, at, a, b)
        out["states"] = H.shape[0]
        out[name] = float(low(H)[0][0])
    out["higher by, if light's ring currents lack the rule"] = out["rule in the crossings only"] - out["rule in both"]
    out["one end without lines"] = bare(1, False)
    save(folder, "match_%s_%s" % (still, most), out)


# ---------------------------------------------------------------- one voxel with its four neighbors

class Star:
    """The middle voxel reads the lines at its four ports. A neighbor has one contact here, so the lines on it say how many charges it has."""

    def __init__(self, reads="full", n=10, U=0.0, swap=1.5, own=True):
        net = Net(STAR, 5, n, own=own, s=swap)
        self.size = net.size
        q = net.count[1:]                                                                           # charges on the neighbors; a neighbor of the second kind with q charges has 2 - q lines coming in
        self.lines = 2 - q
        self.rest = net.rest + U / 2 * (self.lines ** 2).sum(0)
        self.up = []
        base = 5 if reads == "full" else 2
        seen = q if reads == "full" else self.lines & 1
        name = sum(seen[j].astype(np.int64) * base ** j for j in range(4))
        self.name, self.base, self.labels = name, base, base ** 4
        for k in range(4):
            part = [h for h in net.hops if h[0] == k]
            to, f, amp = (np.concatenate([h[x] for h in part]) for x in (3, 4, 5))
            o = np.lexsort((f, to))
            to, f, amp = to[o], f[o], amp[o].astype(complex)
            start = np.searchsorted(to, np.arange(net.size + 1))
            A = sp.csr_matrix((amp, f, start), shape=(net.size,) * 2)
            back = sp.csr_matrix((np.arange(len(f)) + 1.0, f, start), shape=(net.size,) * 2).T.tocsr()     # where each entry sits in the matrix run backwards
            place = back.data.astype(np.int64) - 1
            B = sp.csr_matrix((amp[place].conj(), back.indices, back.indptr), shape=(net.size,) * 2)
            self.up.append((A, amp, name[f], to, f, B, place))

    def matrices(self, phase):
        out = []
        for k, (A, amp, label, _, _, B, place) in enumerate(self.up):
            data = amp * phase[k][label]
            out.append((sp.csr_matrix((data, A.indices, A.indptr), shape=A.shape), sp.csr_matrix((data[place].conj(), B.indices, B.indptr), shape=B.shape)))
        return out

    def relax(self, H, x, steps):
        basis, a, b = [x / np.linalg.norm(x)], [], []
        for _ in range(steps):
            y = self.apply(H, basis[-1])
            a.append(np.vdot(basis[-1], y).real)
            for _ in range(2):
                for v in basis:
                    y -= np.vdot(v, y) * v
            b.append(np.linalg.norm(y))
            if b[-1] < 1e-10:
                break
            basis.append(y / b[-1])
        w, u = np.linalg.eigh(np.diag(a) + np.diag(b[:len(a) - 1], 1) + np.diag(b[:len(a) - 1], -1))
        return sum(c * v for c, v in zip(u[:, 0], basis)), float(w[0]), float(b[-1] * abs(u[-1, 0]))

    def apply(self, H, x):
        y = self.rest * x
        for A, B in H:
            y += A @ x
            y += B @ x
        return y

    def lowest(self, phase, x=None, miss=1e-7):
        H = self.matrices(phase)
        x = np.random.default_rng(5).normal(size=self.size) * np.exp(-(self.rest - self.rest.min()) / 8) + 0j if x is None else x
        for _ in range(200):
            x, e, off = self.relax(H, x, 16)
            if off < miss:
                return e, x
        raise RuntimeError("not settled")

    def pull(self, x):
        out = np.zeros((4, self.labels), complex)
        for k, (_, amp, label, to, f, _, _) in enumerate(self.up):
            z = x[to].conj() * amp * x[f]
            out[k] = np.bincount(label, z.real, self.labels) + 1j * np.bincount(label, z.imag, self.labels)
        return out

    def rule(self):
        """The rule, as phases: minus if the lines at the ports before the one that is crossed are odd in number."""
        digits = np.array([np.arange(self.labels) // self.base ** j % self.base for j in range(4)])
        return np.array([(-1.0) ** (digits[:k].sum(0)) for k in range(4)]) + 0j

    def opposite(self, phase, x, chance=1e-4):
        """How far two crossings by different ports are from counting opposite in the two orders, over all ways in which the lines can stand that come up often enough; and how many squares
        of such ways there are."""
        often = np.bincount(self.name, abs(x) ** 2, self.labels)
        far, squares = 0.0, 0
        step = [self.base ** j for j in range(4)]
        for s in range(self.labels):
            d = [s // step[j] % self.base for j in range(4)]
            for k, l in itertools.combinations(range(4), 2):
                if self.base == 5:
                    if d[k] == 0 or d[l] == 0:
                        continue
                    a, b, ab = s - step[k], s - step[l], s - step[k] - step[l]                      # a charge that comes in by port k is taken from that neighbor
                else:
                    a, b = s ^ 0, s ^ 0
                    a = s + step[k] * (1 - 2 * d[k])
                    b = s + step[l] * (1 - 2 * d[l])
                    ab = a + step[l] * (1 - 2 * d[l])
                if min(often[[s, a, b, ab]]) > chance:
                    squares += 1
                    far = max(far, abs(phase[k][s] * phase[l][a] * np.conj(phase[l][s] * phase[k][b]) + 1))
        return float(far), squares


def best(pull, last):
    size = abs(pull)
    return np.where(size > 1e-14, -pull.conj() / np.maximum(size, 1e-300), last)


def descend(star, rng, most=4000):
    """As in section 9CJ: settle for a few steps, take the best phases, push them on along their last change. Returns the phases, the level, the state and the way down."""
    phase = np.exp(2j * math.pi * rng.uniform(size=(4, star.labels)))
    x = rng.normal(size=star.size) * np.exp(-(star.rest - star.rest.min()) / 8) + 0j
    last, t, plain, way = phase, 1.0, 0, []
    for _ in range(most):
        x, e, miss = star.relax(star.matrices(phase), x, 5)
        way.append(e)
        if plain > 4 and way[-5] - way[-1] < 1e-7 and miss < 1e-4:
            break
        plain = plain + 1 if plain in (1, 2, 3, 4) or len(way) > 5 and abs(way[-5] - way[-1]) < 1e-8 and miss < 1e-4 else 0
        t = 1.0 if plain or len(way) > 1 and way[-1] > way[-2] else t
        after = (1 + math.sqrt(1 + 4 * t * t)) / 2
        new = best(star.pull(x), phase)
        ahead = new + (0 if plain else (t - 1) / after) * (new - last)
        phase, last, t = ahead / np.maximum(abs(ahead), 1e-300), new, after
        phase = np.where(abs(phase) > .5, phase, 1)
    e, x = star.lowest(phase, x)
    return phase, e, x, way


def run_search(reads, seed, *rest):
    """The options are name=value: charges, light (137 times the strength of light, for the lines' own energy), swap, own (0: no rule of its own for two charges on one voxel)."""
    folder, options = rest[-1], dict(x.split("=") for x in rest[:-1])
    n, light, swap, own = int(options.get("charges", 10)), float(options.get("light", 0)), float(options.get("swap", 1.5)), options.get("own", "1") == "1"
    U = strengths(light * ALPHA)[0] if light else 0.0
    star = Star(reads, n, U, swap, own)
    phase, e, x, way = descend(star, np.random.default_rng(2000 + int(seed)))
    far, squares = star.opposite(phase, x)
    exact = Star(reads, n, U, swap) if not own else star
    base = exact.lowest(exact.rule())[0]                                                            # charges that exclude; without the lines' energy it is the sum of the lowest levels of one charge
    assert light or abs(base - star_excluding(s=swap, n=n)) < 1e-6
    out = {"reads": reads, "seed": int(seed), "charges": n, "137 times the strength of light, in the lines' own energy": light, "swap": swap, "own rule for two charges on a voxel": own,
           "phases that are free": int(sum(len(np.unique(u[2])) for u in star.up)), "rounds": len(way), "level": e, "above charges that exclude": e - base,
           "how far two crossings are from counting opposite": far, "ways of the lines checked for that": squares, "way down": way[::max(1, len(way) // 200)]}
    if not own:
        out["no phases at all"] = star.lowest(np.ones((4, star.labels), complex))[0]
    save(folder, "_".join(["search", reads, seed] + [x.replace("=", "") for x in rest[:-1]]), out)


def run_strength(folder):
    out = {}
    for name, alpha in (("none", 0.0), ("1/137", ALPHA), ("3/137", 3 * ALPHA), ("10/137", 10 * ALPHA), ("30/137", 30 * ALPHA), ("100/137", 100 * ALPHA)):
        U = strengths(alpha)[0] if alpha else 0.0
        star = Star("odd", 10, U)
        with_rule, x = star.lowest(star.rule())
        plain, y = star.lowest(np.ones((4, star.labels), complex))
        out[name] = {"a line's store U, in hops": U, "with the rule": with_rule, "without": plain, "the rule gains": plain - with_rule, "lines on a contact, root mean square, with the rule": float(math.sqrt((abs(x) ** 2 @ (star.lines ** 2).T).mean())),
                     "without the rule": float(math.sqrt((abs(y) ** 2 @ (star.lines ** 2).T).mean()))}
        print(name, out[name], flush=True)
    out["charges that exclude, no lines' energy"] = star_excluding()
    save(folder, "strength", out)


def run_both(swap, folder):
    out = {"swap": float(swap)}
    for own in (True, False):
        star = Star("odd", 10, 0.0, float(swap), own)
        for name, phase in (("crossings read the lines", star.rule()), ("crossings read nothing", np.ones((4, star.labels), complex))):
            out["%s, %s own rule" % (name, "with the" if own else "without the")] = star.lowest(phase)[0]
    save(folder, "both_" + swap, out)


if __name__ == "__main__":
    command, *rest = sys.argv[1:]
    globals()["run_" + command](*rest)
