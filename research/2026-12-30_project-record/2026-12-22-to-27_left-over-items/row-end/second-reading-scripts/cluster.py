"""Lowest level of a small piece of foam whose lines come and go, with one whole unit on every voxel of a line, with and without exclusion.

Paper only: tables of numbers, lowest levels. Lengths do not matter, only directions.
A voxel with 0, 1-2, 3-4 lines has 0, 1, 2 units (the units add up: the crossing that pays). An odd number of lines = a loose end sits there.
Every wall has one move T, the same from both sides: it puts a line on the wall or takes it off. A wall that takes a line pushes a unit into each
of its two voxels that has no loose end there, along the arrow from the wall into it. T is its own reverse (film run backward).
Exclusion, read from the lines: T counts minus for every line at a port that comes before the wall's own port, at both voxels.
Contacts: K times the share of two neighbors' units that is grown to the full sum, seen in rolled frames (nought for a row of 1987: rows are free).
"""
import itertools
import sys
import numpy as np
import scipy.sparse as sp
import scipy.sparse.linalg as spl

EPS = np.zeros((3, 3, 3))
for a, b, c in ((0, 1, 2), (1, 2, 0), (2, 0, 1)):
    EPS[a, b, c], EPS[a, c, b] = 1, -1
L1 = -1j * EPS
# two units added up to 2: symmetric tables without trace, five of them, as rows of length nine
r2, r6 = 1 / np.sqrt(2), 1 / np.sqrt(6)
Q = np.zeros((5, 3, 3))
Q[0, 0, 1] = Q[0, 1, 0] = r2
Q[1, 1, 2] = Q[1, 2, 1] = r2
Q[2, 0, 2] = Q[2, 2, 0] = r2
Q[3, 0, 0], Q[3, 1, 1] = r2, -r2
Q[4] = np.diag([-r6, -r6, 2 * r6])
Q9 = Q.reshape(5, 9)
L2 = np.array([Q9 @ (np.kron(l, np.eye(3)) + np.kron(np.eye(3), l)) @ Q9.T for l in L1])
LS = {0: np.zeros((3, 1, 1), complex), 1: L1, 2: L2}
DIM = {0: 1, 1: 3, 2: 5}


def unit(v):
    return v / np.linalg.norm(v)


def push(u, n):
    """table that brings u units to u + 1, the new one along n"""
    if u == 0:
        return n.reshape(3, 1)
    return np.einsum("qab,a->qb", Q, n)


def contact(u, v, n, rolls=True):
    T = 2 * np.outer(n, n) - np.eye(3) if rolls else np.eye(3)
    X = sum(T[a, b] * np.kron(LS[u][a], LS[v][b]) for a in range(3) for b in range(3))
    assert np.abs(X.imag).max() < 1e-12
    e, w = np.linalg.eigh(X.real)
    top = w[:, e > u * v - 1e-6]
    return top @ top.T


class Piece:
    def __init__(self, points, walls, rows=True, rolls=True):
        self.p, self.walls, self.rows, self.rolls = np.array(points, float), walls, rows, rolls
        self.n = len(points)
        self.nw = len(walls)
        self.at = [[w for w, (i, j) in enumerate(walls) if v in (i, j)] for v in range(self.n)]
        self.way = {w: unit(self.p[j] - self.p[i]) for w, (i, j) in enumerate(walls)}
        self.conf = np.arange(1 << self.nw)
        self.lines = np.array([[bin(c & sum(1 << w for w in self.at[v])).count("1") for v in range(self.n)] for c in self.conf])
        self.units = (self.lines + 1) // 2 if rows else 0 * self.lines
        self.ends = (self.lines % 2).sum(1)
        self.dims = np.array([[DIM[u] for u in row] for row in self.units])
        self.size = self.dims.prod(1)
        self.start = np.r_[0, np.cumsum(self.size)]
        self.total = int(self.start[-1])

    def local(self, c, tables):
        """product over voxels of the given tables (identity where none is given)"""
        out = sp.identity(1, format="csr")
        for v in range(self.n):
            out = sp.kron(out, tables[v] if v in tables else sp.identity(self.dims[c][v]), "csr")
        return out

    def two(self, c, i, j, M):
        """a table on voxels i < j"""
        d = self.dims[c]
        di, dj = d[i], d[j]
        a, m, b = int(np.prod(d[:i])), int(np.prod(d[i + 1:j])), int(np.prod(d[j + 1:]))
        M = M.reshape(di, dj, di, dj)
        out = sp.csr_matrix((di * m * dj, di * m * dj))
        for x in range(di):
            for y in range(di):
                block = M[x, :, y, :]
                if np.abs(block).max() < 1e-14:
                    continue
                E = sp.csr_matrix(([1.], ([x], [y])), (di, di))
                out = out + sp.kron(sp.kron(E, sp.identity(m)), sp.csr_matrix(block))
        return sp.kron(sp.kron(sp.identity(a), out), sp.identity(b), "csr")

    def sign(self, c, w):
        """lines at ports before wall w, at both its voxels"""
        return (-1) ** sum(bin(c & sum(1 << q for q in self.at[v] if q < w)).count("1") for v in self.walls[w])

    def tables(self, exclude, phase=None):
        """T for all walls (sum), as a table; ends; contacts"""
        rows, cols, vals = [], [], []
        T = [[None] * (1 << self.nw) for _ in range(1 << self.nw)] if False else None
        blocks = {}
        for w, (i, j) in enumerate(self.walls):
            for c in self.conf:
                if c >> w & 1:
                    continue
                to = c | 1 << w
                t = {}
                if self.rows:
                    if self.lines[c][i] % 2 == 0:
                        t[i] = sp.csr_matrix(push(self.units[c][i], -self.way[w]))
                    if self.lines[c][j] % 2 == 0:
                        t[j] = sp.csr_matrix(push(self.units[c][j], self.way[w]))
                s = self.sign(c, w) if exclude else 1
                if phase is not None:
                    s = s * phase(self, c, w)
                M = self.local(c, t).tocoo() * s
                rows.append(M.row + self.start[to]); cols.append(M.col + self.start[c]); vals.append(M.data)
        up = sp.csr_matrix((np.concatenate(vals), (np.concatenate(rows), np.concatenate(cols))), (self.total, self.total))
        return up + up.conj().T

    def contacts(self):
        parts = []
        for c in self.conf:
            H = sp.csr_matrix((self.size[c], self.size[c]))
            if self.rows:
                for w, (i, j) in enumerate(self.walls):
                    if c >> w & 1:
                        H = H + self.two(c, i, j, contact(self.units[c][i], self.units[c][j], self.way[w], self.rolls))
            parts.append(H)
        return sp.block_diag(parts, "csr")

    def price(self):
        return sp.diags(np.repeat(self.ends, self.size).astype(float))

    def count_units(self):
        return sp.diags(np.repeat(self.units.sum(1), self.size).astype(float))


def lowest(H, k=3):
    if H.shape[0] < 1500:
        return np.linalg.eigvalsh(H.toarray())[:k]
    v0 = np.random.default_rng(3).normal(size=H.shape[0])
    return np.sort(spl.eigsh(H, k=k, which="SA", v0=v0, tol=1e-10, ncv=60, return_eigenvectors=False))


def corner(kelvin=True):
    if kelvin:
        return np.array([[-.5, 0, 0], [.5, 0, 0], [0, .5, .5], [0, -.5, .5]])
    return np.array([[1, 1, 1], [1, -1, -1], [-1, 1, -1], [-1, -1, 1]]) / np.sqrt(8)


K4 = list(itertools.combinations(range(4), 2))

if __name__ == "__main__":
    for name, pts in (("a corner of Kelvin's foam", corner()), ("an even corner", corner(False)), ("a corner without order", np.random.default_rng(int(sys.argv[1]) if len(sys.argv) > 1 else 5).normal(scale=.12, size=(4, 3)) + corner(False))):
        A, B = Piece(pts, K4), Piece(pts, K4, rows=False)
        TA = {x: A.tables(x) for x in (False, True)}
        TB = {x: B.tables(x) for x in (False, True)}
        C = A.contacts()
        print(name, "- states with units", A.total, "without", B.total)
        for E in (1., 2., 4., 8., 14.):
            b = [lowest(E * B.price() - TB[x])[0] for x in (False, True)]
            line = "  price of an end %4.1f steps | no units: no exclusion %.5f, exclusion %.5f" % (E, *b)
            for K in (0.3, 3., 30.):
                a = [lowest(E * A.price() + K * C - TA[x]) for x in (False, True)]
                line += " | units, contact %g: no exclusion %.5f, exclusion %.5f, gain %+.5f" % (K, a[0][0], a[1][0], a[0][0] - a[1][0])
            print(line, flush=True)
