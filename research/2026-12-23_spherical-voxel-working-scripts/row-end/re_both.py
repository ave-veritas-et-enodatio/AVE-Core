"""Do half a unit and exclusion need each other where three voxels meet at a seam (Q2090 to Q2093, section 9 of the test note)?

Usage: re_both.py <six|three|corner <net>|five <foam>>
  six      the six orders in which the walls of a ring of three can take their lines, and what each leaves in the ring's lowest state
  three    three voxels round a seam in full: lines on and off the walls, one unit on each voxel that a line reaches
  corner   four voxels at a corner, with any sign for a move that may depend on the lines at the other ports of its two voxels.
           Net 0 is the even corner, 1 to 3 are corners of foams without order
  five     the three voxels round a seam and the one at each of its two ends, from a foam without order
One move per wall, the same for every end: it takes a line on or off. A voxel that is reached for the first time gets one whole unit from the
wall, its arrow straight across and out of the wall; one that loses its last line gives the unit back the same way.
Level = price of an end (odd number of lines at a voxel) + price of a unit + contacts on walls with a line (even, rolling) - moves.
  plain rule  the moves as they stand
  port rule   an extra minus for each line on a lower-numbered port of the two voxels: moves over walls that share a voxel anticommute
"""
import sys
import time

import numpy as np
import scipy.sparse as sp
import scipy.sparse.linalg as spl

import re_common as re

EPS = np.zeros((3, 3, 3))
for _a, _b, _c in ((0, 1, 2), (1, 2, 0), (2, 0, 1)):
    EPS[_a, _b, _c], EPS[_a, _c, _b] = 1., -1.


def rolling(n):
    """Even contact between two units that roll on each other across a wall with the way n, on arrows along x, y and z (nine by nine, real)."""
    T = 2 * np.outer(n, n) - np.eye(3)
    return -np.einsum("ab,aik,bjl->ijkl", T, EPS, EPS).reshape(9, 9)


class Net:
    """All states of lines and units on a small net. walls: (i, j, way from i to j)."""

    def __init__(self, voxels, walls, units=True):
        self.n, self.units = voxels, units
        self.walls = [(i, j, re.straight(np.asarray(w, float))) for i, j, w in walls]
        self.m = len(self.walls)
        self.at = [[a for a, (i, j, _) in enumerate(self.walls) if v in (i, j)] for v in range(voxels)]
        self.reached, self.start, size = [], [], 0
        for s in range(1 << self.m):
            r = [v for v in range(voxels) if any(s >> a & 1 for a in self.at[v])]
            self.reached.append(r)
            self.start.append(size)
            size += 3 ** len(r) if units else 1
        self.size = size
        self.lower = [sum(1 << b for b in range(a) if set(self.walls[a][:2]) & set(self.walls[b][:2])) for a in range(self.m)]
        ends = np.zeros(size)
        count = np.zeros(size)
        for s in range(1 << self.m):
            block = slice(self.start[s], self.start[s] + self.block(s))
            ends[block] = sum(sum(s >> a & 1 for a in self.at[v]) % 2 for v in range(voxels))
            count[block] = len(self.reached[s])
        self.ends, self.count = ends, count
        self.moves = {(a, s): self.move(a, s) for a in range(self.m) for s in range(1 << self.m) if not s >> a & 1}
        self.contacts = self.all_contacts() if units else sp.csr_matrix((size, size))

    def block(self, s):
        return 3 ** len(self.reached[s]) if self.units else 1

    def digits(self, s):
        k = len(self.reached[s])
        return np.array(np.unravel_index(np.arange(3 ** k), (3,) * k)).reshape(k, -1) if k else np.zeros((0, 1), int)

    def move(self, a, s):
        """The line comes on wall a: rows (with the line), columns (without it), values."""
        t = s | 1 << a
        if not self.units:
            return np.array([self.start[t]]), np.array([self.start[s]]), np.ones(1)
        i, j, n = self.walls[a]
        d, new, old = self.digits(t), self.reached[t], self.reached[s]
        value, column = np.ones(d.shape[1]), np.zeros(d.shape[1], int)
        for place, v in enumerate(new):
            if v in old:
                column = column * 3 + d[place]
            else:
                value = value * (n if v == j else -n)[d[place]]
        keep = np.abs(value) > 1e-15
        return self.start[t] + np.flatnonzero(keep), self.start[s] + column[keep], value[keep]

    def all_contacts(self):
        rows, cols, vals = [], [], []
        table = [rolling(n) for _, _, n in self.walls]
        for s in range(1, 1 << self.m):
            r, k = self.reached[s], len(self.reached[s])
            index = np.arange(3 ** k)
            for a, (i, j, _) in enumerate(self.walls):
                if s >> a & 1:
                    pi, pj = 3 ** (k - 1 - r.index(i)), 3 ** (k - 1 - r.index(j))
                    di, dj = index // pi % 3, index // pj % 3
                    base = index - di * pi - dj * pj
                    for x in range(3):
                        for y in range(3):
                            v = table[a][di * 3 + dj, x * 3 + y]
                            keep = np.abs(v) > 1e-15
                            rows.append(self.start[s] + index[keep])
                            cols.append(self.start[s] + (base + x * pi + y * pj)[keep])
                            vals.append(v[keep])
        return sp.csr_matrix((np.concatenate(vals), (np.concatenate(rows), np.concatenate(cols))), shape=(self.size, self.size))

    def rule(self, name):
        """Sign of every move, for every way the other lines can stand."""
        return {(a, s): 1. if name == "plain" else (-1.) ** bin(s & self.lower[a]).count("1") for a, s in self.moves}

    def still(self, E, U, J):
        return sp.diags(E * self.ends + (U * self.count if self.units else 0)).tocsr() + J * self.contacts

    def moving(self, sign):
        r = np.concatenate([m[0] for m in self.moves.values()])
        c = np.concatenate([m[1] for m in self.moves.values()])
        v = np.concatenate([sign[k] * m[2] for k, m in self.moves.items()])
        M = sp.csr_matrix((v, (r, c)), shape=(self.size, self.size))
        return M + M.T

    def lowest(self, H, count=1, guess=None, tol=0):
        if self.size < 300:
            e, v = np.linalg.eigh(H.toarray())
            return e[:count], v[:, :count]
        rng = np.random.default_rng(5)
        guess = rng.normal(size=self.size) if guess is None else guess + 1e-3 * rng.normal(size=self.size) / np.sqrt(self.size)
        e, v = spl.eigsh(H, k=count, which="SA", v0=guess, tol=tol, ncv=max(20, 4 * count))
        order = np.argsort(e)
        return e[order], v[:, order]


def triangles(number, limit, seed=9000):
    """Seams of foams without order whose three angles are all under the limit (degrees): the three ways v to w, w to x, x to v."""
    out, k = [], 0
    while len(out) < number:
        f = re.foam(k % 10)
        rng = np.random.default_rng(seed + k)
        c, trio = int(rng.integers(f.nc)), rng.permutation(4)[:3]
        p = [f.around[c, t] for t in trio]
        ways = [p[1] - p[0], p[2] - p[1], p[0] - p[2]]
        n = [re.straight(w) for w in ways]
        angles = [np.degrees(np.arccos(-n[i - 1] @ n[i])) for i in range(3)]
        if max(angles) < limit:
            out.append((k, n, angles))
        k += 1
    return out


def six():
    out = []
    orders = [(0, 1, 2), (1, 2, 0), (2, 0, 1), (0, 2, 1), (1, 0, 2), (2, 1, 0)]                       # three even, three odd
    for number, n, angles in triangles(100, 90):
        net = Net(3, [(0, 1, n[0]), (1, 2, n[1]), (2, 0, n[2])])
        full = slice(net.start[7], net.start[7] + 27)
        e, v = np.linalg.eigh(net.contacts[full, full].toarray())
        lowest = v[:, 0]
        share = []
        for order in orders:
            state, s = np.ones(1), 0
            for a in order:
                r, c, x = net.moves[a, s]
                t = s | 1 << a
                new = np.zeros(3 ** len(net.reached[t]))
                np.add.at(new, r - net.start[t], x * state[c - net.start[s]])
                state, s = new, t
            share.append(float(lowest @ state))
        share = np.array(share)
        even, odd = share[:3], share[3:]
        plain, port = share.sum(), even.sum() - odd.sum()
        cosines = np.cos(np.radians(angles))
        out.append(dict(seam=number, angles=angles, ring_level=float(e[0]), next_level=float(e[1]), even=even, odd=odd, plain=abs(plain) / np.abs(share).sum(), port=abs(port) / np.abs(share).sum(),
                        shares_as_cosines=float(np.max(np.abs(np.sort(np.abs(even)) / np.sort(cosines) / (np.abs(even).sum() / cosines.sum()) - 1)))))
    print("plain: the six add up to at most %.1e of their sizes; port rule: to at least %.6f; as the cosines to %.1e; ring's level %.3f to %.3f J, next %.3f at least" % (
        max(o["plain"] for o in out), min(o["port"] for o in out), max(o["shares_as_cosines"] for o in out), min(o["ring_level"] for o in out), max(o["ring_level"] for o in out), min(o["next_level"] - o["ring_level"] for o in out)))
    re.save("both_six.json", out)


def three():
    out = []
    for number, n, angles in triangles(10, 90, seed=9500):
        walls = [(0, 1, n[0]), (1, 2, n[1]), (2, 0, n[2])]
        for units in (True, False):
            net = Net(3, walls, units)
            moving = {r: net.moving(net.rule(r)) for r in ("plain", "port")}
            for J in (0., .35, .7135, 1., 1.5) if units else (0.,):
                still = net.still(1., 1., J)
                for g in (.1, .3, 1.):
                    e = {r: float(net.lowest(still - g * moving[r])[0][0]) for r in moving}
                    out.append(dict(seam=number, units=units, J=J, g=g, **e, port_minus_plain=e["port"] - e["plain"]))
    for units in (True, False):
        for J in sorted({o["J"] for o in out if o["units"] == units}):
            for g in (.1, .3, 1.):
                d = [o["port_minus_plain"] for o in out if (o["units"], o["J"], o["g"]) == (units, J, g)]
                print("units" if units else "none ", "J %.4f g %.1f port minus plain from %+.2e to %+.2e" % (J, g, min(d), max(d)), "port lower in %d of %d" % (sum(x < 0 for x in d), len(d)))
    re.save("both_three.json", out)


def corner_ways(which):
    if which == 0:
        p = np.array([[1, 1, 1], [1, -1, -1], [-1, 1, -1], [-1, -1, 1]]) / np.sqrt(8)
    else:
        f = re.foam(which)
        p = f.around[int(np.random.default_rng(700 + which).integers(f.nc))]
    return p, [(i, j, p[j] - p[i]) for i in range(4) for j in range(i + 1, 4)]


def freest(net, H0, g, sign, vector=None):
    """Lowers the level step by step: for the lowest state give every move, for every way of the lines at the other ports, the sign that
    lowers it most; then the lowest state again; until no sign changes."""
    seen = {(a, s): (a, s & ~sum(1 << b for b in range(net.m) if b == a or not set(net.walls[a][:2]) & set(net.walls[b][:2]))) for a, s in net.moves}
    for turn in range(60):
        e, v = net.lowest(H0 - g * net.moving(sign), guess=vector, tol=1e-9)
        vector = v[:, 0]
        gain = {}
        for k, (r, c, x) in net.moves.items():
            gain[seen[k]] = gain.get(seen[k], 0.) + float(np.dot(vector[r], x * vector[c]))
        new = {k: (1. if gain[seen[k]] > 0 else -1.) if abs(gain[seen[k]]) > 1e-9 else sign[k] for k in sign}
        if new == sign:
            break
        sign = new
    return float(e[0]), sign, turn


def corner(which, starts=200, g=.5, J=1.):
    clock = time.time()
    p, walls = corner_ways(which)
    out = dict(net=which, ways=[w for _, _, w in walls])
    for units in (True, False):
        net = Net(4, walls, units)
        H0 = net.still(1., 1., J)
        row = {r: float(net.lowest(H0 - g * net.moving(net.rule(r)))[0][0]) for r in ("plain", "port")}
        from_port, _, _ = freest(net, H0, g, net.rule("port"))
        rng = np.random.default_rng(which)
        others = lambda a, s: s & ~sum(1 << b for b in range(net.m) if b == a or not set(net.walls[a][:2]) & set(net.walls[b][:2]))
        found = []
        for start in range(starts):
            draw = {}
            sign = {(a, s): draw.setdefault((a, others(a, s)), float(rng.choice((-1., 1.)))) for a, s in net.moves}
            found.append(freest(net, H0, g, sign)[0])
        found = np.sort(found)
        row.update(from_port=from_port, lowest_found=found[:10], share_at_lowest=float(np.mean(found < found[0] + 1e-6)), highest_found=float(found[-1]))
        out["units" if units else "no units"] = row
        print(which, "units" if units else "no units", {k: np.round(v, 6) for k, v in row.items()}, "%.0f s" % (time.time() - clock), flush=True)
    re.save("both_corner_%d.json" % which, out)


def five(which, g=.5, J=1.):
    f = re.foam(which)
    rng = np.random.default_rng(800 + which)
    c = int(rng.integers(f.nc))
    p = f.around[c]
    # the seam through the first three voxels: the corner at its other end has the same three (up to a shift of the box) and a fifth
    for other in range(f.nc):
        for t in range(4):
            q = np.delete(f.around[other], t, axis=0)
            shift = q.mean(0) - p[:3].mean(0)
            if np.linalg.norm(np.sort(np.linalg.norm(q - q.mean(0), axis=1)) - np.sort(np.linalg.norm(p[:3] - p[:3].mean(0), axis=1))) < 1e-9:
                fifth = f.around[other][t] - shift
                if np.linalg.norm(fifth - p[3]) > 1e-6 and all(min(np.linalg.norm(a - shift - b) for b in p[:3]) < 1e-6 for a in q):
                    p = np.vstack([p, fifth])
                    walls = [(i, j, p[j] - p[i]) for i in range(5) for j in range(i + 1, 5) if (i, j) != (3, 4)]
                    out = dict(foam=which, voxels=p)
                    for units in (True, False):
                        net = Net(5, walls, units)
                        H0 = net.still(1., 1., J)
                        out["units" if units else "no units"] = row = {r: float(net.lowest(H0 - g * net.moving(net.rule(r)), tol=1e-10)[0][0]) for r in ("plain", "port")}
                        print(which, "units" if units else "no units", net.size, "states", row, "port minus plain %+.3e" % (row["port"] - row["plain"]), flush=True)
                    re.save("both_five_%d.json" % which, out)
                    return
    raise SystemExit("no fifth voxel found")


if __name__ == "__main__":
    what = sys.argv[1]
    if what in ("corner", "five"):
        {"corner": corner, "five": five}[what](int(sys.argv[2]), **({"starts": int(sys.argv[3])} if len(sys.argv) > 3 else {}))
    else:
        {"six": six, "three": three}[what]()
