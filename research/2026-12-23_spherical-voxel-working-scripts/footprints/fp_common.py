"""Tied pairs as footprints (question 259, second part; lines Q2125 to Q2132): what the fp_ scripts share.

Foams are those of section 9CN (twoends/te_common.py), lengths in mean distances d of neighbors. A wall that a line crosses holds a tied pair
of halves. X switches the pair of one wall on or off. An end steps over a wall with X, plainly, and a pair of ends is made with X, half-turned
about the wall's line. If every wall is lit and dark at once (X = 1 everywhere) the ends move freely: that is the vacuum of section 9PJ.

Energies in units of the pairs' strength p on the mean wall. Light's speed fixes it: hbar c = p times the sum over a voxel's walls of
strength times distance, over three. Steps are `ratio` times as strong. A hop, hbar c / 2d, is what a unit's price is counted in (a voxel's
inertia hbar d / c): a voxel with a unit L costs L (L + 1) hops, each half of a tied pair 3/4 hop.
"""
import json
import os
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = Path(os.environ.get("AVE_SCRIPTS", HERE.parent))
sys.path[:0] = [str(ROOT / x) for x in ("row-end", "rows", "twoends", "flowing_net", "looseends", "fieldlines")]
import te_common as te          # noqa: E402
import re_common as re          # noqa: E402

OUT = Path(os.environ.get("FP_OUT", HERE / "out"))
SIGMA = np.array([[[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]]])
SINGLE = np.array([[0, 1], [-1, 0]])
JOULE_HOP = 1.054571817e-34 * 299792458 / (2 * 3.5e-29)  # one hop at 3.5e-29 m
KINDS = 24                                              # three families of an electron, a neutrino and two quarks in three colors


def save(name, data):
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / name).write_text(json.dumps(data, indent=1, default=te.plain) + "\n")


def load(name):
    return json.loads((OUT / name).read_text())


def foam(which, m=3):
    return te.Foam(*te.kelvin(m)) if which == "kelvin" else re.foam(which, 2 * m ** 3)


class Sea:
    """One kind of end, an electron with its positron, in a foam whose walls are open by u (1: lit and dark at once; 0: shut; -1: the ring
    signs of all its seams turned over). The box is repeated without end; levels are means over mesh^3 waves, k and -k being alike."""

    def __init__(self, f, by_area, ratio=1., mesh=2):
        self.f, self.n, self.nw, self.ratio = f, f.n, f.nw, ratio
        self.t = f.area / f.area.mean() if by_area else np.ones(f.nw)
        self.i, self.j = np.array(f.ends).T
        far = np.linalg.norm(f.way, axis=1)
        self.turn = np.tensordot(f.way / far[:, None], SIGMA, 1)
        g = (np.arange(mesh) + .5) / mesh - .5
        waves = 2 * np.pi / f.side * np.stack(np.meshgrid(g, g, g, indexing="ij"), -1).reshape(-1, 3)
        self.phase = np.exp(-1j * waves @ f.way.T)[: len(waves) // 2]
        self.hop = (2 * self.t @ far / f.n) / 6         # hbar c / 2d in units of p, for this foam's own speed of light
        self.joule = JOULE_HOP / self.hop               # p in joules
        self.walls_of = [np.flatnonzero((self.i == v) | (self.j == v)) for v in range(f.n)]
        self.open_price = ratio * 2 * self.t.sum() / f.n        # strengths of a voxel's walls added up, all walls open: Kelvin's foam 14

    def table(self, E, u, ph):
        """q of h = [[0, q], [q+, 0]]: price less steps, plus pairs less pairs+. Its singular values are the ends' levels."""
        n, x = self.n, u * self.t * ph
        step, pair = np.zeros((n, n), complex), np.zeros((n, n, 2, 2), complex)
        np.add.at(step, (self.j, self.i), x)
        np.add.at(pair, (self.j, self.i), x[:, None, None] * self.turn)
        p = pair.transpose(0, 2, 1, 3).reshape(2 * n, 2 * n)
        return E * np.eye(2 * n) - self.ratio * np.kron(step + step.conj().T, np.eye(2)) + p - p.conj().T

    def level(self, E, u=None):
        """Level of the whole box, electron and positron together, less that of an empty vacuum."""
        u = np.ones(self.nw) if u is None else u
        return 2 * self.n * E - np.mean([np.linalg.svd(self.table(E, u, ph), compute_uv=False).sum() for ph in self.phase])

    def pull(self, E, u):
        """By how much the level of the box goes up if a wall opens a little more: d level / d u for every wall."""
        out, n = np.zeros(self.nw), self.n
        for ph in self.phase:
            W, _, Vh = np.linalg.svd(self.table(E, u, ph))
            g = (W @ Vh).conj().reshape(n, 2, n, 2)     # d level = - Re tr (W Vh)+ dq
            to, back = g[self.j, :, self.i], g[self.i, :, self.j]
            x = self.t * ph
            out += np.einsum("wss,w->w", to, x).real * self.ratio + np.einsum("wss,w->w", back, x.conj()).real * self.ratio
            out -= np.einsum("wab,wab,w->w", to, self.turn, x).real
            out += np.einsum("wab,wba,w->w", back, self.turn.conj(), x.conj()).real
        return out / len(self.phase)

    def light_price(self, u=None):
        """The price at which an end at rest costs nothing: on foams without order the lowest dip of the smallest level at wave nought."""
        u = np.ones(self.nw) if u is None else u
        size = lambda E: np.linalg.svd(self.table(E, u, np.ones(self.nw)), compute_uv=False)[-1]
        grid = np.arange(.7, 1.3, .01) * self.open_price
        best = grid[int(np.argmin([size(E) for E in grid]))]
        for step in (1e-3, 1e-4):
            grid = best + np.arange(-12, 13) * step * self.open_price
            best = grid[int(np.argmin([size(E) for E in grid]))]
        return float(best)

    def answers(self, E, changes, taus):
        """How the sea takes it if walls change suddenly from open: log of <0| exp(-(H' - E0) tau) |0> for each {wall: new u} in changes, and
        what the change costs once the sea has settled. One kind; for N kinds the log counts N times."""
        logs, costs = np.zeros((len(changes), len(taus))), np.zeros(len(changes))
        ones = np.ones(self.nw)
        for ph in self.phase:
            W, s, Vh = np.linalg.svd(self.table(E, ones, ph))
            for a, change in enumerate(changes):
                u = ones.copy()
                for w, x in change.items():
                    u[w] = x
                W1, s1, Vh1 = np.linalg.svd(self.table(E, u, ph))
                left, right = W1.conj().T @ W, Vh1 @ Vh.conj().T
                same, other = (left + right) / 2, (left - right) / 2                    # new filled and new empty levels on the old filled ones
                base = 2 * np.linalg.slogdet(same)[1]
                K0 = np.linalg.solve(same.T, other.T).conj()                              # (other same^-1)+
                cost = s.sum() - s1.sum()
                costs[a] += cost / len(self.phase)
                for k, tau in enumerate(taus):
                    d = np.exp(-tau * s1 / 2)
                    K = d[:, None] * K0 * d[None]
                    logs[a, k] += (base - tau * cost + np.linalg.slogdet(np.eye(2 * self.n) + K @ K.conj().T)[1]) / len(self.phase)
        return logs, costs

    def halves(self, E, taus, u=None):
        """The ends' own turning on one voxel, one kind: <M(tau) M(0)> for one of its three parts, mean over all voxels."""
        u = np.ones(self.nw) if u is None else u
        out = np.zeros(len(taus))
        sz = np.tile([1., -1.], self.n)
        for ph in self.phase:
            W, s, Vh = np.linalg.svd(self.table(E, u, ph))
            V = Vh.conj().T
            for v in range(self.n):
                at = slice(2 * v, 2 * v + 2)
                m = (W[at].conj().T * sz[at]) @ W[at] - (V[at].conj().T * sz[at]) @ V[at]                                # empty on filled, twice
                for k, tau in enumerate(taus):
                    d = np.exp(-tau * s)
                    out[k] += (np.abs(m) ** 2 * d[:, None] * d[None]).sum() / 16
        return out / len(self.phase) / self.n


def pieces(sea):
    """Representative walls of Kelvin's foam, square and six-sided, with their number at one voxel."""
    corners = np.diff(sea.f.d1.tocsc().indptr)
    return {int(k): (int(np.flatnonzero(corners == k)[0]), int((corners[sea.walls_of[0]] == k).sum())) for k in sorted(set(corners))}
