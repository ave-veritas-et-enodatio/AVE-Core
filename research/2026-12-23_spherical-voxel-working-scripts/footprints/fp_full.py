"""The vacuum in which every wall is lit and dark at once: what its walls and voxels cost, and what they win back. (Q2128, Q2129, Q2131)

Usage: fp_full.py     prints the parts for 24 kinds on Kelvin's foam
Start: X = 1 on every wall, the ends of all kinds in their lowest state. A lit wall costs e = 1.5 hops for its two halves, so half of that on
the mean. That energy is a true upper limit. The rest is second order in the hop A, and then beyond:
  a wall that is not lit half of the time     gains (e/2)^2 / (what turning its sign costs)
  two halves h, h' at two walls of one voxel  A L (L + 1) holds 2 A h.h', which puts both pairs into another state than the tied one. Both
                                              walls are shut then until it is taken back
How the ends take it is in Sea.answers, in full. All orders: one voxel with its 14 walls counted in full (star), each wall with two costs, for
its sign turned over and for being shut, that give the same second order. The halves of the ends on the voxel are counted in as one swinging
thing. For comparison the sum over all rounds (the usual random phase sum), which leaves out that a pair in another state keeps its wall lit.
"""
import itertools
import sys

import numpy as np
import scipy.sparse as sp
import scipy.sparse.linalg as spl
from scipy.interpolate import CubicSpline

from fp_common import KINDS, Sea, foam, pieces, save

TAUS = np.r_[0., np.geomspace(2e-3, 6., 34)]


class Answers:
    """For one kind at one price: logs of the sea's answers, as smooth functions of tau, for a wall turned over, a wall shut and two shut."""

    def __init__(self, sea, E):
        self.sea, self.E = sea, E
        kinds = pieces(sea)
        at0 = sea.walls_of[0]
        corners = np.diff(sea.f.d1.tocsc().indptr)
        way = {w: (1 if sea.i[w] == 0 else -1) * sea.f.way[w] / np.linalg.norm(sea.f.way[w]) for w in at0}
        self.pairs = {}                                 # two walls of one voxel, by their corners and the angle between them
        for a, b in itertools.combinations(at0, 2):
            key = (*sorted((int(corners[a]), int(corners[b]))), round(float(way[a] @ way[b]), 3))
            self.pairs.setdefault(key, [a, b, 0])[2] += 1
        self.walls = kinds
        changes = [{w: x} for w, _ in kinds.values() for x in (-1., 0.)] + [{a: 0., b: 0.} for a, b, _ in self.pairs.values()]
        logs, costs = sea.answers(E, changes, TAUS)
        smooth = [CubicSpline(TAUS, y) for y in logs]
        k = len(kinds)
        self.over = {c: smooth[2 * a] for a, c in enumerate(kinds)}
        self.shut = {c: smooth[2 * a + 1] for a, c in enumerate(kinds)}
        self.both = dict(zip(self.pairs, smooth[2 * k:]))
        self.settled = {c: (costs[2 * a], costs[2 * a + 1]) for a, c in enumerate(kinds)}
        self.halves = CubicSpline(TAUS, np.log(sea.halves(E, TAUS)))
        self.level = sea.level(E) / sea.n

    def time(self, log, N, extra=0.):
        """Integral of exp(N log(tau) - extra tau); one over it is the cost that counts in second order."""
        t = np.r_[0., np.geomspace(1e-4, 6., 600)]
        y = np.exp(N * log(t) - extra * t)
        return float(np.trapezoid(y, t))


def swings(quanta=3):
    """Three swings, for x, y and z, with up to so many quanta: how far each is out, and the number of quanta."""
    basis = [k for k in itertools.product(range(quanta + 1), repeat=3) if sum(k) <= quanta]
    where = {k: i for i, k in enumerate(basis)}
    out = []
    for a in range(3):
        m = sp.lil_matrix((len(basis),) * 2)
        for k in basis:
            if k[a]:
                m[where[k[:a] + (k[a] - 1,) + k[a + 1:]], where[k]] = np.sqrt(k[a])
        out.append((m + m.T).tocsr())
    return out, sp.diags([float(sum(k)) for k in basis]).tocsr()


def star(ns, over, shut, A, ends=None):
    """One voxel in full: ns walls of each sort, with cost over (sign turned) and shut (pair in another state). The far half of each pair
    costs 3/4 A when the wall is lit, the near halves A L (L + 1) all together. Returns the lowest level and the mean openness X of each sort.
    ends = (g2, cost): the halves of all ends on this voxel, taken as one swinging thing, g2 the mean square of each of its three parts. What
    they cost by themselves is in the prices and is taken off."""
    states = ["+", "-", "x", "y", "z"]
    root = np.sqrt(.5)
    to_s = np.array([root, -root, 0, 0, 0])             # the tied pair in terms of + and -
    lit = np.zeros((5, 5))
    lit[:2, :2] = np.outer(to_s[:2], to_s[:2])
    lit[2:, 2:] = np.eye(3)
    spin = np.zeros((3, 5, 5), complex)
    for a in range(3):
        t = np.eye(5)[2 + a]
        spin[a] = .5 * (np.outer(t, to_s) + np.outer(to_s, t))
        for b, c in itertools.product(range(3), repeat=2):
            spin[a, 2 + b, 2 + c] += -.5j * (a - b) * (b - c) * (c - a) / 2
    parts = []
    for n, co, cs in zip(ns, over, shut):
        basis = [k for k in itertools.product(range(n + 1), repeat=5) if sum(k) == n]
        where = {k: i for i, k in enumerate(basis)}

        def many(o):
            r, c, v = [], [], []
            for i, k in enumerate(basis):
                for x, y in zip(*np.nonzero(np.abs(o) > 1e-15)):
                    if k[y] == 0:
                        continue
                    new = list(k)
                    new[y] -= 1
                    f = np.sqrt(k[y] * (new[x] + 1))
                    new[x] += 1
                    r.append(where[tuple(new)])
                    c.append(i)
                    v.append(o[x, y] * f)
            return sp.csr_matrix((v, (r, c)), shape=(len(basis), len(basis)))

        own = np.diag([0, co, cs, cs, cs]) + .75 * A * lit
        parts.append(dict(own=many(own), spin=[many(s) for s in spin], X=many(np.diag([1., -1, 0, 0, 0])), n=n, size=len(basis)))
    ones = [sp.identity(p["size"], format="csr") for p in parts]

    def spread(k, m):
        out = sp.identity(1, format="csr")
        for l in range(len(parts)):
            out = sp.kron(out, m if l == k else ones[l], "csr")
        return out

    own = sum(spread(k, p["own"]) for k, p in enumerate(parts))
    spins = [sum(spread(k, p["spin"][a]) for k, p in enumerate(parts)) for a in range(3)]
    first = 1
    if ends:
        out, number = swings()
        first, one = number.shape[0], sp.identity(own.shape[0], format="csr")
        many_ends = lambda m: sp.kron(m, sp.identity(first), "csr")
        own = many_ends(own) + ends[1] * sp.kron(one, number, "csr")
        spins = [many_ends(s) + np.sqrt(ends[0]) * sp.kron(one, x, "csr") for s, x in zip(spins, out)]
    H = spl.LinearOperator(own.shape, matvec=lambda x: own @ x + A * sum(s @ (s @ x) for s in spins), dtype=complex)
    start = np.zeros(own.shape[0], complex)
    index = 0
    for p in parts:                                     # all walls open
        index = index * p["size"] + p["size"] - 1
    start[index * first] = 1
    level, state = spl.eigsh(H, k=1, which="SA", v0=start + 1e-3, tol=1e-9)
    if ends:
        return float(level[0]) - 3 * A * ends[0], None
    x = state[:, 0]
    return float(level[0]), [float((x.conj() @ (spread(k, p["X"]) @ x)).real / p["n"]) for k, p in enumerate(parts)]


def full(ans, N, A):
    """All parts for N kinds and a hop A (in pairs' strengths), a voxel. Kelvin's foam."""
    sea, e = ans.sea, 1.5 * A
    out = dict(kinds=N, price=ans.E, hop=A, ends=N * ans.level, halves_cost=sum(n / 2 * e / 2 for _, n in ans.walls.values()))
    out["upper_limit"] = out["ends"] + out["halves_cost"]
    over = {c: 1 / ans.time(ans.over[c], N) for c in ans.walls}
    out["walls_give_2"] = -sum(n / 2 * (e / 2) ** 2 / over[c] for c, (_, n) in ans.walls.items())
    pair = {k: 1 / ans.time(ans.both[k], N) for k in ans.pairs}
    out["voxel_gives_2"] = -sum(count * 3 / 16 * A ** 2 / pair[k] for k, (_, _, count) in ans.pairs.items())
    out["as_if_apart"] = -sum(count * 3 / 16 * A ** 2 * ans.time(lambda t, k=k: ans.shut[k[0]](t) + ans.shut[k[1]](t), N) for k, (_, _, count) in ans.pairs.items())
    # one cost for a shut wall that gives the same second order: fitted to the pairs of walls, sort by sort
    sorts = list(ans.walls)
    A_ls, b_ls = [], []
    for k, (_, _, count) in ans.pairs.items():
        A_ls.append([np.sqrt(count) / pair[k] * ((k[0] == s) + (k[1] == s)) for s in sorts])
        b_ls.append(np.sqrt(count))
    shut = dict(zip(sorts, np.linalg.lstsq(np.array(A_ls), np.array(b_ls), rcond=None)[0]))
    ns = [ans.walls[s][1] for s in sorts]
    level, X = star(ns, [over[s] for s in sorts], [shut[s] for s in sorts], A)
    alone = {s: over[s] / 2 - np.hypot(over[s], e) / 2 for s in sorts}                    # one wall that need not be half lit, all orders
    apart = {s: over[s] / np.hypot(over[s], e) for s in sorts}                            # its openness
    out["walls_give"] = sum(n / 2 * alone[s] for s, (_, n) in ans.walls.items())
    out["voxel_gives"] = level - sum(n * (e / 2 + alone[s]) for s, (_, n) in ans.walls.items())
    # the ends' own halves on the same voxel, by the sum over all rounds, with the walls' part as in the star
    w = np.linspace(0, 400., 8001)
    ties = sum(n / 8 * 2 * shut[s] / (shut[s] ** 2 + w ** 2) for s, n in zip(sorts, ns))
    t = np.r_[0., np.geomspace(1e-4, 6., 600)]
    m = np.exp(ans.halves(t))
    ends = N * 2 * np.array([np.trapezoid(m * np.cos(x * t), t) for x in w])
    rounds = lambda p: 3 * np.trapezoid(np.log1p(2 * A * p) - 2 * A * p, w) / (2 * np.pi)                                 # twice the half line, half in front
    out["voxel_gives_all_rounds"] = rounds(ties)
    out["ends_halves_all_rounds"] = rounds(ties + ends) - rounds(ties)
    mean = lambda x: sum(ns) / sum(n / x[s] for n, s in zip(ns, sorts))                   # walls of one mean sort, to keep the count small
    g2, rate = N * m[0], m[0] / np.trapezoid(m * np.exp(-mean(shut) * t), t) - mean(shut)
    alike = ((sum(ns),), (mean(over),), (mean(shut),), A)
    out["ends_halves_give"] = star(*alike, ends=(g2, rate))[0] - star(*alike)[0]
    out["openness"] = {s: 1 - (1 - apart[s]) - 2 * (apart[s] - x) for s, x in zip(sorts, X)}
    out["over"], out["shut"] = over, shut
    out["second_order"] = out["upper_limit"] + out["walls_give_2"] + out["voxel_gives_2"] + out["ends_halves_all_rounds"]
    out["best"] = out["upper_limit"] + out["walls_give"] + out["voxel_gives"] + out["ends_halves_give"]
    t_of = {s: float(sea.t[ans.walls[s][0]]) for s in sorts}
    out["price_there"] = sea.ratio * sum(n * t_of[s] * out["openness"][s] for s, n in zip(sorts, ns))
    return out


if __name__ == "__main__":
    out = []
    for by_area in (False, True):
        sea = Sea(foam("kelvin", 3), by_area)
        for E in (14., 12.5):
            r = full(Answers(sea, E), KINDS, sea.hop)
            r["by_area"] = by_area
            out.append(r)
            print("walls", "by area" if by_area else "alike  ", {k: ({a: round(float(b), 4) for a, b in v.items()} if isinstance(v, dict) else v if isinstance(v, int) else round(float(v), 4)) for k, v in r.items()}, flush=True)
    save("full.json", out)
