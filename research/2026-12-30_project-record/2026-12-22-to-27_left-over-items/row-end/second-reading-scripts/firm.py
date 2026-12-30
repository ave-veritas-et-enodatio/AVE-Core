"""Pieces of foam with firm contacts: every row stays in its lowest states, half a unit loose at every end (rows of 1987, crossings add up).

Same moves as cluster.py, seen inside those states only. Any piece whose voxels have at most four walls inside it.
"""
import itertools
import sys
import numpy as np
import scipy.sparse as sp
import scipy.sparse.linalg as spl
from cluster import Q, unit, push, corner, K4

S = np.array([[[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]]], complex)
IY = np.array([[0, 1], [-1, 0]], complex)
ONE = np.array([(s @ IY).conj() for s in S]) / np.sqrt(2)               # arrow from two halves
TWO = np.einsum("qab,aij,bkl->qijkl", Q, ONE, ONE)
assert np.abs(TWO - TWO.transpose(0, 2, 1, 3, 4)).max() < 1e-12 and np.abs(TWO - TWO.transpose(0, 1, 3, 2, 4)).max() < 1e-12


class Firm:
    def __init__(self, points, walls, rows=True):
        self.p, self.walls, self.rows = np.array(points, float), walls, rows
        self.n, self.nw = len(points), len(walls)
        self.at = [[w for w, ij in enumerate(walls) if v in ij] for v in range(self.n)]
        assert max(map(len, self.at)) <= 4
        self.way = [unit(self.p[j] - self.p[i]) for i, j in walls]
        self.conf = range(1 << self.nw)
        self.mask = [sum(1 << w for w in a) for a in self.at]
        self.lines = np.array([[bin(c & m).count("1") for m in self.mask] for c in self.conf])
        self.ends = (self.lines % 2).sum(1)
        self.nlines = np.array([bin(c).count("1") for c in self.conf])
        self.states = [self.build(c) if rows else np.ones((1,) * self.n + (1,)) for c in self.conf]
        self.dim = np.array([s.shape[-1] for s in self.states])
        self.start = np.r_[0, np.cumsum(self.dim)]
        self.total = int(self.start[-1])

    def build(self, c):
        """the row states of one set of lines, orthonormal: physical axes first, then the states"""
        # halves: ('w', wall, voxel) bound across a wall, ('e', voxel) loose
        T, legs = np.ones(()), []
        for v in range(self.n):
            mine = [("w", w) for w in self.at[v] if c >> w & 1]
            if len(mine) % 2:
                mine.append(("e", v))
            A = {0: np.ones((1,)), 2: ONE, 4: TWO}[len(mine)]
            new = [("p", v)] + [m + (v,) if m[0] == "w" else m for m in mine]
            # contract with halves already there across walls
            left, right = [], []
            for k, m in enumerate(new):
                if m[0] == "w":
                    w = m[1]
                    other = self.walls[w][0] if self.walls[w][1] == v else self.walls[w][1]
                    if ("w", w, other) in legs:
                        B = np.tensordot(self.way[w], S, 1) @ IY                # symmetric: no direction needed inside one state
                        A = np.moveaxis(np.tensordot(A, B, (k, 1)), -1, k)
                        left.append(legs.index(("w", w, other))); right.append(k)
            T = np.tensordot(T, A, (left, right))
            legs = [l for i, l in enumerate(legs) if i not in left] + [m for k, m in enumerate(new) if k not in right]
        order = [legs.index(("p", v)) for v in range(self.n)] + [i for i, l in enumerate(legs) if l[0] == "e"]
        T = T.transpose(order)
        shape = T.shape[:self.n]
        M = T.reshape(int(np.prod(shape)), -1)
        u, s, _ = np.linalg.svd(M, full_matrices=False)
        keep = s > 1e-9 * s[0]
        return u[:, keep].reshape(shape + (int(keep.sum()),))

    def before(self, c, w):
        return sum(bin(c & self.mask[v] & ((1 << w) - 1)).count("1") for v in self.walls[w]) % 2

    def moves(self):
        """for every wall and every set of lines without it: the move that puts the line there"""
        out = []
        for w, (i, j) in enumerate(self.walls):
            for c in self.conf:
                if c >> w & 1:
                    continue
                to = c | 1 << w
                psi = self.states[c]
                if self.rows:
                    for v, n in ((i, -self.way[w]), (j, self.way[w])):
                        if self.lines[c][v] % 2 == 0:
                            P = push((self.lines[c][v] + 1) // 2, n)
                            psi = np.moveaxis(np.tensordot(P, psi, (1, v)), 0, v)
                a, b = self.states[to], psi
                M = a.reshape(-1, a.shape[-1]).conj().T @ b.reshape(-1, b.shape[-1])
                out.append((w, c, to, M))
        return out

    def table(self, moves, exclude=False, rule=None):
        rows, cols, vals = [], [], []
        for w, c, to, M in moves:
            s = (-1) ** self.before(c, w) if exclude else 1
            if rule is not None:
                s = s * rule(c, w)
            r, k = np.meshgrid(np.arange(M.shape[0]) + self.start[to], np.arange(M.shape[1]) + self.start[c], indexing="ij")
            rows.append(r.ravel()); cols.append(k.ravel()); vals.append((s * M).ravel())
        up = sp.csr_matrix((np.concatenate(vals), (np.concatenate(rows), np.concatenate(cols))), (self.total, self.total))
        return up + up.conj().T

    def diag(self, x):
        return sp.diags(np.repeat(np.asarray(x, float), self.dim))


def low(H, k=1):
    if H.shape[0] < 2200:
        return np.linalg.eigvalsh(H.toarray())[:k]
    v0 = np.random.default_rng(3).normal(size=H.shape[0]) + 0j
    return np.sort(spl.eigsh(H, k=k, which="SA", v0=v0, tol=1e-9, ncv=40, return_eigenvectors=False))


def swap_piece():
    """three voxels round a seam and one at each of its ends"""
    a = np.array([0, 2, 4]) * np.pi / 3
    ring = np.c_[np.cos(a), np.sin(a), 0 * a] / np.sqrt(3)
    return np.r_[ring, [[0, 0, .82], [0, 0, -.82]]], [(0, 1), (1, 2), (0, 2), (0, 3), (1, 3), (2, 3), (0, 4), (1, 4), (2, 4)]


def octahedron():
    pts = np.array([[1, 0, 0], [-1, 0, 0], [0, 1, 0], [0, -1, 0], [0, 0, 1], [0, 0, -1]]) / np.sqrt(2)
    return pts, [w for w in itertools.combinations(range(6), 2) if np.linalg.norm(pts[w[0]] - pts[w[1]]) < 1.2]


PIECES = {"corner of Kelvin's foam (4 voxels)": (corner(), K4), "even corner (4 voxels)": (corner(False), K4), "seam with both its ends (5 voxels)": swap_piece()}

if __name__ == "__main__":
    for name, (pts, walls) in PIECES.items():
        A, B = Firm(pts, walls), Firm(pts, walls, rows=False)
        ma, mb = A.moves(), B.moves()
        TA = {x: A.table(ma, x) for x in (False, True)}
        TB = {x: B.table(mb, x) for x in (False, True)}
        print(name, "states", A.total, B.total, "walls", len(walls))
        for E in (2., 4., 8., 14., 30., 100.):
            res = []
            for m in np.arange(-1, 6.01, .5) / (3 * E):
                e = [low(A.diag(E * A.ends + m * A.nlines) - TA[x])[0] for x in (False, True)]
                res.append((m * 3 * E, e[0], e[1]))
            res = np.array(res)
            g = res[:, 1] - res[:, 2]
            i = int(np.argmax(g))
            b = [low(B.diag(E * B.ends) - TB[x])[0] for x in (False, True)]
            print("  price %5.0f: gain by exclusion, units: %+.5f at a line's price %.1f/3E (x price^2 %+.3f), least %+.5f (x price^2 %+.3f) | no units %+.5f (x price^2 %+.3f)" % (
                E, g[i], res[i, 0], g[i] * E * E, g.min(), g.min() * E * E, b[0] - b[1], (b[0] - b[1]) * E * E), flush=True)
