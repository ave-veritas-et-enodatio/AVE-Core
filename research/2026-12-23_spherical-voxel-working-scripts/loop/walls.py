"""Shared by the loop scripts: the sponges of ../sponge with walls that can be moved along their own normal, and an offset common to all voxels.

Lengths in the spacing s of unlike neighbors, levels in beats hbar v / s."""
import itertools, os, sys
import numpy as np
from scipy.spatial import cKDTree

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'sponge'))
from waves import sponge, grid, Wave                                        # noqa: E402  (the block solver of the step before)

GRID = {'D': 21, 'K1': 17, 'K2': 21, 'G': 23}


def nearest(X, A, sites, reach=2):
    sh = np.array(list(itertools.product(range(-reach, reach + 1), repeat=3))) @ A
    pts = (sites[:, None] + sh[None]).reshape(-1, 3)
    d, i = cKDTree(pts).query(X.reshape(-1, 3), workers=2)
    return d.reshape(X.shape[:-1]), pts[i].reshape(X.shape)


def into_plus(A, P, Q, X):
    """distance from the plane between the nearest plus and the nearest minus voxel, positive on the plus side, exact for flat windows"""
    a, p = nearest(X, A, P)
    b, q = nearest(X, A, Q)
    return (b * b - a * a) / (2 * np.linalg.norm(p - q, axis=-1))


def turned(M):
    """the same field at -r, on a grid that has the origin as its first point"""
    return np.roll(M[::-1, ::-1, ::-1], 1, axis=(0, 1, 2))


class Sponge:
    def __init__(self, name, N=None, wall=1.5):
        self.name = name; self.A, self.P, self.Q = sponge(name); self.N = N or GRID[name]
        X = grid(self.A, self.N); z = into_plus(self.A, self.P, self.Q, X)
        self.z = (z - turned(z)) / 2                                          # odd to the last digit, also where two voxels are equally near
        self.voxels = len(self.P) + len(self.Q); self.cell = abs(np.linalg.det(self.A)); self.room = self.cell / self.voxels
        self.h = self.cell ** (1 / 3) / self.N; self.w = wall * self.h        # a wall this wide, so that a step falls between grid points smoothly

    def sign(self, move=0.0):
        """+1 in plus, -1 in minus voxels; every wall moved by `move` into the minus side"""
        return np.clip(2 * (self.z + move) / self.w, -1, 1)

    def balanced(self, m):
        self.m = m
        W = Wave(self.A, m * self.sign())
        e, V, r = W.lowest(4, it=160, tol=1e-9, strict=4)
        self.V0 = V; Y = V.reshape(4, -1)
        beta = np.concatenate([V[:, 2:], V[:, :2]], axis=1).reshape(4, -1)    # beta swaps the two halves
        B = Y.conj() @ beta.T
        self.f0 = float(np.abs(np.linalg.eigvalsh(B)).mean()); self.B = B / self.f0
        return float(np.abs(W.signed(V)).max())

    def weight(self, offset=0.0, move=0.0, zero_mean=False):
        """signed weight of the electron: plus sign if the wave is tied as by a positive offset. Also the average of the bias and how alike the four are"""
        s = self.sign(move); M = self.m * s + offset
        if zero_mean: M = M - M.mean()
        W = Wave(self.A, M)
        e, U, r = W.lowest(4, it=160, tol=1e-8, strict=4, start=self.V0.copy())
        Y = self.V0.reshape(4, -1); S = Y.conj() @ W.H(self.V0).reshape(4, -1).T
        g = np.abs(W.signed(U))
        return float(np.sign(np.trace(self.B.conj().T @ S).real) * g.mean()), float(M.mean()), float(np.ptp(g))


def lean(m, w):
    """how far the held wave on a flat wall of width w (bias rising straight from -m to m) moves into the minus side for each unit of offset"""
    z = np.linspace(-30 / m, 30 / m, 60001); d = 1e-4 * m
    def middle(off):
        M = m * np.clip(2 * z / w, -1, 1) + off
        up = np.concatenate([[0], np.cumsum((M[1:] + M[:-1]) / 2 * np.diff(z))]); up -= up.min()
        p = np.exp(-2 * up); return float((z * p).sum() / p.sum())
    return -(middle(d) - middle(-d)) / (2 * d)
