"""Blocks of walls, each twice as wide as the one before: four walls side by side, and four such in a row. What is left of the stiffness, with phases that mix and with phases that do not?
Test note: research/2026-12-25_can-a-quarks-odd-side-..._prereg.md, lines Q1514 and Q1515. The recursion of Migdal and Kadanoff in four dimensions, on the law of a ring of walls. Writes mix.json.
The law is kept as the share c that a turn at random leaves of each load, c = exp(-cost). A plain wall of stiffness x has cost = (load squared) / 2x."""
import json
import os
from itertools import permutations

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
HBARC = 0.1973269804      # GeV fm
VOXEL = 3.5e-14           # fm
PULL = 0.9                # GeV per fm, measured


class Three:
    """Three phases that mix, all turns with determinant one. Loads are pairs (p, q); the plain load is (1, 0), two alike are (2, 0)."""

    def __init__(self, size=256):
        self.M = M = size
        s = (0.31, 0.17)
        t1, t2 = (2 * np.pi * (np.arange(M) + s[0]) / M)[:, None], (2 * np.pi * (np.arange(M) + s[1]) / M)[None]
        k = np.fft.fftfreq(M, 1 / M)
        self.shift = np.exp(2j * np.pi * k * s[0] / M)[:, None] * np.exp(2j * np.pi * k * s[1] / M)[None]
        self.loads = [(p, q) for p in range(M // 2 - 3) for q in range(M // 2 - 3 - p)]
        P = np.array(self.loads)
        m = np.stack([P[:, 0] + P[:, 1] + 2, P[:, 1] + 1, 0 * P[:, 0]])
        self.images = []
        for w in permutations(range(3)):
            sign = round(np.linalg.det(np.eye(3)[list(w)]))
            self.images.append((sign, (m[w[0]] - m[w[2]]) % M, (m[w[1]] - m[w[2]]) % M))
        self.weight = sum(sign * np.exp(1j * ((r[0] - r[2]) * t1 + (r[1] - r[2]) * t2)) for sign, r in ((round(np.linalg.det(np.eye(3)[list(w)])), np.array([2, 1, 0])[list(w)]) for w in permutations(range(3))))
        self.many = (P[:, 0] + 1) * (P[:, 1] + 1) * (P[:, 0] + P[:, 1] + 2) / 2
        self.square = (P[:, 0] ** 2 + P[:, 1] ** 2 + P[:, 0] * P[:, 1]) / 3 + P[:, 0] + P[:, 1]
        self.at = {load: i for i, load in enumerate(self.loads)}

    def plain(self, x):
        return np.exp(-self.square / (2 * x))

    def side_by_side(self, c):
        g = np.zeros((self.M, self.M), complex)
        for sign, a, b in self.images:
            np.add.at(g, (a, b), sign * c * self.many)
        law = (np.fft.ifft2(g * self.shift) * self.M ** 2 / self.weight).real
        law = np.maximum(law / law.max(), 0) ** 4
        back = np.fft.fft2(law * self.weight) / self.M ** 2 / self.shift
        f = back[self.images[0][1], self.images[0][2]].real / self.many
        return np.maximum(f / f[0], 0)

    def twice(self, c):
        return self.side_by_side(c) ** 4


class Two:
    """Two labels that mix. Loads are whole numbers n; the plain load is 1."""

    def __init__(self, size=512):
        self.M = size
        self.t = np.pi * (np.arange(size) + 0.5) / size
        self.n = np.arange(size - 1)
        self.table = np.sin(np.outer(self.n + 1, self.t))
        self.square = self.n * (self.n + 2) / 4

    def plain(self, x):
        return np.exp(-self.square / (2 * x))

    def twice(self, c):
        law = (c * (self.n + 1)) @ self.table / np.sin(self.t)
        law = np.maximum(law / law.max(), 0) ** 4
        f = self.table @ (law * np.sin(self.t)) / (self.n + 1)
        return np.maximum(f / f[0], 0) ** 4


class One:
    """One phase by itself: turns that add up like numbers. Loads are whole numbers n."""

    def __init__(self, size=512):
        self.M = size
        self.n = np.fft.fftfreq(size, 1 / size)
        self.square = self.n ** 2

    def plain(self, x):
        return np.exp(-self.square / (2 * x))

    def twice(self, c):
        law = np.fft.ifft(c).real * self.M
        law = np.maximum(law / law.max(), 0) ** 4
        f = np.fft.fft(law).real
        return np.maximum(f / f[0], 0) ** 4


def small_products(top=6):
    """How often each load comes in the product of two others, for three phases that mix and small loads. Whole numbers, from the weights."""
    loads = [(p, q) for p in range(top + 1) for q in range(top + 1 - p)]
    wide = 6 * top + 12

    def weights(p, q):
        out = {}
        for a in range(p + q, q - 1, -1):            # patterns of Gelfand and Tsetlin, rows (p+q, q, 0), (a, b), (c)
            for b in range(q, -1, -1):
                for c in range(a, b - 1, -1):
                    w = (c, a + b - c, p + 2 * q - a - b)
                    out[w] = out.get(w, 0) + 1
        return out

    table = {}
    for r in loads:
        for s in loads:
            count = {}
            lead = np.array([r[0] + r[1] + 2, r[1] + 1, 0])
            for w, n in weights(*s).items():
                m = lead + np.array(w)
                if len(set(m)) < 3:
                    continue
                order = np.argsort(-m)
                sign = round(np.linalg.det(np.eye(3)[order]))
                m = m[order]
                t = (int(m[0] - m[1] - 1), int(m[1] - m[2] - 1))
                count[t] = count.get(t, 0) + sign * n
            table[r, s] = {t: n for t, n in count.items() if n and sum(t) <= top}
    assert wide and table[(1, 0), (1, 0)] == {(2, 0): 1, (0, 1): 1} and table[(1, 0), (0, 1)].get((1, 1)) == 1
    return loads, table


def shut_walls(c, doublings, loads, table):
    """Goes on where the costs are large, with sums of positive numbers only, so that very small shares stay exact."""
    many = {(p, q): (p + 1) * (q + 1) * (p + q + 2) / 2 for p, q in loads}
    f = {r: c[r] * many[r] for r in loads}

    def times(a, b):
        out = dict.fromkeys(loads, 0.0)
        for r, x in a.items():
            for s, y in b.items():
                for t, n in table[r, s].items():
                    out[t] += x * y * n
        return out

    path = []
    while len(path) < doublings and (not path or path[-1][(1, 0)] > 1e-60):
        two = times(f, f)
        four = times(two, two)
        share = {r: (four[r] / four[(0, 0)] / many[r]) ** 4 for r in loads}
        path.append(share)
        f = {r: share[r] * many[r] for r in loads}
    return path


def walk(kind, x, doublings, load):
    """Stiffness left after each doubling, read from the cost of the plain load."""
    c, left = kind.plain(x), []
    for _ in range(doublings):
        c = kind.twice(c)
        left.append(kind.square[load] / (-2 * np.log(c[load])))
    return left, c


def pull_of(kind, x, loads, table):
    """Cost per area in units of one voxel's, from the first blocks that are shut: each further doubling makes it four times as much but for a fixed part."""
    c, n = kind.plain(x), 0
    one = kind.at[(1, 0)]
    while -np.log(c[one]) < 1.2:
        c, n = kind.twice(c), n + 1
    path = shut_walls({r: c[kind.at[r]] for r in loads}, 7, loads, table)
    return (-np.log(path[-1][(1, 0)]) - 4 / 3 * np.log(4)) / 4.0 ** (n + len(path)), n, path


def main():
    out = {}
    three, two, one = Three(), Two(), One()
    # stiffness lost at a doubling, for stiff walls and for walls like those of the voxel
    out["lost at a doubling"] = {}
    for name, kind, load, phases in (("three phases that mix", three, three.at[(1, 0)], 3), ("two labels that mix", two, 1, 2), ("one phase by itself", one, 1, 0)):
        row = {}
        for x in (30, 20, 10, 5, 3):
            fine = Three(512) if kind is three and x > 10 else kind
            left, _ = walk(fine, x, 3, fine.at[(1, 0)] if kind is three else load)
            row[str(x)] = float(left[1] - left[2])
        out["lost at a doubling"][name] = {"by head": phases / 32, "worked, by stiffness at the start": row}
        print(name, out["lost at a doubling"][name], flush=True)
    exact = lambda n: 2 * 11 * n / 3 / (16 * np.pi ** 2) * np.log(2)
    out["lost at a doubling"]["exact law of long waves, three and two"] = [float(exact(3)), float(exact(2))]
    # light's part over 44 doublings
    left, c = walk(one, 5.1, 44, 1)
    out["one phase by itself, 44 doublings from 5.1"] = {"left": float(left[-1]), "two lines against one": float(np.log(c[2]) / np.log(c[1]))}
    # the stiffness at the voxel that gives the measured pull, without quarks
    loads, table = small_products()
    want = PULL / HBARC * VOXEL ** 2
    lo, hi = 4.0, 6.5
    for _ in range(40):
        mid = (lo + hi) / 2
        got, n, path = pull_of(three, mid, loads, table)
        lo, hi = (mid, hi) if got > want else (lo, mid)
    path = path[:6]
    fm = [VOXEL * 2.0 ** (n + 1 + i) for i in range(len(path))]
    out["three phases that mix, for the measured pull"] = {
        "stiffness at the voxel": mid, "one over the strength": 4 * np.pi * mid, "doublings to the first shut block": n, "size of blocks in fm": fm,
        "cost of one line": [float(-np.log(s[(1, 0)])) for s in path], "two alike against one": [float(np.log(s[(2, 0)]) / np.log(s[(1, 0)])) for s in path],
        "one and its opposite side by side against one": [float(np.log(s[(1, 1)]) / np.log(s[(1, 0)])) for s in path], "a plain wall has": [2.5, 2.25]}
    walked, _ = walk(three, mid, 43, three.at[(1, 0)])
    out["three phases that mix, for the measured pull"]["stiffness left after each doubling"] = [float(v) for v in walked]
    one_more = pull_of(three, mid / 1.01, loads, table)[0] / want
    out["three phases that mix, for the measured pull"]["pull if the strength is one per cent larger"] = float(one_more)
    out["pull by stiffness at the voxel, GeV per fm"] = {"%.2f" % x: float(pull_of(three, x, loads, table)[0] * HBARC / VOXEL ** 2) for x in (1.2, 1.5, 2, 2.5, 3, 3.5, 4, 4.5, 5, 5.5, 6)}
    # a count in threes alone: the law has one number, the share w of a third of a turn
    step = lambda w: (lambda c: (1 - c ** 4) / (1 + 2 * c ** 4))((1 - w ** 4) / (1 + 2 * w ** 4))
    lo, hi = 0.01, 0.99              # below the share that stays, blocks go to nought, above it to one
    for _ in range(200):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if step(mid) < mid else (lo, mid)
    slope = (step(mid + 1e-6) - step(mid - 1e-6)) / 2e-6
    out["a count in threes alone"] = {"share at which nothing changes": mid, "how fast a miss grows at a doubling": float(slope), "how finely the strength has to be set for 44 doublings": float(slope ** -44.0)}
    for k, v in out.items():
        print(k, "|", json.dumps(v), flush=True)
    json.dump(out, open(os.path.join(HERE, "mix.json"), "w"), indent=1)


if __name__ == "__main__":
    main()
