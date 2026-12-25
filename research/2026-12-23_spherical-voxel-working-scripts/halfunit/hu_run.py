"""Can voxels that only turn in whole units leave half a unit over? A pointer on each voxel that stands at one of its four ports takes the place of the voxel's half unit.

Usage: hu_run.py <command> [arguments] <folder for the output>
  levels                     closed nets worked from tables of positions and signs, against charges that exclude (Q479, Q481)
  parts                      one voxel with its four neighbors: no pointer, the third of a turn alone, the minus alone, both (Q480)
  search <family> <seed> [charges]   the best way to move the pointer of the middle voxel, going downhill from a random one (Q482 to Q484). family: alike or free (four positions,
                             ports alike or not), whole (one whole unit without the still way, ports alike), half, eight or one (two, eight or one way, ports left free; one way is a phase alone)
  strength <swap> <seed>     the search with four ways and the ports left free at another strength of the swap
  closed <net> <family> <first> <starts>   the same search on a closed net (pair, block or six) on which every voxel has a pointer with moves of its own (Q485); six is very slow, and none was run to its end
  map <part> <parts>         the closed block of 4 with eight charges over a map of all such moves in steps of 60 degrees (Q485)
  left <degrees>             the two halves that are left over, if the click turns the other half along by this angle (Q486)
  ways                       all ways in which the twelve turns can act on the medium, and which states of the voxel are whole (Q487)
Energies are in units of the plain hop. The store is M = 4, the balance, and the swap 1.5 unless said otherwise.

The voxel is that of section 9CH: two patterns times two half units make four places for a charge. In place of a seat with half a unit it has a pointer. A move of the pointer
belongs to a port and to the number of charges m that the voxel holds before one comes; if the charge leaves again by that port the move is undone."""
import ctypes, functools, itertools, math, os, subprocess, sys, tempfile
import numpy as np
import scipy.sparse as sp
from scipy.linalg import eigh_tridiagonal
from scipy.sparse.linalg import LinearOperator, eigsh

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(HERE, "..", "onekind"), os.path.join(HERE, "..", "notch")]
from nt_voxel import block, patterns  # noqa: E402
from ok_voxel import STORE, crossing, excluding, one_charge, save, star_excluding  # noqa: E402

BALANCE, SWAP = 4.0, 1.5
STAR = [(0, 1 + k, k) for k in range(4)]
PAIR = [(0, 1, k) for k in range(4)]


# ---------------------------------------------------------------- the pointer: positions and signs, worked in whole numbers

CORNERS = np.array([[1, 1, 1], [1, -1, -1], [-1, 1, -1], [-1, -1, 1]])                              # the four ports, without their common length


def round_about(a, right=True):
    """Where each port goes if the voxel makes a third of a turn to the right about port a, seen along it."""
    x, y, z = CORNERS[a]
    turn = np.array([[0, x * y - z, x * z + y], [x * y + z, 0, y * z - x], [x * z - y, y * z + x, 0]]) // 2      # the turn by 120 degrees about (x, y, z)
    turn = turn if right else turn.T
    return [int(np.flatnonzero((CORNERS == turn @ c).all(1))[0]) for c in CORNERS]


def click(a, right=True, third=True, minus=True):
    """The pointer goes round by a third of a turn about port a and counts minus if it stands there."""
    out = np.zeros((4, 4), int)
    for b, to in enumerate(round_about(a, right) if third else range(4)):
        out[to, b] = -1 if minus and b == a else 1
    return out


def times(p, q):
    """The product of two of Hamilton's numbers with four parts."""
    (a, x), (b, y) = (p[0], p[1:]), (q[0], q[1:])
    return np.concatenate([[a * b - x @ y], a * y + b * x + np.cross(x, y)])


def both(a, place):
    """The click by the port and by the place: port b stands for the number (1, corner b)/2, which is multiplied from the left by that of the port crossed and from the
    right by the mirror image of that of the place. The result is again plus or minus one of the four."""
    numbers, out = np.column_stack([np.ones(4, int), CORNERS]), np.zeros((4, 4), int)
    for b in range(4):
        to = times(times(numbers[a], numbers[b]), numbers[place] * [1, -1, -1, -1])
        assert (to % 4 == 0).all()
        hits = [(c, s) for c in range(4) for s in (1, -1) if (to // 4 == s * numbers[c]).all()]
        assert len(hits) == 1
        out[hits[0][0], b] = hits[0][1]
    return out


def by_count(move):
    """The same for every number of charges: the move itself if the count becomes odd, run backwards if it becomes even."""
    return [move if m % 2 == 0 else move.conj().T for m in range(4)]


# ---------------------------------------------------------------- charges on voxels with pointers

class Net:
    """n charges on V voxels joined by contacts (a, b, k): port k of voxel a, which is of the first kind, to voxel b of the second. own: whether charges on one voxel count
    minus if they change places. Nothing else is said about order. The moves of the pointers are given when a level is worked."""

    def __init__(self, contacts, V, n, own=True, M=BALANCE, s=SWAP):
        states = np.array([sum(1 << p for p in c) for c in itertools.combinations(range(4 * V), n)], dtype=np.int64)
        states = np.sort(states)
        number = lambda q: np.searchsorted(states, q)
        on = lambda v, p: states >> 4 * v + p & 1
        self.V, self.n, self.contacts, self.size = V, n, contacts, len(states)
        self.count = np.array([sum(on(v, p) for p in range(4)) for v in range(V)])
        self.rest = M * sum(STORE[p] * on(v, p) for v in range(V) for p in range(4)).astype(float)
        before = lambda v, p: 1 - 2 * (sum((on(v, q) for q in range(p if own else 0)), 0 * states) & 1)
        self.hops = []                                                                              # contact, place on a, place on b, to, from, size
        for i, (a, b, k) in enumerate(contacts):
            T = crossing(k, s)
            for p, q in itertools.product(range(4), repeat=2):
                if abs(T[p, q]) > 1e-14:
                    f = np.flatnonzero(on(b, q) & (1 - on(a, p)))
                    self.hops.append((i, p, q, number(states[f] ^ (1 << 4 * b + q) ^ (1 << 4 * a + p)), f, T[p, q] * (before(a, p) * before(b, q))[f]))

    def matrix(self, moves, places=False):
        """The whole matrix. moves[v][k][m], or moves[v][k][place][m] with `places`: what a charge that comes to voxel v by port k does to its pointer if m are there before it."""
        D = [len(m[0][0][0]) if places else len(m[0][0]) for m in moves]
        H = sp.kron(sp.diags(self.rest), sp.identity(math.prod(D)), format="csr").astype(complex)
        for i, p, q, to, f, size in self.hops:
            a, b, k = self.contacts[i]
            for ma, mb in itertools.product(range(4), repeat=2):
                some = (self.count[a][f] == ma) & (self.count[b][f] == mb + 1)
                if some.any():
                    A, B = (moves[a][k][p][ma], moves[b][k][q][mb]) if places else (moves[a][k][ma], moves[b][k][mb])
                    turn = functools.reduce(np.kron, [A if v == a else np.conj(B).T if v == b else np.eye(D[v]) for v in range(self.V)])
                    part = sp.kron(sp.csr_matrix((size[some], (to[some], f[some])), shape=(self.size,) * 2), sp.csr_matrix(turn), format="csr")
                    H = H + part + part.conj().T
        return H


def lowest(H, tol=1e-11):
    if H.shape[0] < 1500:
        return float(np.linalg.eigvalsh(H.toarray())[0])
    e, x = eigsh(H, k=1, which="SA", v0=np.random.default_rng(5).normal(size=H.shape[0]) + 0j, tol=tol, ncv=30)
    assert np.linalg.norm(H @ x[:, 0] - e[0] * x[:, 0]) < 1e-6
    return float(e[0])


def compare(levels, other, times_each):
    """Largest difference between the levels and those of charges that exclude, for the patterns whose signs multiply to plus and to minus."""
    return {"signs that multiply to " + name: float(abs(levels - np.sort(np.repeat(other[sign], times_each))).max()) if len(levels) == times_each * len(other[sign]) else None for sign, name in ((1, "plus"), (-1, "minus"))}


def clicks():
    """All moves of the pointer from port to port, with signs, that treat the ports alike, up to a common sign: none or a third of a turn about the port crossed, and one sign for the
    port crossed and one for the others. And whether two crossings by different ports count exactly minus against each other in the two orders."""
    out = {}
    for turn, sign in itertools.product(("none", "right", "left"), (1, -1)):
        W = [click(a, turn == "right", turn != "none", sign < 0) for a in range(4)]
        out["turn: %s, sign at the port crossed: %s" % (turn, "like the others" if sign > 0 else "unlike the others")] = bool(all((W[a].T @ W[b] + W[b].T @ W[a] == 0).all() for a, b in itertools.combinations(range(4), 2)))
    return out


def junction():
    """With the framework's own junction (S = J/2 - 1, src/ave/core/k4_tlm.py) between the turn and the minus the click is a turn of one half unit alone: largest difference."""
    S, far = np.ones((4, 4)) / 2 - np.eye(4), 0.0
    for a in range(4):
        minus = np.diag([-1.0 if b == a else 1.0 for b in range(4)])
        far = max(far, abs(minus @ S @ click(a, minus=False) - halves(a, -120, 0)).max())
    return float(far)


def swap():
    """Two charges change places by way of one empty voxel, for each choice of three ports in order: in by the second and out by the first, in by the third and out by the second, in by
    the first and out by the third. What that does to the pointer, where it stands on the way if it starts at port 4, and the same for one charge that goes round alone."""
    W, every, alone = [click(a) for a in range(4)], [], []
    for a, b, c in itertools.permutations(range(4), 3):
        every.append(W[c].T @ W[a] @ W[b].T @ W[c] @ W[a].T @ W[b])
        alone.append(W[b].T @ W[a] @ W[a].T @ W[c] @ W[c].T @ W[b])
    way, at = [{"crossing": "start", "port": 4, "sign": 1}], np.eye(4, dtype=int)[3]
    for port, leaves in ((2, False), (1, True), (3, False), (2, True), (1, False), (3, True)):
        at = (W[port - 1].T if leaves else W[port - 1]) @ at
        way.append({"crossing": "%s by port %d" % ("out" if leaves else "in", port), "port": int(np.flatnonzero(at)[0]) + 1, "sign": int(at.sum())})
    return {"choices of three ports": len(every), "the pointer is back and counts minus in all of them": all((x == -np.eye(4)).all() for x in every),
            "one charge alone: back and plus in all of them": all((x == np.eye(4)).all() for x in alone), "way of the pointer": way}


def run_levels(folder):
    out = {"two charges change places by way of one voxel": swap(), "moves from port to port that make crossings count minus": clicks(), "the click with the junction against a turn of one half": junction(), "the click by port": {"port %d" % (a + 1): [{"from port": b + 1, "to port": int(np.flatnonzero(click(a)[:, b])[0]) + 1, "sign": int(click(a)[:, b].sum())} for b in range(4)] for a in range(4)}}
    hands = {"mirror images": (True, True), "both to the right": (True, False)}                       # a voxel of the second kind has its ports reversed, so a turn to the right along its own port goes the other way round in the names of the ports
    for name, hand in hands.items():
        moves = [[by_count(click(a, h)) for a in range(4)] for h in hand]
        for n in range(1, 8):
            e = np.linalg.eigvalsh(Net(PAIR, 2, n).matrix(moves).toarray())
            out["two voxels, %s, %d charges" % (name, n)] = dict(levels=len(e), lowest=float(e[0]), **compare(e, excluding(PAIR, 2, n), 4))
    for n in range(1, 8):                                                                           # on two voxels alone charges that count plain between the voxels should have the levels of charges that exclude
        net, e = Net(PAIR, 2, n), {1: [], -1: []}
        for u in patterns(PAIR, 2):
            e[int(round(u.prod()))].append(np.linalg.eigvalsh(net.matrix([[by_count(np.array([[x]])) for x in u], [by_count(np.eye(1))] * 4]).toarray()))
        other = excluding(PAIR, 2, n)
        out["two voxels, no pointer, %d charges: difference from charges that exclude" % n] = max(float(abs(np.sort(np.concatenate(e[s])) - other[s]).max()) for s in (1, -1))
    for n in (2, 3, 8):
        net = Net(block(4), 4, n)
        out["block of 4, no pointer, %d charges, lowest for the best signs" % n] = min(lowest(net.matrix([[by_count(np.array([[u[block(4).index(c)] if c[0] == v else 1.0]])) for k in range(4) for c in block(4) if v in c[:2] and c[2] == k] for v in range(4)]), 1e-9) for u in patterns(block(4), 4))
    port_and_place = [[[by_count(both(a, p)) for p in range(4)] for a in range(4)]] * 2
    for n in range(1, 8):
        e = np.linalg.eigvalsh(Net(PAIR, 2, n, own=False).matrix(port_and_place, places=True).toarray())
        out["two voxels, pointer for port and place, no own rule, %d charges" % n] = dict(levels=len(e), lowest=float(e[0]), **compare(e, excluding(PAIR, 2, n), 4))
    kinds = [any(c[0] == v for c in block(4)) for v in range(4)]
    for name, hand in hands.items():
        moves = [[by_count(click(a, hand[0] if first else hand[1])) for a in range(4)] for first in kinds]
        e = np.linalg.eigvalsh(Net(block(4), 4, 1).matrix(moves).toarray())
        out["block of 4, %s, 1 charge" % name] = dict(levels=len(e), lowest=float(e[0]), **compare(e, excluding(block(4), 4, 1), 16))
        for n in (2, 3):
            other = excluding(block(4), 4, n, True)
            out["block of 4, %s, %d charges" % (name, n)] = {"lowest": lowest(Net(block(4), 4, n).matrix(moves)), "excluding, signs that multiply to plus": float(other[1][0]), "to minus": float(other[-1][0])}
    save(folder, "levels", out)


# ---------------------------------------------------------------- one voxel with its four neighbors

@functools.lru_cache(None)
def lib():
    out = os.path.join(tempfile.mkdtemp(prefix="hu_"), "hu_apply.so")
    subprocess.run(["gcc", "-O3", "-march=native", "-ffast-math", "-fopenmp", "-shared", "-fPIC", os.path.join(HERE, "hu_apply.c"), "-o", out], check=True)
    return ctypes.CDLL(out)


def ptr(x):
    return x.ctypes.data_as(ctypes.c_void_p)


def add(K, V, x, y):
    """y += (K x) V^T, for x and y with one column for each way the pointer can stand."""
    V = np.ascontiguousarray(V, dtype=complex)
    lib().hu_apply(ctypes.c_int64(K.shape[0]), ptr(K.indptr), ptr(K.indices), ptr(K.data), len(V), ptr(V), ptr(x), ptr(y))


class Settling:
    """Lanczos' way downhill, for anything that has `apply` and `guess`."""

    def relax(self, moves, x, steps):
        """The lowest state that can be had from x in so many steps, its level, and by how much it misses being a true one."""
        basis, a, b = [x / np.linalg.norm(x)], [], []
        for _ in range(steps):
            y = self.apply(basis[-1], moves)
            a.append(np.vdot(basis[-1], y).real)
            for _ in range(2):
                for v in basis:
                    y -= np.vdot(v, y) * v
            b.append(np.linalg.norm(y))
            if b[-1] < 1e-10:
                break
            basis.append(y / b[-1])
        e, u = eigh_tridiagonal(a, b[:len(a) - 1], select="i", select_range=(0, 0)) if len(a) > 1 else (np.array(a), np.ones((1, 1)))
        return sum(c * v for c, v in zip(u[:, 0], basis)), float(e[0]), float(b[-1] * abs(u[-1, 0]))

    def level(self, moves, x, miss=1e-4, most=400):
        """The lowest level alone, by Lanczos' three terms without keeping the states: good to about the square of `miss`."""
        v, old, a, b = x / np.linalg.norm(x), 0, [], []
        for k in range(1, most + 1):
            y = self.apply(v, moves) - (b[-1] * old if b else 0)
            a.append(np.vdot(v, y).real)
            y -= a[-1] * v
            b.append(np.linalg.norm(y))
            if k > 8 and k % 4 == 0:
                e, u = eigh_tridiagonal(a, b[:-1], select="i", select_range=(0, 0))
                if b[-1] * abs(u[-1, 0]) < miss:
                    return float(e[0])
            old, v = v, y / b[-1]
        raise RuntimeError("not found")

    def lowest(self, moves, x, miss=1e-7):
        for _ in range(60):
            x, e, off = self.relax(moves, x, 16)
            if off < miss:
                break
        self.off = off                                                                              # there is a true level within this of e
        return e, x


class Star(Settling):
    """The voxel in the middle has a pointer, its neighbors need none: each has one contact only. The states are put in order by the number of charges on the middle voxel."""

    def __init__(self, n=10, M=BALANCE, s=SWAP):
        net = Net(STAR, 5, n, True, M, s)
        order = np.argsort(net.count[0], kind="stable")
        place, count = np.argsort(order), net.count[0][order]
        self.begin, self.rest, self.size = np.searchsorted(count, np.arange(6)), net.rest[order], net.size
        self.come = {}
        for k in range(4):
            part = [h for h in net.hops if h[0] == k]
            K = sp.csr_matrix((np.concatenate([h[5] for h in part]), (place[np.concatenate([h[3] for h in part])], place[np.concatenate([h[4] for h in part])])), shape=(net.size,) * 2)
            for m in range(4):
                A = K[self.begin[m + 1]:self.begin[m + 2]][:, self.begin[m]:self.begin[m + 1]].tocsr()
                B = A.conj().T.tocsr()
                for X in (A, B):
                    X.indptr, X.indices, X.data = X.indptr.astype(np.int32), X.indices.astype(np.int32), X.data.astype(complex)
                self.come[k, m] = A, B

    def apply(self, x, moves):
        y = self.rest[:, None] * x
        for (k, m), (A, B) in self.come.items():
            low, high = slice(self.begin[m], self.begin[m + 1]), slice(self.begin[m + 1], self.begin[m + 2])
            add(A, moves[k][m], x[low], y[high])
            add(B, np.conj(moves[k][m]).T, x[high], y[low])
        return y

    def guess(self, rng, D):
        return rng.normal(size=(self.size, D)) * np.exp(-(self.rest - self.rest.min()) / 8)[:, None] + 0j

    def pull(self, x):
        """For every port and number of charges the matrix P for which the level holds twice the real part of the sum of P times the move, entry by entry."""
        out = {}
        for (k, m), (A, _) in self.come.items():
            y = np.zeros((A.shape[0], x.shape[1]), complex)
            add(A, np.eye(x.shape[1]), x[self.begin[m]:self.begin[m + 1]], y)
            out[k, m] = x[self.begin[m + 1]:self.begin[m + 2]].conj().T @ y
        return out


def nearest(P):
    """The loss-free move for which the sum of P times the move, entry by entry, is most negative."""
    u, _, w = np.linalg.svd(P.T)
    return -(u @ w).conj().T


def ways_to_stand(family):
    """For each port a turn of the voxel that brings port 1 there, and the three turns about port 1, as they move the pointer: on its four positions, or on the three ways of one whole unit."""
    turns = [np.eye(4, dtype=int)]
    while len(turns) < 12:
        for g in list(turns):
            for a in range(4):
                h = click(a, minus=False) @ g
                if not any((h == x).all() for x in turns):
                    turns.append(h)
    if family == "whole":
        spread = CORNERS / 2.0                                                                      # the ways x, y and z of a whole unit, by their amplitudes at the four ports
        turned = [spread.T @ g @ spread for g in turns]
    else:
        turned = turns
    to = [next(x for g, x in zip(turns, turned) if g[k, 0]) for k in range(4)]
    return to, [x for g, x in zip(turns, turned) if g[0, 0]]


WAYS = {"alike": 4, "free": 4, "whole": 3, "half": 2, "eight": 8, "one": 1}                        # half: the two ways of half a unit, eight: eight ways, one: no pointer but a phase, all with moves of its own for each port


def start(family, rng):
    """Random loss-free moves, for every port and number of charges."""
    D = WAYS[family]
    draw = lambda: rng.normal(size=(D, D)) + 1j * rng.normal(size=(D, D))
    return settle_on({(k, m): draw() for k in range(4) for m in range(4)}, family)


def settle_on(P, family):
    """The best moves for given pulls; with the ports alike one for port 1, carried to the others by turning the voxel."""
    if family in ("free", "half", "eight", "one"):
        return [[nearest(P[k, m]) for m in range(4)] for k in range(4)]
    to, about = ways_to_stand(family)
    first = []
    for m in range(4):
        mean = sum(to[k].T @ P[k, m] @ to[k] for k in range(4))
        first.append(nearest(sum(g.T @ mean @ g for g in about)))
    return [[to[k] @ first[m] @ to[k].T for m in range(4)] for k in range(4)]


def not_minus(moves):
    """How far two crossings into the voxel, or one into it and one out, by two different ports are from counting exactly minus against each other in the two orders: 0 if they do,
    2 at the most."""
    far = 0.0
    for a, b in itertools.combinations(range(4), 2):
        for m in range(3):
            far = max(far, np.linalg.norm(moves[a][m + 1] @ moves[b][m] + moves[b][m + 1] @ moves[a][m], 2),
                      np.linalg.norm(moves[a][m] @ moves[b][m].conj().T + moves[b][m + 1].conj().T @ moves[a][m + 1], 2))
    return float(far)


def pushed(new, last, by):
    """The new moves pushed on along their last change, and made loss-free again."""
    if isinstance(new, list):
        return [pushed(a, b, by) for a, b in zip(new, last)]
    u, _, w = np.linalg.svd(new + by * (new - last))
    return u @ w


def downhill(net, moves, x, best, most=3000):
    """Each round first lets the state settle for a few steps and then takes the best moves for it. To be faster the moves are pushed on along their last change; if the level rises the
    push starts again from nothing. The end is reached if four rounds without a push lower the level by less than 1e-7, or after `most` rounds."""
    way, last, t, plain = [], moves, 1.0, 0
    for i in range(most):
        x, e, miss = net.relax(moves, x, 5)
        way.append(e)
        if plain > 4 and way[-5] - way[-1] < 1e-7 and miss < 1e-4:
            break
        plain = plain + 1 if plain in (1, 2, 3, 4) or len(way) > 5 and abs(way[-5] - way[-1]) < 1e-8 and miss < 1e-4 else 0
        t = 1.0 if plain or len(way) > 1 and way[-1] > way[-2] else t
        after = (1 + math.sqrt(1 + 4 * t * t)) / 2
        new = best(x, moves)
        moves, last, t = pushed(new, last, 0 if plain else (t - 1) / after), new, after
    e, x = net.lowest(moves, x)
    return e, x, moves, way


def in_numbers(moves):
    return [in_numbers(m) for m in moves] if isinstance(moves, list) else [[[float(z.real), float(z.imag)] for z in row] for row in moves]


def run_search(family, seed, *rest):
    n, folder = int(rest[0]) if len(rest) > 1 else 10, rest[-1]
    star, moves = Star(n), start(family, np.random.default_rng(1000 + int(seed)))
    e, x, moves, way = downhill(star, moves, star.guess(np.random.default_rng(int(seed)), len(moves[0][0])), lambda x, _: settle_on(star.pull(x), family), 3000 if n == 10 else 400)
    out = {"family": family, "seed": int(seed), "charges": n, "rounds": len(way), "level": e, "off by at most": star.off, "above charges that exclude": e - star_excluding(n=n), "how far crossings by two ports are from counting minus": not_minus(moves), "way down": way[::max(1, len(way) // 200)],
           "moves": in_numbers(moves)}
    save(folder, "search_%s_%s" % (family, seed) + ("" if n == 10 else "_%d_charges" % n), out)


def run_strength(swap, seed, folder):
    """The search at another strength of the swap, with ten charges, four ways to stand and each port in its own way."""
    star, moves = Star(s=float(swap)), start("free", np.random.default_rng(1000 + int(seed)))
    e, x, moves, way = downhill(star, moves, star.guess(np.random.default_rng(int(seed)), 4), lambda x, _: settle_on(star.pull(x), "free"))
    base = star_excluding(s=float(swap))
    out = {"swap": float(swap), "seed": int(seed), "rounds": len(way), "level": e, "off by at most": star.off, "above charges that exclude": e - base, "no pointer, above charges that exclude": star.lowest([by_count(np.eye(1))] * 4, star.guess(np.random.default_rng(5), 1))[0] - base,
           "how far crossings by two ports are from counting minus": not_minus(moves), "moves": in_numbers(moves)}
    save(folder, "strength_%s_%s" % (swap, seed), out)


def run_parts(folder):
    star, out = Star(), {"charges that exclude": star_excluding()}
    for name, third, minus in (("no pointer", None, None), ("the third of a turn alone", True, False), ("the minus alone", False, True), ("both", True, True)):
        moves = [by_count(np.eye(1) if third is None else click(a, third=third, minus=minus)) for a in range(4)]
        out[name] = star.lowest(moves, star.guess(np.random.default_rng(5), len(moves[0][0])))[0]
    for n in range(4, 10):                                                                          # away from ten charges
        few = Star(n)
        out["%d charges" % n] = {"charges that exclude": star_excluding(n=n), "no pointer": few.lowest([by_count(np.eye(1))] * 4, few.guess(np.random.default_rng(5), 1))[0]}
    save(folder, "parts", out)


# ---------------------------------------------------------------- closed nets on which every voxel has a pointer

def halves(a, first, second):
    """The pointer's move that turns its one half by the first angle and the other half by the second, in degrees, about port a: Hamilton's numbers multiplied from the two sides."""
    n = CORNERS[a] / math.sqrt(3)
    one = lambda angle: np.concatenate([[math.cos(math.radians(angle) / 2)], math.sin(math.radians(angle) / 2) * n])
    numbers = np.column_stack([np.ones(4), CORNERS]) / 2
    return np.array([[times(times(one(first), numbers[b]), one(second) * [1, -1, -1, -1]) @ numbers[c] for b in range(4)] for c in range(4)])


def dials(a, across, mix, phase):
    """Any loss-free move that treats the ports alike, up to a change of names: the two ways that whirl about port a are turned by the angle `across`, the still way is mixed with the
    way along port a by the angle `mix`, and the whirling ways get a phase, all in degrees."""
    f, x, p = np.radians([across, mix, phase])
    n, ways = CORNERS[a] / math.sqrt(3), np.column_stack([np.ones(4), CORNERS]) / 2                 # the still way and the three ways of one whole unit, by their amplitudes at the ports
    still, along = np.eye(4)[0], np.concatenate([[0], n])
    flat = np.diag([0, 1, 1, 1]) - np.outer(along, along)
    whirl = np.zeros((4, 4))
    whirl[1:, 1:] = [[0, -n[2], n[1]], [n[2], 0, -n[0]], [-n[1], n[0], 0]]
    move = math.cos(x) * (np.outer(still, still) + np.outer(along, along)) + math.sin(x) * (np.outer(along, still) - np.outer(still, along)) + np.exp(1j * p) * (math.cos(f) * flat + math.sin(f) * whirl)
    return ways @ move @ ways.T


class Joined(Settling):
    """Charges on a net on which every voxel has a pointer with D ways to stand. The pointers of all voxels together are the last index of a state."""

    def __init__(self, contacts, V, n, D=4):
        net = Net(contacts, V, n)
        self.net, self.V, self.D, self.contacts = net, V, D, contacts
        self.ways, self.hops = D ** V, []
        for i in range(len(contacts)):
            part = [h for h in net.hops if h[0] == i]
            K = sp.csr_matrix((np.concatenate([h[5] for h in part]), (np.concatenate([h[3] for h in part]), np.concatenate([h[4] for h in part]))), shape=(net.size,) * 2)
            for X in (K, K.conj().T.tocsr()):
                self.hops.append((X.indptr.astype(np.int32), X.indices.astype(np.int32), X.data.astype(complex)))
            net.hops = [h for h in net.hops if h[0] != i]                                           # they are kept in this form only

    def guess(self, rng):
        return rng.normal(size=(self.net.size, self.ways)) * np.exp(-(self.net.rest - self.net.rest.min()) / 8)[:, None] + 0j

    def apply(self, x, moves):
        """moves[v][k][m] as for a net. The rows of a hop are the states after it."""
        x = np.ascontiguousarray(x, dtype=complex).reshape(self.net.size, self.ways)
        y = self.net.rest[:, None] * x
        table = np.array([[[moves[v][k][m] for m in range(4)] for k in range(4)] for v in range(self.V)], dtype=complex)
        count = np.ascontiguousarray(self.net.count, dtype=np.int32)
        for i, (a, b, k) in enumerate(self.contacts):
            for back in (0, 1):
                start, column, size = self.hops[2 * i + back]
                lib().hu_hop(ctypes.c_int64(self.net.size), ptr(start), ptr(column), ptr(size), self.D, ctypes.c_int64(self.D ** (self.V - 1 - a)), ctypes.c_int64(self.D ** (self.V - 1 - b)), ctypes.c_int64(self.ways), back,
                             ptr(count[a].copy()), ptr(count[b].copy()), ptr(table[a, k].copy()), ptr(table[b, k].copy()), ptr(x), ptr(y))
        return y

    def few(self, moves, k, tol=1e-11, ncv=None):
        """The k lowest levels and their states."""
        size = self.net.size * self.ways
        e, u = eigsh(LinearOperator((size, size), matvec=lambda z: self.apply(z, moves).ravel(), dtype=complex), k=k, which="SA", v0=self.guess(np.random.default_rng(5)).ravel(), tol=tol, ncv=ncv)
        order = np.argsort(e)
        return e[order], u[:, order]

    def pull(self, x, moves, first):
        """The pulls on the moves of the voxels of the first or of the second kind, with those of the other kind as they are: {(voxel, port, count): P}."""
        D, X, out = self.D, x.reshape((self.net.size,) + (self.D,) * self.V), {}
        for i, (a, b, k) in enumerate(self.contacts):
            start, column, size = self.hops[2 * i]
            Y = (sp.csr_matrix((size, column, start), shape=(self.net.size,) * 2) @ x.reshape(self.net.size, -1)).reshape(X.shape)          # before the pointers move
            for m, left in itertools.product(range(4), repeat=2):
                rows = np.flatnonzero((self.net.count[a] == m + 1) & (self.net.count[b] == left))
                if len(rows):
                    after, before = (np.moveaxis(Z[rows], (1 + a, 1 + b), (0, 1)).reshape(D * D, -1) for Z in (X, Y))
                    both = (after.conj() @ before.T).reshape((D,) * 4)                              # after on a and b, before on a and b
                    P = np.einsum("cdae,de->ca", both, np.conj(moves[b][k][left]).T) if first else np.einsum("cdae,ca->de", both, moves[a][k][m]).conj().T
                    at = (a, k, m) if first else (b, k, left)
                    out[at] = out.get(at, 0) + P
        return out

    def best(self, x, moves, family):
        """The best moves for a state: first those of the voxels of the first kind, then those of the second."""
        moves = list(moves)
        for first in (True, False):
            P = self.pull(x, moves, first)
            for v in {c[0 if first else 1] for c in self.contacts}:
                moves[v] = settle_on({(k, m): P.get((v, k, m), np.zeros((self.D,) * 2)) for k in range(4) for m in range(4)}, family)
        return moves


def run_closed(net, family, first, starts, folder):
    """A closed net with two charges for each voxel; each voxel has moves of its own. On the pair and the block every voxel has one or two different neighbors, on the block of six three."""
    contacts, V = {"pair": (PAIR, 2), "block": (block(4), 4), "six": (block(6), 6)}[net]
    joined, found = Joined(contacts, V, 2 * V, WAYS[family]), []
    for seed in range(int(first), int(first) + int(starts)):
        rng = np.random.default_rng(2000 + seed)
        e, x, moves, way = downhill(joined, [start(family, rng) for _ in range(V)], joined.guess(rng), lambda x, moves: joined.best(x, moves, family))
        found.append({"seed": seed, "rounds": len(way), "level": e, "off by at most": joined.off, "how far crossings by two ports are from counting minus": [not_minus(m) for m in moves], "moves": in_numbers(moves)})
    signs = {}
    for u in patterns(contacts, V):
        level = "%.8f" % np.linalg.eigvalsh(one_charge(contacts, V, u))[:2 * V].sum()
        signs[level] = signs.get(level, 0) + 1
    save(folder, "closed_%s_%s_%s_%s" % (net, family, first, starts), {"starts": found, "lowest": min(s["level"] for s in found), "charges that exclude: level and number of patterns of signs": signs})


def points():
    """The map of all moves that treat the ports alike in steps of 60 degrees, each kind once."""
    return [(0, mix, phase) for mix in (0, 60) for phase in (0, 60, 120, 180)] + [(60, mix, phase) for mix in (0, 60) for phase in range(0, 360, 60)]


def run_map(part, parts, folder):
    joined, out = Joined(block(4), 4, 8), {}
    for p in points()[int(part)::int(parts)]:
        moves = [[by_count(dials(a, *p)) for a in range(4)]] * 4
        out["%d %d %d" % p] = joined.level(moves, joined.guess(np.random.default_rng(5)))
    save(folder, "map_%s_%s" % (part, parts), out)


def run_left(degrees, folder):
    """The click turns one half by a third of a turn and the other along by some degrees."""
    degrees, joined, out = float(degrees), Joined(PAIR, 2, 4), {}
    numbers = np.column_stack([np.ones(4), CORNERS]) / 2
    unit = [np.array([[times(numbers[b], np.eye(4)[i + 1]) @ numbers[c] for b in range(4)] for c in range(4)]) for i in range(3)]      # a unit from the right: half a turn of the half that is left over
    other = [0.5j * u for u in unit]
    assert np.allclose(sum(o @ o for o in other), 0.75 * np.eye(4)) and np.allclose(other[0] @ other[1] - other[1] @ other[0], -1j * other[2]) or np.allclose(other[0] @ other[1] - other[1] @ other[0], 1j * other[2])
    alike = sum(np.kron(o, o) for o in other)
    for name, hand in (("mirror images", 1), ("both the same way round", -1)):
        moves = [[by_count(halves(a, -120 * h, degrees * h) + 0j) for a in range(4)] for h in (1, hand)]
        e, u = joined.few(moves, 24, ncv=80)
        X = u.T.reshape(24, joined.net.size, 16)
        levels, at = [], 0
        while at < 20:                                                                              # levels that lie together, and how the two halves sit in them: -3/4 opposite, +1/4 alike
            same = [i for i in range(24) if abs(e[i] - e[at]) < 1e-7]
            levels.append({"level": float(e[at]), "times": len(same), "left-over halves": float(np.mean([np.einsum("ri,ij,rj->", X[i].conj(), alike, X[i]).real for i in same]))})
            at = max(same) + 1
        out[name] = levels
    joined = Joined(block(4), 4, 8)
    out["closed block of 4, lowest level"] = joined.level([[by_count(halves(a, -120, degrees) + 0j) for a in range(4)]] * 4, joined.guess(np.random.default_rng(5)))
    save(folder, "left_%g" % degrees, out)


# ---------------------------------------------------------------- how the twelve turns can act

def run_ways(folder):
    """A turn of the voxel brings port a to port g(a). On the medium it may do so with a sign for each port, if the signs cancel at every contact; signs that are the same at all four
    ports are no difference. Written on the four moves of the half unit as on four axes, it is a turn in four dimensions, so a pair of turns, one for even and one for odd counts."""
    numbers = np.column_stack([np.ones(4), CORNERS]) / 2
    turns = []
    for g in itertools.permutations(range(4)):
        if round(np.linalg.det(np.eye(4)[list(g)])) == 1:
            turns.append(g)
    signs = [s for s in itertools.product((1, -1), repeat=4) if s[0] == 1 and np.prod(s) == 1]
    plain = lambda g, s: np.array([[s[a] * (g[a] == b) for a in range(4)] for b in range(4)])        # port a to port g(a), with a sign

    def same(A, B):
        return (A == B).all() or (A == -B).all()

    def grown(two):
        """All products of two such maps, up to a common sign."""
        every = [np.eye(4, dtype=int)]
        for A in every:
            for B in two:
                if not any(same(B @ A, C) for C in every):
                    every.append(B @ A)
                    if len(every) > 48:
                        return every
        return every

    third, half = (0, 2, 3, 1), (1, 0, 3, 2)
    found = []
    for s, t in itertools.product(signs, repeat=2):
        every = grown([plain(third, s), plain(half, t)])
        if len(every) == 12:                                                                        # one map for each turn, and no more
            found.append(every)
    rename = [np.diag(s) for s in signs]
    kinds = []
    for every in found:
        if not any(all(any(same(r @ A @ r, B) for B in other) for A in every) for other in kinds for r in rename):
            kinds.append(every)

    def pair(A):
        """The two half units' turns of such a map: A q = u q (mirror image of v)."""
        spread = lambda q: numbers.T @ A @ numbers @ q                                               # as it acts on Hamilton's numbers
        one = spread(np.eye(4)[0])
        flip = np.array([1, -1, -1, -1])
        inner = np.column_stack([times(one * flip, spread(np.eye(4)[i]))[1:] for i in (1, 2, 3)])     # q -> v q (mirror image of v)
        w, x = np.linalg.eigh(np.block([[np.trace(inner), np.array([[inner[2, 1] - inner[1, 2], inner[0, 2] - inner[2, 0], inner[1, 0] - inner[0, 1]]])],
                                        [np.array([[inner[2, 1] - inner[1, 2]], [inner[0, 2] - inner[2, 0]], [inner[1, 0] - inner[0, 1]]]), inner + inner.T - np.trace(inner) * np.eye(3)]]))
        v = x[:, -1]
        u = times(one, v)
        assert all(np.allclose(spread(q), times(times(u, q), v * flip)) for q in np.eye(4))
        return u, v

    def whole(turned):
        """Whether two half turns about different axes can be done in either order: if they count opposite in the two orders, the thing has half a unit."""
        x, y = turned
        return bool(np.allclose(times(x, y), times(y, x)))

    out, ways = {"ways found": len(found), "different ones, up to signs at the contacts": len(kinds)}, [math.comb(4, n) * 2 for n in range(5)]
    for i, every in enumerate(kinds):
        halfturns = [A for A in every[1:] if same(A @ A, np.eye(4, dtype=int))]
        assert len(halfturns) == 3
        pairs = [pair(A) for A in halfturns[:2]]
        odd, even = whole([p[0] for p in pairs]), whole([p[1] for p in pairs])
        entry = {"voxel at even counts": "whole" if even else "half", "voxel at odd counts": "whole" if odd else "half"}
        film = {}
        for t in signs:                                                                             # the film run backwards may also come with signs at the ports
            A = plain((0, 1, 2, 3), t)
            u, v = pair(A)
            # the film turns each half unit over; done twice: minus for the bare half unit, and what the extra turn adds
            twice = lambda w: -1 if np.allclose(abs(w[0]), 1) else 1
            film[str(t)] = {"even": twice(v), "odd": twice(u)}
        for label, charge in (("charges with half a unit", 1), ("charges without", 0)):
            good = [(even if n % 2 == 0 else odd) == (charge * n % 2 == 0) for n in range(5)]
            entry[label] = {"whole states of 32": sum(w for w, g in zip(ways, good) if g), "whole by turns and film together, best of the film's ways": max(
                sum(w for n, (w, g) in enumerate(zip(ways, good)) if g and film[t]["even" if n % 2 == 0 else "odd"] * (-1) ** (charge * n) == 1) for t in film)}
        out["way %d" % (i + 1)] = entry
    save(folder, "ways", out)


if __name__ == "__main__":
    command, *rest = sys.argv[1:]
    globals()["run_" + command](*rest)
