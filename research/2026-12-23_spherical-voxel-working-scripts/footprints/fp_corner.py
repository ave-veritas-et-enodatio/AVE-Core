"""The four voxels round a corner, six walls and four seams, with all states counted. (Q2131; added after one seam turned out too small)

Usage: fp_corner.py
On one seam all three walls turn over the same ring, so they do not act one by one as on a foam. Round a corner each wall turns over two seams
of its own. To keep it small the ends are here a kind that is its own opposite: half of what an electron with its positron brings, and half as
many states of an end (rg_count.py). Ends, walls (dark, or a pair of halves in any of its four states) and what the unit on each voxel costs,
all in full: 250,000 states with whole units on every voxel.
"""
import itertools
import time

import numpy as np
import scipy.sparse as sp
import scipy.sparse.linalg as spl
from scipy.interpolate import CubicSpline

from fp_common import SIGMA, SINGLE, Sea, save
from fp_dark import seam_hold
from fp_full import TAUS, star

AT = np.array([[1, 1, 1], [1, -1, -1], [-1, 1, -1], [-1, -1, 1]]) / np.sqrt(8)
WALLS = list(itertools.combinations(range(4), 2))
WAYS = np.array([AT[b] - AT[a] for a, b in WALLS])


class Corner:
    def __init__(self):
        n, nw = 4, 6
        modes, sizes = 256, 5 ** nw
        full = modes * sizes
        bits, rest = np.arange(full) // sizes, np.arange(full) % sizes
        parity = np.stack([(bits >> 2 * v & 1) + (bits >> 2 * v + 1 & 1) for v in range(n)])
        for w, (a, b) in enumerate(WALLS):
            lit = rest // 5 ** (nw - 1 - w) % 5 > 0
            parity[a] += lit
            parity[b] += lit
        keep = np.flatnonzero((parity % 2 == 0).all(0))
        self.size, self.keep = len(keep), keep
        where = np.full(full, -1)
        where[keep] = np.arange(len(keep))
        r = np.arange(modes)
        take = []
        for k in range(8):
            has = r[(r >> k & 1) == 1]
            sign = 1. - 2 * (np.array([bin(x & ((1 << k) - 1)).count("1") for x in has]) % 2)
            take.append(sp.csr_matrix((sign, (has ^ (1 << k), has)), shape=(modes, modes)))
        self.bits, self.rest, self.where, self.sizes = bits[keep], rest[keep], where, sizes

        def both(ends, w, wall):
            """ends (on the 256 states of the ends) times wall (5 by 5, on wall w), in the kept states."""
            ends, wall = sp.csc_matrix(ends), sp.csc_matrix(wall)
            place = 5 ** (nw - 1 - w)
            digit = self.rest // place % 5
            rows, cols, vals = [], [], []
            for x in range(5):
                here = np.flatnonzero(digit == x)
                for y, amp in zip(wall.indices[wall.indptr[x]:wall.indptr[x + 1]], wall.data[wall.indptr[x]:wall.indptr[x + 1]]):
                    b = self.bits[here]
                    count = np.diff(ends.indptr)[b]
                    src = np.repeat(here, count)
                    at = np.repeat(ends.indptr[b], count) + np.arange(count.sum()) - np.repeat(np.cumsum(count) - count, count)
                    to = where[ends.indices[at] * sizes + self.rest[src] + (y - x) * place]
                    rows.append(to)
                    cols.append(src)
                    vals.append(amp * ends.data[at])
            rows, cols, vals = map(np.concatenate, (rows, cols, vals))
            assert (rows >= 0).all()
            return sp.csr_matrix((vals, (rows, cols)), shape=(self.size, self.size))

        moves = sp.csr_matrix((self.size, self.size), dtype=complex)
        for w, (a, b) in enumerate(WALLS):
            T = np.tensordot(WAYS[w], SIGMA, 1) @ SINGLE
            tied = np.r_[0, T.ravel() / np.sqrt(2)]
            X = np.outer(tied, np.eye(5)[0]) + np.outer(np.eye(5)[0], tied.conj())
            step = sum(take[2 * b + s].T @ take[2 * a + s] for s in range(2))
            pair = sum(T[s, q] * take[2 * a + s].T @ take[2 * b + q].T for s in range(2) for q in range(2) if abs(T[s, q]) > 1e-14)
            go = -step + pair
            moves = moves + both(go + go.getH(), w, X)
        unit = sp.csr_matrix((self.size, self.size), dtype=complex)
        one5 = np.eye(5)
        for v in range(n):
            for c in range(3):
                S = SIGMA[c] / 2
                ends = sum(S[s, q] * take[2 * v + s].T @ take[2 * v + q] for s in range(2) for q in range(2) if abs(S[s, q]) > 0)
                total = both(ends, 0, one5)
                for w, (a, b) in enumerate(WALLS):
                    if v in (a, b):
                        h = np.zeros((5, 5), complex)
                        h[1:, 1:] = np.kron(S, np.eye(2)) if v == a else np.kron(np.eye(2), S)
                        total = total + both(sp.identity(modes), w, h)
                unit = unit + total @ total
        self.moves, self.unit = moves, unit
        self.count = sp.diags(np.array([bin(x).count("1") for x in range(modes)])[self.bits].astype(float)).tocsr()

    def lowest(self, E, A, v0=None):
        level, state = spl.eigsh((E - .75 * A) * self.count + self.moves + A * self.unit, k=1, which="SA", tol=1e-9, v0=v0)
        return float(level[0]), state[:, 0]


class Piece(Sea):
    """The corner as a sea of its own, for the sums of fp_full.py."""

    def __init__(self):
        self.n, self.nw = 4, 6
        self.ratio, self.t = 1., np.ones(6)
        self.i, self.j = np.array(WALLS).T
        self.turn = np.tensordot(WAYS, SIGMA, 1)
        self.phase = np.ones((1, 6))


def one_wall(E, A):
    """One wall and a kind that is its own opposite: a pair with no unit on either voxel, or a whole one on both."""
    bare = E - .75 * A
    H = np.array([[0, np.sqrt(2) * .5, np.sqrt(1.5)], [np.sqrt(2) * .5, 2 * bare, 0], [np.sqrt(1.5), 0, 2 * bare + 4 * A]])
    return float(np.linalg.eigvalsh(H)[0])


if __name__ == "__main__":
    clock = time.time()
    C, sea, half = Corner(), Piece(), .5
    print("%d states, %.0f s" % (C.size, time.time() - clock), flush=True)
    out = []
    for E in (3.3, 4.):
        first, second = [w for w, x in enumerate(WALLS) if 0 in x][:2]
        logs, costs = sea.answers(E, [{0: -1.}, {0: 0.}, {first: 0., second: 0.}], TAUS)
        smooth = [CubicSpline(TAUS, half * y) for y in logs]
        halves = CubicSpline(TAUS, np.log(half * sea.halves(E, TAUS)))
        t = np.r_[0., np.geomspace(1e-4, 200., 4000)]
        log = lambda f: np.where(t < TAUS[-1], f(np.minimum(t, TAUS[-1])), f(TAUS[-1]) + f(TAUS[-1], 1) * (t - TAUS[-1]))
        over, both = (1 / np.trapezoid(np.exp(log(f)), t) for f in (smooth[0], smooth[2]))
        shut, plus = both / 2, half * sea.level(E)
        w = np.linspace(0, 60., 6001)
        ends = 2 * np.array([np.trapezoid(np.exp(log(halves)) * np.cos(x * t), t) for x in w])
        print("price %.1f: a wall turned over costs %.4f, two shut %.4f, level %.4f; counted without turning costs %.4f" % (E, over, both, plus, C.lowest(E, 0.)[0]), flush=True)
        state = None
        for share in (.03, .1, .2, .27, .4, .7, 1.2):   # hop over the cost of a shut wall; on the foam .27
            A = share * shut
            exact, state = C.lowest(E, A, state)
            e = 1.5 * A
            level, _ = star((3,), (over,), (shut,), A)
            alone = over / 2 - np.hypot(over, e) / 2
            ties = 3 / 8 * 2 * shut / (shut ** 2 + w ** 2)
            rounds = lambda p: 3 * np.trapezoid(np.log1p(2 * A * p) - 2 * A * p, w) / (2 * np.pi)
            limit = plus + 6 * e / 2
            own = 4 * (rounds(ties + ends) - rounds(ties))
            best = limit + 6 * alone + 4 * (level - 3 * (e / 2 + alone)) + own
            order2 = limit - 6 * (e / 2) ** 2 / over - 12 * 3 / 16 * A ** 2 / both + own
            hold = half * seam_hold(E, (1., 1., 1.), 1.) * (2 * E / (2 * E + e)) * (2 * E / (2 * E + 2 * e))
            dark = 6 * one_wall(E, A) - 4 * hold ** 2 / (3 * e)
            r = dict(price=E, share=share, hop=A, exact=exact, limit=limit, second_order=order2, best=best, dark=dark, pairs_cost=6 * e / 2)
            out.append(r)
            print("  hop %.2f of a shut wall: exact %.4f | full of rings: limit %.4f, second order %.4f, best %.4f, miss %+.1f in 100 of the pairs' cost | dark %.4f, miss %+.1f | %.0f s" % (
                share, exact, limit, order2, best, 100 * (best - exact) / (6 * e / 2), dark, 100 * (dark - exact) / (6 * e / 2), time.time() - clock), flush=True)
    save("corner.json", out)
