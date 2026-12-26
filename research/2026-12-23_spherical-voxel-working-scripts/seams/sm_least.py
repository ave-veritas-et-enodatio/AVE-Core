"""Does half a unit ask for exclusion without any row of voxels? One seam, three voxels, and ends that carry their unit themselves (added to section 9CU).

A voxel with an odd number of lines holds an end with s = 0, 1/2, 1 or 3/2 units, any other voxel holds nothing. A wall's move puts a line on the wall or takes it
off, and makes, moves or removes ends at its two voxels. It is drawn at random from all moves that leave the wall alike when it is turned about its own axis and end for
end. The line may stay as it is when its wall is turned end for end (even), or change sign (odd), as one beat of the wall's push to and fro would.
Two makers of ends on different voxels trade with a minus (the ends exclude) or without. In the last part an end has light's plus or minus as well.
For every case: can a wall make a pair out of nothing, and does anything lead from the empty seam to a line closed round it?
Even seam: alike under the half turn that swaps two of its voxels. The share of the closed ring after a short while, to all orders.
Uneven seam: any strengths, prices and directions of the walls. One form of move for all of them, which is its own reverse and alike when a film is run backward. The
six orders in which the three walls can close the ring, added up, over the sum of their sizes: first if a line costs nothing on a wall, then if it costs a third of what an
end costs or less. About a minute.
"""
import itertools

import numpy as np
from scipy.linalg import expm

import sm_common as sm

WALLS = [(0, 1), (1, 2), (2, 0)]
AT = np.array([[-.5, 0, 0], [.5, 0, 0], [0, .9, 0]])
EMPTY, RING = ((0, 0, 0), ()), ((1, 1, 1), ())


def spin(s):
    d = int(round(2 * s + 1))
    m = s - np.arange(d)
    up = np.diag(np.sqrt(np.maximum(s * (s + 1) - m[1:] * (m[1:] + 1), 0)), 1)
    return [(up + up.T) / 2, (up - up.T) / 2j, np.diag(m).astype(complex)]


class Seam:
    def __init__(self, s, exclude, line, charges=1, at=AT):
        """line: +1 even, -1 odd when its wall is turned end for end"""
        self.S = [np.kron(x, np.eye(charges)) for x in spin(s)]
        self.sign, self.line, self.charges, self.d = -1 if exclude else 1, line, charges, len(self.S[0])
        self.way = [sm.unit(at[j] - at[i]) for i, j in WALLS]
        self.states = []
        for lines in itertools.product((0, 1), repeat=3):
            odd = [v for v in range(3) if sum(x for x, w in zip(lines, WALLS) if v in w) % 2]
            self.states += [(lines, tuple(zip(odd, m))) for m in itertools.product(range(self.d), repeat=len(odd))]
        self.index = {s: k for k, s in enumerate(self.states)}
        self.n = len(self.states)

    def turn(self, axis, angle):
        w, u = np.linalg.eigh(sum(x * s for x, s in zip(axis, self.S)))
        return u @ np.diag(np.exp(-1j * angle * w)) @ u.conj().T

    def order(self, ends):
        """sign and sorted list for two makers that act in the order given"""
        if len(ends) == 2 and ends[0][0] > ends[1][0]:
            return self.sign, tuple(ends[::-1])
        return 1, tuple(ends)

    def swapped(self):
        """half a turn of the seam about the axis through voxel 3 and the middle of the wall between 1 and 2"""
        D, to, U = self.turn([0, 1, 0], np.pi), [1, 0, 2], np.zeros((self.n, self.n), complex)
        for k, (lines, ends) in enumerate(self.states):
            for m in itertools.product(range(self.d), repeat=len(ends)):
                s, e = self.order([(to[v], x) for (v, _), x in zip(ends, m)])
                U[self.index[(lines[0], lines[2], lines[1]), e], k] = self.line ** sum(lines) * s * np.prod([D[x, y] for (_, y), x in zip(ends, m)])
        return U

    def alike(self, n, tables, trade=False):
        """the part of a wall's four tables (make a pair, move an end there, back, remove a pair) that the wall's own turns leave as it is; n: across the wall"""
        out = [0] * 4
        for k, flip in itertools.product(range(12), (False, True)):
            A = self.turn(n, np.pi * k / 6)
            if flip:
                A = self.turn(np.cross([0, 0, 1.], n), np.pi) @ A
            make, there, back, gone = tables
            new = [A @ make @ A.T, A @ there @ A.conj().T, A @ back @ A.conj().T, A.conj() @ gone @ A.conj().T]
            if flip:
                new = [self.line * self.sign * new[0].T, self.line * new[2], self.line * new[1], self.line * self.sign * new[3].T]
            out = [x + y / 24 for x, y in zip(out, new)]
        if self.charges == 2:                                      # charge stays: pairs are plus with minus, a step keeps the sign
            q = np.diag(np.tile([1., -1.], self.d // 2))
            out = [(x - q @ x @ q) / 2 if k in (0, 3) else (x + q @ x @ q) / 2 for k, x in enumerate(out)]
        if trade:                                                  # light's plus and minus trade places, and twice is nothing
            C = np.kron(np.eye(self.d // 2), [[0, 1], [1, 0]])
            out = [(x + C @ x @ C) / 2 for x in out]
        return out

    def move(self, a, tables):
        """the wall's move that puts its line there"""
        (i, j), (make, there, back, gone), T = WALLS[a], tables, np.zeros((self.n, self.n), complex)
        for k, (lines, ends) in enumerate(self.states):
            if lines[a]:
                continue
            new, at = tuple(1 if b == a else x for b, x in enumerate(lines)), dict(ends)
            rest = [e for e in ends if e[0] not in (i, j)]
            if i not in at and j not in at:
                for x, y in itertools.product(range(self.d), repeat=2):
                    s, e = self.order([(i, x), (j, y)])
                    T[self.index[new, e], k] += s * make[x, y]
            elif i in at and j in at:
                T[self.index[new, ()], k] += gone[at[i], at[j]] * (1 if i < j else self.sign)
            else:
                f, t, M = (i, j, there) if i in at else (j, i, back)
                s, _ = self.order([(f, at[f])] + rest)
                for y in range(self.d):
                    s2, e = self.order([(t, y)] + rest)
                    T[self.index[new, e], k] += s * s2 * M[y, at[f]]
        return T

    def costs(self, prices, line):
        return np.array([sum(prices[v] for v, _ in e) + line * sum(l) for l, e in self.states])


def draw(q, rng):
    return [rng.normal(size=(q.d, q.d)) + 1j * rng.normal(size=(q.d, q.d)) for _ in range(4)]


def even_seam(rng, *kind, trade=False):
    q = Seam(*kind)
    U = q.swapped()
    T = [q.move(a, q.alike(q.way[a], draw(q, rng), trade)) for a in (0, 1)]
    T.append(U @ T[1] @ U.conj().T)
    assert np.abs(U @ T[0] @ U.conj().T - T[0]).max() < 1e-12
    e = rng.uniform(1, 2, 2)
    H = sum(T)
    F = expm(-.3 * (H + H.conj().T + np.diag(q.costs((e[0], e[0], e[1]), .3))))
    return np.linalg.norm(T[0][:, q.index[EMPTY]]), abs(F[q.index[RING], q.index[EMPTY]] / F[q.index[EMPTY], q.index[EMPTY]])


def uneven_seam(rng, *kind, line=0.):
    q = Seam(*kind, at=AT + np.c_[rng.uniform(-.25, .25, (3, 2)), np.zeros(3)])
    x, film = np.array([1., 0, 0]), q.turn([0, 1, 0], np.pi)
    t = draw(q, rng)
    for _ in range(40):                                            # a film run backward, with a sign for steps where the line is odd: that is a matter of names
        t = [(t[0] + film @ t[0].conj() @ film.T) / 2, (t[1] + q.line * film @ t[1].conj() @ film.conj().T) / 2,
             (t[2] + q.line * film @ t[2].conj() @ film.conj().T) / 2, (t[3] + film.conj() @ t[3].conj() @ film.conj().T) / 2]
        t = q.alike(x, [(t[0] + t[3].conj()) / 2, (t[1] + t[2].conj().T) / 2, (t[2] + t[1].conj().T) / 2, (t[3] + t[0].conj()) / 2])
    T = []
    for a, n in enumerate(q.way):
        A = q.turn([0, 0, 1], np.arctan2(n[1], n[0]))
        T.append(rng.uniform(.5, 1.5) * q.move(a, [A @ t[0] @ A.T, A @ t[1] @ A.conj().T, A @ t[2] @ A.conj().T, A.conj() @ t[3] @ A.conj().T]))
    G = 1 / np.maximum(q.costs(rng.uniform(1, 2, 3), line), 1e-9)
    each = [T[c][q.index[RING]] @ (G * (T[b] @ (G * T[a][:, q.index[EMPTY]]))) for a, b, c in itertools.permutations(range(3))]
    size = np.abs(each).sum()
    return np.linalg.norm(T[0][:, q.index[EMPTY]]), abs(sum(each)) / size if size > 1e-12 else 0.


if __name__ == "__main__":
    rng = np.random.default_rng(1)

    def show(what, got):
        pair, ring = (np.array(x) for x in zip(*got))
        both = "no pair" if pair.max() < 1e-9 else "no ring" if ring.max() < 1e-9 else "ring to %.1f in 1000" % (1000 * ring.max()) if ring.max() < .01 else "BOTH"
        print("%-86s | pair out of nothing %.1e to %.1e | closed ring %.1e to %.1e | %s" % (what, pair.min(), pair.max(), ring.min(), ring.max(), both), flush=True)

    cases = list(itertools.product((0, .5, 1, 1.5), (False, True), (1, -1)))
    say = lambda s, ex, p: "end with %-3s unit, %s, line %s" % ({0: "0", .5: "1/2", 1: "1", 1.5: "3/2"}[s], "excludes" if ex else "does not", "even" if p > 0 else "odd")
    for kind in cases:
        show("even seam, " + say(*kind), [even_seam(rng, *kind) for _ in range(20)])
    for line in (0., .3):
        for kind in cases:
            show("uneven seam, " + say(*kind) + (", lines cost" if line else ""), [uneven_seam(rng, *kind, line=line) for _ in range(20)])
    for trade in (False, True):
        for ex, p in itertools.product((False, True), (1, -1)):
            show("even seam, " + say(.5, ex, p) + ", with light's plus or minus" + (", which may trade" if trade else ""), [even_seam(rng, .5, ex, p, 2, trade=trade) for _ in range(20)])
