"""A boundary that resists bending, at any share of space: its shape at rest and its small ripples.

Its energy is the stiffness times half the square of twice the bend, summed over the boundary, plus the tension times its surface.
With M for twice the bend (positive where voxels bulge out), h for the bending tensor and K for the product of the two bends,

    at rest:   stiffness (-lap M - |h|^2 M + M^3/2) + tension M = push,
    ripple u:  stiffness times the sum over the boundary of
               (lap u + |h|^2 u)^2 + (3/2 M^2 g - 2 M h)(grad u, grad u) + u (2 M grad M - 4 h grad M).grad u
               + (2 M tr h^3 + M^2 K - 2 M^2 |h|^2) u^2,
               plus tension (|grad u|^2 + 2 K u^2), less push M u^2.

Worked by hand for a move straight along the outward direction; on a ball it gives the known levels (l-1) l (l+1) (l+2). The
coverings come from ../film/fm_tests.py and the holds on voxels from ../pressure/pr_tests.py. Lengths are in the net formula's
own units inside and in voxel radii in every output; ripple rates are in the root of stiffness over mass per surface, over the
square of the voxel radius."""
import copy, os, sys

import numpy as np
import scipy.linalg as la
import scipy.sparse as sp
from scipy.sparse.linalg import splu

HERE = os.path.dirname(os.path.abspath(__file__))
BASE = os.environ.get("AVE_WORKING", os.path.join(HERE, ".."))
sys.path[:0] = [os.path.join(BASE, "pressure"), os.path.join(BASE, "film")]
from nk_tests import Surface                               # noqa: E402
from pr_tests import Ripples, balanced, carried            # noqa: E402


class Bent:
    """One film with the field M on it and what its ripples need."""

    def __init__(self, film, M):
        self.film, self.f, self.M = film, film.f, M
        f, T = self.f, film.T
        self.K = f.bend / f.mass
        slope = lambda v: np.einsum("ta,ati->ti", v[T], f.g)
        turn = np.einsum("taj,ati->tij", f.D[T], f.g)                       # how the outward direction turns along each triangle
        flat = np.eye(3) - f.nt[:, :, None] * f.nt[:, None, :]
        h = flat @ (turn + turn.transpose(0, 2, 1)) @ flat / 2
        m = M[T].mean(1)
        self.h = h + ((m - np.trace(h, axis1=1, axis2=2)) / 2)[:, None, None] * flat
        cube = np.trace(self.h @ self.h @ self.h, axis1=1, axis2=2)
        dM = slope(M)
        self.along = 1.5 * (m * m)[:, None, None] * flat - 2 * m[:, None, None] * self.h
        self.mixed = 2 * m[:, None] * dM - 4 * np.einsum("tij,tj->ti", self.h, dM)
        size = M * M - 2 * self.K
        third = np.bincount(T.ravel(), np.repeat(f.A * cube / 3, 3), f.n) / f.mass
        self.on = 2 * M * third + M * M * self.K - 2 * M * M * size
        self.size = size

    def pairs(self, k, blocks):
        """Puts numbers for each triangle and each pair of its corners into a matrix, with the phase from corner to corner."""
        s = self.film
        rows, cols, vals = [], [], []
        for a in range(3):
            for b in range(3):
                rows.append(s.T[:, a]); cols.append(s.T[:, b])
                vals.append(blocks[a][b] * np.exp(1j * (s.S[:, b] - s.S[:, a]) @ s.A @ k))
        return sp.csc_matrix((np.concatenate(vals), (np.concatenate(rows), np.concatenate(cols))), (self.f.n, self.f.n))

    def ripple(self, k, stiffness=1., tension=0., push=0.):
        """The energy of small moves with phase k, as a matrix between points; twice the energy is u Q u."""
        f = self.f
        flat = self.film.flat(k)
        L = flat - sp.diags(self.size * f.mass)
        first = [[f.A * np.einsum("ti,tij,tj->t", f.g[a], self.along, f.g[b])
                  + f.A / 6 * (np.einsum("ti,ti->t", self.mixed, f.g[b]) + np.einsum("ti,ti->t", self.mixed, f.g[a])) for b in range(3)] for a in range(3)]
        Q = stiffness * (L.conj().T @ sp.diags(1 / f.mass) @ L + self.pairs(k, first) + sp.diags(self.on * f.mass))
        return Q + tension * (flat + sp.diags(2 * f.bend)) - push * sp.diags(self.M * f.mass)

    def energy(self, stiffness=1., tension=0.):
        return float(stiffness * (self.M ** 2 @ self.f.mass) / 2 + tension * self.f.A.sum())


def settle(film, share, tension=0., rounds=80):
    """The shape of least energy with the given share of space in voxels, for stiffness 1 and the given tension. The film passed in
    should be close to it. Each round first finds M and the push on the present shape, then moves the shape so that it has that M.
    Only half of each step is taken: with whole steps the search runs away further than 0.08 off level. Returns the bent film and
    the push that holds it there."""
    s = copy.copy(film)
    s.f = f = Surface(s.normals(), s.T, s.X(), None, None)
    M = np.full(f.n, 2 * f.H.sum() / f.A.sum())
    for _ in range(rounds):
        L = s.flat(np.zeros(3)).real - sp.diags(M * M * f.mass - 2 * f.bend)
        slide = sp.csc_matrix(f.D * f.mass[:, None])                                        # moves of the whole film cost nothing
        held = lambda A: splu(sp.bmat([[A, slide], [slide.T, None]], format="csc")).solve
        y = held(L + sp.diags((M * M / 2 + tension) * f.mass))(np.r_[f.mass, np.zeros(3)])[:f.n]      # M for a push of one
        move = held(L)
        a, b = (move(np.r_[q, np.zeros(3)])[:f.n] for q in (-2 * f.H, y * f.mass))
        push = ((share - s.share) * s.V - f.mass @ a) / (f.mass @ b)
        u = a + push * b
        top = abs(u).max()
        s.move((u / 2 * min(1, .1 * s.R / max(top, 1e-12)))[:, None] * f.D)
        change = abs(push * y - M).max()
        M = (M + push * y) / 2
        s.f = f = Surface(s.normals(), s.T, s.X(), None, None)
        if top < 1e-9 * s.R and change * s.R < 1e-9:
            break
    s.area, s.left = f.A.sum(), float(max(top / s.R, change * s.R))
    return Bent(s, M), float(push)
