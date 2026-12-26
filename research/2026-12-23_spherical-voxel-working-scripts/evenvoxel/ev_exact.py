"""Small pieces of foam with every state counted, for voxels that only take half units in twos. (Q2145)

Usage: ev_exact.py [two|seam|corner]
A wall is dark, or it holds two halves: tied to each other (one state) or not (three). An end steps over a wall or is made there in a pair, and
each time the wall's tied pair comes or goes. The halves on a voxel, its walls' and its ends', are even in number. Nothing else is asked of a
voxel, and its halves cost nothing, whichever way they point. Two halves on a wall that are not tied to each other can not be taken up, so
such a wall stays as it is: the whole table falls into blocks, one for each choice of such walls, three times over for each of them.
Beside it stand free ends on the same voxels, with every wall open (+1), turned over (-1) or shut (0), and no halves on walls at all.
  two      two voxels and their wall, an electron and a positron with two states of turning each: 320 levels
  seam     three voxels round a seam, walls of unlike strength: 64,000 levels
  corner   four voxels round a corner, six walls, a kind of end that is its own opposite (as in footprints/fp_corner.py): 250,000 levels
"""
import itertools
import sys

import numpy as np
import scipy.sparse as sp
from scipy.sparse.csgraph import connected_components

from ev_common import SIGMA, save

SINGLE = np.array([[0, 1], [-1, 0]])


def takers(modes):
    """Matrices that take an end away from each mode, on all fillings."""
    r, out = np.arange(1 << modes), []
    ones = np.array([bin(x).count("1") for x in r])
    for k in range(modes):
        has = r[(r >> k & 1) == 1]
        out.append(sp.csr_matrix((1. - 2 * (ones[has & ((1 << k) - 1)] % 2), (has ^ (1 << k), has)), shape=(len(r),) * 2))
    return out


class Piece:
    """Voxels and walls (from, to, way, strength); `moves` holds for each wall what ends do there, on all fillings of the ends' modes."""

    def __init__(self, n, walls, r, own_opposite=False):
        self.n, self.walls, self.pairs = n, walls, own_opposite
        modes = (2 if own_opposite else 4) * n
        take, self.moves = takers(modes), []
        for i, j, way, t in walls:
            turn = np.tensordot(np.array(way) / np.linalg.norm(way), SIGMA, 1)
            if own_opposite:                            # an end over the wall, or two of them made there
                m = -r * sum(take[2 * j + s].T @ take[2 * i + s] for s in range(2))
                T = turn @ SINGLE
                m = m + sum(T[s, q] * take[2 * i + s].T @ take[2 * j + q].T for s in range(2) for q in range(2) if abs(T[s, q]) > 1e-14)
            else:                                       # modes 2v, 2v + 1 the electron's; the same + 2n the positron's, filled when there is none
                m = sp.csr_matrix((1 << modes,) * 2, dtype=complex)
                for s, q in itertools.product(range(2), repeat=2):
                    e, p, E_, P_ = 2 * j + s, 2 * n + 2 * j + s, 2 * i + q, 2 * n + 2 * i + q
                    if s == q:
                        m = m - r * (take[e].T @ take[E_] - take[p].T @ take[P_])
                    if abs(turn[s, q]) > 1e-14:
                        m = m + turn[s, q] * (take[e].T @ take[P_] - take[p].T @ take[E_])
            self.moves.append(t * (m + m.getH()).tocsr())
        full = np.arange(1 << modes)[:, None] >> np.arange(modes) & 1
        at = (np.arange(modes) // 2) % n
        self.odd = np.stack([full[:, at == v].sum(1) % 2 for v in range(n)], 1)
        self.number = full.sum(1).astype(float) if own_opposite else full[:, :2 * n].sum(1) + 2. * n - full[:, 2 * n:].sum(1)

    def halves(self, lit):
        """Odd or even, for each voxel: the halves that these lit walls leave there."""
        out = np.zeros((len(lit), self.n), int)
        for w, (i, j, _, _) in enumerate(self.walls):
            out[:, i] += lit[:, w]
            out[:, j] += lit[:, w]
        return out % 2

    def levels(self, H, states=False):
        """All levels of a sparse table, piece by piece where nothing joins them."""
        H, out = H.tocsr(), []
        _, label = connected_components(H, directed=False)
        order = np.argsort(label, kind="stable")
        cuts = np.flatnonzero(np.diff(label[order])) + 1
        for at in np.split(order, cuts):
            h = H[at][:, at].toarray()
            if states:
                v, s = np.linalg.eigh(h)
                out.append((v[0], at, np.abs(s[:, 0]) ** 2, v))
            else:
                out.append(np.linalg.eigvalsh(h))
        return out

    def every_state(self, E):
        """All levels of the piece with its walls' states, and the share of time that each wall is lit in the lowest one."""
        nw, out, time = len(self.walls), [], None
        for loose in itertools.product((0, 1), repeat=nw):                                  # walls with two halves that are not tied
            free_ = [w for w in range(nw) if not loose[w]]
            m = len(free_)
            some = np.zeros((1 << m, nw), int)
            some[:, free_] = np.arange(1 << m)[:, None] >> np.arange(m) & 1
            some[:, [w for w in range(nw) if loose[w]]] = 1
            even = ((self.odd[:, None, :] + self.halves(some)[None]) % 2 == 0).all(2).ravel()
            keep = np.flatnonzero(even)                                                     # index: filling of the ends times 2^m plus walls
            H = sp.diags(np.repeat(E * self.number, 1 << m)).tocsr().astype(complex)
            for k, w in enumerate(free_):
                r = np.arange(1 << m)
                H = H + sp.kron(self.moves[w], sp.csr_matrix((np.ones(1 << m), (r ^ (1 << k), r))), "csr")
            H = H[keep][:, keep]
            assert abs(H - H.getH()).max() < 1e-12
            if not any(loose):
                found = self.levels(H, states=True)
                low = min(found, key=lambda x: x[0])
                time = (low[2] @ some[keep[low[1]] % (1 << m)]).tolist()
                out += [x[3] for x in found]
            else:
                out.append(np.repeat(np.concatenate(self.levels(H)), 3 ** sum(loose)))
        return np.sort(np.concatenate(out)), time

    def free(self, E):
        """All levels of free ends for walls open, turned over or shut. A shut wall counts three times and leaves one half on each side. Signs that
        differ by turning over all walls of a voxel are one and the same. Voxels that hang together by walls that are not shut hold an even
        number of halves together."""
        out, seen, n = [], set(), self.n
        for x in itertools.product((1, -1, 0), repeat=len(self.walls)):
            same = min(tuple(u * f[i] * f[j] for (i, j, _, _), u in zip(self.walls, x)) for f in itertools.product((1, -1), repeat=n))
            if same in seen:
                continue
            seen.add(same)
            part = list(range(n))
            for (i, j, _, _), u in zip(self.walls, x):
                if u:
                    part = [part[i] if q == part[j] else q for q in part]
            left = self.halves(np.array([[u == 0 for u in x]], int))[0]
            ok = np.ones(len(self.number), bool)
            for g in set(part):
                here = [v for v in range(n) if part[v] == g]
                ok &= (self.odd[:, here].sum(1) + left[here].sum()) % 2 == 0
            H = sp.diags(E * self.number).tocsr().astype(complex)
            for u, m in zip(x, self.moves):
                if u:
                    H = H + u * m
            out.append(np.repeat(np.concatenate(self.levels(H[ok][:, ok])), 3 ** x.count(0)))
        return np.sort(np.concatenate(out))


def waves(n, walls, E, r):
    """The lowest level of free ends with all walls open, from the levels of one end (2 n E less the sum, as in footprints/fp_common.py)."""
    q = E * np.eye(2 * n, dtype=complex)
    for i, j, way, t in walls:
        turn = np.tensordot(np.array(way) / np.linalg.norm(way), SIGMA, 1)
        q[2 * j:2 * j + 2, 2 * i:2 * i + 2] += t * (turn - r * np.eye(2))
        q[2 * i:2 * i + 2, 2 * j:2 * j + 2] += t * (-turn - r * np.eye(2))
    return 2 * n * E - np.linalg.svd(q, compute_uv=False).sum()


def pieces():
    a, at = 2 * np.pi / 3, np.array([[1, 1, 1], [1, -1, -1], [-1, 1, -1], [-1, -1, 1]]) / np.sqrt(8)
    return dict(two=(2, [(0, 1, (.3, .5, .812), 1.)], False, ((1.5, .85), (4., .85), (4., 1.))),
                seam=(3, [(0, 1, (1, 0, 0), 1.), (1, 2, (np.cos(a), np.sin(a), 0), .8), (2, 0, (np.cos(2 * a), np.sin(2 * a), 0), 1.2)], False, ((1.5, .85), (4., .85), (4., 1.))),
                corner=(4, [(i, j, at[j] - at[i], 1.) for i, j in itertools.combinations(range(4), 2)], True, ((3.3, 1.), (4., 1.), (3., .85))))


if __name__ == "__main__":
    for name in sys.argv[1:] or ("two", "seam", "corner"):
        n, walls, own, cases = pieces()[name]
        out = []
        for E, r in cases:
            p = Piece(n, walls, r, own)
            got, time = p.every_state(E)
            want = p.free(E)
            assert len(got) == len(want)
            by_waves = waves(n, walls, E, r) / (2 if own else 1)
            out.append(dict(price=E, steps=r, levels=len(got), off=float(np.abs(got - want).max()), lowest=float(got[0]), by_waves=float(by_waves), lit=time))
            print("%-6s price %.1f, steps %.2f: all %d levels are those of free ends to %.1e; lowest %.8f, from the waves with all walls open %.8f; walls lit %s of the time" % (
                name, E, r, len(got), out[-1]["off"], got[0], by_waves, np.round(time, 9)), flush=True)
        save("exact_%s.json" % name, out)
