"""Nets with all their parts (voxels, contacts, seams, corners, and one order more if beats are counted like
walls), and the hop of an electron that lives on all of them.

A part is given by its corners, as whole steps of the net. `hops` holds, for each part and each part on its
rim: (part, rim part, step from the one's home to the other's, sign times the root of the ratio of their
stores). A part's store is the size of what crosses it over its own size.
"""
import itertools
from math import factorial

import numpy as np


class Net:
    def __init__(self, n, cells, basis, stores=None):
        """cells[p] = list of (corners, frame): corners are tuples of whole steps, the first one is the home;
        frame gives the part's orientation as p vectors, or None for a block of the highest order."""
        self.n, self.cells, self.basis = n, cells, np.array(basis, float)
        self.count = [len(c) for c in cells]
        self.start = np.concatenate([[0], np.cumsum(self.count)])
        self.size = self.start[-1]
        self.degree = np.concatenate([[p] * c for p, c in enumerate(self.count)])
        self.stores = stores

    def x(self, corner):
        return np.array(corner) @ self.basis

    def bloch(self, k):
        """The hop as a table for each wave k (phases for one step of the net each). It is real and changes
        sign when turned round, so in a film i times it is the energy."""
        k = np.asarray(k)
        K = np.zeros(k.shape[:-1] + (self.size, self.size), complex)
        for c, f, off, v in self.hops:
            ph = v * np.exp(1j * (k @ np.array(off)))
            K[..., c, f] += ph
            K[..., f, c] -= v * np.exp(-1j * (k @ np.array(off)))
        return K

    def even_waves(self):
        """The waves without end: one for each constant form, 2^n of them."""
        cols = []
        V = abs(np.linalg.det(self.basis))
        for p in range(self.n + 1):
            for I in itertools.combinations(range(self.n), p):
                col = np.zeros(self.size)
                for i, (w, m) in enumerate(zip(self.stores[p], self.measure[p])):
                    col[self.start[p] + i] = np.sqrt(w / V) * m[I]
                cols.append(col)
        return np.array(cols).T


def minors(vectors, n):
    """All p by p minors of p vectors: the part of them that is a p-form."""
    p = len(vectors)
    if p == 0:
        return {(): 1.0}
    M = np.array(vectors, float)
    return {I: np.linalg.det(M[:, I]) for I in itertools.combinations(range(n), p)}


def norm(corners):
    """Bring a part home: subtract its lowest corner. Returns the shape and where it was."""
    low = min(corners)
    return tuple(sorted(tuple(a - b for a, b in zip(c, low)) for c in corners)), low


def cubic(n):
    parts = [[] for _ in range(n + 1)]
    index, home = {}, (0,) * n
    for p in range(n + 1):
        for I in itertools.combinations(range(n), p):
            index[I] = (p, len(parts[p]))
            corners = [tuple(int(i in S) for i in range(n)) for r in range(p + 1) for S in map(set, itertools.combinations(I, r))]
            parts[p].append((corners, I))
    net = Net(n, parts, np.eye(n), [np.ones(len(c)) for c in parts])
    net.measure = [[{J: float(J == I) for J in itertools.combinations(range(n), p)} for _, I in parts[p]] for p in range(n + 1)]
    net.hops, net.paths = [], []
    for p in range(1, n + 1):
        for i, (_, I) in enumerate(parts[p]):
            for j, mu in enumerate(I):
                f = tuple(x for x in I if x != mu)
                others = [tuple(int(a in S) for a in range(n)) for r in range(p) for S in map(set, itertools.combinations(f, r))]
                for up in (0, 1):
                    off = tuple(int(a == mu) * up for a in range(n))
                    net.hops.append((net.start[p] + i, net.start[p - 1] + index[f][1], off, (-1) ** j * (1 if up else -1)))
                    # the mean phase from the rim part's corners to the part's own: half of each contact along mu
                    net.paths.append([(mu, o, (0.5 if not up else -0.5) / len(others)) for o in others])
    net.ties = [tuple(int(a == mu) for a in range(n)) for mu in range(n)]
    return net


def from_simplices(n, basis, tops, blocks=None):
    """A net from its blocks. `tops`: lists of corners (whole steps). `blocks`: blocks of the highest order that
    are no simplices, each with the simplices on its rim; then `tops` are the simplices one order lower."""
    basis = np.array(basis, float)
    x = lambda c: np.array(c) @ basis
    P = n if blocks is None else n - 1
    shapes = [dict() for _ in range(n + 1)]
    for t in tops:
        for p in range(P + 1):
            for sub in itertools.combinations(t, p + 1):
                s, _ = norm(sub)
                shapes[p].setdefault(s, len(shapes[p]))
    parts = [[(s, None) for s in sorted(d, key=d.get)] for d in shapes]
    net = Net(n, parts, basis)
    net.measure = [[minors([x(c) - x(s[0]) for c in s[1:]], n) for s, _ in parts[p]] for p in range(P + 1)] + ([] if blocks is None else [None])
    for p in range(P + 1):
        net.measure[p] = [{I: v / factorial(p) for I, v in m.items()} for m in net.measure[p]]
    raw = []
    for p in range(1, P + 1):
        for i, (s, _) in enumerate(parts[p]):
            for j in range(p + 1):
                f, off = norm(s[:j] + s[j + 1:])
                rest = s[:j] + s[j + 1:]
                # mean phase from the rim part to the part: from the rim's corners to the corner that is new
                raw.append((p, i, shapes[p - 1][f], off, (-1) ** j, [(w, s[j], 1 / (p * (p + 1))) for w in rest]))
    if blocks is not None:
        net.cells[n], net.measure[n] = [], []
        for i, (corners, rim) in enumerate(blocks):
            net.cells[n].append((tuple(corners), None))
            mid = np.mean([x(c) for c in corners], 0)
            vol = 0
            for t in rim:
                f, off = norm(t)
                t = sorted(t)
                M = np.array([x(c) - x(t[0]) for c in t[1:]] + [x(t[0]) - mid])
                d = np.linalg.det(M)
                vol += abs(d) / factorial(n)
                far = [c for c in corners if c not in t]
                pairs = [(v, w) for v in t for w in far if np.linalg.norm(x(v) + x(w) - 2 * mid) > 1e-9]
                raw.append((n, i, shapes[n - 1][f], off, (1 if d > 0 else -1) * (-1) ** (n - 1), [(v, w, len(far) / len(corners) / len(pairs)) for v, w in pairs]))
            net.measure[n].append({tuple(range(n)): vol})
    net.count = [len(c) for c in net.cells]
    net.start = np.concatenate([[0], np.cumsum(net.count)])
    net.size = net.start[-1]
    net.degree = np.concatenate([[p] * c for p, c in enumerate(net.count)])
    net.raw, net.shapes = raw, shapes
    ties = [s for s, _ in net.cells[1]]
    col = {s[1]: i for i, s in enumerate(ties)}
    net.ties = [s[1] for s in ties]

    def tie(v, w):
        d = tuple(b - a for a, b in zip(v, w))
        if d in col:
            return col[d], v, 1
        d = tuple(-a for a in d)
        return col[d], w, -1

    net.raw_paths = []
    for *_, path in raw:
        q = []
        for v, w, c in path:
            a, o, s = tie(v, w)
            q.append((a, o, s * c))
        net.raw_paths.append(q)
    return net


def finish(net, stores):
    net.stores = [np.asarray(s, float) for s in stores]
    net.hops = [(net.start[p] + i, net.start[p - 1] + f, off, s * np.sqrt(net.stores[p][i] / net.stores[p - 1][f])) for p, i, f, off, s, _ in net.raw]
    net.paths = net.raw_paths
    return net


def twentyfour():
    """Voxels on the net with 24 equal ties. Steps: three in the room of one beat, one to the next beat."""
    basis = np.array([(1, 1, 0, 0), (1, 0, 1, 0), (0, 1, 1, 0), (1, 0, 0, 1)], float)
    inv = np.linalg.inv(basis)
    whole = lambda v: tuple(int(round(a)) for a in np.array(v) @ inv)
    points = [np.array(v, float) for v in itertools.product(range(-2, 3), repeat=4) if sum(v) % 2 == 0]
    blocks, tops = [], []
    for mid in ((1, 0, 0, 0), (0.5, 0.5, 0.5, 0.5), (0.5, 0.5, 0.5, -0.5)):
        mid = np.array(mid, float)
        near = [v for v in points if abs(((v - mid) ** 2).sum() - 1) < 1e-9]
        assert len(near) == 8
        pairs = []
        for v in near:
            w = 2 * mid - v
            if not any(np.allclose(v, a) or np.allclose(v, b) for a, b in pairs):
                pairs.append((v, w))
        rim = [[whole(p[s]) for p, s in zip(pairs, pick)] for pick in itertools.product((0, 1), repeat=4)]
        blocks.append(([whole(v) for v in near], rim))
        tops += rim
    net = from_simplices(4, basis, tops, blocks)
    V = abs(np.linalg.det(basis))
    stores = []
    for p in range(5):                                              # one number for each order, from the sizes
        tot = sum(sum(v * v for v in m.values()) for m in net.measure[p])
        stores.append(np.full(net.count[p], V * len(net.measure[p][0]) / tot))
    return finish(net, stores)


def layer_of_twentyfour():
    """The room of one beat on that net: 12 neighbors, blocks of four and of six."""
    basis = np.array([(1, 1, 0), (1, 0, 1), (0, 1, 1)], float)
    inv = np.linalg.inv(basis)
    whole = lambda v: tuple(int(round(a)) for a in np.array(v) @ inv)
    points = [np.array(v, float) for v in itertools.product(range(-2, 3), repeat=3) if sum(v) % 2 == 0]
    blocks, tops = [], []
    for mid, r2, m in (((0.5, 0.5, 0.5), 0.75, 4), ((0.5, 0.5, -0.5), 0.75, 4), ((1, 0, 0), 1.0, 6)):
        mid = np.array(mid, float)
        near = [v for v in points if abs(((v - mid) ** 2).sum() - r2) < 1e-9]
        assert len(near) == m
        rim = [t for t in itertools.combinations(near, 3) if all(abs(((a - b) ** 2).sum() - 2) < 1e-9 for a, b in itertools.combinations(t, 2))]
        rim = [[whole(v) for v in t] for t in rim]
        assert len(rim) == (4 if m == 4 else 8)
        blocks.append(([whole(v) for v in near], rim))
        tops += rim
    net = from_simplices(3, basis, tops, blocks)
    V = 2.0
    w1 = V * 3 / sum(sum(v * v for v in m.values()) for m in net.measure[1])
    w2 = V * 3 / sum(sum(v * v for v in m.values()) for m in net.measure[2])
    w3 = [1 / m[(0, 1, 2)] for m in net.measure[3]]
    return finish(net, [[V], [w1] * net.count[1], [w2] * net.count[2], w3])


def check(net, name):
    """The rim of a rim is nothing, long waves have no pull, and they are complete. If every voxel's phase is
    turned at will, each part turning by the mean of its corners, light's phase along each hop makes up for it."""
    rng = np.random.default_rng(1)
    k = rng.uniform(-3, 3, net.n)
    turn = {}
    at = lambda v: turn.setdefault(tuple(int(a) for a in v), rng.normal())
    add = lambda a, b: tuple(x + y for x, y in zip(a, b))
    own = [np.array([tuple(c) for c in s]) for cells in net.cells for s, _ in cells]
    slip = 0
    for (c, f, off, _), path in zip(net.hops, net.paths):
        ends = np.mean([at(v) for v in own[c]]) - np.mean([at(add(v, off)) for v in own[f]])
        slip = max(slip, abs(ends - sum(g * (at(add(o, net.ties[a])) - at(o)) for a, o, g in path)))
    K = net.bloch(k)
    up = np.where(net.degree[:, None] == net.degree[None, :] + 1, K, 0)
    P = net.even_waves()
    zero = net.bloch(np.zeros(net.n)) @ P
    print(f"{name}: parts for each voxel {net.count if net.count[0] == 1 else [round(c / net.count[0], 2) for c in net.count]}; rim of a rim {np.abs(up @ up).max():.0e};"
          f" pull on even waves {np.abs(zero).max():.0e}; even waves complete to {np.abs(P.T @ P - np.eye(P.shape[1])).max():.0e}; light's phases make up for any turn within {slip:.0e}")


if __name__ == "__main__":
    check(cubic(3), "cubic, a film")
    check(cubic(4), "cubic, the sum")
    check(layer_of_twentyfour(), "24 grips, the room of one beat")
    check(twentyfour(), "24 grips, the sum")
