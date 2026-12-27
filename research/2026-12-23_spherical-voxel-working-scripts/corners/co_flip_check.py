"""Two points of the independent check of section 9CX, tried again (27 December 2026: F4 and F5; no line fixed beforehand)

Usage: co_flip_check.py order              does the order of the switches in a corner's row matter? Three corners, two seams at each, uneven, no electron more
       co_flip_check.py rings price mirror the smallest whole foam for (+-+) with ring signs of just plus or minus, as if no crossing counted a quarter of a cycle: all 64
                                           sets. mirror -1: a positron steps with the other sign
Unit: a pair. One kind of particle and its opposite. order: levels of the whole piece; rings: for one corner.
"""
import collections
import itertools
import sys

import numpy as np

from co_angle import NETS
from co_common import save
from co_flip import free
from co_settle import even, exclude
from co_signs import Ends


class Order:
    """All states of three corners with two seams at each: which ends are there and which seams are lit, no electron more than positrons."""

    def __init__(self, draw=27):
        self.net, rng = NETS["wall"](), np.random.default_rng(draw)
        n, S = self.net.n, len(self.net.seams)
        self.step, self.pair, self.price = .75 * rng.uniform(.7, 1.3, S), rng.uniform(.7, 1.3, S), rng.uniform(1.5, 2.6, n)
        self.at = [[e for e, x in enumerate(self.net.seams) if a in x] for a in range(n)]
        self.states = [ends | lit << 4 * n for ends in range(1 << 4 * n) if sum((1 if s < 2 else -1) * (ends >> 4 * a + s & 1) for a in range(n) for s in range(4)) == 0
                       for lit in range(1 << S) if all(((ends >> 4 * a & 15).bit_count() + sum(lit >> e & 1 for e in self.at[a])) % 2 == 0 for a in range(n))]
        self.where = {x: i for i, x in enumerate(self.states)}

    def on(self, x, a, k):
        """Is switch k of corner a on? 0 to 3: the ends, 4 and 5: the seams."""
        return x >> 4 * a + k & 1 if k < 4 else x >> 4 * self.net.n + self.at[a][k - 4] & 1

    def levels(self, row, own, many=8):
        """The lowest levels if a crossing counts a minus for each switch that is on and stands between the two it flips. own: the crossed seam's switch counts
        as well if it stands before the end's, read while the end is in."""
        n, net = self.net.n, self.net
        H = np.diag([sum(self.price[a] * (x >> 4 * a & 15).bit_count() for a in range(n)) for x in self.states]).astype(complex)

        def crossing(e, p, q, before, amp):
            for i, x in enumerate(self.states):
                if (x >> 4 * p[0] + p[1] & 1, x >> 4 * q[0] + q[1] & 1) != before:
                    continue
                y, minus = x ^ (1 << 4 * p[0] + p[1] | 1 << 4 * q[0] + q[1] | 1 << 4 * n + e), 0
                for c, s in (p, q):
                    end, seam = row.index(s), row.index(4 + self.at[c].index(e))
                    minus += sum(self.on(x, c, row[k]) for k in range(min(end, seam) + 1, max(end, seam)))
                    if own and seam < end:
                        minus += self.on(x if x >> 4 * c + s & 1 else y, c, row[seam])
                H[self.where[y], i] += amp * (-1) ** minus
                H[i, self.where[y]] += np.conj(amp) * (-1) ** minus
        for e, (a, b) in enumerate(net.seams):
            for s in range(4):
                crossing(e, (a, s), (b, s), (1, 0), 1j * self.step[e])
            for i, j in ((a, b), (b, a)):
                for k, l in itertools.product((0, 1), repeat=2):
                    if abs(net.turn[e][k, l]) > 1e-12:
                        crossing(e, (i, k), (j, 2 + l), (0, 0), -1j * self.pair[e] * net.turn[e][k, l])
        assert abs(H - H.conj().T).max() < 1e-12
        return np.linalg.eigvalsh(H)[:many]


class Plain(Ends):
    """Ends that share between corners, with the plain strengths that ends that exclude have: no quarter of a cycle, a ring's sign is plus or minus."""

    def crossings(self, s, step, pair, mirror=1):
        way, self.way = self.way, "-" + self.way[1:]                    # the signs of trading places were listed before; this only sets the strengths
        out = super().crossings(s, step, pair, mirror)
        self.way = way
        return out


if __name__ == "__main__":
    rows = []
    if sys.argv[1] == "order":
        piece = Order()
        want = np.array(free(piece.net, piece.step, piece.pair, piece.price, 0, 8))
        for places in itertools.combinations(range(6), 2):              # where the two seams stand in the row; the four ends in between in their own order
            ends, seams = iter(range(4)), iter((4, 5))
            row = [next(seams) if k in places else next(ends) for k in range(6)]
            off = [float(abs(piece.levels(row, own) - want).max()) for own in (False, True)]
            rows.append(dict(row=row, between=off[0], own_too=off[1]))
            print("".join("s" if k > 3 else "e" for k in row), f": off from ends that exclude by {off[0]:.1e} if only the switches between count, by {off[1]:.1e} if the seam's own counts too", flush=True)
    else:
        net, x, mirror = NETS["whole"](), float(sys.argv[2]), int(sys.argv[3])
        step, pair, _ = even(net, .75)
        table, price, got = Plain(net, "+-+"), np.full(5, x), collections.Counter()
        for s in net.choices():
            got[round(table.energy(s, step, pair, price, mirror), 4)] += 1
        best = float(min(exclude(net, s, step, pair, price)[0] for s in net.choices()))
        rows.append(dict(price=x, mirror=mirror, levels=sorted(got.items()), exclude=best))
        print(f"price {x:g}, positrons step {'alike' if mirror > 0 else 'with the other sign'}: (+-+) with plain ring signs, level and how many sets:", sorted(got.items()), f"; ends that exclude {best:.4f}")
    save(f"flip_check_{'_'.join(sys.argv[1:])}.json", rows)
