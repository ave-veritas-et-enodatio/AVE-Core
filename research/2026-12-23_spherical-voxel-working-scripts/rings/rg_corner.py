"""Four voxels round a corner of Kelvin's foam: lines, tied and untied pairs, and ends, in full. (Q2121, Q2123, Q2124)

Usage: rg_corner.py <tied|table|walk>
  tied   nobody moves: how surely the pair of a lit wall is tied, with no end there and with two (Q2121)
  table  everything at once, against the table of the electron's steps and pairs for four voxels (Q2123)
  walk   two ends that step, with what lines and halves cost (Q2124)

Parts. A voxel has a place for a loose half (up, down, both or none) and one place for a half at each of its three walls. A wall is dark (no half
on either side) or lit (one half on each side, in any of four states). Each voxel holds an even number of halves in all, so it has whole
units only. Inside a voxel two halves trade places with a minus. Every move is a product of moves inside single voxels (checked: `act`
works them out voxel by voxel and in one long row, and the two must agree).
  X of a wall     puts the tied pair in, or takes it out
  ring current    -K X X X for the three walls round each of the four seams
  step            an end goes over a wall and keeps its half as it is, times X
  pair            two ends are made at a wall, half-turned, times X
  lit wall        costs its line; a voxel with halves that add up to L costs (2 hops / 2) L^2
"""
import itertools
import sys

import numpy as np
import scipy.sparse as sp
import scipy.sparse.linalg as spl

from rg_common import SIGMA, load, save, te, tied

UNIT_PRICE = 2.                                         # hops: hbar c / d for one whole unit
STEP = 194 / 451.7                                      # hops: a step of the light electron (section 9PJ)


def corner(which=0):
    """The four voxels round one corner of Kelvin's foam: ways of the six walls, and whether they are square."""
    f = te.Foam(*te.kelvin(3))
    x = f.around[which]
    ways = [x[j] - x[i] for i, j in te.PAIRS]
    square = np.isclose([np.linalg.norm(w) for w in ways], max(np.linalg.norm(w) for w in ways))
    assert square.sum() == 2
    return ways, square, f.area[f.walls[which]] / f.area.mean()


class Corner:
    def __init__(self, ends=None):
        """ends: None (any number), a number, or the voxels on which one end each stands."""
        self.ways, self.square, self.strength = corner()
        self.table = [tied(w) for w in self.ways]
        self.port = {}                                  # place of the half at wall w on voxel v
        for v in range(4):
            for p, w in enumerate(k for k, q in enumerate(te.PAIRS) if v in q):
                self.port[v, w] = 8 * v + 2 + 2 * p
        S = []
        halves = list(itertools.product((0, 1), repeat=2))
        for lit in itertools.product((0, 1), repeat=6):
            odd = [sum(lit[k] for k, q in enumerate(te.PAIRS) if v in q) % 2 for v in range(4)]
            loose = [((1, 2) if o else (0, 3)) for o in odd]
            if isinstance(ends, tuple):
                if [v for v in range(4) if odd[v]] != sorted(ends):
                    continue
                loose = [(1, 2) if o else (0,) for o in odd]
            on = [k for k in range(6) if lit[k]]
            for l in itertools.product(*loose):
                if isinstance(ends, int) and sum(bin(q).count("1") for q in l) != ends:
                    continue
                base = sum(q << (8 * v) for v, q in enumerate(l))
                for h in itertools.product(halves, repeat=len(on)):
                    S.append(base + sum((1 << (self.port[te.PAIRS[k][0], k] + a)) + (1 << (self.port[te.PAIRS[k][1], k] + b)) for k, (a, b) in zip(on, h)))
        self.S = np.sort(np.array(S, np.uint64))
        self.n = len(self.S)

    def count(self, places):
        return np.bitwise_count(self.S & np.uint64(sum(1 << p for p in places))).astype(float)

    def act(self, ops):
        """A product of single moves of halves, the last one first: [(place, put in or take out)]. Returns rows, columns and signs."""
        idx = np.arange(self.n)
        s = self.S.copy()
        for place, put in reversed(ops):                # which states does it act on
            b = np.uint64(1 << place)
            ok = ((s & b) == 0) == put
            s, idx = s[ok] ^ b, idx[ok]
        if not len(s):
            return idx, idx, np.zeros(0)
        # in one long row, voxel after voxel
        t, sign = self.S[idx], np.zeros(len(idx), int)
        for place, put in reversed(ops):
            sign += np.bitwise_count(t & np.uint64((1 << place) - 1))
            t = t ^ np.uint64(1 << place)
        # voxel by voxel: gather the moves of each voxel, and count only the halves on the voxel itself
        order = sorted(range(len(ops)), key=lambda k: ops[k][0] // 8)
        swaps = sum(1 for a in range(len(order)) for b in range(a) if order[b] > order[a])
        t, own = self.S[idx], np.full(len(idx), swaps)
        for k in reversed(order):
            place = ops[k][0]
            own += np.bitwise_count(t & np.uint64(((1 << place) - 1) & ~((1 << (place // 8 * 8)) - 1)))
            t = t ^ np.uint64(1 << place)
        assert ((sign - own) % 2 == 0).all(), "a voxel changed the sign of what another does"
        row = np.searchsorted(self.S, s)
        good = (row < self.n) & (self.S[np.minimum(row, self.n - 1)] == s)
        return row[good], idx[good], 1. - 2 * (sign[good] % 2)

    def matrix(self, terms):
        R, C, V = [], [], []
        for amp, ops in terms:
            if abs(amp) > 1e-14:
                r, c, v = self.act(ops)
                R.append(r), C.append(c), V.append(amp * v)
        if not R:
            return sp.csr_matrix((self.n, self.n), dtype=complex)
        return sp.csr_matrix((np.concatenate(V), (np.concatenate(R), np.concatenate(C))), shape=(self.n, self.n), dtype=complex)

    def X(self, w):
        i, j = te.PAIRS[w]
        put = [(self.table[w][a, b], [(self.port[i, w] + a, True), (self.port[j, w] + b, True)]) for a in (0, 1) for b in (0, 1)]
        out = [(np.conj(self.table[w][a, b]), [(self.port[j, w] + b, False), (self.port[i, w] + a, False)]) for a in (0, 1) for b in (0, 1)]
        return [t for t in put + out if abs(t[0]) > 1e-14]

    def times(self, *factors):
        """Products of sums of moves."""
        return [(np.prod([t[0] for t in c]), sum((t[1] for t in c), [])) for c in itertools.product(*factors)]

    def rings(self, K=1.):
        H = 0
        for s in te.TRIPLES:
            H = H - K * self.matrix(self.times(*(self.X(te.PAIRS.index(q)) for q in itertools.combinations(s, 2))))
        return H

    def steps(self, t):
        H = 0
        for w, (i, j) in enumerate(te.PAIRS):
            for a in (0, 1):
                m = self.matrix(self.times([(1., [(8 * j + a, True), (8 * i + a, False)])], self.X(w)))
                H = H - t[w] * (m + m.conj().T)
        return H

    def pairs(self, t):
        H = 0
        for w, (i, j) in enumerate(te.PAIRS):
            M = self.table[w] * np.sqrt(2)
            m = self.matrix(self.times([(M[a, b], [(8 * i + a, True), (8 * j + b, True)]) for a in (0, 1) for b in (0, 1)], self.X(w)))
            H = H + t[w] * (m + m.conj().T)
        return H

    def ends(self):
        return sp.diags(self.count([8 * v + a for v in range(4) for a in (0, 1)]))

    def lit(self, w):
        i, _ = te.PAIRS[w]
        return self.count([self.port[i, w], self.port[i, w] + 1])

    def lines(self, cost):
        return sp.diags(sum(c * self.lit(w) for w, c in enumerate(cost)))

    def units(self, U):
        """(U / 2) L^2 for every voxel, L the sum of all its halves."""
        H = 0
        for v in range(4):
            up = [8 * v + 2 * p for p in range(4)]
            z = (self.count(up) - self.count([u + 1 for u in up])) / 2
            rise = self.matrix([(1., [(u, True), (u + 1, False)]) for u in up])
            H = H + U / 2 * (rise.conj().T @ rise + sp.diags(z * z + z))
        return H

    def tie(self, w, psi):
        """How often wall w is lit, and how often its pair is tied, in the state psi: take the tied pair out and put it in again."""
        put, out = self.X(w)[:-(len(self.X(w)) // 2)], self.X(w)[len(self.X(w)) // 2:]
        return float((self.lit(w) * abs(psi) ** 2).sum()), float((psi.conj() @ (self.matrix(self.times(put, out)) @ psi)).real)


def lowest(H, k):
    H = (H + H.conj().T) / 2
    if H.shape[0] <= 1500:
        e, v = np.linalg.eigh(H.toarray())
        return e[:k], v[:, :k]
    e, v = spl.eigsh(H.tocsr(), k=k, which="SA", ncv=max(3 * k, 60), v0=np.random.default_rng(7).normal(size=H.shape[0]) + 0j, tol=1e-11)
    o = np.argsort(e)
    return e[o], v[:, o]


def costs(choice="the dearest choices", d=3.5e-29):
    r = next(x for x in load("tipping.json")["second line"] if x["choice"] == choice and x["d"] == d)
    return r["wrong_ring_hops"] / 2, r["line_hops"]


def tied_pairs():
    out = []
    for choice in ("the dearest choices", "strands alone"):
        K, (six, four) = costs(choice)
        for ends in ((), (0, 1), (0, 2), (0, 3)):
            c = Corner(ends if ends else 0)
            line = np.where(c.square, four, six)
            H = K * c.rings() + c.lines(line) + c.units(UNIT_PRICE)
            e, psi = lowest(H, 8)
            t = np.array([c.tie(w, psi[:, 0]) for w in range(6)])
            wall = "none" if not ends else "square" if c.square[te.PAIRS.index(ends)] else "six-sided"
            row = dict(choice=choice, hold=K, line=line, ends=ends, wall_between=wall, states=c.n, levels=e - e[0], lowest=e[0], lit=t[:, 0], tied=t[:, 1], tied_share=t[:, 1].sum() / t[:, 0].sum(), least_share=(t[:, 1] / t[:, 0]).min())
            out.append(row)
            print("%-19s hold %.1f; ends at %-6s wall between: %-9s %5d states; lit on the mean %.3f; tied %.5f, least wall %.5f; levels above the lowest:" % (
                choice, K, ends, wall, c.n, t[:, 0].mean(), row["tied_share"], row["least_share"]), np.round(e[1:7] - e[0], 4), flush=True)
    save("corner_tied.json", out)


def free(E, t, pairs=True, most=None, levels=True):
    """The table for four voxels: exclusive ends on 8 places, steps plain, pairs half-turned. Only even numbers of ends. Its levels, or the
    table itself with its states (bit m: place m = 2 * voxel + (0 up, 1 down) is taken)."""
    ways, _, _ = corner()
    N = np.arange(256)
    c = []
    for m in range(8):                                  # take a half from place m; the sign counts the places before it
        op = np.zeros((256, 256))
        on = N[(N >> m) & 1 == 1]
        op[on ^ (1 << m), on] = 1. - 2 * (np.bitwise_count(on & ((1 << m) - 1)) % 2)
        c.append(op)
    H = E * sum(x.T @ x for x in c).astype(complex)
    for w, (i, j) in enumerate(te.PAIRS):
        M = tied(ways[w]) * np.sqrt(2)
        for a in (0, 1):
            m = c[2 * j + a].T @ c[2 * i + a]
            H -= t[w] * (m + m.T)
        if pairs:
            m = sum(M[a, b] * c[2 * i + a].T @ c[2 * j + b].T for a in (0, 1) for b in (0, 1))
            H += t[w] * (m + m.conj().T)
    n = np.bitwise_count(N).astype(int)
    keep = n % 2 == 0 if most is None else n == most
    H = H[np.ix_(keep, keep)]
    return np.linalg.eigvalsh(H) if levels else (H, N[keep])


def table(k=20):
    """The liquid with ends in the pattern `s` of the table: every way to lay lines and tied pairs that fits s, all alike. On these states
    everything at once must do what the table does; and what is left over must lie higher than the table's lowest levels."""
    c = Corner()
    print("%d states" % c.n, flush=True)
    R, N = c.rings(), c.ends()
    _, places = free(1., np.ones(6), levels=False)
    r, col, val = [], [], []
    for m, s in enumerate(places):
        loose = sum(((int(s) >> (2 * v + a)) & 1) << (8 * v + a) for v in range(4) for a in (0, 1))
        odd = [((int(s) >> (2 * v)) & 1) ^ ((int(s) >> (2 * v + 1)) & 1) for v in range(4)]
        for lit in itertools.product((0, 1), repeat=6):
            if [sum(lit[q] for q, p in enumerate(te.PAIRS) if v in p) % 2 for v in range(4)] == odd:
                on = [q for q in range(6) if lit[q]]
                for h in itertools.product(itertools.product((0, 1), repeat=2), repeat=len(on)):
                    amp = np.prod([c.table[q][ab] for q, ab in zip(on, h)]) if on else 1.
                    if abs(amp) > 1e-14:
                        r.append(loose + sum((1 << (c.port[te.PAIRS[q][0], q] + a)) + (1 << (c.port[te.PAIRS[q][1], q] + b)) for q, (a, b) in zip(on, h)))
                        col.append(m), val.append(amp / np.sqrt(8))
    r = np.searchsorted(c.S, np.array(r, np.uint64))
    # the order of the halves in a tied pair and of the loose halves: signs of the two orders, one row
    V = sp.csr_matrix((np.array(val) * order_sign(c, r), (r, col)), shape=(c.n, len(places)))
    print("the %d states of the table are at right angles to 1: worst %.1e" % (len(places), abs((V.conj().T @ V - sp.identity(len(places)))).max()))
    K, out = 25., []
    for name, t in (("alike", np.ones(6)), ("by area", c.strength)):
        moving = c.steps(t) + c.pairs(t)
        for E in (1.5, 3.):
            H = K * R + moving + E * N
            T = free(E, t, levels=False)[0] - 4 * K * np.eye(len(places))
            miss = float(np.linalg.norm((H @ V - V @ T).toarray() if sp.issparse(H @ V - V @ T) else H @ V - V @ T, axis=0).max())
            f = np.linalg.eigvalsh(T)
            far = 1e3
            op = spl.LinearOperator(H.shape, matvec=lambda x: H @ x + far * (V @ (V.conj().T @ x)), dtype=complex)
            other = float(spl.eigsh(op, k=1, which="SA", ncv=30, v0=np.random.default_rng(3).normal(size=c.n) + 0j, tol=1e-6)[0][0])
            out.append(dict(walls=name, price=E, hold=K, table=f, worst_miss=miss, lowest_of_the_rest=other, number_of_table_levels_below=int((f < other).sum())))
            print("walls %-7s price %.1f: everything at once does what the table does, to %.1e; the rest starts at %.3f, above the lowest %d levels of the table (%.3f to %.3f)" % (
                name, E, miss, other, (f < other).sum(), f[0], f[f < other][-1]), flush=True)
    save("corner_table.json", out)


def order_sign(c, rows):
    """A state of the table is written with loose halves first, a tied pair as (here, there). In one long row, voxel after voxel, that is
    another order: the sign of the swap."""
    s, sign = c.S[rows], np.zeros(len(rows), int)
    listed = [8 * v + a for v in range(4) for a in (0, 1)]
    for w, (i, j) in enumerate(te.PAIRS):
        listed += [(c.port[i, w], c.port[i, w] + 1), (c.port[j, w], c.port[j, w] + 1)]
    before = []
    for q in listed:                                    # count pairs that stand the other way round in the long row
        q = (q,) if isinstance(q, int) else q
        here = np.zeros(len(rows), int) - 1
        for p in q:
            here = np.where((s >> np.uint64(p)) & np.uint64(1) == 1, p, here)
        for old in before:
            sign += (here >= 0) & (old > here)
        before.append(here)
    return 1. - 2 * (sign % 2)


def walk():
    c, out = Corner(2), []
    print("%d states" % c.n, flush=True)
    R, unit = c.rings(), c.units(UNIT_PRICE)
    for choice in ("the dearest choices", "strands alone"):
        K, (six, four) = costs(choice)
        line = np.where(c.square, four, six)
        for name, t in (("alike", np.ones(6)), ("by area", c.strength)):
            t = t * STEP
            f = free(0., t, pairs=False, most=2)
            full = K * R + c.steps(t) + c.lines(line) + unit
            e, _ = lowest(full, len(f))
            both = sp.diags(sum((c.count([8 * v]) * c.count([8 * v + 1]) for v in range(4))))       # two ends on one voxel, whose halves add to nought: added after
            e2, _ = lowest(full + .75 * UNIT_PRICE * both, len(f))
            fit = lambda x: (float((x - x.mean()) @ (f - f.mean()) / ((f - f.mean()) @ (f - f.mean()))), float(abs((x - x.mean()) - (f - f.mean())).max() / (f[-1] - f[0])))
            out.append(dict(choice=choice, walls=name, hold=K, levels=e, free=f, stretch_and_worst=fit(e), with_the_pull_on_one_voxel_taken_out=dict(levels=e2, stretch_and_worst=fit(e2))))
            print("%-19s walls %-7s free levels %s" % (choice, name, np.round(np.unique(np.round(f - f[0], 6)), 3)))
            print("     in full: spread %.4f against %.4f, stretch %.4f, worst level off by %.3f of the spread; with the pull between two ends on one voxel taken out: stretch %.4f, worst %.4f" % (
                e[-1] - e[0], f[-1] - f[0], *fit(e), *fit(e2)), flush=True)
    save("corner_walk.json", out)


if __name__ == "__main__":
    dict(tied=tied_pairs, table=table, walk=walk)[sys.argv[1]]()
