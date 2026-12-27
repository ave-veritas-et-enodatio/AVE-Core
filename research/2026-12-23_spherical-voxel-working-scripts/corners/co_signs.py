"""Eight ways to count when two ends trade places, and which of them a vacuum is made of (question 157f, Q2411 to Q2416)

Usage: co_signs.py eight four|ports4|whole step price [plain] [way ...]     small pieces with all switches (co_flip.py's row), some ways or all eight
       co_signs.py turned four|ports4                       the slip: which ways single out a direction? The same piece, turned against up and down
       co_signs.py ends whole|kelvin way part of            closed nets, ends only, all sets of ring signs (whole) or all wall signs, two ways to close (Q2413, Q2414)
       co_signs.py pieces kelvin|ports way most part of price ...            connected pieces of an endless net (Q2411, Q2412, Q2415)
       co_signs.py exact price ...                          the endless nets for ends that exclude, without pieces (with the word other: do electron and positron step alike by choice?)
       co_signs.py mixed even|draw                          four corners, each of them (---) or (+-+) (Q2416)
       co_signs.py costly step ...                          an electron that costs much to make: the first order in one over the price at which the ways,
                                                            and the angles of a crossing, differ. One seam, two seams at a corner, small rings
       co_signs.py star price ...                           one corner with its four seams worked in full at high prices, against what costly adds up to
A way is three signs, + or -: for two ends at two corners, for two ends of the same charge at one corner (one up, one down), and for an electron with a
positron at one corner. (---) is exclusion. Never two ends in one and the same state at one corner. A plus in the middle singles out the direction along
which up and down are told apart, so no vacuum that looks alike in all directions can have it. Footprints of half units; electrons and positrons step alike.
The word other at the end: a positron steps with the other sign than an electron (Q2417, Q2418). Then the two are alike only on nets without odd rings.
Unit: a pair. Energies for one corner. One kind of particle and its opposite.
"""
import collections
import itertools
import sys

import numpy as np
import scipy.sparse as sp

from co_angle import NETS, Turning
from co_common import save
from co_flip import Row
from co_settle import FLIP, FOUR, SIGMA, Net, as_net, even, exclude, lowest, near, pieces, shape

WAYS = ["".join(w) for w in itertools.product("-+", repeat=3)]


def turned(net, seed):
    """The same net, turned against up and down by a turn drawn by lot."""
    q = np.linalg.qr(np.random.default_rng(seed).normal(size=(3, 3)))[0]
    return Net(net.n, net.seams, [q * np.linalg.det(q) @ np.array(w, float) for w in net.way], net.walls)


class Ends:
    """All states with as many electrons as positrons, ends only. The lit seams follow from them but for the ring signs. The moves are listed once.
    Bits: four for each corner, electron up, down, positron up, down. An end that goes or comes counts a minus for every end after it in this row that it
    trades with by a minus. most: leave out states with more pairs than that, for a quick look (levels come out a little too high)."""

    def __init__(self, net, way, most=None):
        self.net, n, self.way = net, net.n, way
        st = np.arange(1 << 4 * n, dtype=np.int64)
        charge = sum((1 if k % 4 < 2 else -1) * (st >> k & 1).astype(np.int8) for k in range(4 * n))
        self.states = st = st[(charge == 0) & (np.bitwise_count(st) <= 2 * (most or 4 * n))]
        where = np.full(1 << 4 * n, -1, np.int32)
        where[st] = np.arange(len(st), dtype=np.int32)
        self.at = [sum((st >> 4 * c + k & 1).astype(np.int8) for k in range(4)) for c in range(n)]

        def later(k):
            c, s, m = k // 4, k % 4, 0
            for j in range(k + 1, 4 * n):
                m |= (way[0 if j // 4 != c else 1 if j % 4 // 2 == s // 2 else 2] == "-") << j
            return m
        self.moves = []                                 # (what goes or comes first, what second, seam, name, forward over the seam?, spins)
        for e, (a, b) in enumerate(net.seams):
            for s in range(4):
                self.moves.append((4 * a + s, 4 * b + s, e, "electron" if s < 2 else "positron", True, (0, 0)))
            for i, j in ((a, b), (b, a)):
                for k, l in itertools.product((0, 1), repeat=2):
                    if abs(net.turn[e][k, l]) > 1e-12:
                        self.moves.append((4 * j + 2 + l, 4 * i + k, e, "pair", i == a, (k, l)))
        rows, cols, code = [], [], []
        for q, (one, two, _, name, _, _) in enumerate(self.moves):
            i = np.flatnonzero((st >> one & 1 == (name != "pair")) & (st >> two & 1 == 0)).astype(np.int32)
            x = st[i]
            odd = (np.bitwise_count((x & later(one)) ^ (x ^ 1 << one) & later(two)) & 1).astype(np.int16)      # until 27 December 2026 an eight-bit number: wrong with more than 128 moves, which no stored run had
            to = where[x ^ (1 << one | 1 << two)]
            rows.append(to[to >= 0]), cols.append(i[to >= 0]), code.append((q + len(self.moves) * odd).astype(np.int16)[to >= 0])
        r, c, d = map(np.concatenate, (rows, cols, code))
        o = np.argsort(r, kind="stable")
        self.start, self.place, self.code = np.r_[0, np.cumsum(np.bincount(r, minlength=len(st)))].astype(np.int32), c[o], d[o]
        self.kind, self.close = np.complex64 if n > 5 else np.complex128, None

    def numbers(self, s, step, pair, mirror=1):
        """What the codes stand for: first all moves with a plus, then with a minus."""
        plus, amp = self.way[0] == "+", []
        for _, _, e, name, forward, (k, l) in self.moves:
            amp.append(s[e] * (1j if plus else 1) * (pair[e] * self.net.turn[e][k, l] * (1 if plus or forward else -1) if name == "pair" else -step[e] * (mirror if name == "positron" else 1)))
        return np.array(amp + [-x for x in amp]).astype(self.kind)

    def crossings(self, s, step, pair, mirror=1):
        """All steps and pairs as a table. s: a sign for each seam. Ends that trade with a plus between corners count a quarter of a cycle for a crossing,
        forward one way and back the other. mirror -1: a positron steps with the other sign."""
        amp = self.numbers(s, step, pair, mirror)
        half = sp.csr_matrix((amp[self.code], self.place, self.start), shape=(len(self.states),) * 2)
        return half + half.getH().tocsr()

    def energy(self, s, step, pair, price, mirror=1):
        still = sum(p * a for p, a in zip(price, self.at)).astype(np.float32 if self.kind == np.complex64 else float)
        return lowest(self.crossings(s, step, pair, mirror), still, self.kind, close=self.close) / self.net.n


# ---------------------------------------------------------------- endless nets

PORTS = np.array([(1, 1, 1), (1, -1, -1), (-1, 1, -1), (-1, -1, 1)])


def pieces_of_ports(most):
    """As co_settle.pieces, for the net of four ports: lengths in quarters of its cube, corners of the first kind have even places."""
    def round_about(p):
        return [tuple(int(x) for x in np.array(p) + (d if sum(p) % 2 == 0 else -d)) for d in PORTS]

    def norm(bonds):
        first = min(p for x in bonds for p in x)
        s = tuple(4 * (x // 4) for x in first)
        return frozenset(tuple(sorted(tuple(x - y for x, y in zip(p, s)) for p in b)) for b in bonds)
    homes = [tuple(np.add(p, q)) for p in ((0, 0, 0), (0, 2, 2), (2, 0, 2), (2, 2, 0)) for q in ((0, 0, 0), (1, 1, 1))]
    now, out = {norm([(h, q)]) for h in homes for q in round_about(h)}, []
    for size in range(1, most + 1):
        out.append({k: v / len(homes) for k, v in collections.Counter(shape(sorted(x)) for x in now).items()})
        if size < most:
            now = {norm(list(x) + [y]) for x in now for p in {p for b in x for p in b} for q in round_about(p) for y in [tuple(sorted((p, q)))] if y not in x}
    return out


def endless(which, step, price, L=12, mirror=1):
    """Ends that exclude on the endless net, squares and hexagons all of one sign: a sum over waves, on a grid that leaves out standing still.
    mirror: the sign of a positron's step against an electron's, one for all seams or one for each sort of seam."""
    if which == "ports":
        kinds, cell = 2, np.array([(0, 2, 2), (2, 0, 2), (2, 2, 0)])
        seams = [(0, 1, d) for d in PORTS]
    else:
        places = [p for p in itertools.product(range(4), repeat=3) if near(np.array(p)) and len(near(np.array(p))) == 4 and sorted(x % 4 for x in p) in ([0, 1, 2], [0, 2, 3])]
        kinds, cell = len(places), 4 * np.eye(3, dtype=int)
        seams = [(i, places.index(tuple(x % 4 for x in q)), np.subtract(q, p)) for i, p in enumerate(places) for q in near(np.array(p)) if tuple(np.subtract(q, p)) > (0, 0, 0)]
    waves, total = 2 * np.pi * np.linalg.inv(cell).T, 0.
    for m in itertools.product(range(L), repeat=3):
        k = (np.array(m) + .5) / L @ waves.T if which == "ports" else waves @ ((np.array(m) + .5) / L)
        h = np.diag(np.r_[np.full(2 * kinds, price), np.full(2 * kinds, -price)]).astype(complex)
        for (a, b, d), sign in zip(seams, np.broadcast_to(mirror, len(seams))):
            turn, go = np.tensordot(d / np.linalg.norm(d), SIGMA, 1) @ FLIP, np.exp(1j * k @ d)            # from a to b
            A, B, C, D = (slice(2 * x, 2 * x + 2) for x in (a, b, kinds + a, kinds + b))
            m_ = np.zeros_like(h)
            m_[B, A] += -step * np.conj(go) * np.eye(2)
            m_[D, C] += sign * step * np.conj(go) * np.eye(2)
            m_[A, D] += go * turn
            m_[B, C] += -np.conj(go) * turn
            h += m_ + m_.conj().T
        w = np.linalg.eigvalsh(h)
        total += w[w < 0].sum() + 2 * kinds * price
    return total / L ** 3 / kinds


# ---------------------------------------------------------------- an electron that costs much to make

def fourth(times, ends, empty):
    """The level of the empty state for a high price, by four crossings one after the other: what stands before one over the price to the third power.
    times: all steps and pairs at once; ends: how many ends each state has; empty: the state without ends, once for each state of the parts."""
    over = np.where(ends > 0, 1 / np.maximum(ends, 1), 0.)[:, None]
    one = [over * times(v) for v in empty]
    three = [times(over * times(v)) for v in one]
    table = -np.array([[np.vdot(a, c) for c in three] for a in one])
    table += np.array([[np.vdot(a, b) for b in one] for a in one]) @ np.array([[np.vdot(v, times(b)) for b in one] for v in empty])
    level = np.linalg.eigvalsh((table + table.conj().T) / 2)
    assert np.ptp(level) < 1e-9                         # the state of the parts does not matter
    return float(level[0])


def costly(net, step, way=None, angle=None, s=None, mirror=1):
    """fourth() for one way to count, or for one angle of a crossing with a minus at one corner. Everything on seams all alike, a pair as the unit."""
    m, s = len(net.seams), np.ones(len(net.seams)) if s is None else s
    if way:
        table = Ends(net, way)
        V, ends, many = table.crossings(s, np.full(m, step), np.ones(m), mirror), sum(table.at), 1
        times = V.__matmul__
    else:
        table = Turning(net, -1, np.complex128)
        table.ready(s, np.full(m, step), np.ones(m), np.zeros(net.n), mirror=mirror)
        ends, many, times = table.at.sum(0), 1 << net.n, lambda v: table.times(v, np.full(net.n, np.radians(angle)))
    empty = np.zeros((many, len(ends), many), complex)
    empty[range(many), np.flatnonzero(ends == 0)[0], range(many)] = 1
    return fourth(times, ends.astype(float), empty)


def third(net, step, way, s, mirror=1):
    """The same by three crossings, what stands before one over the price squared: only a ring of three seams has any."""
    table = Ends(net, way)
    V, ends = table.crossings(np.array(s), np.full(3, step), np.ones(3), mirror), sum(table.at).astype(float)
    empty = np.zeros(len(ends), complex)
    empty[np.flatnonzero(ends == 0)[0]] = 1
    one = np.where(ends > 0, 1 / np.maximum(ends, 1), 0.) * (V @ empty)
    return float(np.vdot(one, V @ one).real)


def ring(places):
    """A closed ring of straight seams through these places."""
    P = np.array(places, float)
    return Net(len(P), [(k, (k + 1) % len(P)) for k in range(len(P))], list(np.roll(P, -1, 0) - P))


if __name__ == "__main__":
    what, arg, mirror = sys.argv[1], [a for a in sys.argv[2:] if a not in ("plain", "other")], -1 if "other" in sys.argv else 1
    said = ", positrons step with the other sign" if mirror < 0 else ""
    name, rows = f"signs_{'_'.join(sys.argv[1:])}.json".replace("+", "p").replace("---", "mmm").replace("--", "mm"), []
    if what == "eight":
        net, t, x, plain = NETS[arg[0]](), float(arg[1]), float(arg[2]), "plain" in sys.argv
        step, pair, _ = even(net, t)
        for way in arg[3:] or WAYS:
            E = Row(net, step, pair, np.full(net.n, x), rule=way, plain=plain, mirror=mirror, kind=np.complex64 if net.n > 4 else np.complex128).lowest()
            rows.append(dict(piece=arg[0], step=t, price=x, plain=plain, mirror=mirror, way=way, level=E))
            print(f"{arg[0]}, step {t:g}, price {x:g}" + (", a crossing counts nothing beside the signs" if plain else "") + said + f": ({way}) {E:.4f}", flush=True)
    elif what == "turned":
        net = NETS[arg[0]]()
        step, pair, _ = even(net, .75)
        for way in WAYS:
            E = [Row(x, step, pair, np.full(net.n, 3.), rule=way).lowest() for x in (net, turned(net, 1), turned(net, 2))]
            rows.append(dict(piece=arg[0], way=way, levels=E))
            print(f"{arg[0]}, ({way}), three ways round: {np.round(E, 4).tolist()}", flush=True)
    elif what == "ends":
        net, way, part, of = NETS[arg[0]](), arg[1], int(arg[2]), int(arg[3])
        step, pair, price = even(net, .75)
        table = Ends(net, way)
        if net.walls:
            by = net.sorted(1j if way[0] == "+" else 1)
            todo = [(k, w, by[k][w]) for k in sorted(by) for w in (0, 5)]
        else:
            todo = [("", w, s) for w, s in enumerate(net.choices())]
        for k, w, s in todo[part::of]:
            rows.append(dict(piece=arg[0], way=way, mirror=mirror, walls=k, close=w, level=table.energy(s, step, pair, price, mirror)))
            print(f"{arg[0]}, ({way}){said}, walls {k or 'none named'}, set {w}: {rows[-1]['level']:.4f}", flush=True)
        print("lowest", min(r["level"] for r in rows), flush=True)
    elif what == "pieces":
        which, way, most, part, of, prices = arg[0], arg[1], *map(int, arg[2:5]), list(map(float, arg[5:]))
        for k, (piece, many) in enumerate(x for size in (pieces if which == "kelvin" else pieces_of_ports)(most) for x in sorted(size.items())):
            if k % of != part:
                continue
            net = as_net(piece)
            step, pair, _ = even(net, .75)
            table, got = Ends(net, way), {}
            table.kind, table.close = np.complex128, 1e-4      # since 27 December 2026. In short numbers a piece with six corners is off by 1e-5, and there are hundreds a corner
            for (signs, s), (_, t) in zip(sorted((a, b[0]) for a, b in net.sorted(1j).items()), sorted((a, b[0]) for a, b in net.sorted(1).items())):
                for x in prices:
                    price = np.full(net.n, x)
                    got[f"{x:g}{signs}"] = [table.energy(s if way[0] == "+" else t, step, pair, price, mirror) * net.n, float(exclude(net, t, step, pair, price)[0] * net.n)]
            rows.append(dict(net=which, way=way, mirror=mirror, piece=piece, many=many, energy=got))
            print(f"{which}, ({way}){said}, {len(piece)} seams, {net.n} corners, {many:.3f} a corner:", {k: np.round(v, 6).tolist() for k, v in got.items()}, flush=True)
    elif what == "exact":
        for which, x in itertools.product(("kelvin", "ports"), map(float, arg)):
            rows.append(dict(net=which, price=x, mirror=mirror, level=[endless(which, .75, x, L, mirror) for L in ((4, 6) if which == "kelvin" else (10, 14))]))
            if mirror < 0 and which == "ports":             # on one, two, three of the four sorts of seams only
                rows[-1]["some"] = [endless(which, .75, x, 10, [-1] * k + [1] * (4 - k)) for k in (1, 2, 3)]
            print(f"{which}, price {x:g}, ends that exclude{said}, two grids: {np.round(rows[-1]['level'], 5).tolist()}", *(["on some seams:", np.round(rows[-1]["some"], 5).tolist()] if "some" in rows[-1] else []), flush=True)
    elif what == "costly":
        one, two = Net(2, [(0, 1)], [FOUR[0]]), {c: Net(3, [(0, 1), (0, 2)], [np.array([0, 0, 1.]), np.array([np.sqrt(1 - c * c), 0, c])]) for c in (-1 / 3, -.5, 0.)}
        square = {"flat": ring([(0, 0, 0), (1, 0, 0), (1, 1, 0), (0, 1, 0)]), "bent": ring([(0, 0, 0), (1, 0, .3), (1, 1, 0), (0, 1, .3)])}
        three = ring([(0, 0, 0), (1, 0, 0), (.5, np.sqrt(3) / 2, 0)])
        for t in map(float, arg):
            for key in [dict(way=w) for w in WAYS if w[1] == "-"] + [dict(angle=x) for x in range(0, 181, 15)]:
                a = costly(one, t, mirror=mirror, **key)
                b = {c: costly(x, t, mirror=mirror, **key) - 2 * a for c, x in two.items()}
                rows.append(dict(step=t, mirror=mirror, **key, one=a, two=b, corner=2 * a + 6 * b[-1 / 3], kelvin=2 * a + 4 * b[-.5] + 2 * b[0.]))
                if "way" in key:
                    rows[-1]["square"] = {k: (costly(x, t, mirror=mirror, **key) - costly(x, t, s=np.r_[1, 1, 1, -1], mirror=mirror, **key)) / 2 for k, x in square.items()}
                    rows[-1]["three"] = [third(three, t, key["way"], s, mirror) for s in ((1, 1, 1), (1, 1, -1))]
                print({k: v if not isinstance(v, (float, dict)) else round(v, 4) if isinstance(v, float) else {i: round(j, 4) for i, j in v.items()} for k, v in rows[-1].items()}, flush=True)
    elif what == "star":
        net, one, two = Net(5, [(0, k) for k in range(1, 5)], list(FOUR)), Net(2, [(0, 1)], [FOUR[0]]), Net(3, [(0, 1), (0, 2)], [FOUR[0], FOUR[1]])
        for way in (w for w in WAYS if w[1] == "-"):
            table, a = Ends(net, way), costly(one, .75, way, mirror=mirror)
            full = [(5 * table.energy(np.ones(4), np.full(4, .75), np.ones(4), np.full(5, x), mirror) + 8 / x) * x ** 3 for x in map(float, arg)]
            rows.append(dict(way=way, mirror=mirror, prices=arg, full=full, sum=4 * a + 6 * (costly(two, .75, way, mirror=mirror) - 2 * a)))
            print(f"one corner with its four seams, ({way}){said}, times the price to the third, at {' '.join(arg)}: {np.round(full, 3).tolist()}; four seams and six pairs of them: {rows[-1]['sum']:.3f}", flush=True)
    elif what == "mixed":
        net = NETS["four"]()
        step, pair, _ = even(net, .75)
        price = np.full(4, 3.)
        if arg[0] != "even":                            # the draws of co_flip.py drawn
            rng = np.random.default_rng([157, 24, int(arg[0])])
            step, pair = .75 * rng.uniform(.7, 1.3, 6), rng.uniform(.7, 1.3, 6)
            price = rng.uniform(1.8, 2.7, 4)
        for home in (h for k in range(5) for h in itertools.combinations(range(4), k)):
            rows.append(dict(draw=arg[0], home=home, level=Row(net, step, pair, price, rule=["+-+" if c in home else "---" for c in range(4)]).lowest()))
            print(f"{arg[0]}, corners that are (+-+): {home or 'none'}: {rows[-1]['level']:.4f}", flush=True)
    save(name, rows)
