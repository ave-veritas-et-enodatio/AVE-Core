"""Small pieces of foam in full: lines that come and go on the walls, and whole units on the voxels that a line reaches.

One move T per wall, the same from both sides, real, its own reverse. It puts a line on the wall or takes it off. A voxel has one unit for each
row through it (1, 1, 2, 2, 3, 3 units for 1 to 6 lines; at a crossing they add up in full). An odd number of lines means that a loose end sits
there. A wall that takes a line hands a unit to each of its two voxels that has no loose end, as an arrow out of the wall, straight across.
Exclusion (the port rule of section 9CL): minus for each line on a port that comes before the wall's own port, at both voxels.
Piece: all states of the units, contacts of any strength.   Firm: only the rows' lowest states (rows of 1987, half a unit loose at every end).
Only directions matter, no lengths. Paper only: tables of numbers and their lowest levels.
"""
import itertools
import os
from pathlib import Path

import numpy as np
import scipy.sparse as sp
import scipy.sparse.linalg as spl

HERE = Path(__file__).resolve().parent
OUT = Path(os.environ.get("SM_OUT", HERE / "out"))

EPS = np.zeros((3, 3, 3))
for _a, _b, _c in ((0, 1, 2), (1, 2, 0), (2, 0, 1)):
    EPS[_a, _b, _c], EPS[_a, _c, _b] = 1, -1
SIGMA = np.array([[[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]]], complex)
IY = np.array([[0, 1], [-1, 0]], complex)
SEAM = np.array([[-.5, 0, 0], [.5, 0, 0], [0, .5, .5]])                       # three voxels round a seam of Kelvin's foam
CORNER = np.array([[-.5, 0, 0], [.5, 0, 0], [0, .5, .5], [0, -.5, .5]])       # four voxels round a corner of it
EVEN = np.array([[1, 1, 1], [1, -1, -1], [-1, 1, -1], [-1, -1, 1]]) / np.sqrt(8)


def unit(v):
    return np.asarray(v, float) / np.linalg.norm(v)


def tower(top=3):
    """turning tables L[u] of u units added up in full, and UP[u][old, arrow, new]: one unit more"""
    L, up = [np.zeros((3, 1, 1), complex), -1j * EPS], [np.eye(3).reshape(1, 3, 3)]
    for u in range(1, top):
        d = 2 * u + 1
        tot = np.array([np.kron(L[u][a], np.eye(3)) + np.kron(np.eye(d), L[1][a]) for a in range(3)])
        C = sum(t @ t for t in tot)
        e, w = np.linalg.eigh(C.real)
        B = w[:, np.abs(e - (u + 1) * (u + 2)) < 1e-6]
        L.append(np.array([B.T @ t @ B for t in tot]))
        up.append(B.reshape(d, 3, -1))
    return L, up


L, UP = tower()


def half_turn(n):
    return 2 * np.outer(n, n) - np.eye(3)


def contact(u, v, n, kind):
    """rolling: units seen after half a turn about n. even: L.TL.   1987: the share that is grown to the full sum.   grown: L.L, no half turn"""
    T = np.eye(3) if kind == "grown" else half_turn(n)
    X = sum(T[a, b] * np.kron(L[u][a], L[v][b]) for a in range(3) for b in range(3)).real
    if kind != "1987":
        return X
    e, w = np.linalg.eigh(X)
    top = w[:, e > u * v - 1e-6]
    return top @ top.T


def low(H, k=1):
    if H.shape[0] < 1500:
        return np.linalg.eigvalsh(H.toarray())[:k]
    v0 = np.random.default_rng(3).normal(size=H.shape[0]) + (0j if np.iscomplexobj(H.data) else 0.)
    return np.sort(spl.eigsh(H, k=k, which="SA", v0=v0, tol=1e-11, ncv=max(40, 4 * k), return_eigenvectors=False))


def bits(x):
    return bin(x).count("1")


class Net:
    """walls: (i, j, way from i to j)."""

    def __init__(self, voxels, walls):
        self.n, self.walls = voxels, [(i, j, unit(w)) for i, j, w in walls]
        self.m = len(self.walls)
        self.at = [sum(1 << a for a, w in enumerate(self.walls) if v in w[:2]) for v in range(voxels)]
        self.sets = range(1 << self.m)
        self.lines = np.array([[bits(s & a) for a in self.at] for s in self.sets])
        self.ends = (self.lines % 2).sum(1)
        self.nlines = np.array([bits(s) for s in self.sets])

    def port_sign(self, s, a):
        return (-1) ** sum(bits(s & self.at[v] & ((1 << a) - 1)) for v in self.walls[a][:2])

    def assemble(self, moves, sign):
        r, c, x = [], [], []
        for a, s, row, col, val in moves:
            r.append(row); c.append(col); x.append(val * sign(s, a))
        up = sp.csr_matrix((np.concatenate(x), (np.concatenate(r), np.concatenate(c))), (self.size, self.size))
        return (up + up.conj().T).tocsr()

    def moving(self, rule):
        """rule: 'plain', 'port', or a function of (set of lines, wall)"""
        return self.assemble(self.moves, {"plain": lambda s, a: 1, "port": self.port_sign}.get(rule, rule) if isinstance(rule, str) else rule)

    def still(self, per_set):
        return sp.diags(np.repeat(np.asarray(per_set, float), self.dims))


class Piece(Net):
    def __init__(self, voxels, walls, kind="even", most=9):
        """most: no voxel holds more units than this (1: one unit however many lines)"""
        super().__init__(voxels, walls)
        self.units = np.minimum((self.lines + 1) // 2, most)
        d = 2 * self.units + 1
        self.dims = d.prod(1)
        self.start = np.r_[0, np.cumsum(self.dims)]
        self.size = int(self.start[-1])
        self.moves, blocks = [], []
        for s in self.sets:
            H = sp.csr_matrix((self.dims[s],) * 2)
            for a, (i, j, w) in enumerate(self.walls):
                if s >> a & 1:
                    H = H + self.two(d[s], i, j, contact(self.units[s][i], self.units[s][j], w, kind))
                else:
                    t = s | 1 << a
                    M = sp.identity(1, format="csr")
                    for v in range(self.n):
                        u, new = self.units[s][v], self.units[t][v]
                        M = sp.kron(M, sp.identity(d[s][v]) if new == u else sp.csr_matrix(np.tensordot(UP[u], w if v == j else -w, (1, 0)).T), "csr")
                    M = M.tocoo()
                    self.moves.append((a, s, M.row + self.start[t], M.col + self.start[s], M.data))
            blocks.append(H)
        self.contacts = sp.block_diag(blocks, "csr")

    def two(self, d, i, j, M):
        """a table on the voxels i and j"""
        if i > j:
            M = M.reshape(d[i], d[j], d[i], d[j]).transpose(1, 0, 3, 2).reshape(d[i] * d[j], -1)
            i, j = j, i
        a, mid, b = (int(np.prod(x)) for x in (d[:i], d[i + 1:j], d[j + 1:]))
        M = M.reshape(d[i], d[j], d[i], d[j])
        out = sp.csr_matrix((d[i] * mid * d[j],) * 2)
        for x in range(d[i]):
            for y in range(d[i]):
                if np.abs(M[x, :, y]).max() > 1e-14:
                    out = out + sp.kron(sp.kron(sp.csr_matrix(([1.], ([x], [y])), (d[i],) * 2), sp.identity(mid)), sp.csr_matrix(M[x, :, y]))
        return sp.kron(sp.kron(sp.identity(a), out), sp.identity(b), "csr")


class Bare(Net):
    """lines alone, no units"""

    def __init__(self, voxels, walls):
        super().__init__(voxels, walls)
        self.dims = np.ones(1 << self.m, int)
        self.size = 1 << self.m
        self.moves = [(a, s, np.array([s | 1 << a]), np.array([s]), np.ones(1)) for a in range(self.m) for s in self.sets if not s >> a & 1]


ONE = np.array([(s @ IY).conj() for s in SIGMA]) / np.sqrt(2)                  # one unit from two halves
TWO = np.einsum("aeq,aij,ekl->qijkl", UP[1].transpose(0, 1, 2), ONE, ONE)      # two units added up, from four halves


class Firm(Net):
    """every row in its lowest states; at most four walls to a voxel"""

    def __init__(self, voxels, walls):
        super().__init__(voxels, walls)
        self.states = [self.build(s) for s in self.sets]
        self.dims = np.array([x.shape[-1] for x in self.states])
        self.start = np.r_[0, np.cumsum(self.dims)]
        self.size = int(self.start[-1])
        self.moves = []
        for a, (i, j, w) in enumerate(self.walls):
            for s in self.sets:
                if s >> a & 1:
                    continue
                t, x = s | 1 << a, self.states[s]
                for v, n in ((i, -w), (j, w)):
                    if self.lines[s][v] % 2 == 0:
                        x = np.moveaxis(np.tensordot(np.tensordot(UP[(self.lines[s][v] + 1) // 2], n, (1, 0)), x, (0, v)), 0, v)
                y = self.states[t]
                M = y.reshape(-1, y.shape[-1]).conj().T @ x.reshape(-1, x.shape[-1])
                r, c = np.meshgrid(np.arange(M.shape[0]) + self.start[t], np.arange(M.shape[1]) + self.start[s], indexing="ij")
                self.moves.append((a, s, r.ravel(), c.ravel(), M.ravel()))

    def build(self, s):
        T, legs = np.ones(()), []                                               # halves: (wall, voxel) bound across a wall, ('end', voxel) loose
        for v in range(self.n):
            mine = [(a, v) for a in range(self.m) if s & self.at[v] & 1 << a]
            mine += [("end", v)] * (len(mine) % 2)
            A = {0: np.ones(1), 2: ONE, 4: TWO}[len(mine)]
            left, right = [], []
            for k, (a, _) in enumerate(mine):
                if a != "end":
                    i, j, w = self.walls[a]
                    other = (a, i if j == v else j)
                    if other in legs:                                          # bound to nought in rolled frames
                        A = np.moveaxis(np.tensordot(A, np.tensordot(w, SIGMA, 1) @ IY, (k + 1, 1)), -1, k + 1)
                        left.append(legs.index(other)); right.append(k + 1)
            T = np.tensordot(T, A, (left, right))
            legs = [x for k, x in enumerate(legs) if k not in left] + ["voxel %d" % v] + [x for k, x in enumerate(mine) if k + 1 not in right]
        order = [legs.index("voxel %d" % v) for v in range(self.n)] + [k for k, x in enumerate(legs) if x[0] == "end"]
        T = T.transpose(order)
        shape = T.shape[:self.n]
        u, size, _ = np.linalg.svd(T.reshape(int(np.prod(shape)), -1), full_matrices=False)
        keep = size > 1e-9 * size[0]
        return u[:, keep].reshape(shape + (int(keep.sum()),))


def touching(points, pairs=None):
    p = np.asarray(points, float)
    return len(p), [(i, j, p[j] - p[i]) for i, j in pairs or itertools.combinations(range(len(p)), 2)]


def pieces():
    a = np.array([0, 2, 4]) * np.pi / 3
    ring = np.c_[np.cos(a), np.sin(a), 0 * a] / np.sqrt(3)
    seam = np.r_[ring, [[0, 0, .82], [0, 0, -.82]]], [(0, 1), (1, 2), (0, 2), (0, 3), (1, 3), (2, 3), (0, 4), (1, 4), (2, 4)]
    return {"corner of Kelvin's foam, 4 voxels": touching(CORNER), "even corner, 4 voxels": touching(EVEN), "a seam with both its ends, 5 voxels": touching(*seam),
            "5 voxels that all touch": touching(np.r_[[[0, 0, 0]], EVEN * np.sqrt(8 / 3)])}


def triangles(count, most=90., seed=7):
    """seams with no angle over `most`: ways 0 to 1, 1 to 2, 2 to 0"""
    rng, out = np.random.default_rng(seed), []
    while len(out) < count:
        p = rng.normal(size=(3, 3))
        w = np.array([unit(p[1] - p[0]), unit(p[2] - p[1]), unit(p[0] - p[2])])
        if all(-w[i - 1] @ w[i] > np.cos(np.radians(most)) for i in range(3)):
            out.append(w)
    return out
