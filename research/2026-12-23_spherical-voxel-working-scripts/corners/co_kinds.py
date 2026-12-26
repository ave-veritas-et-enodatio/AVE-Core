"""Very many kinds of particle at once on the smallest whole foam, half a unit of turning at each corner, and nothing said about two unlike ends at one corner
(question 157h, section 10 of its test note, Q2438 and Q2439).

With very many kinds, price xi times the root of their number, all pairs of one seam together are one oscillator: 2 xi for each pair that is there, pulling with strength 2
on what a crossing does to the parts at the seam's two ends, all in units of a pair times the root of the number of kinds. Without a word on unlike ends the acts of two seams
that meet change sign with each other, and those of two seams that don't meet do not mind each other: five things c that change sign with each other, one for each corner,
and i c c' for the seam between two of them. With a minus for unlike ends no seam minds another, and the level is -4/xi a corner.

Usage: co_kinds.py most xi ...        the lowest level with at most so many pairs at once, and how much of the win of the other vacuum is left
       co_kinds.py check              the same sum with acts that do not mind each other, where the answer is known, and two seams that meet, by powers of 1/xi
"""
import itertools
import sys

import numpy as np
from scipy.sparse.linalg import LinearOperator, eigsh

from co_common import save

CORNERS = 5
SEAMS = list(itertools.combinations(range(CORNERS), 2))


def five():
    """Five 4 by 4 matrices that change sign with each other, each its own undoing."""
    x, y, z, one = np.array([[0, 1], [1, 0]]), np.array([[0, -1j], [1j, 0]]), np.diag([1, -1]), np.eye(2)
    c = [np.kron(x, one), np.kron(y, one), np.kron(z, x), np.kron(z, y), np.kron(z, z)]
    for a, b in itertools.combinations_with_replacement(range(5), 2):
        assert np.allclose(c[a] @ c[b] + c[b] @ c[a], 2 * (a == b) * np.eye(4))
    return c


class Pairs:
    """How many pairs are on each seam, at most so many in all; and what a crossing does to the parts."""

    def __init__(self, acts, most):
        self.acts, modes = [np.asarray(a, np.complex64) for a in acts], len(acts)
        count = np.zeros((1, 0), np.int8)
        for _ in range(modes):
            left = most - count.sum(1)
            rows = np.repeat(np.arange(len(count)), left + 1)
            count = np.column_stack([count[rows], (np.arange(len(rows)) - np.repeat(np.cumsum(left + 1) - left - 1, left + 1)).astype(np.int8)])
        self.total, key = count.sum(1).astype(np.float32), count.astype(np.int64) @ (most + 1) ** np.arange(modes)[::-1]
        assert (np.diff(key) > 0).all()
        self.lower = np.flatnonzero(self.total < most)
        self.upper = [np.searchsorted(key, key[self.lower] + (most + 1) ** (modes - 1 - e)).astype(np.int32) for e in range(modes)]
        self.root = [np.sqrt(count[self.lower, e] + 1).astype(np.float32)[:, None] for e in range(modes)]
        self.shape = len(count), self.acts[0].shape[0]

    def level(self, xi):
        def times(v):
            v = v.reshape(self.shape).astype(np.complex64)
            out = 2 * np.float32(xi) * self.total[:, None] * v
            for act, up, root in zip(self.acts, self.upper, self.root):
                w = v @ act.T
                out[up] += 2 * root * w[self.lower]
                out[self.lower] += 2 * root * w[up]
            return out.ravel()
        size = self.shape[0] * self.shape[1]
        E, V = eigsh(LinearOperator((size, size), times, dtype=np.complex64), k=1, which="SA", ncv=16, tol=1e-6, v0=np.random.default_rng(157).normal(size=size).astype(np.complex64))
        p = (np.abs(V[:, 0].reshape(self.shape)) ** 2).sum(1)
        return float(E[0]), float(p @ self.total), float(p[self.total == self.total.max()].sum())


if __name__ == "__main__":
    c = five()
    if sys.argv[1] == "check":
        one = Pairs([np.eye(1)] * len(SEAMS), 10)
        for xi in (4., 2.):
            print(f"acts that do not mind each other, xi {xi:g}: {one.level(xi)[0] / CORNERS:.5f} a corner, by hand {-4 / xi:.5f}")
        two = Pairs([1j * c[0] @ c[1], 1j * c[0] @ c[2]], 12)
        for xi in (16., 8.):        # further out the difference drowns in single precision
            print(f"two seams that meet, xi {xi:g}: {two.level(xi)[0] * xi ** 3 + 4 * xi ** 2:.3f} over xi^3 more than each by itself, by hand 4")
    else:
        most, rows = int(sys.argv[1]), []
        pairs = Pairs([1j * c[a] @ c[b] for a, b in SEAMS], most)
        for xi in map(float, sys.argv[2:]):
            E, mean, edge = pairs.level(xi)
            rows.append(dict(xi=xi, level=E / CORNERS, left=-E / CORNERS * xi / 4, pairs=mean, edge=edge))
            print(f"xi {xi:g}, at most {most} pairs: {E / CORNERS:.4f} a corner, {rows[-1]['left']:.4f} of the win left, by hand for large xi {1 - 6 / xi ** 2:.4f}; pairs there on the mean {mean:.2f}, share at the edge {edge:.1e}", flush=True)
        save(f"kinds_{most}_{'_'.join(f'{r['xi']:g}' for r in rows)}.json", rows)
