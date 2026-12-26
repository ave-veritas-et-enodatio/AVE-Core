"""Q1840 to Q1842: which bundle is the cheapest that the vacuum can take in, by the push of the wires, with and without gyrators.

Two wires, each for itself. A bundle has q line ends and m partner ends in each wire, all on one corner and one of the voxels round it.
A gyrator of y units lays y times m units of line on the voxels round the corner in wire 1, and the opposite in wire 2.
Usage: fp_first.py cubic | Kelvin | <seed>"""
import itertools
import json
import sys

import numpy as np

import fp_common as fp

ALL = np.array([x for x in itertools.product(range(-2, 3), repeat=4) if any(x)])            # q1, q2, m1, m2
ALL = ALL[[tuple(x) > tuple(-x) for x in ALL]]                                              # a bundle and its opposite cost the same
FILL = ALL[(ALL[:, 0] * ALL[:, 2] + ALL[:, 1] * ALL[:, 3]) % 2 == 0]                        # those that do not exclude their like
SIGN = np.array([1, -1])                                                                    # the gyrator's sense in the two wires
FOUR, PAIR = (1, -1, -1, -1), (1, 1, -1, 1)
PUSHES = np.logspace(-3, 3, 241)


def named(x):
    x = tuple(int(i) for i in x)
    return x if x > tuple(-i for i in x) else tuple(-i for i in x)


def prices(a, y, g, c, kinds=FILL):
    """All line ends on the voxel that the gyrator has chosen: g and c are the cost of one unit there and at the corner."""
    e = kinds[:, :2] + y * SIGN * kinds[:, 2:]
    return fp.line(a, g) * (e ** 2).sum(1) + fp.partner(a, c) * (kinds[:, 2:] ** 2).sum(1)


def cheapest(a, y, g, c):
    p = prices(a, y, g, c)
    i = np.argsort(p, kind="stable")
    return [(named(FILL[k]), float(p[k])) for k in i[:4]]


def right(a, y, g, c):
    """Foursome and pair are the two cheapest, and the third costs more."""
    top = cheapest(a, y, g, c)
    return {top[0][0], top[1][0]} == {FOUR, PAIR} and top[2][1] > top[1][1] * (1 + 1e-9)


def from_push(f):
    """The least push from which on f holds, on the grid and then more closely. None if it never holds at the end."""
    ok = [bool(f(a)) for a in PUSHES]
    if not ok[-1]:
        return None
    i = len(ok) - 1
    while i > 0 and ok[i - 1]:
        i -= 1
    if i == 0:
        return float(PUSHES[0])
    lo, hi = PUSHES[i - 1], PUSHES[i]
    for _ in range(40):
        mid = (lo * hi) ** .5
        lo, hi = (lo, mid) if f(mid) else (mid, hi)
    return float(hi)


def window(f):
    ys = np.arange(0, 2.0001, .0005)
    ok = np.array([f(y) for y in ys])
    return [float(ys[ok][0]), float(ys[ok][-1])] if ok.any() else None


def slack(a, g, c, most=40):
    """How far the gyrator's unit may be off, either way, so that foursome and pair stay the cheapest. Any number of line ends, up to `most` partner ends in one wire."""
    E, M = fp.line(a, g), fp.partner(a, c)
    m = np.arange(1, most + 1)
    u = np.arange(0, .5, .0005)
    ok = np.full(len(u), 2 * M < E)
    for s in (1, -1):
        y = 1 + s * u[:, None]
        q = np.where(m % 2, 2 * np.round(m * y / 2), np.round(m * y))       # with an odd number of partner ends only an even number of line ends
        rival = np.minimum(((m * y - q) ** 2 * E + m ** 2 * M).min(1), E)
        ok &= 2 * u ** 2 * E + 2 * M < rival * (1 + 1e-12)
    return float(u[ok.argmin() - 1]) if ok[0] and not ok.all() else (float(u[-1]) if ok.all() else 0.)


def main(name):
    net = fp.Net(name)
    g, c = net.own.mean(), net.corner.mean()
    out = {"voxels and corners": [len(net.own), len(net.corner)], "a unit of line, cost over 4 pi a: mean, least, most": [g, net.own.min(), net.own.max()],
           "a partner's end, cost times a over pi: mean, least, most": [c, net.corner.min(), net.corner.max()]}

    # Q1840: no gyrator
    firsts = [cheapest(a, 0, g, c)[0][0] for a in PUSHES]
    kinds = sorted({str(x) for x in firsts})
    at = np.nonzero([x[2:] != (0, 0) for x in firsts])[0][0]
    two = [min(prices(a, 0, g, c)[[named(x) == k for x in FILL]][0] for k in (FOUR, PAIR)) / cheapest(a, 0, g, c)[0][1] for a in PUSHES]
    low = [min(fp.line(a, net.own.min()), fp.partner(a, net.corner.min())) for a in PUSHES]           # the same with every place
    r = net.round
    every = [min((2 * fp.line(a, net.own[r]).min(1) + 2 * fp.partner(a, net.corner)).min() / l, 1e9) for a, l in zip(PUSHES, low)]
    out["no gyrator"] = {"cheapest over all pushes": kinds, "partner ends are cheaper than line ends from a push of": float((c / 4 / g) ** .5), "on the grid from": float(PUSHES[at]),
                         "foursome or pair over the cheapest, least over all pushes": float(min(two)), "the same with the cheapest place for each": float(min(every))}

    # Q1841: one whole unit, on one voxel
    start = from_push(lambda a: right(a, 1, g, c))
    dear = from_push(lambda a: 2 * fp.partner(a, net.corner.max()) < min(fp.line(a, net.own.min()), (fp.partner(a, net.corner) + fp.line(a, net.own[r]).min(1)).min()))
    row = {"foursome and pair are the two cheapest from a push of": start, "times the strands' push": start / fp.STRANDS, "from this on the dearest corner still beats the cheapest rival": dear,
           "price of foursome and of pair there, hops": [float(prices(start, 1, g, c)[[named(x) == k for x in FILL]][0]) for k in (FOUR, PAIR)],
           "price of one end there, mean and least and most over the corners, hops": [fp.partner(start, x) for x in (c, net.corner.min(), net.corner.max())],
           "the four cheapest at the strands' push": cheapest(fp.STRANDS, 1, g, c), "at 1.5 times the start": cheapest(1.5 * start, 1, g, c)}
    without = FILL[[(x[2:] != 0).any() for x in FILL]]
    def no_plain(a):                                                        # plain line ends kept out by hand
        p = prices(a, 1, g, c, without)
        i = np.argsort(p, kind="stable")
        return {named(without[k]) for k in i[:2]} == {FOUR, PAIR} and p[i[2]] > p[i[1]] * (1 + 1e-9)
    row["the same start if plain line ends are kept out by hand"] = from_push(no_plain)
    row["one wire alone, two ends on one corner, from"] = float((4 * c / 4 / g) ** .5)
    row["one wire alone, two ends on neighboring corners, from"] = float((net.next.mean() / 4 / g) ** .5)
    out["one unit, whole in place"] = row

    # Q1842: how exact
    out["units that do, by push, up to two partner ends in a wire"] = {"%.3g" % a: window(lambda y: right(a, y, g, c)) for a in (1.2 * start, 2 * start, 1e3)}
    wide = [slack(a, g, c) for a in PUSHES]
    out["how far the unit may be off, up to 40 partner ends in a wire"] = {
        "most": max(wide), "at a push of": float(PUSHES[int(np.argmax(wide))]), "at 1.2 and 2 times the start": [slack(1.2 * start, g, c), slack(2 * start, g, c)],
        "at a push of 10, 100, 1000": [slack(a, g, c) for a in (10, 100, 1000)]}

    r, k = net.round, net.round.shape[1]
    best = net.own[r].argmin(1)

    G = net.G[r[:, :, None], r[:, None, :]]                                 # a line's end one voxel off the gyrator's unit: the line between the two is left
    d = np.diagonal(G, axis1=1, axis2=2)
    i = np.arange(len(r))
    off = np.sort(d[i, best][:, None] + d - 2 * G[i, best], axis=1)[:, 1:]
    out["a line's end on another voxel of the corner than the gyrator's unit, at the start, costs more by hops: middle, least, most"] = [fp.line(start, float(f(off))) for f in (np.median, np.min, np.max)]

    def laid(x):
        """The unit laid on the voxels round each corner, x of it on the voxel `best`."""
        lay = np.full((len(r), k), (1 - x) / (k - 1))
        lay[np.arange(len(r)), best] = x
        return lay
    even = laid(1 / k)
    alone, beside = net.laid(even), np.min([net.laid(even - np.eye(k)[i]) for i in range(k)], axis=0)
    out["shared evenly"] = {"the laid unit alone, over a unit on one voxel": float((alone / g).mean()), "with a line's end beside it": float((beside / g).mean()),
                            "corners where a foursome beats a lone partner's end at some push": int((2 * beside < alone).sum()), "corners": len(r)}

    def loose(x):
        """Push 1000: at which corners foursome and pair are the cheapest of all bundles with up to two line ends, in any places, and two partner ends in each wire."""
        lay, one, ring = laid(x), np.eye(k), fp.partner(1e3, net.corner) / fp.line(1e3, 1)
        put = {0: [0 * one[0]], 1: list(one), 2: [one[i] + one[j] for i in range(k) for j in range(i, k)]}
        cost = {}                                                           # by line ends and partner ends in one wire
        for m in range(3):
            for n, places in put.items():
                for s in ((1, -1) if n and m else (1,)):
                    cost[s * n, m] = np.min([net.laid(m * lay + s * p) for p in places], axis=0) + m ** 2 * ring
        cost[1, 0] = np.full(len(r), net.own.min())                         # a plain line's end sits where it is cheapest
        rival = np.min([cost[x] + cost[y] for x in cost for y in cost if x >= y and (x, y) != ((0, 0), (0, 0)) and (x, y) != ((-1, 1), (-1, 1))
                        and (x[0] * x[1] + y[0] * y[1]) % 2 == 0], axis=0)
        return 2 * cost[-1, 1] < rival * (1 - 1e-9)
    need, still = np.ones(len(r)), np.ones(len(r), bool)
    for x in np.arange(1, 1 / k, -.005 if name == "cubic" or len(r) > 2000 else -.01):
        still &= loose(x)
        need[still] = x
    out["share of the unit that has to go to one voxel, very loose wires: middle, least, most"] = [float(np.median(need)), float(need.min()), float(need.max())]
    fp.save("first_%s.json" % name, out)
    print(name)
    for q, v in out.items():
        print("  ", q, "|", v if not isinstance(v, dict) else "")
        if isinstance(v, dict):
            for s, t in v.items():
                print("       ", s, ":", t)


if __name__ == "__main__":
    main(sys.argv[1])
