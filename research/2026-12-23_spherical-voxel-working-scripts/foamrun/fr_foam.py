"""Foams for the second run: bubbles round middles that were thrown at random, in a box that closes on itself, and parts of light on their walls and seams."""
import ctypes as ct
import os
import subprocess
import tempfile
import time

import numpy as np
from scipy.spatial import Delaunay

HERE = os.path.dirname(os.path.abspath(__file__))
D, P32, P64, P8 = (ct.POINTER(q) for q in (ct.c_double, ct.c_int32, ct.c_int64, ct.c_int8))
I64 = ct.c_int64


def compiled():
    so = os.path.join(tempfile.mkdtemp(), 'fr_step.so')
    subprocess.run(['gcc', '-O3', '-march=native', '-ffast-math', '-fopenmp', '-shared', '-fPIC', '-o', so, os.path.join(HERE, 'fr_step.c'), '-lm'], check=True)
    lib = ct.CDLL(so)
    lib.throw_in.restype = ct.c_int64
    return lib


LIB = compiled()
d_ = lambda x: x.ctypes.data_as(D)
k_ = lambda x: x.ctypes.data_as(P32)
i_ = lambda x: x.ctypes.data_as(P64)
b_ = lambda x: x.ctypes.data_as(P8)


def in_rows(x, L, step=2.0):
    """an order in which neighbors stand near each other in memory: along a winding path through small cubes"""
    c = np.floor(x / step).astype(np.int64)
    key = np.zeros(len(x), np.int64)
    for b in range(10):
        for d in range(3):
            key |= ((c[:, d] >> b) & 1) << (3 * b + d)
    return np.argsort(key, kind='stable')


def thrown(n, L, seed, dmin=0.8):
    x = np.zeros((n, 3))
    got = LIB.throw_in(I64(n), d_(np.asarray(L, float)), ct.c_double(dmin), ct.c_uint64(0x9E3779B97F4A7C15 ^ (seed * 7919 + 1)), d_(x), I64(4000 * n))
    assert got == n, (got, n)
    return x[in_rows(x, L)]


class Foam:
    """x: the middles; the mean room of a voxel is 1, so lengths are in the mean spacing"""

    def __init__(self, x, L, margin=3.0):
        L = np.asarray(L, float)
        N = len(x)
        self.N, self.x, self.L = N, x, L
        # the box and a rim of its own images round it
        base, shift = [np.arange(N)], [np.zeros((N, 3))]
        for d in range(3):
            b, s = np.concatenate(base), np.concatenate(shift)
            p = x[b, d] + s[:, d]
            lo, hi = p < margin, p > L[d] - margin
            e = np.eye(3)[d] * L[d]
            base, shift = [b, b[lo], b[hi]], [s, s[lo] + e, s[hi] - e]
        base, shift = np.concatenate(base), np.concatenate(shift)
        pts = x[base] + shift
        home = np.arange(len(base)) < N
        tet = Delaunay(pts)
        T, nb = tet.simplices, tet.neighbors
        del tet
        p = pts[T]
        a, u = p[:, 0], p[:, 1:] - p[:, :1]
        q = (u ** 2).sum(2)
        cr = [np.cross(u[:, 1], u[:, 2]), np.cross(u[:, 2], u[:, 0]), np.cross(u[:, 0], u[:, 1])]
        den = 2 * (u[:, 0] * cr[0]).sum(1)
        cc = a + sum(q[:, [j]] * cr[j] for j in range(3)) / den[:, None]                       # middle of the ball through the four: a corner of the foam
        del p, u, q, cr
        S = []
        n = np.arange(len(T))
        for k in range(4):                                                                     # each seam once: the triangle that two corners share
            m = nb[:, k] > n
            tri = T[m][:, [j for j in range(4) if j != k]]
            t0, t1 = n[m], nb[m, k]
            o = np.argsort(base[tri], axis=1)
            tri = np.take_along_axis(tri, o, 1)
            keep = home[tri[:, 0]]
            S.append((tri[keep], np.linalg.norm(cc[t0[keep]] - cc[t1[keep]], axis=1), cc[t0[keep]].astype(np.float32), cc[t1[keep]].astype(np.float32)))
        del T, nb
        tri = np.concatenate([s[0] for s in S])
        length = np.concatenate([s[1] for s in S])
        self.ends = [np.concatenate([s[j] for s in S]) for j in (2, 3)]
        del S
        o = np.argsort(base[tri[:, 0]], kind='stable')
        tri, length = tri[o], length[o]
        self.ends = [e[o] for e in self.ends]
        A, B, C = (pts[tri[:, j]] for j in range(3))
        ab, bc, ac = B - A, C - B, C - A
        area = np.linalg.norm(np.cross(ab, ac), axis=1) / 2
        ia, ib, ic = (base[tri[:, j]].astype(np.int64) for j in range(3))
        self.voxels3 = np.stack([ia, ib, ic], 1).astype(np.int32)
        key = np.concatenate([ia * N + ib, ib * N + ic, ia * N + ic])
        cot = np.concatenate([(ac * bc).sum(1), (ab * ac).sum(1), (-ab * bc).sum(1)]) / (2 * np.tile(area, 3))   # of the angle across from ab, bc, ac
        way = np.concatenate([ab, bc, ac])
        uk, first, inv = np.unique(key, return_index=True, return_inverse=True)
        self.W, self.S = len(uk), len(area)
        self.a, self.b = (uk // N).astype(np.int32), (uk % N).astype(np.int32)
        self.way = np.ascontiguousarray(way[first])
        self.gap = np.linalg.norm(self.way, axis=1)
        self.dir = np.ascontiguousarray(self.way / self.gap[:, None])
        self.area = np.bincount(inv, weights=np.tile(length, 3) * cot * np.linalg.norm(way, axis=1) / 4, minlength=self.W)
        self.sw = np.ascontiguousarray(inv.reshape(3, -1).T.astype(np.int32))                   # seam -> walls ab, bc, ac
        self.seam_len, self.seam_area = length, area
        del key, cot, way, uk, first, inv
        # ports: the walls of each voxel, one after the other
        v = np.concatenate([self.a, self.b])
        o = np.argsort(v, kind='stable')
        self.ptr = np.concatenate([[0], np.cumsum(np.bincount(v, minlength=N))]).astype(np.int64)
        self.wl = np.tile(np.arange(self.W, dtype=np.int32), 2)[o]
        self.sd = np.repeat(np.array([1, -1], np.int8), self.W)[o]
        at = np.empty(2 * self.W, np.int32)
        at[o] = np.arange(2 * self.W, dtype=np.int32)
        self.ha, self.hb = at[:self.W].copy(), at[self.W:].copy()
        self.tw = np.empty(2 * self.W, np.int32)
        self.tw[self.ha], self.tw[self.hb] = self.hb, self.ha
        self.of = v[o]                                                                          # the voxel a port belongs to
        self.surface = np.bincount(v, weights=np.tile(self.area, 2), minlength=N)
        self.room = np.bincount(v, weights=np.tile(self.area * self.gap / 6, 2), minlength=N)
        self.rA, self.rS = np.sqrt(np.maximum(self.area, 0)), 1 / np.sqrt(self.surface)
        # the seams of each wall
        w = self.sw.T.reshape(-1)
        o = np.argsort(w, kind='stable')
        self.wp = np.concatenate([[0], np.cumsum(np.bincount(w, minlength=self.W))]).astype(np.int64)
        self.ws = np.tile(np.arange(self.S, dtype=np.int32), 3)[o]
        self.wg = np.repeat(np.array([1, 1, -1], np.int8), self.S)[o]

    def tests(self):
        c = np.zeros((self.N, 3))
        for d in range(3):
            c[:, d] = np.bincount(self.a, weights=self.area * self.dir[:, d], minlength=self.N) - np.bincount(self.b, weights=self.area * self.dir[:, d], minlength=self.N)
        nn = np.einsum('w,wi,wj->ij', self.area * self.gap, self.dir, self.dir) / np.prod(self.L)
        return dict(voxels=self.N, walls_a_voxel=2 * self.W / self.N, seams_a_voxel=self.S / self.N, room=float(self.room.sum() / np.prod(self.L)), closed=float(abs(c).max()),
                    even=float(abs(nn - np.eye(3)).max()), smallest_area=float(self.area.min()), surface=float(self.surface.mean() / (np.prod(self.L) / self.N) ** (2 / 3)),
                    room_spread=float(self.room.std() / self.room.mean()), speed_spread=float((self.room / self.surface).std() / (self.room / self.surface).mean()))


if __name__ == '__main__':
    import sys
    n = int(sys.argv[1])
    s = n ** (1 / 3)
    t = time.time()
    x = thrown(n, [s] * 3, 1)
    t1 = time.time()
    f = Foam(x, [s] * 3)
    print('thrown %.1f s, foam %.1f s' % (t1 - t, time.time() - t1), f.tests())
