"""Shared parts for the step 'voxel coordinates and wave coordinates' (section 9JA, lines Q1000 to Q1011).

Three nets of voxels joined by contacts: six ports (cubic), four (diamond), three (srs). Unit of length d, one contact.
Everything is worked wave number by wave number on one cell. Nothing is stepped in time.
"""
import itertools
import numpy as np

S3 = np.sqrt(3.0)
N4 = np.array([[1, 1, 1], [1, -1, -1], [-1, 1, -1], [-1, -1, 1]]) / S3


class Net:
    """pos: voxels of one cell; cell: rows are the three steps of the lattice; contacts (i, j, shift): voxel i to voxel j in cell 'shift'"""

    def __init__(self, name, pos, cell, z, ring_len):
        self.name, self.pos, self.cell, self.z, self.ring_len = name, np.array(pos, float), np.array(cell, float), z, ring_len
        self.V = abs(np.linalg.det(self.cell)) / len(self.pos)          # volume per voxel
        self.contacts, self.vec = [], []
        for i, j in itertools.product(range(len(pos)), repeat=2):
            for s in itertools.product((-1, 0, 1), repeat=3):
                v = self.pos[j] + np.array(s) @ self.cell - self.pos[i]
                if abs(np.linalg.norm(v) - 1) < 1e-9:
                    if (i, j, s) not in self.contacts and (j, i, tuple(-np.array(s))) not in self.contacts:
                        self.contacts.append((i, j, tuple(int(q) for q in s)))
                        self.vec.append(v)
        self.vec = np.array(self.vec)
        self.mid = np.array([self.pos[c[0]] + v / 2 for c, v in zip(self.contacts, self.vec)])
        self.at = [[] for _ in pos]                                     # contacts at each voxel, with +1 if they start there
        for q, (i, j, s) in enumerate(self.contacts):
            self.at[i].append((q, +1))
            self.at[j].append((q, -1))
        assert all(len(a) == z for a in self.at), (name, [len(a) for a in self.at])
        self.rings = self._rings()

    def _rings(self):
        """all shortest rings, one per lattice translation: lists of (contact, direction, cell of the contact's start)"""
        nb = [[] for _ in self.pos]
        for q, (i, j, s) in enumerate(self.contacts):
            nb[i].append((j, np.array(s), q, +1))
            nb[j].append((i, -np.array(s), q, -1))
        found = {}
        L = self.ring_len

        def walk(path, steps, site, cell):
            if len(steps) == L:
                if site == path[0][0] and not np.any(cell):
                    key = frozenset((q, tuple(c)) for q, sg, c in steps)
                    lo = min(tuple(c) for q, c in key)
                    can = frozenset((q, tuple(np.array(c) - np.array(lo))) for q, c in key)
                    if can not in found:
                        found[can] = [(q, sg, tuple(np.array(c) - np.array(lo))) for q, sg, c in steps]
                return
            for j, s, q, sg in nb[site]:
                c2 = cell + s
                start = tuple(cell) if sg > 0 else tuple(c2)
                if steps and steps[-1][0] == q and steps[-1][2] == start:
                    continue
                pt = (j, tuple(c2))
                if len(steps) < L - 1 and pt in path:
                    continue
                if np.linalg.norm(self.pos[j] + c2 @ self.cell - self.pos[path[0][0]]) > (L - len(steps) - 1) + 1e-9:
                    continue
                walk(path + [pt], steps + [(q, sg, start)], j, c2)
        for i in range(len(self.pos)):
            walk([(i, (0, 0, 0))], [], i, np.zeros(3, int))
        rings = []
        for can, st in found.items():
            pts = []
            for q, sg, c in st:
                i, j, s = self.contacts[q]
                a = self.pos[i] + np.array(c) @ self.cell
                pts.append(a if sg > 0 else a + self.vec[q])
            pts = np.array(pts)
            area = 0.5 * np.sum(np.cross(pts, np.roll(pts, -1, axis=0)), axis=0)
            rings.append((st, area, pts.mean(0)))
        return rings

    def D(self, k):
        """outward sums at the voxels, phases taken at true places: voxels x contacts"""
        M = np.zeros((len(self.pos), len(self.contacts)), complex)
        for q, (i, j, s) in enumerate(self.contacts):
            M[i, q] += np.exp(1j * k @ self.vec[q] / 2)
            M[j, q] -= np.exp(-1j * k @ self.vec[q] / 2)
        return M

    def K(self, k):
        """ring sums, phases taken at true places: rings x contacts"""
        M = np.zeros((len(self.rings), len(self.contacts)), complex)
        for r, (st, area, cen) in enumerate(self.rings):
            for q, sg, c in st:
                M[r, q] += sg * np.exp(1j * k @ (self.mid[q] + np.array(c) @ self.cell - cen))
        return M


def six():
    return Net('six ports', [[0, 0, 0]], np.eye(3), 6, 4)


def four():
    a = 2 / S3
    return Net('four ports', [[0, 0, 0], [1 / S3] * 3], [[0, a, a], [a, 0, a], [a, a, 0]], 4, 6)


def three():
    a = 2 * np.sqrt(2)
    p = np.array([[1, 1, 1], [3, 7, 5], [7, 5, 3], [5, 3, 7]]) / 8 * a
    return Net('three ports', p, np.array([[-1, 1, 1], [1, -1, 1], [1, 1, -1]]) * a / 2, 3, 10)


def dirs(m, seed=1):
    v = np.random.default_rng(seed).normal(size=(m, 3))
    return v / np.linalg.norm(v, axis=1)[:, None]


def slope(x, y):
    return float(np.polyfit(np.log(x), np.log(y), 1)[0])
