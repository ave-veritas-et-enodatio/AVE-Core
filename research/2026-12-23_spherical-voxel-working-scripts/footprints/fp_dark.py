"""The vacuum in which next to no wall is lit: what pairs that come and go bring it. (Q2128, Q2129)

Usage: fp_dark.py     prints the parts for 24 kinds on Kelvin's foam
A pair at a wall costs its two prices, its footprint, and what the units on its two voxels cost. An end and the half that the footprint leaves
beside it make no unit on a voxel (one time in four) or a whole one. (A slip, found 2026-12-26, 14:38Z, by a second lane and left as it was:
the two ends together make a whole unit, so a pair never leaves both voxels without one. See flywheel/fw_shares.py.) Parts, a voxel:
  one wall    all kinds on one wall, up to six pairs at a time, counted in full (a second pair takes the footprint of the first away)
  more walls  what one kind gains by moves over more than one wall, from random ring signs: mean level less that of single walls
  voxel       pairs on several walls of one voxel at a time (one voxel in ten has two or more with 24 kinds): their units turn against each
              other. One voxel with all its walls, up to six of them with a pair, counted in full, less the same without that. Added 10:20Z
  rings       a round trip leaves three footprints, and another one takes them away; second order
"""
import functools
import itertools

import numpy as np
import scipy.sparse as sp
import scipy.sparse.linalg as spl

from fp_common import KINDS, Sea, foam, save


def one_wall(E, A, N, t=1., ratio=1.):
    """Lowest level of one wall with N kinds. Prices E hold the 3/4 A of an end's own half."""
    bare, modes = E - .75 * A, 4 * N                    # a kind's pair can lie two ways round, each with two states' worth of strength
    levels, link = [0.], []
    # one pair: no unit on either voxel, or a whole one on both; the pair is made a quarter in the first and three quarters in the second
    H = np.zeros((8, 8))
    H[1, 1], H[2, 2] = 2 * bare, 2 * bare + 4 * A
    H[0, 1] = H[1, 0] = t * np.sqrt(modes) * .5
    H[0, 2] = H[2, 0] = t * np.sqrt(modes) * np.sqrt(.75)
    cost = lambda m: 2 * m * bare + 2 * .75 * A * (m + m % 2)
    for m in range(2, 7):
        H[m + 1, m + 1] = cost(m)
    more = lambda m: t * np.sqrt((m + 1) * max(modes - m, 0))
    H[1, 3] = H[3, 1] = more(1) * .5
    H[2, 3] = H[3, 2] = more(1) * np.sqrt(.75)
    for m in range(2, 6):
        H[m + 1, m + 2] = H[m + 2, m + 1] = more(m)
    return float(np.linalg.eigvalsh(H)[0])


@functools.lru_cache
def many_walls(n, most):
    """n like walls of one voxel, up to `most` that are not empty. A wall is empty, has a pair without units (state 0), one with a whole unit
    along a on this voxel and along b on the far one (states 1 + 3 a + b), or two pairs and no footprint (state 10). Returns: number of walls
    with one pair, with units, with two pairs; making of a first pair and of a second; and L (L + 1) of this voxel."""
    basis = [b for k in range(most + 1) for b in itertools.combinations_with_replacement(range(11), k)]
    where = {b: i for i, b in enumerate(basis)}
    first, second, turn = [], [], [[] for _ in range(3)]
    for i, b in enumerate(basis):
        for x in (0, 1, 5, 9):                          # a quarter without units; three quarters with, along x, y and z alike
            new = tuple(sorted(b + (x,)))
            if len(new) <= most:
                first.append((where[new], i, .5 * np.sqrt((n - len(b)) * new.count(x))))
        for y in set(b) - {10}:
            rest = list(b)
            rest.remove(y)
            if y in (0, 1, 5, 9):
                new = tuple(sorted(rest + [10]))
                second.append((where[new], i, .5 * np.sqrt(b.count(y) * new.count(10))))
            if y:
                c, far = divmod(y - 1, 3)
                for a in {0, 1, 2} - {c}:
                    x = 3 - a - c
                    new = tuple(sorted(rest + [1 + 3 * x + far]))
                    sign = (a - x) * (x - c) * (c - a) / 2
                    turn[a].append((where[new], i, -1j * sign * np.sqrt(b.count(y) * new.count(1 + 3 * x + far))))

    def matrix(entries):
        r, c, v = zip(*entries)
        return sp.csr_matrix((v, (r, c)), shape=(len(basis),) * 2)

    count = lambda which: np.array([float(sum(x in which for x in b)) for b in basis])
    one, two = matrix(first), matrix(second)
    return count(range(10)), count(range(1, 10)), count((10,)), one + one.T, two + two.T, sum(l @ l for l in map(matrix, turn)).real.tocsr()


def voxel(E, A, N, t, n, most=6):
    """What the units of pairs on several walls of one voxel win by turning against each other."""
    pairs, units, twice, one, two, turning = many_walls(n, most)
    H = sp.diags(pairs * (2 * E - 1.5 * A) + units * 2 * A + twice * 4 * E) + t * np.sqrt(4 * N) * one + t * np.sqrt(2 * (4 * N - 1)) * two
    start = np.r_[1., np.full(len(pairs) - 1, 1e-4)]
    level = lambda h: float(spl.eigsh(h.tocsr(), k=1, which="SA", v0=start, tol=1e-9, return_eigenvectors=False)[0])
    return level(H + A * turning) - level(H + sp.diags(units * 2 * A))


def two_voxels(E, t, ratio):
    """One kind on one wall that is open: the same sum as Sea.level, for two voxels."""
    pair = t * np.array([[1., 0], [0, -1]])
    q = np.block([[E * np.eye(2), -ratio * t * np.eye(2) - pair], [-ratio * t * np.eye(2) + pair, E * np.eye(2)]])
    return 4 * E - np.linalg.svd(q, compute_uv=False).sum()


def seam_hold(E, t, ratio):
    """Half of what one seam of three voxels costs one kind if its ring sign is turned over (strengths t of its three walls)."""
    ways = np.array([[1., 0], [-.5, np.sqrt(3) / 2], [-.5, -np.sqrt(3) / 2]])
    sx, sy = np.array([[0, 1], [1, 0]]), np.array([[0, -1j], [1j, 0]])

    def level(last):
        q = E * np.eye(6, dtype=complex)
        for (a, b), way, x in zip(((0, 1), (1, 2), (2, 0)), ways, (t[0], t[1], last * t[2])):
            p = x * (way[0] * sx + way[1] * sy)
            q[2 * b:2 * b + 2, 2 * a:2 * a + 2] += -ratio * x * np.eye(2) + p
            q[2 * a:2 * a + 2, 2 * b:2 * b + 2] += -ratio * x * np.eye(2) - p
        return 6 * E - np.linalg.svd(q, compute_uv=False).sum()

    return (level(-1) - level(1)) / 2


def dark(sea, E, N, A, draws=6, seed=5):
    f = sea.f
    rng = np.random.default_rng(seed)
    single = {x: one_wall(E, A, N, x) for x in np.unique(np.round(sea.t, 6))}
    out = dict(kinds=N, price=E, hop=A)
    out["one_wall"] = sum(single[x] for x in np.round(sea.t, 6)) / f.n
    apart = sum(two_voxels(E, x, sea.ratio) for x in sea.t) / f.n
    chance = [sea.level(E, rng.choice((-1., 1.), f.nw)) / f.n for _ in range(draws)]
    out["random_signs"], out["random_spread"] = float(np.mean(chance)), float(np.std(chance))
    e = 1.5 * A
    dressing = 2 * E / (2 * E + e)
    out["more_walls"] = N * (np.mean(chance) - apart) * dressing
    walls = f.d1.tocsr()
    hold = np.array([N * seam_hold(E, sea.t[walls.indices[walls.indptr[s]:walls.indptr[s + 1]]], sea.ratio) for s in range(f.ns)])
    hold = hold * dressing * 2 * E / (2 * E + 2 * e)    # the first pair has one footprint to pay, after its first step two
    out["seam_hold"] = float(hold.mean())
    out["rings"] = -float((hold ** 2).sum()) / (3 * e) / f.n
    out["voxel"] = voxel(E, A, N, float(np.sqrt(np.mean(sea.t ** 2))), int(round(2 * f.nw / f.n)))
    out["best"] = out["one_wall"] + out["more_walls"] + out["rings"] + out["voxel"]
    out["plain_second_order"] = -N * float((4 * sea.t ** 2 * (.25 / (2 * E - e) + .75 / (2 * E - e + 4 * A))).sum()) / f.n
    return out


if __name__ == "__main__":
    out = []
    for by_area in (False, True):
        sea = Sea(foam("kelvin", 3), by_area)
        for E in (14., 13.6, 12.5):
            r = dark(sea, E, KINDS, sea.hop)
            r["by_area"] = by_area
            out.append(r)
            print("walls", "by area" if by_area else "alike  ", {k: (round(float(v), 4) if not isinstance(v, (bool, int)) else v) for k, v in r.items()}, flush=True)
    save("dark.json", out)
