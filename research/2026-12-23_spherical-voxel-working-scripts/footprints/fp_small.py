"""Small pieces with all states counted. (Q2125, Q2126, Q2131)

Usage: fp_small.py <seam|hands|footprints>
  seam        one kind of end on the three voxels round a seam. Ends, walls (dark, or a pair of halves in any of its four states) and what
              the unit on each voxel costs, all in full. Every voxel holds whole units only. The lowest level, from a hop far under what the
              24 kinds of the foam have in relation to the walls' costs to one far over it, against the sums of fp_full.py for this piece
  hands       halves that share places: one seam with walls that treat both sides alike
  footprints  the counting of halves on boxes of foam
"""
import itertools
import sys

import numpy as np
import scipy.sparse as sp
import scipy.sparse.linalg as spl

from scipy.interpolate import CubicSpline

from fp_common import SIGMA, SINGLE, Sea, foam, save
from fp_dark import one_wall, seam_hold
from fp_full import TAUS, star

WAYS = np.array([[1., 0, 0], [-.5, np.sqrt(3) / 2, 0], [-.5, -np.sqrt(3) / 2, 0]])
WALLS = ((0, 1), (1, 2), (2, 0))


class Seam:
    """States: 12 places for ends (voxel, state, electron or positron) times 5 states for each wall. Kept: those with an even number of halves
    on each voxel. A wall's states: dark, then up up, up down, down up, down down for the halves at its first and second voxel."""

    def __init__(self):
        place = lambda v, s, q: 4 * v + 2 * s + q
        full = 4096 * 125
        bits = np.arange(full) // 125
        rest = np.arange(full) % 125
        wall = np.stack([rest // 25, rest // 5 % 5, rest % 5])
        filled = lambda k: bits >> k & 1
        parity = np.stack([sum(filled(4 * v + k) for k in range(4)) for v in range(3)])
        for w, (a, b) in enumerate(WALLS):
            parity[a] += wall[w] > 0
            parity[b] += wall[w] > 0
        keep = np.flatnonzero((parity % 2 == 0).all(0))
        cut = sp.csr_matrix((np.ones(len(keep)), (keep, np.arange(len(keep)))), shape=(full, len(keep)))
        one5, walls_one = sp.identity(5), sp.identity(125, format="csr")
        take = []                                       # ends exclude: they trade places with a minus
        for k in range(12):
            r = np.arange(4096)
            has = r[(r >> k & 1) == 1]
            sign = 1. - 2 * (np.array([bin(x & ((1 << k) - 1)).count("1") for x in has]) % 2)
            take.append(sp.csr_matrix((sign, (has ^ (1 << k), has)), shape=(4096, 4096)))
        on_wall = lambda w, o: sp.kron(sp.kron(o if w == 0 else one5, o if w == 1 else one5), o if w == 2 else one5, "csr")
        self.number = sum(t.T @ t for t in take)
        moves = sp.csr_matrix((full, full), dtype=complex)
        for w, (a, b) in enumerate(WALLS):
            T = np.tensordot(WAYS[w], SIGMA, 1) @ SINGLE
            tied = np.r_[0, T.ravel() / np.sqrt(2)]
            X = sp.csr_matrix(np.outer(tied, np.eye(5)[0]) + np.outer(np.eye(5)[0], tied.conj()))
            step = sum(take[place(b, s, q)].T @ take[place(a, s, q)] for s in range(2) for q in range(2))
            pair = sum(T[s, r] * take[place(a, s, q)].T @ take[place(b, r, 1 - q)].T for s in range(2) for r in range(2) for q in range(2) if abs(T[s, r]) > 1e-14)
            go = -step + pair
            moves = moves + sp.kron(go + go.getH(), on_wall(w, X), "csr")
        unit = sp.csr_matrix((full, full), dtype=complex)
        for v in range(3):
            total = [sp.csr_matrix((full, full), dtype=complex) for _ in range(3)]
            for c in range(3):
                S = SIGMA[c] / 2
                ends = sum(S[s, r] * take[place(v, s, q)].T @ take[place(v, r, q)] for s in range(2) for r in range(2) for q in range(2) if abs(S[s, r]) > 0)
                total[c] = total[c] + sp.kron(ends, walls_one, "csr")
                for w, (a, b) in enumerate(WALLS):
                    if v in (a, b):
                        h = np.kron(S, np.eye(2)) if v == a else np.kron(np.eye(2), S)
                        total[c] = total[c] + sp.kron(sp.identity(4096), on_wall(w, sp.csr_matrix(np.block([[np.zeros((1, 1)), np.zeros((1, 4))], [np.zeros((4, 1)), h]]))), "csr")
            unit = unit + sum(t @ t for t in total)
        chop = lambda M: (cut.T @ M @ cut).tocsr()
        self.moves, self.unit, self.count = chop(moves), chop(unit), chop(sp.kron(self.number, walls_one, "csr"))
        tied = [np.r_[0, (np.tensordot(WAYS[w], SIGMA, 1) @ SINGLE).ravel() / np.sqrt(2)] for w in range(3)]
        two = [np.stack([np.eye(5)[0], x], 1) for x in tied]                            # walls dark or tied, and nothing else
        both = cut.T @ sp.kron(sp.identity(4096), sp.csr_matrix(np.kron(np.kron(two[0], two[1]), two[2])), "csc")
        self.two = both[:, np.flatnonzero(np.asarray(abs(both).sum(0)).ravel() > 0)].tocsr()
        self.lit = [chop(sp.kron(sp.identity(4096), on_wall(w, sp.diags([0., 1, 1, 1, 1])), "csr")) for w in range(3)]
        self.size = len(keep)

    def table(self, E, A):
        """Prices E hold the 3/4 A of an end's own half."""
        return (E - .75 * A) * self.count + self.moves + A * self.unit

    def lowest(self, E, A, k=1):
        level, state = spl.eigsh(self.table(E, A), k=k, which="SA", tol=1e-10)
        order = np.argsort(level)
        return level[order], state[:, order]


def free_ends(E, flux):
    """All 12 places: levels of one kind on a seam whose walls are open, with ring sign flux; and the lowest level of the sea."""
    q = E * np.eye(6, dtype=complex)
    for w, (a, b) in enumerate(WALLS):
        x = flux if w == 2 else 1.
        p = x * np.tensordot(WAYS[w], SIGMA, 1)
        q[2 * b:2 * b + 2, 2 * a:2 * a + 2] += -x * np.eye(2) + p
        q[2 * a:2 * a + 2, 2 * b:2 * b + 2] += -x * np.eye(2) - p
    s = np.linalg.svd(q, compute_uv=False)
    return s, 6 * E - s.sum()


def hands():
    """Ends that share places, walls that treat both sides alike: a step counts i one way and -i the other. Levels for both hands of a seam."""
    out = []
    for E in (5., 8., 14., 20.):
        row = dict(price=E)
        for hand in (1, -1):
            S, P = np.zeros((6, 6), complex), np.zeros((6, 6), complex)
            for w, (a, b) in enumerate(WALLS):
                x = 1j * hand
                S[2 * b:2 * b + 2, 2 * a:2 * a + 2] += x * np.eye(2)
                S[2 * a:2 * a + 2, 2 * b:2 * b + 2] += np.conj(x) * np.eye(2)
                p = x * np.tensordot(WAYS[w], SIGMA, 1)
                P[2 * b:2 * b + 2, 2 * a:2 * a + 2] += p
                P[2 * a:2 * a + 2, 2 * b:2 * b + 2] += -p.conj().T
            one = E * np.eye(6)
            M = np.block([[one - S, P], [P.conj().T, one + S]])
            low = np.linalg.cholesky(M)                 # fails if the vacuum does not hold
            row["share, hand %+d" % hand] = float(np.abs(np.linalg.eigvalsh(low.conj().T @ np.diag([1.] * 6 + [-1.] * 6) @ low)).sum() / 2 - 6 * E)
        row["exclude, ring plus"], row["exclude, ring minus"] = free_ends(E, 1)[1], free_ends(E, -1)[1]
        out.append(row)
        print({k: round(v, 10) for k, v in row.items()}, "| hands differ by %.1e, ring signs by %.4f" % (abs(row["share, hand +1"] - row["share, hand -1"]), row["exclude, ring minus"] - row["exclude, ring plus"]))
    save("hands.json", out)


def footprints(moves=1000, spheres=200):
    """Pairs and steps in any order from a dark start; then count the lit walls round regions."""
    rng = np.random.default_rng(11)
    out = []
    for which in ("kelvin", 0, 1, 2, 3, 4):
        f = foam(which, 3)
        i, j = np.array(f.ends).T
        ends, lit = np.zeros(f.n, int), np.zeros(f.nw, int)
        for _ in range(moves):
            w = rng.integers(f.nw)
            a, b = (i[w], j[w]) if rng.random() < .5 else (j[w], i[w])
            if ends[a] and rng.random() < .8:           # an end steps over the wall
                ends[a] -= 1
                ends[b] += 1
            else:                                       # a pair is made at it
                ends[a] += 1
                ends[b] += 1
            lit[w] ^= 1
        wrong = 0
        for _ in range(spheres):
            inside = np.zeros(f.n, bool)
            inside[rng.integers(f.n)] = True
            for _ in range(rng.integers(0, f.n // 2)):  # a region that grows by neighbors
                rim = np.flatnonzero(inside[i] != inside[j])
                w = rng.choice(rim)
                inside[i[w]] = inside[j[w]] = True
            wrong += int((lit[inside[i] != inside[j]].sum() - ends[inside].sum()) % 2)
        halves = ends + np.bincount(i, lit, f.n).astype(int) + np.bincount(j, lit, f.n).astype(int)
        out.append(dict(foam=which, voxels=f.n, ends=int(ends.sum()), lit=int(lit.sum()), walls=f.nw, regions=spheres, wrong=wrong, voxels_with_odd_halves=int((halves % 2).sum())))
        print(out[-1])
    save("footprints.json", out)


def started_dark(S, E=5., k=20):
    """Turning costs nothing: levels in the space that moves reach from the dark start, against free ends round a ring that counts plus or minus."""
    H = (S.two.getH() @ S.table(E, 0.) @ S.two).tocsr()
    dark = np.flatnonzero((S.two.getH() @ (S.count + sum(S.lit)) @ S.two).diagonal().real < 1e-12)
    x = np.zeros(H.shape[0])
    x[dark] = 1
    for _ in range(12):                                 # which states moves reach
        x = (abs(H) @ x + x > 0) * 1.
    leaves = abs(S.table(E, 0.) @ S.two - S.two @ H).max()
    found = np.sort(spl.eigsh(H, k=3 * k, ncv=12 * k, which="SA", tol=1e-12)[0])[:k]
    table = []
    for flux in (1, -1):
        s, sea = free_ends(E, flux)
        one = np.repeat(s, 2)                           # an electron or a positron in each level
        table += [sea + sum(one[list(c)]) for number in (0, 2, 4) for c in itertools.combinations(range(12), number)]
    table = np.sort(table)[:k]
    out = dict(price=E, states=H.shape[0], reached=int(x.sum()), leaves_that_space=float(leaves), counted=found, free_ends=table, worst=float(np.abs(found - table).max()))
    print("started dark: %d of %d states with dark or tied walls are reached, moves leave them by %.0e; 20 lowest levels %.4f to %.4f, against free ends worst miss %.1e" % (
        out["reached"], out["states"], leaves, found[0], found[-1], out["worst"]))
    save("started_dark.json", out)


class Piece(Sea):
    """The seam as a sea of its own, for the sums of fp_full.py."""

    def __init__(self):
        self.n = self.nw = 3
        self.ratio, self.t = 1., np.ones(3)
        self.i, self.j = np.array(WALLS).T
        self.turn = np.tensordot(WAYS, SIGMA, 1)
        self.phase = np.ones((1, 3))


def seam():
    """Lowest level in full against the sums: walls lit and dark at once (all orders on each voxel), and the dark vacuum."""
    S, sea = Seam(), Piece()
    started_dark(S)
    out = []
    for E in (2.6, 3., 4.):
        logs, costs = sea.answers(E, [{0: -1.}, {0: 0.}, {0: 0., 1: 0.}], TAUS)
        smooth = [CubicSpline(TAUS, y) for y in logs]
        halves = CubicSpline(TAUS, np.log(sea.halves(E, TAUS)))
        t = np.r_[0., np.geomspace(1e-4, 200., 4000)]
        log = lambda f: np.where(t < TAUS[-1], f(np.minimum(t, TAUS[-1])), f(TAUS[-1]) + f(TAUS[-1], 1) * (t - TAUS[-1]))
        over, both = (1 / np.trapezoid(np.exp(log(f)), t) for f in (smooth[0], smooth[2]))
        shut, plus = both / 2, sea.level(E)
        w = np.linspace(0, 60., 6001)
        m = np.exp(log(halves))
        ends = 2 * np.array([np.trapezoid(m * np.cos(x * t), t) for x in w])
        print("price %.1f: one kind, a wall turned over costs %.4f, two shut %.4f, level %.4f" % (E, over, both, plus))
        for share in (.03, .1, .2, .27, .4, .7, 1.2, 2.5, 6.):                           # hop over the cost of a shut wall; on the foam .27
            A = share * shut
            exact = S.lowest(E, A)[0][0]
            e = 1.5 * A
            level, _ = star((2,), (over,), (shut,), A)
            alone = over / 2 - np.hypot(over, e) / 2
            ties = 2 / 8 * 2 * shut / (shut ** 2 + w ** 2)
            rounds = lambda p: 3 * np.trapezoid(np.log1p(2 * A * p) - 2 * A * p, w) / (2 * np.pi)
            limit = plus + 3 * e / 2
            best = limit + 3 * alone + 3 * (level - 2 * (e / 2 + alone)) + 3 * (rounds(ties + ends) - rounds(ties))
            second = limit - 3 * (e / 2) ** 2 / over - 3 * 3 / 16 * A ** 2 / both + 3 * (rounds(ties + ends) - rounds(ties))
            apart = 3 * one_wall(E, A, 1)
            hold = seam_hold(E, (1., 1., 1.), 1.) * (2 * E / (2 * E + e)) * (2 * E / (2 * E + 2 * e))
            dark = apart - hold ** 2 / (3 * e)
            r = dict(price=E, share=share, hop=A, exact=exact, limit=limit, second_order=second, best=best, dark=dark, pairs_cost=3 * e / 2)
            out.append(r)
            print("  hop %.2f of a shut wall: exact %.4f | full of rings: limit %.4f, second order %.4f, best %.4f, miss %+.1f in 100 of the pairs' cost | dark %.4f" % (
                share, exact, limit, second, best, 100 * (best - exact) / (3 * e / 2), dark), flush=True)
    save("seam.json", out)


if __name__ == "__main__":
    dict(hands=hands, footprints=footprints, seam=seam)[sys.argv[1]]()
