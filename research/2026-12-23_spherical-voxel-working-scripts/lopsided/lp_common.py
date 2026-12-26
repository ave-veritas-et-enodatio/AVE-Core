"""Two wires on a foam, what they share, and which filling a shared part calls up first.

Used by the other lp_ scripts. Places, steps and cuts are those of section 9PG (jo_common). Wire 1 is the table of its plus ends and of
the holes of its minus ends, two rows for each place. The image of an end is the opposite end in the other wire at the same place, with the
film run backwards. A tie is written as a table Y between wire 1 and the images of wire 2, two rows and two columns for each place.
Strengths are in steps (walking and cutting, all alike), lengths in mean distances of neighbors, energies of the vacuum in steps a voxel.
"""
import os
import sys
from pathlib import Path

import numpy as np
import scipy.sparse.linalg as spla

HERE = Path(__file__).resolve().parent
ROOT = Path(os.environ.get("AVE_SCRIPTS", HERE.parent))
sys.path.insert(0, str(ROOT / "joint"))
os.environ.setdefault("JO_OUT", os.environ.get("LP_OUT", str(HERE / "out")))
import jo_common as jo          # noqa: E402

te = jo.te
save = jo.save


def uneven(seed, voxels=16):
    return te.Foam(*te.evened(voxels, seed))


class Net:
    """One wire of a foam at a set of waves, its film image, and which wave is minus which.

    Kelvin's foam is folded to one voxel with m^3 waves. A foam without order is a box, with the waves that fit it (wave number nought)."""

    def __init__(self, which, m=4, voxels=16):
        self.which = which
        if which == "kelvin":
            foam = te.Foam(*te.kelvin(3))
            pl = jo.Places(foam)
            _, name = jo.one_voxel(foam, pl)
            first = np.array([np.nonzero(name == a)[0][0] for a in range(24)])
            self.n, self.voxels = 24, 1
            self.x, self.z = pl.x[first], pl.z[first]
            self.corner = pl.x[first] * pl.far[first, None]                       # from the voxel's middle to the corner
            self.voxel = np.zeros(24, int)
            side = foam.side / 3
            b = 2 * np.pi * np.array([[0, 1, 1], [1, 0, 1], [1, 1, 0]], float) / side
            g = (np.arange(m) + .5) / m - .5
            grid = np.stack(np.meshgrid(*[np.arange(m)] * 3, indexing="ij"), -1).reshape(-1, 3)
            self.k = g[grid] @ b
            self.minus = np.ravel_multi_index(tuple((m - 1 - grid).T), (m,) * 3)
            a = side / 2 * np.array([[-1, 1, 1], [1, -1, 1], [1, 1, -1]], float)  # the ways between voxels
            self.ways = a
            self.fold = lambda t: jo.fold(t, name, 24, foam.n)
            self.name = name
        else:
            foam = uneven(int(which), voxels)
            pl = jo.Places(foam)
            self.n, self.voxels = pl.n, foam.n
            self.x, self.z = pl.x, pl.z
            self.voxel = pl.voxel
            self.corner = np.repeat(foam.middle, 4, axis=0)                       # where the corner lies in the box
            self.k = np.zeros((1, 3))
            self.minus = np.zeros(1, int)
            self.ways = np.eye(3) * foam.side
            self.fold = lambda t: t
        self.foam, self.places = foam, pl
        self.nk = len(self.k)
        self.sign = np.r_[np.ones(self.n), -np.ones(self.n)]                      # plus ends, holes of minus ends
        one = self.fold(pl.table(0., tie=(0., 0.), wires=(1,)))
        self.free = np.array([one.at(k) for k in self.k])                         # wire 1 without its price
        two = self.fold(pl.table(0., tie=(0., 0.), wires=(2,)))
        self.free2 = np.array([two.at(k) for k in self.k])

    def levels(self, price):
        """Levels and states of wire 1 at a price."""
        return np.linalg.eigh(self.free + price * np.diag(self.sign))

    # ---- the image

    def trade(self, t):
        """Rows and columns of a table: plus ends for holes of minus ends at the same place."""
        n = self.n
        r = np.r_[n:2 * n, 0:n]
        return t[..., r, :][..., :, r]

    def film(self, Y):
        """What a film run backwards makes of a tie, for ends that count minus when it is run backwards twice."""
        return -self.trade(Y[self.minus].transpose(0, 2, 1))

    # ---- what a tie calls up, and what the shared part makes of it

    def answer(self, lev, Y):
        """The filling that a small tie Y brings forth, once for each wave."""
        e, v = lev
        a = np.abs(e)
        same = (e[:, :, None] > 0) == (e[:, None, :] > 0)
        w = v.conj().transpose(0, 2, 1) @ Y @ v
        return v @ (w * same / (a[:, :, None] + a[:, None, :])) @ v.conj().transpose(0, 2, 1)

    def shared(self, kind, reach=None):
        """The pull between two places, for every difference of two waves: one voxel, one corner, or fading with the way between corners."""
        same = self.voxel[:, None] == self.voxel[None, :]
        if kind == "voxel":
            return np.repeat(same[None].astype(float), self.nk, 0) + 0j
        if kind == "turning":
            return np.repeat((same * (self.x @ self.x.T))[None], self.nk, 0) + 0j
        q = self.k - self.k[0]
        if kind == "corner":
            far = 1.
        else:
            far = 14 * reach if self.nk > 1 else 0.
        step = np.linalg.norm(self.ways, axis=1).min()
        big = int(np.ceil((far + 3) / step)) + 2
        g = np.arange(-big, big + 1)
        R = np.stack(np.meshgrid(g, g, g, indexing="ij"), -1).reshape(-1, 3) @ self.ways
        R = R[np.linalg.norm(R, axis=1) < far + 2 * np.linalg.norm(self.corner - self.corner.mean(0), axis=1).max() + 1e-6]
        out = np.zeros((self.nk, self.n, self.n), complex)
        gap = self.corner[:, None] - self.corner[None, :]
        if self.nk == 1 and kind == "fading":                                     # one wave does not tell the images of a place apart: the nearest counts
            way = np.min([np.linalg.norm(gap + r, axis=-1) for r in R], axis=0)
            return np.exp(-way / reach)[None] + 0j
        for r in R:                                                               # the voxel of the first place lies at r from the other's
            way = np.linalg.norm(gap + r, axis=-1)
            f = (way < 1e-6).astype(float) if kind == "corner" else np.exp(-way / reach) * (way < far)
            if f.any():
                out += np.exp(-1j * (q @ r))[:, None, None] * f
        return out

    def spread(self, K, P):
        """The tie that a shared part with pull K makes of a filling P (ends of any sign are pulled alike)."""
        s = self.sign
        P = s[:, None] * P * s
        n = self.n
        out = np.zeros_like(P)
        if self.nk == 1:
            for i in (0, n):
                for j in (0, n):
                    out[0, i:i + n, j:j + n] = K[0] * P[0, i:i + n, j:j + n]
            return out
        m = round(self.nk ** (1 / 3))
        grid = lambda t: t.reshape(m, m, m, self.n, self.n)
        Kr = np.fft.ifftn(grid(K), axes=(0, 1, 2))                                # a product over the ways, a sum over the waves
        for i in (0, n):
            for j in (0, n):
                p = np.fft.ifftn(grid(P[:, i:i + n, j:j + n]), axes=(0, 1, 2))
                out[:, i:i + n, j:j + n] = np.fft.fftn(Kr * p, axes=(0, 1, 2)).reshape(self.nk, n, n)
        return out

    def first(self, price, K, keep=None, tol=1e-6):
        """The least pull that brings a filling, and that filling. keep: +1 or -1, only ties that a film run backwards keeps or turns round."""
        lev = self.levels(price)
        shape = self.free.shape

        def act(y):
            Y = y.reshape(shape)
            if keep:
                Y = (Y + keep * self.film(Y)) / 2
            Y = self.spread(K, self.answer(lev, Y))
            if keep:
                Y = (Y + keep * self.film(Y)) / 2
            return Y.ravel()

        size = int(np.prod(shape))
        start = np.repeat(np.eye(2 * self.n)[None], self.nk, 0).astype(complex)
        if keep == 1:
            rng = np.random.default_rng(5)
            start = act((rng.normal(size=shape) + 1j * rng.normal(size=shape)).ravel()).reshape(shape)
        op = spla.LinearOperator((size, size), matvec=act, dtype=complex)
        w, v = spla.eigs(op, k=1, which="LR", v0=start.ravel(), tol=tol, ncv=16, maxiter=60)
        Y = v[:, 0].reshape(shape)
        return 1 / w[0].real, Y
