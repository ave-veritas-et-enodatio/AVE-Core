"""One kind of voxel with four fixed ports that turns a third of a turn when a charge crosses and can hold up to four charges: what a vacuum of them does.

Usage: ok_voxel.py <command> [arguments] <folder for the output>
  levels                  the closed block of 4: all levels of one and two charges and the lowest of eight, against those of charges that exclude (Q462)
  still                   the same block with eight charges if none, or only some, of its voxels turn (Q463)
  bound <store> <swap>    a strict floor under the endless net if no voxel turns (added after the lines were fixed); with the word neither: and has no rule of its own
  gain <store>            what the star gains by turning at other stores and swaps (added)
  places                  the same with plain hops only and one to four places on a voxel (added)
  rule <star or block>    with and without the voxel's own rule, with and without turning (added)
  inner                   a second seat that turns by the place a charge takes, instead of the voxel's own rule (added)
  star <units> <degrees>  one voxel with its four neighbors and ten charges; units of turning on the middle seat, 0 if it does not turn (Q463 to Q465)
  together <degrees>      the closed block of 4 with eight charges if all of its voxels turn by this angle (added)
  even                    the eight even patterns of half turns through the six-rings of the endless net (Q466)
  random <part>           25 random patterns of half turns on 432 voxels, for part 0 to 3 (Q466)
  flip                    one contact of the endless net flipped (Q466)
  ceiling                 the swap at which the rings stop coming to rest at the balance (Q467)
  string <store> <cells>  the waves along two straight strings, half the cells across apart (Q468)
  weigh <store> <cells>   what such a string costs for its length (added); a third number gives another swap
  zone <swap>             where filled and empty levels meet at the balance (Q469)
  counts                  how often a voxel of the endless vacuum holds 0 to 4 charges at the balance, and on the block of 4 by both ways (added)
  cut <store>             the levels of the net along three straight cuts, for the picture (added)
  phase <store>           what half a turn of phase across a closed block costs (Q469)
  step                    voxels with their own rule that do not turn: best product states, and light's rest rate (Q470)
  anyhow                  the same with every voxel of a larger block free (a check, added)
Energies are in units of the plain hop. The store is M, the swap is s; where nothing is said M = 4 (the balance) and s = 1.5.

A voxel has four places for a charge: two patterns (plain, turned) times two half units (up, down). Charges on one voxel count minus if they change places; that is
the voxel's own rule. Operators of different voxels are multiplied as plain parts, so no sign is put on anything that happens between voxels. When a
charge crosses a contact, the seat of each of the two voxels is turned about that contact by one notch: right if its count becomes odd, left if even."""
import itertools, json, math, os, sys
import numpy as np
import scipy.sparse as sp
from scipy.optimize import brentq, minimize
from scipy.sparse.linalg import LinearOperator, eigsh

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "notch"))
from nt_voxel import PORTS, at_places, block, patterns, turned  # noqa: E402

BALANCE, SWAP = 4.0, 1.5
ONE = np.eye(2, dtype=complex)
SIGMA = np.array([[[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]]], complex)
ALPHA = 1 / 137.035999


def along(c):
    """The half unit read along a direction."""
    return np.tensordot(c, SIGMA, 1)


def crossing(k, s):
    """What a charge does when it goes to a voxel of the first kind through its port k: keep its pattern, or swap it steered by its half unit."""
    return np.kron(np.diag([-1, 1]), ONE) + 1j * s * np.kron([[0, 1], [1, 0]], along(PORTS[k]))


STORE = np.array([1, 1, -1, -1.0])


# ---------------------------------------------------------------- charges on voxels, counted one by one

class Voxels:
    """n charges on V voxels; `seats` gives the units of turning of every voxel, 0 for one that does not turn. The seats of all voxels form the last index.
    own: whether charges on one voxel count minus if they change places. Without that rule the places have to be named: up and down are read along `axis`."""

    def __init__(self, contacts, seats, n, M=BALANCE, s=SWAP, degrees=120.0, own=True, axis=(0, 0, 1)):
        V = len(seats)
        every = np.arange(1 << 4 * V, dtype=np.int64)
        count = np.zeros(len(every), np.int8)
        for bit in range(4 * V):
            count += (every >> bit & 1).astype(np.int8)
        states = every[count == n]
        number = np.full(1 << 4 * V, -1, np.int32)
        number[states] = np.arange(len(states))
        self.on = on = [sum((states >> 4 * v + p & 1) for p in range(4)) for v in range(V)]
        before = lambda v, p: 1 - 2 * (sum(((states >> 4 * v + q & 1) for q in range(p if own else 0)), 0 * states) & 1)   # the voxel's own rule: a sign for every charge that stands before place p
        read = np.kron(ONE, np.linalg.eigh(-along(np.array(axis) / np.linalg.norm(axis)))[1])
        self.dims = [int(2 * S + 1) for S in seats]
        self.shape = (len(states), math.prod(self.dims))
        self.rest = M * sum(STORE[p] * (states >> 4 * v + p & 1) for v in range(V) for p in range(4))
        self.parts = []
        for a, b, k in contacts:                                                                  # from b to a
            T, rows, cols, sizes = read.conj().T @ crossing(k, s) @ read, [], [], []
            for p, q in itertools.product(range(4), repeat=2):
                if abs(T[p, q]) > 1e-14:
                    fits = np.flatnonzero((states >> 4 * b + q & 1) & (1 - (states >> 4 * a + p & 1)))
                    rows.append(number[states[fits] ^ (1 << 4 * b + q) ^ (1 << 4 * a + p)])
                    cols.append(fits)
                    sizes.append(T[p, q] * (before(a, p) * before(b, q))[fits])
            r, c, w = map(np.concatenate, (rows, cols, sizes))
            odd_a, odd_b = (on[a][c] + 1) % 2, (on[b][c] - 1) % 2
            for x, y in itertools.product((0, 1), repeat=2):
                if (seats[a] == 0 and x) or (seats[b] == 0 and y):
                    continue
                some = (seats[a] == 0 or odd_a == x) & (seats[b] == 0 or odd_b == y) & np.ones(len(r), bool)
                if some.any():
                    K = sp.csr_matrix((w[some], (r[some], c[some])), shape=(len(states),) * 2)
                    turn = np.eye(1)
                    for v, S in enumerate(seats):
                        turn = np.kron(turn, turned(S, PORTS[k], degrees if x else -degrees) if v == a and S else turned(S, -PORTS[k], degrees if y else -degrees) if v == b and S else np.eye(self.dims[v]))
                    self.parts.append((K, turn))
        self.back = [K.conj().T.tocsr() for K, _ in self.parts]

    def apply(self, x):
        X = x.reshape(self.shape)
        Y = self.rest[:, None] * X
        for (K, turn), L in zip(self.parts, self.back):
            Y = Y + (K @ X) @ turn.T + (L @ X) @ turn.conj()
        return Y.reshape(x.shape)

    def matrix(self):
        H = np.kron(np.diag(self.rest), np.eye(self.shape[1])).astype(complex)
        for K, turn in self.parts:
            part = np.kron(K.toarray(), turn)
            H += part + part.conj().T
        return H

    def lowest(self, tol=1e-11, allowed=1e-7):
        """The lowest level by itself. `allowed`: how far the state found may be from a true one; the level is then good to about the square of that."""
        size = self.shape[0] * self.shape[1]
        start = np.random.default_rng(size).normal(size=size) + 0j
        op = LinearOperator((size, size), matvec=lambda x: self.apply(x.ravel()), dtype=complex)
        e, x = eigsh(op, k=1, which="SA", v0=start, tol=tol, ncv=24)
        miss = float(np.linalg.norm(self.apply(x[:, 0]) - e[0] * x[:, 0]))
        assert miss < allowed, miss
        self.found = x[:, 0]
        return float(e[0])

    def chances(self):
        """How often a voxel holds 0 to 4 charges in the state found last, as the mean over all voxels."""
        share = (abs(self.found) ** 2).reshape(self.shape).sum(1)
        return np.mean([np.bincount(n, share, 5) for n in self.on], axis=0)


def one_charge(contacts, V, u, M=BALANCE, s=SWAP):
    """What one charge does on contacts with signs u; charges that exclude fill the levels of this matrix."""
    H = np.kron(np.eye(V), np.diag(M * STORE)).astype(complex)
    for (a, b, k), sign in zip(contacts, u):
        T = sign * crossing(k, s)
        H[4 * a:4 * a + 4, 4 * b:4 * b + 4] += T
        H[4 * b:4 * b + 4, 4 * a:4 * a + 4] += T.conj().T
    return H


def excluding(contacts, V, n, only_lowest=False, M=BALANCE, s=SWAP):
    """The levels of n charges that exclude each other, for the patterns whose signs multiply to plus and to minus."""
    out = {1: [], -1: []}
    for u in patterns(contacts, V):
        e = np.linalg.eigvalsh(one_charge(contacts, V, u, M, s))
        out[int(round(u.prod()))] += [e[:n].sum()] if only_lowest else [sum(c) for c in itertools.combinations(e, n)]
    return {sign: np.sort(np.array(v)) for sign, v in out.items()}


# ---------------------------------------------------------------- Q462

def run_levels(folder):
    contacts, out = block(4), {}
    for n in (1, 2):
        e = np.linalg.eigvalsh(Voxels(contacts, [0.5] * 4, n).matrix())
        other = excluding(contacts, 4, n)
        out["%d charges" % n] = {"levels": len(e), "lowest": e[0], "highest": e[-1], "largest difference, signs that multiply to plus": float(abs(e - other[1]).max()) if len(e) == len(other[1]) else None,
                                 "to minus": float(abs(e - other[-1]).max()) if len(e) == len(other[-1]) else None}
    v, other = Voxels(contacts, [0.5] * 4, 8), excluding(contacts, 4, 8, True)
    out["8 charges"] = {"ways": v.shape[0] * v.shape[1], "lowest": v.lowest(), "excluding, lowest, signs that multiply to plus": other[1][0], "to minus": other[-1][0]}
    out["check: two charges on the star, with seats on two of the neighbors as well, turns of 100 degrees"] = star_seats()
    save(folder, "levels", out)


def star_seats():
    """A neighbor in the star has one contact only, so its turns go to and fro about one axis and play no part: largest difference of the levels."""
    contacts = [(0, 1 + k, k) for k in range(4)]
    few = np.linalg.eigvalsh(Voxels(contacts, [0.5, 0, 0, 0, 0], 2, degrees=100.0).matrix())
    two = np.linalg.eigvalsh(Voxels(contacts, [0.5, 0.5, 0.5, 0, 0], 2, degrees=100.0).matrix())
    return float(abs(np.repeat(few, 4) - two).max())


# ---------------------------------------------------------------- Q463 to Q465

def run_still(folder):
    contacts, out = block(4), {}
    other = excluding(contacts, 4, 8, True)
    for name, seats in (("none turns", [0] * 4), ("one does not turn", [0, 0.5, 0.5, 0.5]), ("one does not turn, of the second kind", [0.5, 0.5, 0, 0.5]), ("only one turns", [0.5, 0, 0, 0]), ("all turn", [0.5] * 4)):
        out[name] = Voxels(contacts, seats, 8).lowest()
    out["excluding, lowest"] = min(v[0] for v in other.values())
    save(folder, "still", out)


def run_rule(which, folder):
    """Added: what the voxel's own rule is worth beside the notch. Without it charges on one voxel count plain, still no two of them in one place, up and down read along an axis."""
    contacts, V, n = ([(0, 1 + k, k) for k in range(4)], 5, 10) if which == "star" else (block(4), 4, 8)
    out = {}
    for turning in (True, False):
        seats = ([0.5, 0, 0, 0, 0] if which == "star" else [0.5] * 4) if turning else [0] * V
        for own, axis in ((True, (0, 0, 1)), (False, (0, 0, 1)), (False, (1, 1, 1))):
            out["%s, %s" % ("turning" if turning else "not turning", "own rule" if own else "no own rule, up and down along %s" % (axis,))] = Voxels(contacts, seats, n, own=own, axis=axis).lowest(1e-9, 1e-5)
    save(folder, "rule_" + which, out)


def inner(contacts, V, n, M=BALANCE, s=SWAP):
    """The same voxels with a second seat in place of their own rule. Charges on one voxel count plain, and no two of them are in one place. A charge that comes to place p
    or leaves it turns the second seat by a third about the direction that belongs to p, right or left by the same rule of odd and even; the four directions stand like the four ports."""
    every = [q for q in range(1 << 4 * V) if bin(q).count("1") == n]
    number = {q: i for i, q in enumerate(every)}
    count = lambda q, v: bin(q >> 4 * v & 15).count("1")
    H = sp.kron(sp.diags([M * sum(STORE[p] * (q >> 4 * v + p & 1) for v in range(V) for p in range(4)) for q in every]), sp.identity(4 ** V), format="csr").astype(complex)
    for a, b, k in contacts:
        T = crossing(k, s)
        for p, q in itertools.product(range(4), repeat=2):
            if abs(T[p, q]) < 1e-14:
                continue
            for x, y in itertools.product((1, 0), repeat=2):                                      # whether the counts on a and on b are odd afterwards
                pairs = [(number[z ^ (1 << 4 * b + q) ^ (1 << 4 * a + p)], i) for i, z in enumerate(every) if z >> 4 * b + q & 1 and not z >> 4 * a + p & 1 and (count(z, a) + 1) % 2 == x and (count(z, b) - 1) % 2 == y]
                if pairs:
                    r, c = np.array(pairs).T
                    seat = {a: np.kron(turned(0.5, PORTS[k], 120 if x else -120), turned(0.5, PORTS[p], 120 if x else -120)), b: np.kron(turned(0.5, -PORTS[k], 120 if y else -120), turned(0.5, PORTS[q], 120 if y else -120))}
                    part = sp.kron(sp.csr_matrix((np.full(len(r), T[p, q]), (r, c)), shape=(len(every),) * 2), at_places(seat, [4] * V), format="csr")
                    H = H + part + part.conj().T
    return H


def run_inner(folder):
    """Added: can the voxel's own rule be had by the same notch once more, inside? All levels of two voxels joined by all four ports, for every number of charges, and the lowest of two charges on the block of 4."""
    out, pair = {}, [(0, 1, k) for k in range(4)]
    for n in range(1, 8):
        own = np.linalg.eigvalsh(Voxels(pair, [0.5] * 2, n).matrix())
        new = np.linalg.eigvalsh(inner(pair, 2, n).toarray())
        out["two voxels, %d charges" % n] = {"levels": len(new), "largest difference from the voxels with their own rule, each level four times": float(abs(np.repeat(own, 4) - new).max())}
    H = inner(block(4), 4, 2)
    out["block of 4, two charges, lowest"] = [float(eigsh(H, k=1, which="SA", v0=np.random.default_rng(3).normal(size=H.shape[0]) + 0j, tol=1e-10, ncv=30, return_eigenvectors=False)[0]), min(float(v[0]) for v in excluding(block(4), 4, 2).values())]
    save(folder, "inner", out)


def star(S, degrees, M=BALANCE, s=SWAP, n=10, own=True):
    return Voxels([(0, 1 + k, k) for k in range(4)], [S, 0, 0, 0, 0], n, M, s, degrees, own)


def star_excluding(M=BALANCE, s=SWAP, n=10):
    return float(np.linalg.eigvalsh(one_charge([(0, 1 + k, k) for k in range(4)], 5, np.ones(4), M, s))[:n].sum())


KINDS = np.array([[2, 1, 0], [4, 3, 1], [5, 4, 2]])                                                # by charges in the plain and in the turned pattern: 0 at rest, 1 one charge off, 2 two off alike, 3 one swapped, 4 both, 5 two swapped


def held(n, M, s, own):
    """A star with the full store on the middle voxel and a quarter of it on each neighbor, and the kind of state of each voxel."""
    v = star(0, 0, M, s, n, own)
    every = np.arange(1 << 20, dtype=np.int64)
    states = every[sum((every >> bit & 1).astype(np.int8) for bit in range(20)) == n]
    places = [[states >> 4 * w + p & 1 for p in range(4)] for w in range(5)]
    v.kinds = [KINDS[q[0] + q[1], q[2] + q[3]] for q in places]
    v.stores = sum((M if w == 0 else M / 4) * STORE[p] * places[w][p] for w in range(5) for p in range(4))
    v.last = np.random.default_rng(n).normal(size=v.shape[0] * v.shape[1]) + 0j
    return v


def level(v, given, tol=1e-8, start=None):
    """The lowest level of such a star, and how much more often each kind of state is found on the middle voxel than on a neighbor."""
    g = np.concatenate([[0], given])
    v.rest = v.stores + g[v.kinds[0]] - sum(g[k] for k in v.kinds[1:]) / 4
    if len(v.last) < 1500:
        return float(np.linalg.eigvalsh(v.matrix())[0]), None
    op = LinearOperator((len(v.last),) * 2, matvec=lambda x: v.apply(x.ravel()), dtype=complex)
    e, x = eigsh(op, k=1, which="SA", v0=v.last if start is None else start, tol=tol, ncv=20)
    v.last, share = x[:, 0], (abs(x[:, 0]) ** 2).reshape(v.shape).sum(1)
    return float(e[0]), np.bincount(v.kinds[0], share, 6) - sum(np.bincount(k, share, 6) for k in v.kinds[1:]) / 4


def run_bound(M, s, *last):
    """Added: a strict floor under the energy of the endless net whose voxels do not turn. The net is the mean of all its stars, half of them about each kind of voxel, with
    the full store on the middle voxel and a quarter of it on each neighbor. Any energy that is given to a kind of state on the middle voxel and taken off
    the four neighbors in quarters adds up to nothing over the net. So for every choice of these energies the net lies above the lowest level of such a star,
    taken over all numbers of charges. The choice is made as good as it gets."""
    *word, folder = last
    M, s, own = float(M), float(s), word != ["neither"]
    v = held(10, M, s, own)
    first = level(v, np.zeros(5))[0]
    r = minimize(lambda g: (lambda e, d: (-e, -d[1:]))(*level(v, g)), np.array([0.8, 1.6, 1.6, 2.4, 3.2]), jac=True, method="BFGS", options={"maxiter": 14, "gtol": 2e-3})
    again = [level(v, r.x, 1e-10, np.random.default_rng(i).normal(size=len(v.last)) + 0j)[0] for i in (1, 2)]
    other = {n: level(held(n, M, s, own), r.x)[0] for n in (0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 11)}
    turning = 2 * for_each_voxel(REST, 16, M, s)
    floor = min(list(other.values()) + again)
    save(folder, "_".join(["bound_%g_%g" % (M, s)] + word), {"store": M, "swap": s, "the voxels have their own rule": own, "floor for a pair of voxels with nothing given": first, "energies given to the kinds of states": r.x.tolist(), "floor for a pair of voxels": floor,
                                          "by number of charges on the star": dict(other, **{"10, two other starts": again}), "a pair of voxels that turn, exact": turning, "gain by turning for each voxel, at least": (floor - turning) / 2})


def run_gain(M, folder):
    """Added: what the star gains if its middle voxel turns, at other stores and swaps."""
    M = float(M)
    save(folder, "gain_%g" % M, {"store": M, "gain by swap": {s: star(0, 0, M, s).lowest(1e-7, 1e-4) - star_excluding(M, s) for s in (0.5, 1.0, 1.5, 2.0)}})


def plain_hops(contacts, V, P, n):
    """The lowest level of n charges on voxels that do not turn, with P places on each and nothing but plain hops, each charge keeping its place."""
    every = np.arange(1 << P * V, dtype=np.int64)
    states = every[sum((every >> bit & 1).astype(np.int8) for bit in range(P * V)) == n]
    number = np.full(1 << P * V, -1, np.int32)
    number[states] = np.arange(len(states))
    before = lambda v, p: 1 - 2 * (sum(((states >> P * v + q & 1) for q in range(p)), 0 * states) & 1)
    H = sp.csr_matrix((len(states),) * 2)
    for (a, b, _), p in itertools.product(contacts, range(P)):
        fits = np.flatnonzero((states >> P * b + p & 1) & (1 - (states >> P * a + p & 1)))
        H = H + sp.csr_matrix((-1.0 * (before(a, p) * before(b, p))[fits], (number[states[fits] ^ (1 << P * b + p) ^ (1 << P * a + p)], fits)), shape=H.shape)
    H = H + H.T
    if len(states) < 1500:
        return float(np.linalg.eigvalsh(H.toarray())[0])
    return float(eigsh(H, k=1, which="SA", v0=np.random.default_rng(1).normal(size=len(states)), tol=1e-10, return_eigenvectors=False)[0])


def run_places(folder):
    """Added: from how many places on a voxel does turning pay? Plain hops only, no store, half full. If the voxels turn, the charges exclude and take the best pattern."""
    out = {}
    for name, contacts, V, some in (("star", [(0, 1 + k, k) for k in range(4)], 5, (1, 2, 3, 4)), ("star of three ports", [(0, 1 + k, k) for k in range(3)], 4, (1, 2, 3, 4)), ("block of 4", block(4), 4, (1, 2, 3, 4)), ("block of 8", block(8), 8, (1, 2))):
        for P in some:
            n, turning = P * V // 2, 0.0
            for u in patterns(contacts, V):
                h = np.zeros((V, V))
                for (a, b, _), sign in zip(contacts, u):
                    h[a, b] -= sign
                    h[b, a] -= sign
                turning = min(turning, float(np.sort(np.repeat(np.linalg.eigvalsh(h), P))[:n].sum()))
            still = plain_hops(contacts, V, P, n)
            out["%s, %d places on a voxel, %d charges" % (name, P, n)] = {"turning": turning, "not turning": still, "gain by turning": still - turning}
    save(folder, "places", out)


def run_star(S, degrees, folder):
    save(folder, "star_%s_%s" % (S, degrees), {"units on the middle seat": float(S), "degrees": float(degrees), "lowest": star(float(S), float(degrees)).lowest(), "excluding, lowest": star_excluding()})


def run_together(degrees, folder):
    """Added: is a third of a turn the best also when all voxels of a closed block turn by the same angle, and not only the middle one of the star?"""
    save(folder, "together_%s" % degrees, {"degrees": float(degrees), "lowest": Voxels(block(4), [0.5] * 4, 8, degrees=float(degrees)).lowest(1e-9, 1e-5)})


# ---------------------------------------------------------------- the net with charges that exclude

def half(signs, wave, M, s):
    """Half of the medium on a repeating block of cells. The levels come in pairs, one above and one below nought, of the size of the singular values of this matrix.
    signs[port][cell]: the sign on the contact of the first voxel of the cell; port 0 stays in its cell, port k goes to the next cell along way k.
    wave: phase over the whole block along each way; the last axis of the result is ordered by voxel kind, cell, half unit."""
    shape = signs.shape[1:]
    n = np.arange(math.prod(shape)).reshape(shape)
    N = n.size
    D = np.zeros((4 * N, 4 * N), complex)
    for k in range(4):
        u, there = signs[k].astype(complex), n
        if k:
            there = np.roll(n, -1, axis=k - 1)
            last = np.arange(shape[k - 1]) == shape[k - 1] - 1
            u = u * np.exp(1j * wave[k - 1] * last).reshape([-1 if a == k - 1 else 1 for a in range(3)])
        for x, y in itertools.product(range(2), repeat=2):
            to_first, to_second = -(ONE - s * along(PORTS[k]))[x, y], -(ONE + s * along(PORTS[k]))[x, y]
            np.add.at(D, (2 * n.ravel() + x, 2 * N + 2 * there.ravel() + y), (to_first * u).ravel())
            np.add.at(D, (2 * N + 2 * there.ravel() + x, 2 * n.ravel() + y), (to_second * u.conj()).ravel())
    D[np.arange(4 * N), np.arange(4 * N)] += M
    return D


def sizes(D):
    return np.linalg.svd(D, compute_uv=False)


def waves(points, ways=3):
    return itertools.product((np.arange(points) + 0.5) * 2 * math.pi / points, repeat=ways)


def for_each_voxel(signs, points, M=BALANCE, s=SWAP):
    """The energy of the half-filled endless net for each voxel, by a sum over wave numbers."""
    return -sum(sizes(half(signs, q, M, s)).sum() for q in waves(points)) / points ** 3 / (2 * signs[0].size)


def rings(L):
    """All six-rings of a closed block of L^3 cells: the names of their contacts and the port they do not use."""
    e = np.vstack([np.zeros(3, int), np.eye(3, dtype=int)])
    name = lambda cell, k: 4 * int(np.ravel_multi_index(np.mod(cell, L), (L, L, L))) + k
    found = set()
    for r in itertools.product(range(L), repeat=3):
        for i, j, k in itertools.permutations(range(4), 3):
            r_ = np.array(r)
            ring = [name(r_, i), name(r_ + e[i] - e[j], j), name(r_ + e[i] - e[j], k), name(r_ - e[j] + e[k], i), name(r_ - e[j] + e[k], j), name(r_, k)]
            found.add((tuple(sorted(c for c in set(ring) if ring.count(c) % 2)), ({0, 1, 2, 3} - {i, j, k}).pop()))
    return sorted(found)


def even_pattern(kinds, L=2):
    """Signs on a repeating block of L^3 cells with half a turn through every six-ring of the given kinds and through no other; solved with numbers that are only odd or even."""
    wall, pivots = 1 << 4 * L ** 3, {}
    for ring, kind in rings(L):
        row = sum(1 << c for c in ring) | (wall if kind in kinds else 0)
        for p, q in pivots.items():
            if row >> p & 1:
                row ^= q
        body = row & (wall - 1)
        if not body:
            assert not row, "no such pattern"
            continue
        p = body.bit_length() - 1
        pivots = {a: (b ^ row if b >> p & 1 else b) for a, b in pivots.items()}
        pivots[p] = row
    u = np.ones(4 * L ** 3)
    for p, q in pivots.items():
        if q & wall:
            u[p] = -1
    u = u.reshape(L, L, L, 4)
    for ring, kind in rings(L):
        assert np.prod(u.ravel()[list(ring)]) == (-1 if kind in kinds else 1)
    return u.transpose(3, 0, 1, 2)


EVEN = [()] + list(itertools.combinations(range(4), 2)) + [(0, 1, 2, 3)]
REST = np.ones((4, 1, 1, 1))


def run_even(folder):
    """Rest is worked on the same repeating block and wave numbers as the others."""
    out = {}
    for M in (3.5, 4.0, 4.5):
        for s in (0.5, 1.0, 1.5, 2.0):
            e = [for_each_voxel(even_pattern(kinds), 6, M, s) for kinds in EVEN]
            out["store %g, swap %g" % (M, s)] = {"rest": e[0], "above rest, by kinds of ring with half a turn": {str(k): x - e[0] for k, x in zip(EVEN[1:], e[1:])}}
    fine = {}
    for points in (6, 8, 10):
        e = [for_each_voxel(even_pattern(kinds), points) for kinds in ((), (0, 1), (0, 1, 2, 3))]
        fine[points] = {"two kinds": e[1] - e[0], "all four": e[2] - e[0]}
    out["check at the balance, swap 1.5, by grid of wave numbers"] = fine
    save(folder, "even", out)


def run_random(part, folder):
    L, rng = 6, np.random.default_rng(466 + int(part))
    voxels = 2 * L ** 3
    rest = -sizes(half(np.ones((4, L, L, L)), (0, 0, 0), BALANCE, SWAP)).sum() / voxels
    e = [-sizes(half(rng.choice((1.0, -1.0), size=(4, L, L, L)), (0, 0, 0), BALANCE, SWAP)).sum() / voxels for _ in range(25)]
    save(folder, "random_" + part, {"voxels": voxels, "rest": rest, "above rest": [x - rest for x in e]})


def flipped(M, s, points, spread=32):
    """What it costs to flip the sign of one contact of the endless net: a sum over imaginary rates."""
    D = np.array([half(REST, q, M, s) for q in waves(points)])
    u, w, v = np.linalg.svd(D)
    V = np.zeros((8, 8), complex)                                                                  # the contact stays in its cell; first the four rows of the half matrix, then its four columns
    V[:4, 4:] = -2 * (half(np.array([1, 0, 0, 0]).reshape(4, 1, 1, 1), (0, 0, 0), 0, s))
    V[4:, :4] = V[:4, 4:].conj().T
    x, weight = np.polynomial.legendre.leggauss(spread)
    total = 0.0
    for t, wt in zip((x + 1) / 2, weight / 2):                                                     # the rate runs from nought to endless as 4t/(1 - t)
        r = 4 * t / (1 - t)
        g = 1 / (r * r + w * w)
        top = np.einsum("kab,kb,kcb->ac", u, -1j * r * g, u.conj()) / len(D)
        low = np.einsum("kba,kb,kbc->ac", v.conj(), -1j * r * g, v) / len(D)
        across = np.einsum("kab,kb,kbc->ac", u, -w * g, v) / len(D)
        G = np.block([[top, across], [across.conj().T, low]])
        total -= wt * 4 / (1 - t) ** 2 * math.log(abs(np.linalg.det(np.eye(8) - G @ V))) / math.pi
    return total


def flipped_block(M, s, L):
    """The same by all levels of a closed block of L^3 cells that is joined to itself with half a turn of phase along each way."""
    u = np.ones((4, L, L, L))
    a = sizes(half(u, (math.pi,) * 3, M, s)).sum()
    u[0, 0, 0, 0] = -1
    return a - sizes(half(u, (math.pi,) * 3, M, s)).sum()


def run_flip(folder):
    out = {"endless net at the balance, swap 1.5, by grid of wave numbers": {p: flipped(BALANCE, SWAP, p) for p in (12, 16, 24)},
           "the same with more rates": flipped(BALANCE, SWAP, 12, 64),
           "check: sum on a grid of 5^3 and all levels of a block of 5^3 cells with the same wave numbers": [flipped(BALANCE, SWAP, 5, 64), flipped_block(BALANCE, SWAP, 5)],
           "other stores and swaps": {"store %g, swap %g" % (M, s): flipped(M, s, 16) for M, s in ((3.5, 1.5), (4.5, 1.5), (3, 1.5), (5, 1.5), (4, 0.5), (4, 1), (4, 2), (4, 3), (4, 4))}}
    save(folder, "flip", out)


def run_ceiling(folder):
    """At the balance: the energy of the even patterns above rest for swaps up to 4, and the swap at which each would cross rest. Added: far stronger swaps, and weaker stores."""
    pattern = {k: even_pattern(k) for k in ((), (0, 1), (2, 3), (0, 1, 2, 3))}
    above = lambda M, s, k, points: for_each_voxel(pattern[k], points, M, s) - for_each_voxel(pattern[()], points, M, s)
    out = {"swap %g" % s: {str(k): above(BALANCE, s, k, 5) for k in pattern if k} for s in (0.25, 0.5, 1, 1.5, 2, 2.3, 2.5, 3, 3.5, 4)}
    out["check by finer grid at a swap of 4"] = {str(k): above(BALANCE, 4.0, k, 8) for k in pattern if k}
    out["added, stronger swaps"] = {"swap %g" % s: {str(k): above(BALANCE, s, k, 5) for k in pattern if k} for s in (5, 6, 7, 8, 9, 10, 14, 20, 40)}
    lower = {}
    for s in (1.0, 1.5, 2.0, 3.0):
        least = lambda M: min(above(M, s, k, 5) for k in pattern if k)
        lower["swap %g" % s] = brentq(least, 0.0, 4.0, xtol=1e-3) if least(0.0) < 0 else None
    out["added, the store below which rest is no longer the lowest"] = lower
    save(folder, "ceiling", out)


# ---------------------------------------------------------------- Q468

LONG = math.sqrt(8 / 3)                                                                           # a step from cell to cell, in contact lengths


def strip(L):
    """Two straight strings along the third way of the cells, L/2 cells apart: the edges of a strip of contacts with minus signs."""
    u = np.ones((4, L, L, 1))
    u[1, 0, :L // 2] = -1
    return u


def run_string(M, L, folder):
    """Phases from cell to cell along the string: a few small ones, and on the smallest net all the others."""
    M, L = float(M), int(L)
    top = 4 * SWAP / 3
    near, u = {}, strip(L)
    for q in (0.0, 0.05, 0.1, 0.2) + ((0.3, 0.4, 0.5, 0.6, 0.8, 1.0, 1.2, 1.4, 1.6, 1.8, 2.0, 2.2, 2.4, 2.6, 2.8, 3.0, math.pi) if L <= 12 else ()):
        near["%.4f" % q] = np.sort(sizes(half(u, (0, 0, q), M, SWAP)))[:12].tolist()
    k = np.array(list(itertools.product(np.arange(L) * 2 * math.pi / L, repeat=2)))
    bulk = {q: float(net(np.column_stack([k, np.full(len(k), float(q))]), M, SWAP).min()) for q in near}
    out = {"store": M, "cells across": L, "top speed": top, "least levels above nought, by phase from cell to cell along the string": near, "the same with no string": bulk,
           "speed of the lowest wave between phases of 0.1 and 0.2, by the least level squared": math.sqrt(max(0.0, (near["0.2000"][0] ** 2 - near["0.1000"][0] ** 2) / ((0.2 / LONG) ** 2 - (0.1 / LONG) ** 2)))}
    save(folder, "string_%g_%d" % (M, L), out)


def run_weigh(M, L, *last):
    """Added: what a straight string costs for each contact length: half of what the two cost together, over the net at rest."""
    *swap, folder = last
    M, L, points, s = float(M), int(L), 12, float(swap[0]) if swap else SWAP
    E = 0.0
    for q in (np.arange(points) + 0.5) * math.pi / points:                                        # the other half of the wave numbers gives the same
        E += sizes(half(np.ones((4, L, L, 1)), (0, 0, q), M, s)).sum() - sizes(half(strip(L), (0, 0, q), M, s)).sum()
    save(folder, "weigh_%g_%d" % (M, L) + ("_%g" % s if swap else ""), {"store": M, "swap": s, "cells across": L, "hops for each contact length of one string": E / points / 2 / LONG})


def net(waves_, M, s):
    """The levels above nought of the endless net at rest, four for each set of phases."""
    z = np.exp(1j * np.column_stack([np.zeros(len(waves_)), waves_]))
    D = np.zeros((len(waves_), 4, 4), complex)
    D[:, :2, 2:] = -np.einsum("qk,kab->qab", z, np.array([ONE - s * along(c) for c in PORTS]))
    D[:, 2:, :2] = -np.einsum("qk,kab->qab", z.conj(), np.array([ONE + s * along(c) for c in PORTS]))
    D[:, range(4), range(4)] += M
    return np.linalg.svd(D, compute_uv=False)


# ---------------------------------------------------------------- Q469

def run_zone(s, folder):
    s, points = float(s), 48
    q = np.array(list(itertools.product(np.arange(points) * 2 * math.pi / points, repeat=3)))
    least = net(q, BALANCE, s)[:, -1].reshape((points,) * 3)
    low = np.ones_like(least, bool)
    for step in itertools.product((-1, 0, 1), repeat=3):                                           # places lower than all their neighbors
        if any(step):
            low &= least <= np.roll(least, step, axis=(0, 1, 2)) + 1e-12
    found = []
    for i in np.flatnonzero(low.ravel()):
        r = minimize(lambda x: net(x[None], BALANCE, s)[0, -1], q[i], method="Nelder-Mead", options={"xatol": 1e-10, "fatol": 1e-13, "maxiter": 4000})
        place = np.angle(np.exp(1j * r.x))
        if not any(abs(np.exp(1j * place) - np.exp(1j * np.array(f["phases"]))).max() < 1e-3 for f in found):
            found.append({"phases": place.tolist(), "least level": float(r.fun), "levels at nought there": int(2 * (net(place[None], BALANCE, s)[0] < 1e-6).sum())})
    save(folder, "zone_%g" % s, {"swap": s, "places where the least level is lowest": sorted(found, key=lambda f: f["least level"])[:12], "places where levels meet": sum(f["least level"] < 1e-6 for f in found)})


def spread(table):
    """Chances for 0 to 4 charges on a voxel whose charges exclude, from the table of how its four places are filled together."""
    p = np.ones(1)
    for n in np.linalg.eigvalsh(table):
        p = np.convolve(p, [1 - n, n])
    return p


def run_counts(folder):
    out, points = {}, 24
    q = np.array(list(waves(points)))
    z = np.exp(1j * np.column_stack([np.zeros(len(q)), q]))
    for s in (0.5, 1.0, 1.5, 2.0):
        H = np.zeros((len(q), 8, 8), complex)
        H[:, :4, 4:] = np.einsum("qk,kab->qab", z, np.array([crossing(k, s) for k in range(4)]))
        H[:, 4:, :4] = H[:, :4, 4:].conj().transpose(0, 2, 1)
        H[:, range(8), range(8)] += BALANCE * np.tile(STORE, 2)
        filled = np.linalg.eigh(H)[1][:, :4, :4]                                                  # the lower half of the levels, on the first voxel
        out["endless net, swap %g" % s] = spread(np.einsum("qai,qbi->ab", filled, filled.conj()) / len(q)).tolist()
    contacts = block(4)
    v = Voxels(contacts, [0.5] * 4, 8)
    lowest = v.lowest()
    out["block of 4, voxels that turn"] = v.chances().tolist()
    same = []
    for u in patterns(contacts, 4):
        e, x = np.linalg.eigh(one_charge(contacts, 4, u))
        if abs(e[:8].sum() - lowest) < 1e-8:
            C = x[:, :8] @ x[:, :8].conj().T
            same.append(np.mean([spread(C[4 * w:4 * w + 4, 4 * w:4 * w + 4]) for w in range(4)], axis=0).tolist())
    out["block of 4, charges that exclude, for each pattern with this lowest level"] = same
    save(folder, "counts", out)


def run_cut(M, folder):
    """Added, for the picture: the levels above nought along straight cuts from the middle of the repeat to its edge and beyond, for waves of growing number; lengths in contact lengths."""
    M, k = float(M), np.linspace(0, 1, 61)
    ways = {"along a cube axis": (np.array([1, 0, 0]), math.sqrt(3) * math.pi / 2), "along a port": (np.array([1, 1, 1]) / math.sqrt(3), 3 * math.pi / 4), "along a face diagonal": (np.array([1, 1, 0]) / math.sqrt(2), math.sqrt(3 / 2) * math.pi)}
    save(folder, "cut_%g" % M, {"store": M, "swap": SWAP, "cuts": {name: {"wave number": (k * end).tolist(), "levels": np.sort(net(np.outer(k * end, w) @ (PORTS[1:] - PORTS[0]).T, M, SWAP), axis=1).tolist()} for name, (w, end) in ways.items()}})


def run_phase(M, folder):
    """Half a turn of phase across a closed block of L^3 cells: what it costs, and the stiffness for each voxel read from it, in hops times contact lengths squared."""
    M, out = float(M), {}
    for L in (6, 12, 18, 24):
        ways = np.arange(L) * 2 * math.pi / L
        E = [-net(np.array(list(itertools.product(ways + t / L, ways, ways))), M, SWAP).sum() for t in (0, math.pi)]
        out[L] = {"cost of half a turn, whole block": E[1] - E[0], "stiffness for each voxel": 2 * (E[1] - E[0]) / (2 * L ** 3) / (0.75 * math.pi / L) ** 2}
    save(folder, "phase_%g" % M, out)


# ---------------------------------------------------------------- Q470

def off():
    """Taking a charge off each of the four places of one voxel, with the voxel's own rule."""
    lower, flip, one, out = np.array([[0, 1], [0, 0.0]]), np.diag([1, -1.0]), np.eye(2), []
    for p in range(4):
        x = np.eye(1)
        for r in range(4):
            x = np.kron(x, flip if r < p else lower if r == p else one)
        out.append(x)
    return np.array(out)


OFF = off()
HOLDS = sum(e * x.T @ x for e, x in zip(STORE, OFF))
COUNT = sum(x.T @ x for x in OFF)


def answer(f, M):
    """The best state of one voxel in the common wave f of its neighbors: what it adds to the wave, what it stores, and its charges."""
    w, v = np.linalg.eigh(M * HOLDS + np.tensordot(f, OFF.transpose(0, 2, 1), 1) + np.tensordot(f.conj(), OFF, 1))
    x = v[:, 0]
    return np.array([x.conj() @ a @ x for a in OFF]), M * float((x.conj() @ HOLDS @ x).real), float((x.conj() @ COUNT @ x).real)


def product(contacts, V, M, s, start, rounds=20000, tol=1e-13):
    """Best product state on given contacts (first voxel, second voxel, port, phase), from given waves; each voxel in turn takes its best state, so the energy can only fall."""
    psi, stored, charges, last = start.copy(), np.zeros(V), np.zeros(V), 9.9
    T = [np.exp(1j * phase) * crossing(k, s) for _, _, k, phase in contacts]
    around = [[] for _ in range(V)]
    for (a, b, _, _), t in zip(contacts, T):
        around[a].append((b, t))
        around[b].append((a, t.conj().T))
    for _ in range(rounds):
        for v in range(V):
            psi[v], stored[v], charges[v] = answer(sum(t @ psi[b] for b, t in around[v]), M)
        E = (stored.sum() + 2 * sum((psi[a].conj() @ t @ psi[b]).real for (a, b, _, _), t in zip(contacts, T))) / V
        if abs(E - last) < tol:
            break
        last = E
    return E, psi, charges


def strongest(phases, s):
    """The strongest wave the ports can carry with these phases on ports 1 to 3."""
    z = np.concatenate([[1], np.exp(1j * np.asarray(phases))])
    return np.linalg.norm(np.tensordot(z, np.array([ONE + s * along(c) for c in PORTS]), 1), 2)


def best_wave(s, points=20):
    grid = np.arange(points) * 2 * math.pi / points
    z = np.exp(1j * np.array(list(itertools.product(grid, repeat=3))))
    A = np.array([ONE + s * along(c) for c in PORTS])
    all_ = np.linalg.norm(A[0] + np.einsum("qk,kab->qab", z, A[1:]), 2, axis=(1, 2))
    best = (0, None)
    for i in np.argsort(-all_)[:12]:
        r = minimize(lambda x: -strongest(x, s), np.angle(z[i]), method="Nelder-Mead", options={"xatol": 1e-9, "fatol": 1e-13, "maxiter": 4000})
        if -r.fun > best[0] + 1e-9:
            best = (-r.fun, r.x)
    return best


def run_step(folder):
    out, rng = {}, np.random.default_rng(470)
    for s in (0.5, 1.0, 1.25, 1.5, 2.0, 3.0):
        Mc, q = best_wave(s)
        cell = lambda q: [(0, 1, k, 0 if k == 0 else q[k - 1]) for k in range(4)]
        here = {"strongest wave the ports can carry": Mc, "by hand": max(4, 2 * (1 + s), 4 * s * math.sqrt(2 / 3)), "phases on ports 1 to 3": np.angle(np.exp(1j * q)).tolist()}
        for name, M in (("1 per cent below", 0.99 * Mc), ("1 per cent above", 1.01 * Mc), ("at the balance", BALANCE)):
            E, psi, charges = min((product(cell(q), 2, M, s, rng.normal(size=(2, 4)) + 1j * rng.normal(size=(2, 4))) for _ in range(3)), key=lambda x: x[0])
            here[name] = {"store": M, "gain for each voxel": -2 * M - E, "by hand": (Mc - M) ** 2 / (4 * Mc) if M < Mc else 0.0, "share in the wave": float(np.linalg.norm(psi) ** 2 / 2), "charges on the two voxels": charges.tolist()}
        if Mc > BALANCE + 1e-6:
            gain = lambda k: (lambda m: (m - BALANCE) ** 2 / (4 * m) if m > BALANCE else 0.0)(strongest(q + (PORTS[1:] - PORTS[0]) @ k, s))
            h, I = 0.02, np.eye(3)
            stiff = np.array([[-(gain(h * (I[i] + I[j])) - gain(h * (I[i] - I[j])) - gain(h * (I[j] - I[i])) + gain(-h * (I[i] + I[j]))) / (4 * h * h) for j in range(3)] for i in range(3)])
            volume = 8 / (3 * math.sqrt(3))
            rate = lambda r: math.sqrt(max(r, 0) * 4 * math.pi * ALPHA / volume * 3 / (4 * s))
            k = 0.05 * np.array([0.48, 0.6, 0.64])
            Ek = min((product(cell(q + (PORTS[1:] - PORTS[0]) @ k), 2, BALANCE, s, rng.normal(size=(2, 4)) + 1j * rng.normal(size=(2, 4))) for _ in range(3)), key=lambda x: x[0])[0]
            here["stiffness for each voxel along its three axes"] = np.linalg.eigvalsh(stiff).tolist()
            here["light's rest rate in c/d"] = {"mean over all directions": rate(np.trace(stiff) / 3), "along the axes": [rate(r) for r in np.linalg.eigvalsh(stiff)]}
            here["check: gain at another wave number, by product state and by hand"] = [-2 * BALANCE - Ek, gain(k)]
        out["swap %g" % s] = here
    save(folder, "step", out)


def run_anyhow(folder):
    """Added check: product states with every voxel of a block of 2^3 cells free, from random starts, against the best single wave by hand."""
    out, rng, L = {}, np.random.default_rng(471), 2
    n = np.arange(L ** 3).reshape(L, L, L)
    for s in (1.5, 2.0):
        Mc, q = best_wave(s)
        contacts = []
        for r in itertools.product(range(L), repeat=3):
            for k in range(4):
                t = list(r)
                if k:
                    t[k - 1] = (t[k - 1] + 1) % L
                contacts.append((int(n[r]), 8 + int(n[tuple(t)]), k, 0 if k == 0 else q[k - 1]))
        found = [-2 * BALANCE - product(contacts, 16, BALANCE, s, rng.normal(size=(16, 4)) + 1j * rng.normal(size=(16, 4)), 1500, 1e-11)[0] for _ in range(6)]
        out["swap %g" % s] = {"gain for each voxel, from six random starts": found, "the most, by hand": (Mc - BALANCE) ** 2 / (4 * Mc)}
    save(folder, "anyhow", out)


def save(folder, name, out):
    with open(os.path.join(folder, name + ".json"), "w") as f:
        json.dump(out, f, indent=1)
    print(name, json.dumps(out)[:1500])


if __name__ == "__main__":
    globals()["run_" + sys.argv[1]](*sys.argv[2:])
