"""The four voxels round a corner with all states counted, for a flywheel near light's speed. (Q2142, second half)

Usage: fw_corner.py <weight in beats | slow>
fp_corner.py once more (six walls, four seams, a kind of end that is its own opposite, 250,000 states), with the cost F(J) on each voxel instead
of the slow law. Three walls and two states for an end make no more than two units on a voxel, so F is put in exactly by three points. Beside it
the count of fw_common.py for this piece, for both vacua. On so small a piece the lowest state is a blend, and where a hop is dear it is the dark
one. A beat is two hops, and a hop is given as a share of what a shut wall costs; on the foam that is .27.
"""
import sys
import time

import numpy as np
import scipy.sparse as sp
import scipy.sparse.linalg as spl
from scipy.interpolate import CubicSpline

from fw_common import Star, drawn, halves, ring, save, slow
from fp_common import SIGMA
from fp_corner import WALLS, Corner, Piece
from fp_dark import seam_hold
from fp_full import TAUS


class Turning(Corner):
    """Corner, with S^2 of each voxel kept apart."""

    def __init__(self):
        super().__init__()
        n, nw, modes = 4, 6, 256
        r = np.arange(modes)
        take = []
        for k in range(8):
            has = r[(r >> k & 1) == 1]
            sign = 1. - 2 * (np.array([bin(x & ((1 << k) - 1)).count("1") for x in has]) % 2)
            take.append(sp.csr_matrix((sign, (has ^ (1 << k), has)), shape=(modes, modes)))

        def both(ends, w, wall):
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
                    rows.append(self.where[ends.indices[at] * self.sizes + self.rest[src] + (y - x) * place])
                    cols.append(src)
                    vals.append(amp * ends.data[at])
            rows, cols, vals = map(np.concatenate, (rows, cols, vals))
            return sp.csr_matrix((vals, (rows, cols)), shape=(self.size, self.size))

        self.each = []
        for v in range(n):
            unit = sp.csr_matrix((self.size,) * 2, dtype=complex)
            for c in range(3):
                S = SIGMA[c] / 2
                ends = sum(S[s, q] * take[2 * v + s].T @ take[2 * v + q] for s in range(2) for q in range(2) if abs(S[s, q]) > 0)
                total = both(ends, 0, np.eye(5))
                for w, (a, b) in enumerate(WALLS):
                    if v in (a, b):
                        h = np.zeros((5, 5), complex)
                        h[1:, 1:] = np.kron(S, np.eye(2)) if v == a else np.kron(np.eye(2), S)
                        total = total + both(sp.identity(modes), w, h)
                unit = unit + total @ total
            self.each.append(unit)
        assert abs(sum(self.each) - self.unit).max() < 1e-12
        self.square = sum(u @ u for u in self.each)

    def level(self, P, F, v0=None):
        """P: bare price of an end; F(1), F(2) for one and two units."""
        one, two = F(np.arange(3))[1:]
        b = (two / 6 - one / 2) / 4                     # F = a x + b x^2 with x = J (J + 1) = 2 and 6
        a = one / 2 - 2 * b
        x, state = spl.eigsh(P * self.count + self.moves + a * self.unit + b * self.square, k=1, which="SA", tol=1e-9, v0=v0)
        return float(x[0]), state[:, 0]


if __name__ == "__main__":
    what = sys.argv[1]
    clock = time.time()
    C, sea, star, half = Turning(), Piece(), Star((3,)), .5
    print("%d states, %.0f s" % (C.size, time.time() - clock), flush=True)
    out = []
    for E in (3.3, 4.):
        first, second = [w for w, x in enumerate(WALLS) if 0 in x][:2]
        logs, _ = sea.answers(E, [{0: -1.}, {first: 0., second: 0.}], TAUS)
        smooth = [CubicSpline(TAUS, half * y) for y in logs]
        ends_h = CubicSpline(TAUS, np.log(half * sea.halves(E, TAUS)))
        t = np.r_[0., np.geomspace(1e-4, 200., 4000)]
        log = lambda f: np.where(t < TAUS[-1], f(np.minimum(t, TAUS[-1])), f(TAUS[-1]) + f(TAUS[-1], 1) * (t - TAUS[-1]))
        over, both = (1 / np.trapezoid(np.exp(log(f)), t) for f in smooth)
        shut, plus = both / 2, half * sea.level(E)
        number = half * (sea.level(E + 1e-3) - sea.level(E - 1e-3)) / 2e-3 / 4
        w = np.linspace(0, 60., 6001)
        ends = 2 * np.array([np.trapezoid(np.exp(log(ends_h)) * np.cos(x * t), t) for x in w])
        state = None
        for share in (.01, .03, .1, .27, .5):
            hop = share * shut
            F = (lambda J: 2 * hop * slow(1.)(J)) if what == "slow" else (lambda J, m=float(what): 2 * hop * ring(m)(J))
            h = halves(star, np.array([over]), np.array([shut]), F, drawn(number, 2), pairs_off=True)
            A, more = h["tie"], h["one_more"]
            exact, state = C.level(E - more, F, state)
            ties = 3 / 8 * 2 * shut / (shut ** 2 + w ** 2)
            rounds = lambda p: 3 * np.trapezoid(np.log1p(2 * A * p) - 2 * A * p, w) / (2 * np.pi)
            own = 4 * (rounds(ties + ends) - rounds(ties))
            best = plus + 4 * h["halves"] + own
            P, one = E - more, float(F(np.arange(2))[1])
            pair = np.array([[0, np.sqrt(.5), np.sqrt(1.5)], [np.sqrt(.5), 2 * P, 0], [np.sqrt(1.5), 0, 2 * P + 2 * one]])
            E1, e = P + .375 * one, .75 * one
            hold = half * seam_hold(E1, (1., 1., 1.), 1.) * (2 * E1 / (2 * E1 + e)) * (2 * E1 / (2 * E1 + 2 * e))
            dark = 6 * float(np.linalg.eigvalsh(pair)[0]) - 4 * hold ** 2 / (3 * e)
            lit = 6 * h["lit"] * 2 * more
            out.append(dict(weight=what, price=E, bare=E - more, share=share, exact=exact, best=best, own=own, dark=dark, miss=(best - exact) / lit, dark_miss=(dark - exact) / lit, lit_cost=lit, tie=A / hop, one_more=more / hop))
            print("weight %s, price %.1f, hop %.2f of a shut wall: one more half costs %.3f hops, ties as the slow law with A = %.3f hops | exact %.4f | full of footprints %.4f, miss %+.1f in 100 of what the lit walls cost | dark %.4f, miss %+.1f | %.0f s" % (
                what, E, share, more / hop, A / hop, exact, best, 100 * (best - exact) / lit, dark, 100 * (dark - exact) / lit, time.time() - clock), flush=True)
    save("corner_%s.json" % what, out)
