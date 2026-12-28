"""Two seats at a corner, one for the electron and one for the positron, each taken up or down: does an electron come out light there? (check of section 9MJ, K1, K2, K5)

Usage: co_seat_check.py check                                          the flip rule by the same roads, where a lone electron at rest has to cost the price less four steps
       co_seat_check.py lone room net most workers step price=loose ...    a lone electron at rest in an endless net (kelvin, ports, wp), by all connected pieces with up to so many seams
       co_seat_check.py count room net most workers step price=loose ...   which way to count lies lowest there
       co_seat_check.py box room step price ...                            Kelvin's voxel closed on itself: one electron more, and the first state above the vacuum
       co_seat_check.py nostep                                             the same voxel, four plain switches at a corner, no steps, up along each corner's own fourfold line:
                                                                           all signs with at most three pairs, then the best with all states (6 GB)
room: charge (one seat for each charge), kind (one seat for both), or flip (up and down of both charges at once, counted by the flip rule).
The lone electron: how the vacuum answers when an end is put in at one corner and taken out at another. That answer, turned round (its inverse), adds up over pieces:
what a piece brings beyond the pieces inside it goes to nothing unless all its seams work together. Summed over all corners, for a wave alike at every corner, it is
nought at the electron's level. With the flip rule only single seams bring anything, and the level is the price less four steps, exactly.
loose: as in co_seat.py, each missing seam puts this much on its corner's price, each seam that is there takes it off again. The sum may not depend on it.
Unit: a pair. One kind of particle, seams all alike, pull 1.
"""
import collections
import itertools
import multiprocessing
import sys

import numpy as np
import scipy.sparse as sp
import scipy.sparse.linalg as sl

from co_common import save
from co_seat import Pieces, ring_of
from co_settle import Net, corner, exclude, kelvin, turned
from co_switch import Switches, along, strengths, tables

WAYS = {"exclude": (-1, -1, 1, False), "exclude, positrons -": (-1, -1, -1, False), "exclude, plus at a corner": (-1, 1, 1, False), "exclude, plus at a corner, positrons -": (-1, 1, -1, False),
        **{f"share{', minus at a corner' * (c < 0)}{', positrons -' * (m < 0)}{', plain' * (not q)}": (1, c, m, q) for q in (True, False) for c in (1, -1) for m in (1, -1)}}
SHUT = {"flip": (1, 2, 4, 8), "charge": (3, 3, 12, 12), "kind": (15,) * 4}        # what must not be at a corner where electron up, down, positron up, down is to come


class Room:
    """States of n corners. Bits of a corner: electron up, down, positron up, down.
    minus: what two ends count that trade places at two corners, and an electron with a positron at one corner (two of one charge there: a minus)."""

    def __init__(self, n, room, minus=(-1, -1)):
        one = np.array([v for v in range(16) if all(not v >> f & 1 or v & SHUT[room][f] & ~(1 << f) == 0 for f in range(4))])
        st = np.zeros(1, np.int64)
        for c in range(n):
            st = (st[:, None] + (one << 4 * c)).ravel()
        st.sort()
        electrons = sum(3 << 4 * c for c in range(n))
        more = np.bitwise_count(st & electrons).astype(int) - np.bitwise_count(st & ~electrons).astype(int)
        self.n, self.shut, self.states = n, SHUT[room], {q: st[more == q] for q in (-1, 0, 1)}
        self.before = [((1 << 4 * c) - 1) * (minus[0] < 0) + (((3 * (minus[1] < 0)) * (f > 1) + (f % 2) * (1 << f - 1 if f else 0)) << 4 * c) for c in range(n) for f in range(4)]
        self.known = {}

    def put(self, k, more):
        """Puts end k into the states with so many electrons more than positrons."""
        if (k, more) not in self.known:
            to, st = more + (1 if k % 4 < 2 else -1), self.states[more]
            if to not in self.states:
                return None
            ok = np.flatnonzero(st & self.shut[k % 4] << k // 4 * 4 == 0)
            sign = 1. - 2 * (np.bitwise_count(st[ok] & self.before[k]) % 2)
            self.known[k, more] = sp.csr_matrix((sign, (np.searchsorted(self.states[to], st[ok] + (1 << k)), ok)), shape=(len(self.states[to]), len(st)))
        return self.known[k, more]

    def through(self, k, l, more):
        """End k put in after end l was put in (l >= 0) or taken out (l = -1 - end), by whichever sector is at hand."""
        if l >= 0:
            a = self.put(l, more)
            if a is not None:
                return self.put(k, more + (1 if l % 4 < 2 else -1)) @ a
            return self.swap(k, l) * (self.put(l, more + (1 if k % 4 < 2 else -1)) @ self.put(k, more))
        l = -1 - l
        low = more - (1 if l % 4 < 2 else -1)
        if low in self.states:
            return self.put(k, low) @ self.put(l, low).T
        return self.swap(k, l) * (self.put(l, more).T @ self.put(k, more)) if k // 4 != l // 4 else None

    def swap(self, k, l):
        """What putting in k and l counts in the other order."""
        a, b = max(k, l), min(k, l)
        return 1 - 2 * (self.before[a] >> b & 1)

    def matrix(self, seams, turn, s, step, price, mirror=1, quarter=False, more=0):
        H = sp.csr_matrix((len(self.states[more]),) * 2, dtype=complex)
        for (a, b), sign, x in zip(seams, s, turn):
            unit = sign * (1j if quarter else 1)
            for f in range(4):
                H = H + -step * unit * (1 if f < 2 else mirror) * self.through(4 * b + f, -1 - (4 * a + f), more)
            for i, j, back in ((a, b, 1), (b, a, 1 if quarter else -1)):
                for k, l in itertools.product((0, 1), repeat=2):
                    if abs(x[k, l]) > 1e-12:
                        H = H + unit * back * x[k, l] * self.through(4 * i + k, 4 * j + 2 + l, more)
        many = sum(p * np.bitwise_count(self.states[more] >> 4 * c & 15) for c, p in enumerate(np.broadcast_to(np.asarray(price, float), (self.n,))))
        return (H + H.conj().T + sp.diags(many)).tocsr()


def ground(H, count=1):
    if H.shape[0] < 700:
        e, v = np.linalg.eigh(H.toarray())
        return e[:count], v[:, 0]
    e, v = sl.eigsh(H, k=count, which="SA", tol=1e-11, v0=np.random.default_rng(5).normal(size=H.shape[0]))
    o = np.argsort(e)
    return e[o], v[:, o[0]]


def solve(H, shift, U):
    """(H + shift) Y = U for many columns at once, H + shift above nought (conjugate gradients)."""
    if H.shape[0] < 700:
        return np.linalg.solve(H.toarray() + shift * np.eye(H.shape[0]), U)
    Y, r = np.zeros_like(U), U.copy()
    p, now = r.copy(), np.einsum("ij,ij->j", r.conj(), r).real
    first = np.maximum(now, 1e-30)
    for _ in range(1000):
        if (now <= 1e-20 * first).all():
            return Y
        q = H @ p + shift * p
        a = now / np.maximum(np.einsum("ij,ij->j", p.conj(), q).real, 1e-300)
        Y += a * p
        r -= a * q
        new = np.einsum("ij,ij->j", r.conj(), r).real
        p, now = r + new / np.maximum(now, 1e-300) * p, new
    raise RuntimeError("no answer found")


def answer(room, seams, turn, step, price, ways):
    """Sum over all corners of the turned-round answer, for an electron that keeps its spin, at each energy in ways."""
    s, none = np.ones(len(seams)), 0
    H = {q: room.matrix(seams, turn, s, step, price, more=q) for q in (-1, 0, 1)}
    e, v = ground(H[none])
    ends = range(4 * room.n)                                    # an electron taken out, or a positron put in, and the other way about
    come = np.array([room.put(k, 0) @ v if k % 4 < 2 else room.put(k, 1).T @ v for k in ends]).T            # one charge up
    gone = np.array([room.put(k, -1).T @ v if k % 4 < 2 else room.put(k, 0) @ v for k in ends]).T           # one charge down
    out = []
    for w in ways:
        G = -come.conj().T @ solve(H[1], -e[0] - w, come) + (gone.conj().T @ solve(H[-1], -e[0] + w, gone)).T
        back = np.linalg.inv(G)
        up = [4 * c + f for c in range(room.n) for f in (0, 1)]
        out.append(sum(back[i, j] for i in up for j in up if (i - j) % 4 == 0).real / 2)
    return out


def alone(job):
    X, seams, step, prices, ways, room = job
    n, turn = len(X), turned([X[b] - X[a] for a, b in seams])
    missing, table = 4 - np.bincount(np.ravel(seams), minlength=n), Room(n, room)
    return {x: np.array(answer(table, seams, turn, step, x[0] + x[1] * missing, ways[x])) for x in prices}


def lone(room, name, most, workers, step, prices):
    """For each price the level of a lone electron at rest, with pieces up to 1, 2, ... seams."""
    middle, rows = {x: x[0] - 4 * step + {"flip": .1, "charge": 1.1, "kind": 2}[room] for x in prices}, []
    for size in (2, 3, 3, most):                                # small pieces first: they say round which energy to look
        pieces, ways = Pieces(name, size), {x: [middle[x] + d for d in (-.4, -.13, .13, .4)] for x in prices}
        with multiprocessing.get_context("fork").Pool(workers) as pool:
            got = pool.map(alone, [(*pieces.drawn(x), step, prices, ways, room) for x, _, _ in pieces.shapes], chunksize=1)
        for x in prices:
            one, adds, sums = np.array(ways[x]) - x[0] - 4 * x[1], [], np.zeros((size, 4))      # a corner without seams answers with its price alone
            for (piece, k, many), f in zip(pieces.shapes, got):
                corners = len({c for s in piece for c in s})
                adds.append(f[x] - corners * one - sum(m * adds[q] for q, m in pieces.smaller(piece).items()))
                sums[k - 1] += many * adds[-1]
            levels = []
            for y in one + np.cumsum(sums, 0):                  # nought of a cubic through four energies
                roots = np.roots(np.polyfit(np.array(ways[x]) - middle[x], y, 3))
                levels.append(float(middle[x] + min((r.real for r in roots if abs(r.imag) < 1e-9), key=abs)))
            middle[x] = levels[-1]
            if size == most:
                rows.append(dict(room=room, net=name, step=step, price=x[0], loose=x[1], level=levels[-1], by_size=levels, largest=float(max(abs(a).max() for a in adds))))
        if size == most:
            break
    for r in rows:
        print(f"{name}, {room}, step {step:g}, price {r['price']:g}, loose {r['loose']:g}: a lone electron at rest {r['level']:+.4f}, pieces up to 1, 2, ... seams "
              f"{[round(v, 4) for v in r['by_size']]}; the flip rule {r['price'] - 4 * step:+.4f}", flush=True)
    return rows


def ways_in(room):
    """With one seat for both an electron and a positron never meet at a corner, so what they would count there has no meaning."""
    return {w: v for w, v in WAYS.items() if room != "kind" or "at a corner" not in w}


def level(job):
    """The vacuum of one piece, for all ways to count and both signs of its ring."""
    X, seams, step, prices, room = job
    n, turn, ring, out = len(X), turned([X[b] - X[a] for a, b in seams]), ring_of(len(X), seams), {}
    missing, rooms = 4 - np.bincount(np.ravel(seams), minlength=n), {m: Room(n, room, m) for m in {w[:2] for w in ways_in(room).values()}}
    for way, (a, c, mirror, quarter) in ways_in(room).items():
        for g in (1, -1):
            s = np.ones(len(seams))
            if ring:
                got = np.prod([(1j if quarter else 1.) if d > 0 else np.conj(1j if quarter else 1.) for _, d in ring])
                s[ring[0][0]] = np.real(g * (1j if quarter and len(ring) % 2 else 1) / got)
            for x in prices:
                out[way, g, x] = out[way, 1, x] if g < 0 and not ring else ground(rooms[a, c].matrix(seams, turn, s, step, x[0] + x[1] * missing, mirror, quarter))[0][0]
    return len(ring), out


def count(room, name, most, workers, step, prices):
    pieces = Pieces(name, most)
    with multiprocessing.get_context("fork").Pool(workers) as pool:
        got = pool.map(level, [(*pieces.drawn(x), step, prices, room) for x, _, _ in pieces.shapes], chunksize=1)
    adds, sums = [], collections.defaultdict(float)
    for (x, size, many), (ring, E) in zip(pieces.shapes, got):
        inside = pieces.smaller(x)
        adds.append({k: v - sum(m * adds[q][k] for q, m in inside.items()) for k, v in E.items()})
        for (way, g, price), v in adds[-1].items():
            sums[way, price, size, ring, g] += many * v
    rings, rows = sorted({r for r, _ in got if r}), []
    for price in prices:
        by = {way: [sum(sums[way, price, k, 0, 1] for k in range(1, upto + 1)) + sum(min(sum(sums[way, price, k, r, g] for k in range(1, upto + 1)) for g in (1, -1)) for r in rings)
                    for upto in range(1, most + 1)] for way in ways_in(room)}
        for way, e in by.items():
            rows.append(dict(room=room, net=name, step=step, price=price[0], loose=price[1], way=way, level=e[-1], over=[float(a - b) for a, b in zip(e, by["exclude"])]))
        others = sorted((r for r in rows[-len(by):] if r["way"] != "exclude"), key=lambda r: r["level"])
        shares = next(r for r in others if r["way"].startswith("share"))
        print(f"{name}, {room}, step {step:g}, price {price[0]:g}, loose {price[1]:g}: exclude {by['exclude'][-1]:.4f}; next {others[0]['way']}, over it by {[round(v, 4) for v in others[0]['over']]}; "
              f"best that shares {shares['way']}, {[round(v, 4) for v in shares['over']]}", flush=True)
    return rows


def no_steps(job):
    """Four plain switches at each corner of Kelvin's closed voxel, for one set of signs, with a quarter for each crossing or without."""
    quarter, s, pairs = job
    net = kelvin()
    places = sorted({min(tuple(int(x) % 4 for x in np.add(p, t)) for t in ((0, 0, 0), (2, 2, 2))) for p in itertools.product(range(4), repeat=3) if corner(p)})
    lines = along(np.array(places) % 2 * 1.)                    # one of a corner's three places is odd: its fourfold line runs that way
    return Switches(6, net.seams, pairs).ground(strengths(net.seams, lines, lines, *tables(net.way), np.array(s, float), 0., 1, quarter), np.full(6, 3.))[0] / 6


if __name__ == "__main__":
    what, arg, rows = sys.argv[1], sys.argv[2:], []
    if what == "check":
        rows = lone("flip", "kelvin", 3, 4, .75, [(3., 0.), (3.4, 0.), (3.4, .3)])
        x, table = 2.4, Room(4, "flip")                         # four corners all joined, seams that point anywhere: all states against free ends
        small = Net(4, list(itertools.combinations(range(4), 2)), list(np.random.default_rng(3).normal(size=(6, 3))))
        one = [ground(table.matrix(small.seams, small.turn, np.ones(6), .75, x, more=q))[0][0] for q in (0, 1, -1)]
        E, least = exclude(small, np.ones(6, int), np.full(6, .75), np.ones(6), np.full(4, x))
        print(f"four corners, the flip rule: vacuum {one[0]:.8f}, free ends {4 * E:.8f}; one end more {one[1] - one[0]:.8f} and {one[2] - one[0]:.8f}, free ends {least:.8f}", flush=True)
        rows.append(dict(four=one, free=[4 * E, least]))
    elif what in ("lone", "count"):
        prices = [tuple(map(float, (x + "=0").split("=")[:2])) for x in arg[5:]]
        rows = (lone if what == "lone" else count)(arg[0], arg[1], int(arg[2]), int(arg[3]), float(arg[4]), prices)
    elif what == "box":
        net, table, step = kelvin(), Room(6, arg[0]), float(arg[1])
        for x in map(float, arg[2:]):
            E, one = [ground(table.matrix(net.seams, net.turn, np.ones(12), step, x, more=q), 2)[0] for q in (0, 1)]
            rows.append(dict(room=arg[0], step=step, price=x, vacuum=E[0] / 6, electron=one[0] - E[0], pair=E[1] - E[0]))
            print({k: round(float(v), 5) if k != "room" else v for k, v in rows[-1].items()}, flush=True)
    elif what == "nostep":
        net = kelvin()
        jobs = [(q, s, 3) for q in (True, False) for s in net.choices()]
        with multiprocessing.get_context("fork").Pool(4) as pool:
            E = pool.map(no_steps, jobs)
        best = jobs[int(np.argmin(E))]
        flip = min(exclude(net, s, np.zeros(12), np.ones(12), np.full(6, 3.))[0] for s in net.choices())
        rows.append(dict(quarter=best[0], signs=best[1], three_pairs=min(E), all_states=no_steps((*best[:2], None)), flip=flip))
        print(f"Kelvin's voxel without steps: plain switches {rows[0]['all_states']:.5f} ({min(E):.5f} with at most three pairs), the flip rule {flip:.5f}", flush=True)
    save(f"seat_check_{'_'.join(sys.argv[1:])}.json", rows)
