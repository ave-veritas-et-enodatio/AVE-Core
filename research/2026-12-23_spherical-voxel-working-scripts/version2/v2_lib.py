"""Shared parts for version 2 of the vacuum's ideal circuit (Q1929 to Q1939): the net of lumps on a foam.

Each voxel a node; each wall a capacitor eps0 A / h (area over the distance between its two middles); each seam a coil mu0 T / s for the
ring of the three walls round it (T: area of the triangle of the three middles, s: length of the seam). Foams and the waves in the walls
themselves come from foamcell/fc_lib.py. Units: light's speed, eps0 and mu0 are 1, lengths in d, the cube root of a voxel's room.
"""
import json
import os
import sys
from pathlib import Path
os.environ.setdefault('OPENBLAS_NUM_THREADS', '1')
import numpy as np                                                                      # noqa: E402
sys.path.insert(0, str(Path(__file__).parent.parent / 'foamcell'))
import fc_lib as fc                                                                     # noqa: E402

OUT = Path(__file__).parent / 'out'
OUT.mkdir(exist_ok=True)
H, HBAR, Q, C = fc.H, fc.HBAR, fc.Q, fc.C
EPS0 = fc.EPS0
MU0, Z0 = 1 / (EPS0 * C ** 2), 1 / (EPS0 * C)
ALPHA = Q ** 2 / (4 * np.pi * EPS0 * HBAR * C)
D = 7.0e-32                                                                             # m, the spacing of version 2: borrowed from version 1's box


def save(name, data):
    (OUT / f'{name}.json').write_text(json.dumps(data, indent=1, default=lambda x: x.tolist() if hasattr(x, 'tolist') else float(x)))


def load(name):
    return json.loads((OUT / f'{name}.json').read_text())


class Lumps:
    """The net: C of every wall, L of every seam, and which walls a seam's ring runs through (sign, box shift)."""

    def __init__(self, foam):
        self.f = foam
        W = foam.walls
        self.nw, self.nv = len(W), foam.N
        self.C = np.array([w.area / w.h for w in W])
        self.h = np.array([w.h for w in W])
        where = {}                                                                      # wall by its two voxels, both ways
        for i, w in enumerate(W):
            where[(w.a[0], w.b[0], tuple(np.subtract(w.b[1], w.a[1])))] = (i, 1.0, w.a[1])
            where[(w.b[0], w.a[0], tuple(np.subtract(w.a[1], w.b[1])))] = (i, -1.0, w.b[1])
        seams = {}
        for w in W:
            for m, cells in enumerate(w.seams):
                assert len(cells) == 3, 'a seam of three voxels'
                T0 = min(cells)[1]
                key = tuple(sorted((c[0], tuple(np.subtract(c[1], T0))) for c in cells))
                ends = np.array([w.poly[m], w.poly[(m + 1) % len(w.poly)]])
                seams.setdefault(key, {})[np.round(np.linalg.norm(ends[0] - ends[1]), 9)] = ends - np.array(T0) @ foam.cell
        self.seams, self.L, self.T, self.s = [], [], [], []
        r, c, v, t = [], [], [], []
        for key, e in sorted(seams.items()):
            assert len(e) == 1
            x = [foam.pts[i] + np.array(S) @ foam.cell for i, S in key]
            T = .5 * np.linalg.norm(np.cross(x[1] - x[0], x[2] - x[0]))
            s = float(next(iter(e)))
            n = len(self.seams)
            self.seams.append(key), self.L.append(T / s), self.T.append(T), self.s.append(s)
            for a, b in ((0, 1), (1, 2), (2, 0)):
                (i, Si), (j, Sj) = key[a], key[b]
                w, sg, Sa = where[(i, j, tuple(np.subtract(Sj, Si)))]
                # the wall's own first voxel sits in the box Sa when the wall is taken as stored; here its first voxel sits in Si (or Sj)
                shift = np.subtract(Si, Sa) if sg > 0 else np.subtract(Si, Sa)
                r.append(n), c.append(w), v.append(sg), t.append(shift)
        self.L = np.array(self.L)
        self.r, self.c, self.v, self.t = np.array(r), np.array(c), np.array(v), np.array(t, float)
        self.ns = len(self.L)

    def D1(self, k):
        """voltages round each seam's ring from the walls' voltages"""
        m = np.zeros((self.ns, self.nw), complex)
        np.add.at(m, (self.r, self.c), self.v * np.exp(1j * (self.t @ self.f.cell) @ np.asarray(k, float)))
        return m

    def D0(self, k):
        """walls' voltages from the voxels' potentials"""
        m = np.zeros((self.nw, self.nv), complex)
        for i, w in enumerate(self.f.walls):
            m[i, w.a[0]] -= np.exp(1j * (np.array(w.a[1]) @ self.f.cell) @ np.asarray(k, float))
            m[i, w.b[0]] += np.exp(1j * (np.array(w.b[1]) @ self.f.cell) @ np.asarray(k, float))
        return m

    def matrix(self, k, C=None, L=None):
        C, L = self.C if C is None else C, self.L if L is None else L
        D = self.D1(k) / np.sqrt(C)[None, :] / np.sqrt(L)[:, None]
        return D.conj().T @ D

    def beats(self, k, **kw):
        """all beats (radians, in c/d) for one wave number, the voxels' own charges first, at nought"""
        w = np.linalg.eigvalsh(self.matrix(k, **kw))
        return np.sqrt(np.clip(w, 0, None))


def even_grid(foam, n):
    """n^3 wave numbers spread evenly over the net's own cell of wave numbers, off the symmetric points"""
    B = 2 * np.pi * np.linalg.inv(foam.cell).T
    g = (np.arange(n) + .5) / n - .5
    return np.array([a * B[0] + b * B[1] + c * B[2] for a in g for b in g for c in g])
