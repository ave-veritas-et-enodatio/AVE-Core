"""Q1818 and Q1819: which fillings of the vacuum leave a loose end that excludes, and whether the rule for lines comes along.

Signs are counted exactly, as odd or even. Foams here are closed ones, given only by who meets whom at which corner; they
change at random by a wall that opens or shuts and a voxel that comes in at a corner or goes.
Usage: te_rule.py <changes> <seed>. Writes out/rule.json."""
import itertools
import sys
from math import gcd

import numpy as np

import te_common as te


# ---------------------------------------------------------------- fillings

def fillings(most=50, reach=6):
    """The vacuum takes in and gives out bundles of 2p line ends and 2q partner ends. What is loose, does it exclude?"""
    count, excluding, agree = 0, 0, 0
    classes = {(1, 0): 0, (0, 1): 0, (1, 1): 0}
    for p, q in itertools.product(range(most + 1), repeat=2):
        if gcd(p, q) != 1:
            continue
        count += 1
        classes[p % 2, q % 2] += 1
        n = np.arange(-reach * p, reach * p + 1)[:, None] if p else np.zeros((1, 1), int)
        m = np.arange(-reach * q, reach * q + 1)[None] if q else np.zeros((1, 1), int)
        loose = n * 2 * q - m * 2 * p == 0                      # it does not wind up the filling
        odd = (n * m) % 2 == 1                                  # (-1)^(NM): it excludes its like
        found = bool((loose & odd).any())
        excluding += found
        agree += found == (p % 2 == 1 and q % 2 == 1)
    unit = {str(c): str(((c[0] + c[1]) % 2, c[1])) for c in classes}    # one whole unit of gyrator: a line's end for each partner's end
    twice = {c: unit[unit[c]] for c in unit}
    return {"p and q up to": most, "bundles": count, "loose end excludes": excluding, "share": excluding / count, "just where both are odd": agree == count,
            "classes": {str(k): v for k, v in classes.items()}, "one unit of gyrator takes": unit, "two units take": twice}


# ---------------------------------------------------------------- tables of signs at one voxel

def rank(rows):
    """Rank of rows given as whole numbers, bit by bit, over odd and even."""
    basis = {}
    for r in rows:
        while r:
            h = r.bit_length()
            if h not in basis:
                basis[h] = r
                break
            r ^= basis[h]
    return len(basis)


def tables(z):
    """Tables of plus and minus for each two of z crossings, such that of every three crossings an odd number of pairs is minus."""
    pairs = {p: i for i, p in enumerate(itertools.combinations(range(z), 2))}
    rows = [sum(1 << pairs[p] for p in itertools.combinations(tri, 2)) for tri in itertools.combinations(range(z), 3)]
    full = (1 << len(pairs)) - 1
    named = {full ^ sum(1 << i for (a, b), i in pairs.items() if (c >> a ^ c >> b) & 1) for c in range(1 << z)}
    ok = all(bin(s & r).count("1") % 2 == 1 for s in named for r in rows)
    out = {"tables": 2 ** (len(pairs) - rank(rows)), "got from 'every pair counts minus' by new names": len(named), "all of these pass": ok, "2^(z-1)": 2 ** (z - 1)}
    if z <= 6:
        s = np.arange(1 << len(pairs), dtype=np.int64)
        good = np.ones(len(s), bool)
        for r in rows:
            odd = np.zeros(len(s), np.int8)
            for i in range(len(pairs)):
                if r >> i & 1:
                    odd ^= (s >> i & 1).astype(np.int8)
            good &= odd == 1
        out["found by trying every table"] = int(good.sum())
    return out


# ---------------------------------------------------------------- closed foams that change

class Closed:
    """Corners as sets of four voxels. sign[seam] is 0 or 1: plus or minus on that ring, against the plainest setting."""

    def __init__(self, rng):
        self.corners = {frozenset(c) for c in itertools.combinations(range(5), 4)}
        self.next, self.rng = 5, rng
        name = {frozenset(w): int(rng.integers(2)) for w in itertools.combinations(range(5), 2)}
        self.sign = {frozenset(s): sum(name[frozenset(w)] for w in itertools.combinations(s, 2)) % 2 for s in itertools.combinations(range(5), 3)}

    def parts(self, k):
        return {frozenset(p) for c in self.corners for p in itertools.combinations(sorted(c), k)}

    def options(self, kind):
        """The places where a change of this kind can happen: corners that go, corners that come."""
        if kind == "a voxel comes in":
            c = list(self.corners)[self.rng.integers(len(self.corners))]
            return [({c}, {frozenset(s | {self.next}) for s in map(set, itertools.combinations(c, 3))})]
        out = []
        if kind == "a wall opens":
            meet = {}
            for c in self.corners:
                for v in c:
                    meet.setdefault(c - {v}, []).append(v)
            walls = self.parts(2)
            for seam, (a, b) in meet.items():
                if frozenset((a, b)) not in walls:
                    out.append(({seam | {a}, seam | {b}}, {frozenset(p) | {a, b} for p in itertools.combinations(seam, 2)}))
            return out
        k = 2 if kind == "a wall shuts" else 1
        at = {}
        for c in self.corners:
            for p in itertools.combinations(sorted(c), k):
                at.setdefault(frozenset(p), []).append(c)
        seams = self.parts(3)
        for p, cs in at.items():
            rest = frozenset().union(*cs) - p
            if k == 2 and len(cs) == 3 and rest not in seams:
                out.append((set(cs), {rest | {v} for v in p}))
            if k == 1 and len(cs) == 4 and len(self.corners) > 5 and rest not in self.corners:
                out.append((set(cs), {rest}))
        return out

    def change(self, kind):
        """Make one change at random. Returns how many settings of the new rings go on from those that stay, how many
        of these are told apart by the names of the new crossings alone, and whether all corners are in order after it."""
        where = self.options(kind)
        if not where:
            return None
        go, come = where[self.rng.integers(len(where))]
        old_walls, old_seams = self.parts(2), self.parts(3)
        self.corners = (self.corners - go) | come
        if kind == "a voxel comes in":
            self.next += 1
        new_walls, new_seams = sorted(self.parts(2) - old_walls, key=sorted), sorted(self.parts(3) - old_seams, key=sorted)
        for s in old_seams - self.parts(3):
            del self.sign[s]
        good = []
        for bits in itertools.product((0, 1), repeat=len(new_seams)):
            trial = dict(zip(new_seams, bits))
            get = lambda s: trial[s] if s in trial else self.sign[s]
            if all(sum(get(frozenset(s)) for s in itertools.combinations(c, 3)) % 2 == 0 for c in come):
                good.append(bits)
        names = {tuple((bits[i] + sum(n for w, n in zip(new_walls, nm) if w < s)) % 2 for i, s in enumerate(new_seams))
                 for bits in good[:1] for nm in itertools.product((0, 1), repeat=len(new_walls))}
        self.sign.update(zip(new_seams, good[self.rng.integers(len(good))]))
        order = all(sum(self.sign[frozenset(s)] for s in itertools.combinations(c, 3)) % 2 == 0 for c in self.corners)
        return len(good), len(names), set(good) == names, order, len(new_seams), len(new_walls)


def settings(foam):
    """Settings of all rings that every corner allows, over those that are only other names of crossings: how many kinds."""
    seams = {s: i for i, s in enumerate(sorted(foam.parts(3), key=sorted))}
    walls = sorted(foam.parts(2), key=sorted)
    corners = [sum(1 << seams[frozenset(s)] for s in itertools.combinations(sorted(c), 3)) for c in foam.corners]
    named = [sum(1 << i for s, i in seams.items() if w < s) for w in walls]
    return 2 ** (len(seams) - rank(corners) - rank(named))


# ---------------------------------------------------------------- loose ends as lines, against electrons

def times(a, b):
    """Product of two strings of flips x and readings z, with a count of quarter turns: (q, x, z) = i^q X^x Z^z."""
    return (a[0] + b[0] + 2 * bin(a[2] & b[1]).count("1")) % 4, a[1] ^ b[1], a[2] ^ b[2]


def line_levels(foam, rng):
    """Levels of loose ends that cross by the rule for lines of section 9CL: a crossing flips the wall's line and counts minus if
    the lines at the ports before it are odd in number, at both voxels. The ports of each voxel are numbered at random, the
    signs of the rings are those that the corners ask for. All voxels and even numbers of loose ends."""
    voxels = sorted(frozenset().union(*foam.corners))
    walls = sorted((tuple(sorted(w)) for w in foam.parts(2)))
    bit = {w: 1 << i for i, w in enumerate(walls)}
    ports = {v: list(rng.permutation([i for i, w in enumerate(walls) if v in w])) for v in voxels}
    cross = {}
    for i, w in enumerate(walls):
        z = 0
        for v in w:
            for j in ports[v][:ports[v].index(i)]:
                z ^= 1 << int(j)
        cross[w] = (0, 1 << i, z)
        if times(cross[w], cross[w])[0] == 2:                   # let its square be one
            cross[w] = (1, 1 << i, z)
    count = {v: (0, 0, sum(bit[w] for w in walls if v in w)) for v in voxels}
    # the vacuum: no loose end anywhere, and each ring at one and the same value for crossings named from lower to higher number
    fixed = [count[v] for v in voxels]
    ring = lambda a, b, c: times(times(cross[a, b], cross[b, c]), cross[a, c])
    rings = [ring(*sorted(s)) for s in sorted(foam.parts(3), key=sorted)]
    basis = {}                                                  # strings whose value is fixed, in their plainest form

    def put(g):
        """Bring a string to its plainest form with what is fixed already. Returns what is left over."""
        while g[1] or g[2]:
            key = (g[1] << len(walls) | g[2]).bit_length()
            if key not in basis:
                return g
            g = times(basis[key], g)
        return g

    def fix(g, quarter):
        """Fix the value of a string to i^quarter. False if it is fixed to another value already."""
        r = put(((g[0] - quarter) % 4, g[1], g[2]))
        if r[1] or r[2]:
            q = times(r, r)[0]
            assert q == 0                                       # squares to one
            basis[(r[1] << len(walls) | r[2]).bit_length()] = r
            return True
        return r[0] == 0

    ok = all(fix(g, 0) for g in fixed)
    clash = 0
    for g in rings:
        if not fix(g, 3):                                       # so that a loose end that goes round a ring comes back as it was
            clash += 1
    # states: loose ends on an even set of voxels, made by crossings along a tree
    parent, seen = {}, [voxels[0]]
    for v in seen:
        for w in walls:
            if v in w:
                u = w[0] if w[1] == v else w[1]
                if u not in seen:
                    seen.append(u)
                    parent[u] = v

    def make(even):
        g, left = (0, 0, 0), set(even)
        for v in reversed(seen[1:]):
            if v in left:
                g = times(cross[tuple(sorted((v, parent[v])))], g)
                left ^= {v, parent[v]}
        assert not left
        return g

    states = [frozenset(s) for k in range(0, len(voxels) + 1, 2) for s in itertools.combinations(voxels, k)]
    made = {s: make(s) for s in states}
    index = {s: i for i, s in enumerate(states)}
    H = np.zeros((len(states), len(states)), complex)
    for s in states:
        for w in walls:
            if (w[0] in s) == (w[1] in s):
                continue
            to = s ^ frozenset(w)
            g = made[to]
            back = (-g[0] + 2 * bin(g[1] & g[2]).count("1")) % 4, g[1], g[2]    # the way back
            r = put(times(back, times(cross[w], made[s])))
            assert not (r[1] or r[2])
            H[index[to], index[s]] -= 1j * (1 if w[1] in s else -1) * 1j ** r[0]    # i T (P_v - P_w) / 2, v < w
    assert np.abs(H - H.conj().T).max() < 1e-12
    e = np.linalg.eigvalsh(H)
    one = np.linalg.eigvalsh(-np.array([[float(tuple(sorted((a, b))) in bit) if a != b else 0. for a in voxels] for b in voxels]))
    want = np.sort([sum(one[list(k)]) for n in range(0, len(voxels) + 1, 2) for k in itertools.combinations(range(len(voxels)), n)])
    # the same loose ends with a plain sign (no rule): as many states, other levels
    P = np.zeros(H.shape)
    for s in states:
        for w in walls:
            if (w[0] in s) != (w[1] in s):
                P[index[s ^ frozenset(w)], index[s]] = -1
    return len(voxels), len(walls), ok, clash, float(np.abs(e - want).max()), float(np.abs(np.linalg.eigvalsh(P) - want).max())


if __name__ == "__main__":
    changes, seed = int(sys.argv[1]), int(sys.argv[2])
    data = {"fillings": fillings(), "tables": {str(z): tables(z) for z in range(3, 8)}}
    print(data["fillings"])
    print(data["tables"])
    rng = np.random.default_rng(seed)
    foam, log, kinds = Closed(rng), [], ("a wall opens", "a wall shuts", "a voxel comes in", "a voxel goes")
    small = []
    size = []
    while len(log) < changes:
        n = len(frozenset().union(*foam.corners))
        want = [.3, .3, .3, .1] if n < 12 else [.35, .35, .1, .2]
        kind = kinds[rng.choice(4, p=want)]
        got = foam.change(kind)
        if got:
            log.append((kind, *got))
            size.append(len(frozenset().union(*foam.corners)))
    data["changes"] = {k: {"times": sum(x[0] == k for x in log), "ways to go on": sorted({x[1] for x in log if x[0] == k}), "names of the new crossings make": sorted({x[2] for x in log if x[0] == k}),
                           "the same ones": all(x[3] for x in log if x[0] == k), "all corners in order": all(x[4] for x in log if x[0] == k)} for k in kinds}
    data["the last foam"] = {"voxels": size[-1], "corners": len(foam.corners), "kinds of settings in all": settings(foam)}
    data["voxels, least and most"] = [min(size), max(size)]
    print(data["changes"], data["the last foam"], data["voxels, least and most"])
    levels = []
    for k in range(12):
        f = Closed(np.random.default_rng([seed, k]))
        goal = 5 + k % 4
        for _ in range(400):
            n = len(frozenset().union(*f.corners))
            kind = kinds[f.rng.choice(4)]
            if (kind == "a voxel comes in" and n >= goal):
                continue
            f.change(kind)
            if _ > 30 and len(frozenset().union(*f.corners)) == goal:
                break
        levels.append(line_levels(f, f.rng))
    data["loose ends as lines, against electrons"] = [dict(zip(("voxels", "walls", "no loose end to begin with", "rings that clash", "levels differ from electrons by at most", "without the rule they differ by"), x)) for x in levels]
    for x in levels:
        print(x)
    te.save("rule.json", data)
