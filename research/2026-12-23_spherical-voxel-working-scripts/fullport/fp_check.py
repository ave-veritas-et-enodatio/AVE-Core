"""Checks of the layer product on two closed blocks that can be counted in another way. Writes check.json.
Block of four voxels, one to a layer: every one of the 9^8 fillings of its eight contacts is looked at.
Block of eight voxels, two to a layer: each voxel of one half touches each of the other half just once, so the pictures are counted from the two halves, without any layers.
Also there: pictures with single ends, and with every contact taken (Q774)."""
import itertools, json, os
from collections import Counter, defaultdict
import numpy as np
import fp_layers as L

HERE = os.path.dirname(os.path.abspath(__file__))
UP = L.UP


def by_layers(n, x):
    """Sum over all pictures of the closed block of four layers, from the layer product: the trace over every flow."""
    total, seen = 0.0, set()
    for f in itertools.product(range(-2 * n, 2 * n + 1), repeat=4):
        if sum(map(abs, f)) > 2 * n:
            continue
        low = tuple(v - min(f) for v in f)                   # flows that differ by whole nodes are one flow
        if low in seen:
            continue
        seen.add(low)
        cut, tables, turns = L.prepare(n, True, f)
        w = x ** cut.taken
        m = np.eye(len(cut.codes))
        for k in range(4):
            for t in tables:
                m = t @ m
            m = (m * w[:, None])[turns[k]]
        total += np.trace(m)
    return total


def four_voxels(x):
    """The same for one voxel to a layer, by looking at every filling of the eight contacts."""
    per_two = np.arange(81)
    flow2 = UP[per_two % 9] + UP[per_two // 9]               # two contacts between two layers
    ones = np.ones(4, int)
    d = flow2[:, None, :] - flow2[None, :, :]
    ok = np.all(d == 0, 2) | np.all(d == ones, 2) | np.all(d == -ones, 2)
    taken = (per_two % 9 > 0).astype(int) + (per_two // 9 > 0)
    total = 0.0
    for a in range(81):                                      # contacts of the first pair; the other three pairs all at once
        good = ok[a][:, None, None] & ok[:, :, None] & ok[None, :, :] & ok[:, a][None, None, :]
        t = taken[a] + taken[:, None, None] + taken[None, :, None] + taken[None, None, :]
        total += (x ** t[good]).sum()
    return total


def eight_voxels(ends=None, only_full=False):
    """Number of pictures by the number of taken contacts, from two halves. ends: net flow out of each of the eight voxels that is left by ends sitting there."""
    zero, one = (0,) * 4, (1,) * 4
    add = lambda f, g, s=1: tuple(a + s * b for a, b in zip(f, g))
    ends = ends or [zero] * 8
    rows = {}
    for load in set(ends[:4]):                               # all ways for one voxel of the first kind: what it sends to each of the four of the second kind
        rows[load] = []
        for ports in itertools.product(range(9), repeat=4):
            if only_full and 0 in ports:
                continue
            f = tuple(int(v) for v in sum(UP[p] for p in ports))
            if add(f, load, -1) in (zero, one, (-1,) * 4):
                rows[load].append((tuple(tuple(int(v) for v in UP[p]) for p in ports), sum(p > 0 for p in ports)))
    halves = []
    for a, b in ((0, 1), (2, 3)):
        half = defaultdict(Counter)
        for f, t in rows[ends[a]]:
            for g, u in rows[ends[b]]:
                half[tuple(add(p, q) for p, q in zip(f, g))][t + u] += 1
        halves.append(half)
    total = Counter()
    for f, counts in halves[0].items():
        for left in itertools.product((-1, 0, 1), repeat=4):  # what arrives at a voxel of the second kind is minus its own flow out, up to a node
            g = tuple(tuple(-e + l - p for e, p in zip(ends[4 + j], f[j])) for j, l in enumerate(left))
            other = halves[1].get(g)
            if other:
                for t, c in counts.items():
                    for u, d in other.items():
                        total[t + u] += c * d
    return dict(sorted(total.items()))


e = lambda i, s=1: tuple(s * (j == i) for j in range(4))
plus = lambda f, g: tuple(a + b for a, b in zip(f, g))
none = (0,) * 4
out = {"four voxels": {}, "eight voxels": {}}
for x in (.6, 1.0):
    a, b = by_layers(1, x), four_voxels(x)
    out["four voxels"][str(x)] = [a, b]
    assert abs(a / b - 1) < 1e-12
count = eight_voxels()
for x in (.6, 1.0):
    a, b = by_layers(2, x), sum(c * x ** t for t, c in count.items())
    out["eight voxels"][str(x)] = [a, b]
    assert abs(a / b - 1) < 1e-12
out["pictures of eight voxels by taken contacts"] = count
single = [e(0), none, none, none, e(0, -1), none, none, none]
double = [plus(e(0), e(1)), none, none, none, plus(e(0, -1), e(1, -1)), none, none, none]
out["one end and the opposite one, by taken contacts"] = eight_voxels(single)
out["the same with every contact taken"] = eight_voxels(single, True)
out["two ends and the two opposite ones, every contact taken"] = eight_voxels(double, True)
json.dump(out, open(os.path.join(HERE, "check.json"), "w"), indent=1)
print(json.dumps(out, indent=1))
