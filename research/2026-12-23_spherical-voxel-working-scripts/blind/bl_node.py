"""Q893: a node on one voxel that is alike for all twelve kinds of ends, worked exactly on all 48 waves. Writes node.json.
Each kind has four waves, spin up or down with label up or down, which together turn like a vector with four directions. The node puts one wave on every kind, all twelve in one and the same
direction u, and takes the average over all directions u. A mixture of the kinds cannot change that, nor can a turn of spin or label. It is the only way to take twelve ends that has both.
The 2^48 fillings fall into sectors, one for each way in which kinds can be marked: kinds sorted by how many waves they hold, against the emptiest. Kinds that hold equally many are alike,
so a sector is a product of a few symmetric powers, and its tables have at most some thousands of rows. All levels come from plain tables, nothing is sampled."""
import itertools, json, os, sys, time
from collections import defaultdict
from functools import lru_cache
from math import comb, factorial
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
TURN = ((1, 1), (1, -1), (-1, 1), (-1, -1))                     # spin and label of the four waves of a kind, in halves
HELD = [[s for s in range(16) if bin(s).count("1") == i] for i in range(5)]


def rule(t, i):
    """Put one wave of direction u on a kind that holds i of its four; u with u0 u3 = t and u1 u2 = t - 1."""
    u = (t ** .5, (1 - t) ** .5, -(1 - t) ** .5, t ** .5)
    m = np.zeros((len(HELD[i + 1]), len(HELD[i])))
    for j, s in enumerate(HELD[i]):
        for a in range(4):
            if not s >> a & 1:
                m[HELD[i + 1].index(s | 1 << a), j] = u[a] * (-1) ** bin(s & (1 << a) - 1).count("1")
    return m


@lru_cache(None)
def fillings(i, g):
    """g alike kinds that hold i waves each: how many of them hold which waves. Returns the list, its places, and spin and label of each."""
    if g == 0:
        rows = [(0,) * len(HELD[i])]
    else:
        rows = [tuple(b - a - 1 for a, b in zip((-1,) + bars, bars + (g + len(HELD[i]) - 1,))) for bars in itertools.combinations(range(g + len(HELD[i]) - 1), len(HELD[i]) - 1)]
    turn = np.array([[sum(TURN[a][x] for a in range(4) if s >> a & 1) for s in HELD[i]] for x in (0, 1)])
    return np.array(rows), {r: k for k, r in enumerate(rows)}, (np.array(rows) @ turn.T).astype(int)


NODES, SHARES = np.polynomial.legendre.leggauss(4)              # exact here: every entry is a polynomial of degree 6 at most
NODES, SHARES = (NODES + 1) / 2, SHARES / 2


@lru_cache(None)
def power(n, i, g):
    """The rule on g alike kinds that hold i waves each, at direction number n."""
    if g == 0:
        return np.ones((1, 1))
    m, small = rule(NODES[n], i), power(n, i, g - 1)
    rows, _, _ = fillings(i + 1, g)
    cols, _, _ = fillings(i, g)
    _, rows_at, _ = fillings(i + 1, g - 1)
    _, cols_at, _ = fillings(i, g - 1)
    out = np.zeros((len(rows), len(cols)))
    first = (cols > 0).argmax(1)
    low = np.array([cols_at[tuple(c - (np.arange(len(c)) == f))] for c, f in zip(cols, first)])
    for s in range(rows.shape[1]):
        has = np.nonzero(rows[:, s])[0]
        down = np.array([rows_at[tuple(rows[k] - (np.arange(rows.shape[1]) == s))] for k in has])
        out[has] += small[np.ix_(down, low)] * m[s, first] * np.sqrt(rows[has, s])[:, None]
    return out / np.sqrt(cols[np.arange(len(cols)), first])


def groups(kinds, marks, j):
    """Sizes of the groups of alike kinds that hold 0 to 4 waves, on rung j of the sector with these marks."""
    size = [0] * 5
    for k in range(kinds):
        size[j + sum(k < m for m in marks)] += 1
    return size


def states(size, turn):
    """All fillings with the wanted spin and label, as places in the lists of the five groups."""
    lists = [fillings(i, g)[2] for i, g in enumerate(size)]
    grid = np.indices([len(l) for l in lists]).reshape(5, -1)
    total = sum(l[g] for l, g in zip(lists, grid))
    return grid[:, (total == turn).all(1)]


def step(size, low, high):
    """The node from one rung to the next, as a table. Unit: its smallest term."""
    n = sum(size) // 2
    unit = factorial(n + 1) / factorial(n // 2) / factorial(n - n // 2)
    out = 0.
    for k, w in enumerate(SHARES):
        m = 1.
        for i in range(4):
            if size[i]:
                m = m * power(k, i, size[i])[np.ix_(high[i + 1], low[i])]
        out = out + unit * w * m
    return out


def sector(kinds, marks, turn=None, most=None):
    """All levels below nought of one sector, lowest first."""
    if turn is None:
        turn = (sum(marks) % 2,) * 2
    rungs = 5 - len(marks)
    sizes = [groups(kinds, marks, j) for j in range(rungs)]
    lists = [states(s, turn) for s in sizes]
    steps = [step(sizes[j], lists[j], lists[j + 1]) for j in range(rungs - 1)]
    # levels come in pairs, plus and minus: work on every second rung only, the smaller half
    half = min((0, 1), key=lambda h: sum(l.shape[1] for l in lists[h::2]))
    mine = list(range(half, rungs, 2))
    at = np.concatenate([[0], np.cumsum([lists[j].shape[1] for j in mine])])
    H = np.zeros((at[-1], at[-1]))
    for x, j in enumerate(mine):
        a = slice(at[x], at[x + 1])
        if j > 0:
            H[a, a] += steps[j - 1] @ steps[j - 1].T
        if j < rungs - 1:
            H[a, a] += steps[j].T @ steps[j]
        if x + 1 < len(mine):
            b = slice(at[x + 1], at[x + 2])
            H[b, a] = steps[j + 1] @ steps[j]
            H[a, b] = H[b, a].T
    e = np.linalg.eigvalsh(H)[::-1]
    e = -np.sqrt(e[e > 1e-6 * max(1, e[0])]) if len(e) and e[0] > 1e-9 else np.zeros(0)
    return e[:most], [l.shape[1] for l in lists]


def size_of(kinds, marks):
    """States that mixtures of the kinds make of one: the size of the shape whose columns are the marks."""
    row = [sum(k < m for m in marks) for k in range(kinds)]
    top = bottom = 1
    for a, b in itertools.combinations(range(kinds), 2):
        top *= row[a] - row[b] + b - a; bottom *= b - a
    return top // bottom


def all_sectors(kinds, widest):
    for w in range(widest + 1):
        yield from itertools.combinations_with_replacement(range(kinds - 1, 0, -1), w)


def by_formula(kinds, m):
    """By head, for states without spin and label: squares of the steps of the ladder on which pair of kinds number i holds m[i] pairs more than the emptiest."""
    n = kinds // 2
    unit = (factorial(n // 2) * factorial(n - n // 2)) ** 2
    out, m = [], list(m)
    while max(m) < 4 // 2 * 1 + 2 and m[0] <= 3:
        s = 1
        for i, v in enumerate(m, 1):
            s *= (v + kinds + 1 - 2 * i) * (2 + 2 * i - v)
        out.append(s / unit)
        m = [v + 1 for v in m]
    return out


def ladder(squares):
    d = np.sqrt(squares)
    return float(-np.linalg.eigvalsh(np.diag(d, 1) + np.diag(d, -1))[-1])


if __name__ == "__main__":
    t0, out = time.time(), {}
    # four kinds, against section 9HB
    four = defaultdict(list)
    for marks in all_sectors(4, 3):
        e, _ = sector(4, marks)
        four[",".join(map(str, marks)) or "none"] = [float(v) for v in e[:3]]
    out["four kinds, lowest levels by marks"] = four
    print("four kinds", {k: [round(x, 4) for x in v] for k, v in four.items()}, round(time.time() - t0, 1), flush=True)
    rows = []
    for marks in all_sectors(12, 3):
        other = tuple(sorted((12 - m for m in marks), reverse=True))
        if other > marks:                                       # full and empty exchanged: same levels
            continue
        e, dims = sector(12, marks)
        rows.append({"marks": marks, "same as": other, "tables": dims, "lowest": [float(v) for v in e[:6]], "states that mixtures make of one": size_of(12, marks)})
        if len(marks) < 2 or len(rows) % 20 == 0:
            print(marks, dims, [round(float(v), 1) for v in e[:4]], round(time.time() - t0, 1), flush=True)
    out["twelve kinds, by marks"] = rows
    out["by head, no spin and no label"] = {name: {"squares": by_formula(12, m), "level": ladder(by_formula(12, m))} for name, m in (("nothing marked", (0,) * 6), ("a pair", (1,) + (0,) * 5), ("a set of four", (1, 1) + (0,) * 4), ("three pairs", (1, 1, 1, 0, 0, 0)))}
    out["by head, four kinds"] = {name: {"squares": by_formula(4, m), "level": ladder(by_formula(4, m))} for name, m in (("nothing marked", (0, 0)), ("a pair", (1, 0)))}
    out["seconds"] = time.time() - t0
    json.dump(out, open(os.path.join(HERE, "node.json"), "w"), indent=1)
    print(json.dumps({k: v for k, v in out.items() if k.startswith("by head")}, indent=1)); print("seconds", out["seconds"])
