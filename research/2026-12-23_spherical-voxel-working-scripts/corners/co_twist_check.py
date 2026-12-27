"""Points of the blind check of section 9CZ, tried again (27 December 2026: N3, N4, N5, N8, N9; no line fixed beforehand)

Usage: co_twist_check.py corner            one corner with four different neighbors and no rings: what it costs if it is of the first sort, at prices 3 and 6, and how much of it is of the
                                           second sort with half a pair for a full turn
       co_twist_check.py rings net size    a wide net of four ports or of Kelvin's foam, size cubes along each edge: how far the best ring signs lie below signs by lot, a corner, and how much
                                           of the flicker is left the same if the signs of two seams at one corner are turned. By hand from it: where the rings let go, for one kind and 24
       co_twist_check.py kinds             two kinds on one corner, by hand and in full: which sort is lower if ends of different kinds count a minus for their order, and if they don't
Unit: a pair, 1,769 J at the widest voxel. One kind of particle and its opposite, step 0.75.
"""
import ctypes
import itertools
import sys

import numpy as np
import scipy.sparse.linalg

from co_common import save
from co_pair import star
from co_settle import STEPS, Net, corner, even, exclude
from co_twist import Wound

ARMS = 4


def middle_wrong(price):
    """The level of the piece with the middle corner of the second sort, and with it of the first. At the others there is one seam, so their sort doesn't matter."""
    net = star(ARMS)
    w = Wound(net, np.full(ARMS, .75), np.ones(ARMS), np.full(net.n, price))
    w.wind(0, "cos")
    return w, [w.plain(sorts)[0] for sorts in (31, 30)]


def share(w, T, law):
    """How much of the middle corner is of the second sort if a full turn costs it T. The other corners' sorts don't matter, so two columns do."""
    near, far = T * w.body[0].cost(law)[w.lit[0]].T
    sign, rows = w.sign[:, [30, 31]].copy(), w.shape[0]

    def act(v):
        v = np.ascontiguousarray(v, complex).reshape(rows, 2)
        out = (w.still + (near + far) / 2)[:, None] * v - ((far - near) / 2)[:, None] * v[:, ::-1]
        w.fast(ctypes.c_int(rows), ctypes.c_int(2), *(x.ctypes.data_as(ctypes.c_void_p) for x in (w.start, w.place, w.val, w.wound, sign, v, out)))
        return out.ravel()
    first = np.random.default_rng(3).normal(size=2 * rows) + 0j
    _, x = scipy.sparse.linalg.eigsh(scipy.sparse.linalg.LinearOperator((2 * rows, 2 * rows), act, dtype=complex), k=1, which="SA", tol=1e-7, v0=first, ncv=24)
    return float((abs(x.reshape(rows, 2)[:, 1]) ** 2).sum())


def wide(name, size):
    """Corners, seams and their ways on a box closed on itself, and a set of signs that turns a charge's wave over once on each way through the box. No ring notices, but without it the
    longest wave of an electron with a positron costs nothing at price 3, and two vacua in a box differ by whether it is taken, which says nothing about a wide foam."""
    if name == "ports":
        half = [np.array(x) * 4 + 2 * np.array(f) for x in itertools.product(range(size), repeat=3) for f in ((0, 0, 0), (0, 1, 1), (1, 0, 1), (1, 1, 0))]
        place = {tuple(p): 2 * i for i, p in enumerate(half)}
        place |= {tuple((p + 1) % (4 * size)): 2 * i + 1 for i, p in enumerate(half)}
        ways = [np.array(d) for d in ((1, 1, 1), (1, -1, -1), (-1, 1, -1), (-1, -1, 1))]
        rows = [((place[tuple(p)], place[tuple((p + d) % (4 * size))]), d, p + d) for p in half for d in ways]
    else:
        places = [p for p in itertools.product(range(4 * size), repeat=3) if corner(p)]
        place = {p: i for i, p in enumerate(places)}
        rows = [((i, place[tuple((np.array(p) + d) % (4 * size))]), d, np.array(p) + d) for i, p in enumerate(places) for d in STEPS if corner(tuple(np.array(p) + d)) and tuple(d) > (0, 0, 0)]
    seams, way, end = zip(*rows)
    assert (np.bincount(np.ravel(seams)) == 4).all()
    return Net(len(place), list(seams), list(way)), np.array([(-1) ** int(((x < 0) | (x >= 4 * size)).sum()) for x in end])


def vacuum(net, s, price):
    """The places that are taken when all levels below nought are, for ends that exclude, as the columns of a table (see exclude in co_settle.py)."""
    n = net.n
    h = np.diag(np.r_[np.full(2 * n, price), np.full(2 * n, -price)]).astype(complex)
    for e, (a, b) in enumerate(net.seams):
        for f, t in ((0, -.75), (2 * n, .75)):
            for i, j in ((a, b), (b, a)):
                h[f + 2 * j:f + 2 * j + 2, f + 2 * i:f + 2 * i + 2] += t * s[e] * np.eye(2)
        for i, j, sign in ((a, b, 1), (b, a, -1)):
            x = sign * s[e] * net.turn[e]
            h[2 * i:2 * i + 2, 2 * n + 2 * j:2 * n + 2 * j + 2] += x
            h[2 * n + 2 * j:2 * n + 2 * j + 2, 2 * i:2 * i + 2] += x.conj().T
    w, v = np.linalg.eigh(h)
    return (w[w < 0].sum() + 2 * n * price) / n, v[:, w < 0]


if __name__ == "__main__":
    if sys.argv[1] == "corner":
        rows = []
        for price in (3., 6.):
            w, (right, wrong) = middle_wrong(price)
            row = dict(price=price, right=right, wrong=wrong, second={law: share(w, .5, law) for law in ("cos", "square")})
            rows.append(row)
            print(f"one corner, four neighbors, price {price:g}: of the second sort {right:.5f}, of the first {wrong:.5f}, higher by {wrong - right:.3f} pairs, {1769 * (wrong - right):.0f} J;"
                  + "".join(f" half a pair for a full turn, {k}: {v:.3f} of it is of the second sort;" for k, v in row["second"].items()), flush=True)
        save("twist_check_corner.json", rows)
    elif sys.argv[1] == "rings":
        name, size, rng, rows = sys.argv[2], int(sys.argv[3]), np.random.default_rng(1575), []
        net, once = wide(name, size)
        step, pair, _ = even(net, .75)
        for price in (3., 6.):
            _, (right, wrong) = middle_wrong(price)
            best, taken = vacuum(net, once, price)
            lot = [exclude(net, rng.choice((-1, 1), len(net.seams)), step, pair, np.full(net.n, price))[0] for _ in range(4)]
            at = [e for e, x in enumerate(net.seams) if 0 in x]
            left = []
            for two in itertools.combinations(at, 2):
                s = once.copy()
                s[list(two)] *= -1
                left.append(abs(np.linalg.det(taken.conj().T @ vacuum(net, s, price)[1])))
            rings, sort = np.mean(lot) - best, wrong - right
            # by hand: two ties at one corner, one after the other, turn the signs of two seams. If they win more than the rings do, the rings let go: 12 (T/8)^2 / sort = rings, a corner
            where = [np.sqrt(16 / 3 * rings * sort), np.sqrt(16 / 3 * rings * sort / np.mean(left))]
            rows.append(dict(price=price, best=best, lot=lot, rings=rings, sort=sort, left=left, where=where))
            print(f"{name}, {net.n} corners, price {price:g}: best ring signs {best:.4f} a corner, signs by lot {np.mean(lot):.4f} +- {np.std(lot):.4f}, so the rings hold {rings:.4f} a corner, "
                  f"{1769 * rings:.0f} J; two seams turned leave {min(left):.2f} to {max(left):.2f} of the flicker the same, for 24 kinds {np.mean(left) ** 24:.0e}; a wrong corner {sort:.3f}; "
                  f"the rings let go at a full turn's cost of some {where[0]:.2f}, or {where[1]:.2f} pairs with that part, {1769 * where[1]:.0f} J", flush=True)
        save(f"twist_check_rings_{name}_{size}.json", rows)
    elif sys.argv[1] == "kinds":
        net, rows = star(2), []
        for price in (3., 6.):
            level = {}
            for mind, sorts in itertools.product((True, False), (7, 6)):
                w = Wound(net, np.full(2, .75), np.ones(2), np.full(3, price), kinds=2)
                if not mind:                            # ends of the first kind sit in the lower four places of a corner's row: take back the minus for each of the other kind in between
                    n, m = net.n, 8
                    rowsof = np.repeat(np.arange(len(w.states)), np.diff(w.start))
                    x, y = w.states[rowsof], w.states[w.place]
                    changed = (x ^ y) & ((1 << m * n) - 1)
                    minus = np.zeros(len(x), np.int64)
                    for c in range(n):
                        bits = changed >> m * c & 255
                        place = np.log2(np.maximum(bits, 1)).astype(np.int64)
                        above = (x >> m * c + 4 & 15) * (place < 4)                     # an end of the first kind has passed those of the second
                        minus ^= np.where(bits > 0, np.bitwise_count(above).astype(np.int64) & 1, 0)
                    w.val = w.val * (1 - 2 * minus)
                w.wind(0, "cos")
                level[mind, sorts] = w.plain(sorts)[0]
            rows.append(dict(price=price, level=[[*k, v] for k, v in level.items()]))
            print(f"two kinds, one corner with two seams, price {price:g}: first sort above the second by {level[True, 6] - level[True, 7]:+.5f} pairs if ends of different kinds count a minus for their order, "
                  f"by {level[False, 6] - level[False, 7]:+.5f} if they don't", flush=True)
        save("twist_check_kinds.json", rows)
