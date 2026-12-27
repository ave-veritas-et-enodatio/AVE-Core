"""Two points of the blind check of section 9CY worked again (J4 and J13), with half units written out at every corner

Usage: co_half_check.py alike price pairs axis    may two ends alike stand at one corner (up to nine), beside a minus for two unlike ones there? Net of four ports, four corners in two cells,
                                                  a third of a turn, all states with at most so many pairs: the lowest vacuum and what one electron more costs. axis 0, 1, 2: the same net
                                                  with the axis of up and down laid three ways, which must not matter if no direction is singled out (J4a, J4b)
       co_half_check.py order                     two pairs on two seams that meet, made in the one order and in the other: what the half unit at the corner makes of it if a turn goes
                                                  forward out of an even corner and back out of an odd one, and if it goes forward on the way in and back on the way out (J13)
Unit: a pair. Step 0.75.
"""
import itertools
import sys

import numpy as np
import scipy.sparse as sp
from scipy.sparse.linalg import eigsh
from scipy.spatial.transform import Rotation

from co_common import save
from co_settle import FOUR, SIGMA


def turn(way, degrees=120.):
    x = np.radians(degrees) / 2
    return np.cos(x) * np.eye(2) - 1j * np.sin(x) * np.tensordot(way, SIGMA, 1)


def ways(sorts, ends, cap):
    """All ways to share so many ends over so many places, at most cap to a place."""
    if sorts == 0:
        return [()] if ends == 0 else []
    return [(k, *rest) for k in range(min(ends, cap) + 1) for rest in ways(sorts - 1, ends - k, cap)]


class Box:
    """Four corners, two of each kind; every corner has two seams to either corner of the other kind."""
    seams = [(c, 2 + (c + (a > 1)) % 2, a) for c in (0, 1) for a in range(4)]

    def __init__(self, cap, more, most, out):
        shares = lambda ends: ways(8, ends, cap)
        self.occ = np.array([[x for c in range(4) for x in (*e[2 * c:2 * c + 2], *p[2 * c:2 * c + 2])] for k in range(most + 1) for e in shares(k + more) for p in shares(k)])
        self.cap, self.out, self.odd = cap, out, self.occ.reshape(-1, 4, 4).sum(2) % 2
        self.key = 12 ** np.arange(16, dtype=object)
        self.where = {int(o @ self.key): i for i, o in enumerate(self.occ.astype(object))}

    def cross(self, moves, a, strength):
        """One crossing by seam a: (corner, sort, 1 for an end more there or -1 for one less) at its two corners. A minus for every unlike end ahead of it at that corner."""
        n = len(self.occ)
        new, f, ok = self.occ.copy(), np.full(n, complex(strength)), np.ones(n, bool)
        for c, sort, d in moves:
            m = 4 * c + sort
            f = f * (-1.) ** new[:, 4 * c:m].sum(1) * np.sqrt(np.maximum(new[:, m] + (d > 0), 0))
            new[:, m] += d
            ok &= (new[:, m] >= 0) & (new[:, m] <= self.cap)
        here = np.flatnonzero(ok)
        there = np.array([self.where.get(int(k), -1) for k in new[here].astype(object) @ self.key])
        here, there = here[there >= 0], there[there >= 0]
        (c, _, _), (k, _, _) = moves
        H = sp.csr_matrix((16 * n, 16 * n), dtype=complex)
        for p, q in itertools.product((0, 1), repeat=2):
            some = (self.odd[here, c] == p) & (self.odd[here, k] == q)
            half = [np.eye(2)] * 4
            for x, odd in ((c, p), (k, q)):
                u = turn(self.out[a] if x < 2 else -self.out[a])
                half[x] = u.conj().T if odd else u
            table = np.kron(np.kron(half[0], half[1]), np.kron(half[2], half[3]))
            H = H + sp.kron(sp.csr_matrix((f[here[some]], (there[some], here[some])), shape=(n, n)), table, format="csr")
        return H

    def lowest(self, price, step=.75):
        H = 0
        for i, j, a in self.seams:
            m = np.tensordot(self.out[a], SIGMA, 1) @ np.array([[0, 1], [-1, 0]])
            for sort in range(4):
                H = H + self.cross([(i, sort, 1), (j, sort, -1)], a, -step)
            for u, v in itertools.product((0, 1), repeat=2):
                if abs(m[u, v]) > 1e-12:
                    H = H + self.cross([(i, u, 1), (j, 2 + v, 1)], a, m[u, v]) + self.cross([(i, 2 + v, 1), (j, u, 1)], a, -m[u, v])
        return float(eigsh(H + H.conj().T + sp.diags(np.repeat(price * self.occ.sum(1), 16)), k=1, which="SA", tol=1e-7)[0][0])


if __name__ == "__main__":
    if sys.argv[1] == "order":
        a, b = turn(FOUR[0]), turn(FOUR[1])
        same = lambda x, y: float(np.trace(x.conj().T @ y).real / 2)
        r = dict(even_odd=same(b.conj().T @ a, a.conj().T @ b), in_out=same(b @ a, a @ b))
        print(f"the two orders laid side by side: by even and odd {r['even_odd']:+.6f}, by in and out {r['in_out']:+.6f}")
    else:
        price, most, axis = float(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
        lay = [np.eye(3), Rotation.align_vectors([[0, 0, 1]], [FOUR[0]])[0].as_matrix(), Rotation.from_rotvec([.7, -.4, 1.1]).as_matrix()][axis]
        r = {}
        for cap, name in ((1, "never two alike at a corner"), (9, "two alike may stand at a corner")):
            none, one = (Box(cap, more, most, FOUR @ lay.T).lowest(price) for more in (0, 1))
            r[name] = dict(vacuum=none, one_electron=one - none)
            print(f"price {price:g}, at most {most} pairs, axis laid way {axis}, {name}: vacuum {none:.6f}, one electron costs {one - none:.4f}", flush=True)
    save(f"half_check_{'_'.join(sys.argv[1:])}.json", r)
