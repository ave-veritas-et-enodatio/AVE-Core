"""Q1843: four strands in two lanes on the cubic net, every bundle with up to two line ends on each strand in each lane.

A partner's end takes all four strands of its lane alike. In a lane the differences between strands push with 1/20, so that both lanes
together have the measured 1/40; the common count of a lane pushes with A. The gyrator's unit is spread evenly over the four strands and
sits whole on the voxel of the line's end, one unit in lane 1 and minus one in lane 2.
Usage: fp_strands.py"""
import itertools

import numpy as np

import fp_common as fp

G = fp.cubic(0, 0, 0)
LANE = 2 * fp.STRANDS
SENSE = (1, -1)
q = np.array(list(itertools.product(range(-2, 3), repeat=4)))              # line ends on the four strands of one lane
Q = q.sum(1)
uneven = (q ** 2).sum(1) - Q ** 2 / 4                                       # how much of them the differences between strands see


def lane(A, i, m, w):
    """Price of line ends q[i] with m partner ends in lane w."""
    return fp.line(1, G) * (LANE * uneven[i] + A * (Q[i] + SENSE[w] * m) ** 2) + fp.partner(A, G) * m ** 2


def bundles():
    """All bundles that do not exclude their like: rows of line ends in both lanes and partner ends in both. Light and color see the sum over both lanes only."""
    where = {tuple(x): i for i, x in enumerate(q)}
    out = []
    for i, x in enumerate(q):                                               # blind: both lanes together put the same on all four strands
        for c in range(-4, 5):
            j = where.get(tuple(c - x))
            if j is not None:
                out += [(i, j, m, n) for m in range(-2, 3) for n in range(-2, 3) if (Q[i] * m + Q[j] * n) % 2 == 0]
    return np.array(out)


NONE = int(np.nonzero((q == 0).all(1))[0][0])
ALL = bundles()
ALL = ALL[(uneven[ALL[:, 0]] + uneven[ALL[:, 1]] + Q[ALL[:, 0]] ** 2 + Q[ALL[:, 1]] ** 2 + ALL[:, 2] ** 2 + ALL[:, 3] ** 2) > 0]
# an end in lane 1 has one line end and minus one partner end, in lane 2 one and one. A bundle spoils it if it is noticed by it.
SPOILS = (ALL[:, 2] + Q[ALL[:, 0]] != 0) | (ALL[:, 3] - Q[ALL[:, 1]] != 0)


def price(A, b):
    i, j, m, n = b.T
    return lane(A, i, m, 0) + lane(A, j, n, 1)


def foursome(a, b):
    """The end on strand b in lane 2 with the opposite of the end on strand a in lane 1."""
    x, y = np.zeros((2, 4), int)
    x[a], y[b] = -1, 1
    find = lambda v: int(np.nonzero((q == v).all(1))[0][0])
    return np.array([[find(x), find(y), 1, 1]])


def start(f):
    lo, hi = .05, 20.
    assert f(hi) and not f(lo)
    for _ in range(50):
        mid = (lo * hi) ** .5
        lo, hi = (lo, mid) if f(mid) else (mid, hi)
    return hi


def told(b):
    return "lines %s and %s, partner ends %d and %d" % (tuple(q[b[0]].tolist()), tuple(q[b[1]].tolist()), b[2], b[3])


if __name__ == "__main__":
    like = np.concatenate([foursome(a, a) for a in range(4)])
    bad = ALL[SPOILS]
    good = lambda A: price(A, like).max() < price(A, bad).min()
    one = lambda A: lane(A, int(np.nonzero((q == [1, 0, 0, 0]).all(1))[0][0]), 0, 0)       # a plain end of one strand; light and color do notice it
    first, second = start(good), start(lambda A: good(A) and price(A, like).max() < one(A))
    out = {"bundles that light and color do not notice": len(ALL), "of these spoil the loose ends": int(SPOILS.sum()), "from a push by the common count of": first,
           "with a plain end of one strand as a rival": second, "price of a foursome at the two, hops": [float(price(A, like)[0]) for A in (first, second)]}
    for A in (first, second, 2.):
        p = price(A, bad)
        out["cheapest spoilers at %.3f" % A] = [[told(bad[k]), float(p[k])] for k in np.argsort(p, kind="stable")[:3]]
        p = price(A, ALL)
        n = np.argsort(p, kind="stable")[:9]
        out["cheapest of all that light and color do not notice at %.3f" % A] = [[told(ALL[k]), float(p[k])] for k in n]
    # not asked for by the line: what the rule of thumb would bring first if light and color did not have to stay free
    every = [(lane(first, i, m, 0), told((i, NONE, m, 0))) for i in range(len(q)) for m in range(-2, 3) if (Q[i] * m) % 2 == 0 and (uneven[i] > 0 or Q[i] or m)]
    out["the cheapest bundle of all in one lane, light and color do notice it"] = list(min(every)[::-1])
    # once the four foursomes are in, line ends may go from one lane to the other on each strand: only the sum over both lanes has a field
    pair = {}
    for a, b in itertools.combinations_with_replacement(range(4), 2):
        x = np.zeros(4)
        x[a] += 1
        x[b] += 1
        seen = (x ** 2).sum() - x.sum() ** 2 / 4
        share = np.linspace(0, 1, 101)                                      # how much of it stays in lane 1
        pair["%d and %d" % (a + 1, b + 1)] = float(min(fp.line(LANE, G) * (s ** 2 + (1 - s) ** 2) * seen for s in share))
    same, mixed = [v for k, v in pair.items() if k[0] == k[-1]], [v for k, v in pair.items() if k[0] != k[-1]]
    out["one line end with the opposite of one on another strand, once the foursomes are in"] = float(min(fp.line(LANE, G) * (s ** 2 + (1 - s) ** 2) * 2 for s in share))
    out["a pair once the foursomes are in, what the differences between strands cost, hops"] = {"twice on one strand": [min(same), max(same)], "on two strands": [min(mixed), max(mixed)],
                                                                                                "cheaper on two by": min(same) - max(mixed)}
    # added after: an end on each of the four strands, two in each lane. Does it leave light, color and the loose ends alone, and what does it cost?
    at = lambda v: int(np.nonzero((q == v).all(1))[0][0])
    rows = {}
    for tag, x, y, m, n in (("one end on each strand, two in each lane", (1, 1, 0, 0), (0, 0, 1, 1), -2, 2), ("two ends on one strand", (1, 0, 0, 0), (1, 0, 0, 0), -1, 1), ("two ends on two strands", (1, 0, 0, 0), (0, 1, 0, 0), -1, 1)):
        b = np.array([[at(x), at(y), m, n]])
        s = np.add(x, y)
        rows[tag] = {"light and color notice it": bool((s ** 2).sum() - s.sum() ** 2 / 4 > 0), "the loose ends notice it": bool(m + sum(x) or n - sum(y)), "excludes its like": bool((sum(x) * m + sum(y) * n) % 2),
                     "price at the second push once the foursomes are in, hops": float(fp.partner(second, G) * (m ** 2 + n ** 2) + fp.line(LANE, G) / 2 * ((s ** 2).sum() - s.sum() ** 2 / 4))}
    out["which second filling"] = rows
    fp.save("strands.json", out)
    for k, v in out.items():
        print(k, "|", v)
