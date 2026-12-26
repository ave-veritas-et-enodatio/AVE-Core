"""Can a row close up round a ring? All orders in which the walls can take their lines, added up, with exclusion read from the lines and without.

1 rings   3, 4, 5 and 6 voxels, rows of 1987 with 1 to 4 units on a voxel (they end in 1/2, 1, 3/2, 2), walls that roll and hand over units
          standing straight across
2 seams   the same for 100 seams of three voxels with no angle over 85 degrees, and for a seam of Kelvin's foam
3 orders  the six orders one by one for one unit a voxel: rolling contacts (even), those of 1987, and units grown together
4 trip    one electron, its row running on to a far partner, goes once round a ring of three or four and comes home: one way against the other
sm_rings.py > out/rings.txt      half a minute"""
import itertools

import numpy as np
from scipy.linalg import expm

from sm_common import SEAM, Firm, Piece, touching, triangles, unit

ORDERS = [(0, 1, 2), (1, 2, 0), (2, 0, 1), (0, 2, 1), (1, 0, 2), (2, 1, 0)]


def spin(j):
    m = np.arange(j, -j - 1, -1)
    up = np.diag(np.sqrt(j * (j + 1) - m[1:] * (m[1:] + 1)), 1)
    return np.array([(up + up.T) / 2, (up - up.T) / 2j, np.diag(m)], complex)


class Row:
    """S units on a voxel, split into two bundles of S halves, one bound across each wall"""

    def __init__(self, S):
        self.S, self.d = S, S + 1
        a = self.a = spin(S / 2)
        tot = np.array([np.kron(x, np.eye(S + 1)) + np.kron(np.eye(S + 1), x) for x in a])
        e, w = np.linalg.eigh(sum(t @ t for t in tot))
        B = w[:, np.abs(e - S * (S + 1)) < 1e-6]
        self.L = np.array([B.conj().T @ t @ B for t in tot])
        self.T = B.reshape(self.d, self.d, -1)
        self.pair = expm(-1j * np.pi * a[1])
        e, v = np.linalg.eigh(self.L[2])
        self.zero = v[:, np.argmin(np.abs(e))]

    def arrow(self, w):
        """the state without turning about w, brought over from z the short way, so that no sign is left to choose"""
        u = np.array([-w[1], w[0], 0.])
        s = np.linalg.norm(u)
        if s < 1e-12:
            return self.zero * (1 if w[2] > 0 else (-1) ** self.S)
        return expm(-1j * np.arctan2(s, w[2]) * np.tensordot(u / s, self.L, 1)) @ self.zero

    def orders(self, ways):
        """ways[w]: from voxel w to voxel w + 1. For every order: its share, and its sign by exclusion"""
        N = len(ways)
        link = [(expm(-1j * np.pi * np.tensordot(w, self.a, 1)) @ self.pair).conj() for w in ways]
        table = {}
        for v in range(N):
            for w, back in ((v - 1) % N, 1), (v, -1):
                table[v, w] = np.einsum("abm,m->ab", self.T.conj(), self.arrow(back * ways[w])) @ link[v]
        E = [np.einsum("abm,cdm->acbd", self.T.conj(), self.T).reshape(self.d ** 2, -1) @ np.kron(l, l.conj()) for l in link]
        norm = np.sqrt(np.trace(np.linalg.multi_dot(E)).real)
        out = []
        for order in itertools.permutations(range(N)):
            place = {w: k for k, w in enumerate(order)}
            M, s = np.eye(self.d), 1
            for v in range(N):
                a, b = (v - 1) % N, v
                M = M @ table[v, a if place[a] < place[b] else b]
                s = -s if place[min(a, b)] < place[max(a, b)] else s
            out.append((np.trace(M) / norm, s))
        return np.array([x for x, _ in out]), np.array([s for _, s in out])


def left(S, rings):
    row, r = Row(S), []
    for ways in rings:
        x, s = row.orders(ways)
        r.append((abs(x.sum()), abs((x * s).sum()), np.abs(x).sum()))
    r = np.array(r)
    return r[:, 0] / r[:, 2], r[:, 1] / r[:, 2], r


print("1 rings a little out of shape; what is left of the sizes of all orders")
rng = np.random.default_rng(11)
for N, count in ((3, 20), (4, 20), (5, 20), (6, 5)):
    rings = []
    for _ in range(count):
        t = 2 * np.pi * np.arange(N) / N
        p = np.c_[np.cos(t), np.sin(t), 0 * t] + rng.normal(scale=.12, size=(N, 3))
        rings.append([unit(w) for w in np.roll(p, -1, 0) - p])
    for S in (1, 2, 3) if N < 6 else (1, 2):
        a, b, _ = left(S, rings)
        print("  %d voxels, a row ends in %s: without exclusion %.1e to %.3f, with exclusion %.1e to %.3f" % (N, {1: "1/2", 2: "1  ", 3: "3/2"}[S], a.min(), a.max(), b.min(), b.max()))

print("2 100 seams with no angle over 85 degrees")
kelvin = [unit(SEAM[j] - SEAM[i]) for i, j in ((0, 1), (1, 2), (2, 0))]
for S in (1, 2, 3, 4):
    a, b, _ = left(S, triangles(100, 85.))
    _, _, k = left(S, [kelvin])
    print("  a row ends in %s: without exclusion %.1e to %.1e of the sizes, with exclusion %.1e to %.1e | Kelvin's seam %.4f and %.4f" % ({1: "1/2", 2: "1  ", 3: "3/2", 4: "2  "}[S], a.min(), a.max(), b.min(), b.max(), k[0, 0], k[0, 1]))

print("3 the six orders one by one, one unit a voxel, bare arrows on the ring's lowest state")
for kind in ("even", "1987", "grown"):
    res = []
    for ways in [kelvin] + triangles(100):
        P = Piece(3, [(0, 1, ways[0]), (1, 2, ways[1]), (2, 0, ways[2])], kind)
        block = slice(P.start[7], P.start[7] + 27)
        e, v = np.linalg.eigh(P.contacts[block, block].toarray())
        step = {(a, s): (r, c, x) for a, s, r, c, x in P.moves}
        share = []
        for order in ORDERS:
            state, s = np.array([1.]), 0
            for a in order:
                r, c, x = step[a, s]
                t = s | 1 << a
                new = np.zeros(P.dims[t])
                np.add.at(new, r - P.start[t], x * state[c - P.start[s]])
                state, s = new, t
            share.append(v[:, 0] @ state)
        res.append(np.array(share) * np.sign(share[0] if abs(share[0]) > 1e-9 else 1))
    res = np.array(res)
    plain, port = np.abs(res.sum(1)), np.abs(res[:, :3].sum(1) - res[:, 3:].sum(1))
    print("  contacts %-5s: Kelvin's seam, even orders %s, odd ones %s | 100 seams: added up at most %.1e, with exclusion %.3f to %.3f" % (
        kind, np.round(res[0, :3], 4), np.round(res[0, 3:], 4), plain[1:].max(), port[1:].min(), port[1:].max()))

print("4 one electron once round, one way against the other (1 = alike, -1 = opposite), 60 rings each")
rng = np.random.default_rng(11)
for N in (3, 4):
    for rule in ("plain", "port"):
        res = []
        for _ in range(60 if N == 3 else 20):
            x, w, y = np.array([1., 0, 0]) + .1 * rng.normal(size=3), np.array([.5, .87, 0]) + .1 * rng.normal(size=3), np.array([.5, -.87, 0]) + .1 * rng.normal(size=3)
            home, far = np.zeros(3), unit(rng.normal(size=3))
            ring = [home, x, w] if N == 3 else [home, x, x + y + .1 * rng.normal(size=3), y]
            P = Firm(*touching([far] + ring, [(0, 1)] + [(k, k + 1) for k in range(1, N)] + [(1, N)]))
            step = {}
            for a, s, r, c, val in P.moves:
                M = np.zeros((P.dims[s | 1 << a], P.dims[s]), complex)
                M[r - P.start[s | 1 << a], c - P.start[s]] = val * (P.port_sign(s, a) if rule == "port" else 1)
                step[a, s] = M
            def trip(order):
                s, M = 1, np.eye(P.dims[1])
                for a in order:
                    M, s = step[a, s] @ M, s | 1 << a
                return M
            f, b = trip(range(1, N + 1)), trip(range(N, 0, -1))
            res.append((np.vdot(f, b) / np.sqrt(np.vdot(f, f) * np.vdot(b, b))).real)
        print("  ring of %d, %-17s: from %+.3f to %+.3f" % (N, "exclusion" if rule == "port" else "without exclusion", min(res), max(res)))
