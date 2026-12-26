"""The rule itself, by exact bookkeeping of signs (Q1868 to Q1871).

Usage: co_rule.py     prints all four lines and saves rule.json
Every operator here is a product of switches X and signs Z with a power of i in front, so whole foams can be done without rounding: (x, z, p)
stands for i^p X^x Z^z, with one bit for each seam and, for the part, two for each corner.
Crossing seam e from corner a to corner b:  T = V_a V_b S_e.  S = XZ switches the seam's footprint; it is real and turns its sign with the
direction, as a tied pair does. V is the corner's own share: the part, turned by a third (four signs that trade places with minus), or the
signs of the lit seams that stand before this one (the reading rule), or nothing.
"""
import itertools
import sys

import numpy as np

from co_common import FOAMS, net, save

SIGMA = np.array([[[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]]])


# ---------------------------------------------------------------- one corner

def turned(n, angle):
    """Half a unit turned by `angle` about n."""
    return np.cos(angle / 2) * np.eye(2) - 1j * np.sin(angle / 2) * np.tensordot(n, SIGMA, 1)


def corner(angle_between):
    """Four seams, any two of them at this angle as far as that goes: the foam's four are opened or closed like an umbrella about the first.
    Returns the largest miss of 'every way through is half a turn' and of 'two crossings trade places with minus'."""
    c = np.cos(angle_between)
    ring = [np.array([np.sqrt(1 - c * c) * np.cos(a), np.sqrt(1 - c * c) * np.sin(a), c]) for a in 2 * np.pi * np.arange(3) / 3]
    seams = [np.array([0, 0, 1.]), *ring]
    R = [turned(n, 2 * np.pi / 3) for n in seams]
    V = [np.block([[np.zeros((2, 2)), r.conj().T], [r, np.zeros((2, 2))]]) for r in R]       # no end here / an end here
    half = max(abs(np.trace(R[b].conj().T @ R[a])) / 2 for a, b in itertools.combinations(range(4), 2))        # nought for half a turn
    minus = max(np.abs(V[a] @ V[b] + V[b] @ V[a]).max() for a, b in itertools.combinations(range(4), 2))
    ways = {(a, b): R[b].conj().T @ R[a] for a, b in itertools.combinations(range(4), 2)}
    order = {}
    for p, q in itertools.combinations(ways, 2):
        both = ways[p] @ ways[q] @ np.linalg.inv(ways[q] @ ways[p])
        order.setdefault(len(set(p) & set(q)), set()).add(round(float((np.trace(both) / 2).real), 9))
    return half, minus, order


# ---------------------------------------------------------------- products of switches and signs

def times(a, b):
    return a[0] ^ b[0], a[1] ^ b[1], (a[2] + b[2] + 2 * (a[1] & b[0]).bit_count()) % 4


def agree(a, b):
    """Do they trade places plainly?"""
    return ((a[0] & b[1]).bit_count() + (a[1] & b[0]).bit_count()) % 2 == 0


class Signs:
    """corners: how a crossing marks its corner ('part', 'reading' or 'none'); tied: footprints with a direction, or plain switches."""

    def __init__(self, x, corners="part", tied=True):
        self.x, self.tied = x, tied
        self.V = {}
        for c, ports in enumerate(x.ports):
            a, b = 1 << (x.nw + 2 * c), 1 << (x.nw + 2 * c + 1)
            part = [(a | b, 0, 0), (a | b, b, 1), (a, b, 0), (a, a, 1)]         # XX, XY, XZ, Y1: any two trade places with minus
            before = 0
            for k, (e, _, _) in enumerate(ports):
                self.V[c, e] = part[k] if corners == "part" else (0, before, 0) if corners == "reading" else (0, 0, 0)
                before |= 1 << e

    def step(self, e, from_first=True):
        a, b = self.x.ends[e]
        s = (1 << e, 1 << e if self.tied else 0, 0 if from_first or not self.tied else 2)
        return times(times(self.V[int(a), e], self.V[int(b), e]), s)

    def ring(self, w, backward=False):
        """A round trip along wall w: the first step stands on the right, the next to its left, and so on, as an electron would walk them.
        +1 means that such a walk brings it home as it was, so that all its ways add up."""
        way = [(e, int(self.x.ends[e][0]) == c) for c, e in self.x.rings[w]]
        if backward:
            way = [(e, not first) for e, first in reversed(way)]
        out = (0, 0, 0)
        for e, first in way:
            out = times(self.step(e, first), out)
        return out

    def stars(self):
        """For each corner: the signs of its four seams together, +1 where no end sits."""
        return [sum(1 << e for e, _, _ in p) for p in self.x.ports]


def rank(rows):
    piv = {}
    for r in rows:
        while r:
            h = r.bit_length()
            if h not in piv:
                piv[h] = r
                break
            r ^= piv[h]
    return len(piv), piv


def inside(r, piv):
    while r:
        h = r.bit_length()
        if h not in piv:
            return False
        r ^= piv[h]
    return True


def whole(x, corners):
    """All of Q1869 on one foam."""
    s = Signs(x, corners)
    W = [s.ring(w) for w in range(x.ns)]
    T = [s.step(e) for e in range(x.nw)]
    bits = x.nw + 2 * x.n
    joined = [(a << bits) | b for a, b, _ in W]
    stars = s.stars()
    _, star_piv = rank(stars)
    out = dict(corners=x.n, walls=x.ns, rule=corners)
    out["rings_that_disagree"] = sum(not agree(a, b) for a, b in itertools.combinations(W, 2))
    out["steps_that_disagree"] = sum(not agree(a, t) for a in W for t in T)
    out["squares_not_one"] = sum(times(a, a) != (0, 0, 0) for a in W)
    bad = 0
    for v in range(x.nv):
        p = (0, 0, 0)
        for w, _ in x.walls_of[v]:
            p = times(p, W[w])
        bad += not (p[0] == 0 and p[2] == 0 and inside(p[1], star_piv))        # +1 wherever no end sits
    out["voxels_not_plus_one"] = bad
    # what is left over once all rings and corners are fixed: switches and parts, less the number of things that are fixed
    if corners == "part":
        ends = [stars[c] | 1 << (x.nw + 2 * c) for c in range(x.n)]             # the part knows whether an end sits at its corner
        fixed, things = rank(joined + ends + stars)[0], bits
    else:
        fixed, things = rank(joined + stars)[0], x.nw
    out["left_over"] = things - fixed
    return out


# ---------------------------------------------------------------- foams from their corners' four voxels, and a swap

class Cells:
    """A foam given by the four voxels at each corner."""

    def __init__(self, tets):
        self.tets = [tuple(sorted(t)) for t in tets]
        self.n = len(self.tets)
        tri = {}
        for c, t in enumerate(self.tets):
            for f in itertools.combinations(t, 3):
                tri.setdefault(f, []).append(c)
        assert all(len(v) == 2 for v in tri.values()), "two corners for every seam"
        self.seam = {f: e for e, f in enumerate(sorted(tri))}                   # order and direction hang on the voxels only, so that a
        self.ends = np.array([sorted(tri[f], key=lambda c: self.tets[c]) for f in self.seam])        # corner that stays keeps its reading order
        self.nw = len(tri)
        self.ports = [[] for _ in range(self.n)]
        for f, e in self.seam.items():
            a, b = self.ends[e]
            self.ports[a].append((e, int(b), 1))
            self.ports[b].append((e, int(a), -1))
        rings, names = [], []
        for pair in sorted({p for t in self.tets for p in itertools.combinations(t, 2)}):
            round_it = [f for f in self.seam if pair[0] in f and pair[1] in f]
            left = {self.seam[f] for f in round_it}
            e = left.pop()
            at, first, ring = int(self.ends[e][1]), int(self.ends[e][0]), [(int(self.ends[e][0]), e)]
            while at != first:
                e = next(e for e in left if at in self.ends[e])
                left.remove(e)
                ring.append((at, e))
                at = int(self.ends[e][0] if self.ends[e][1] == at else self.ends[e][1])
            assert not left, "one ring for every wall"
            rings.append(ring)
            names.append(pair)
        self.rings, self.ns, self.pairs = rings, len(rings), names
        voxels = sorted({v for t in self.tets for v in t})
        self.nv = len(voxels)
        self.walls_of = [[(w, 1) for w, p in enumerate(names) if v in p] for v in voxels]

    def swap(self, seam):
        """The two voxels at the ends of a seam meet: the seam goes, a three-sided wall comes. None if they touch already."""
        a, b = (set(self.tets[c]) for c in self.ends[self.seam[seam]])
        p, q = (a - set(seam)).pop(), (b - set(seam)).pop()
        if p == q or tuple(sorted((p, q))) in self.pairs:
            return None
        gone = {tuple(sorted(a)), tuple(sorted(b))}
        return Cells([t for t in self.tets if t not in gone] + [(p, q, x, y) for x, y in itertools.combinations(seam, 2)])

    def born(self, c):
        """A new voxel arrives at a corner."""
        new = max(v for t in self.tets for v in t) + 1
        return Cells(self.tets[:c] + self.tets[c + 1:] + [(*f, new) for f in itertools.combinations(self.tets[c], 3)])


def vacuum(x):
    """The signs of the one state in which all rings are +1, for every way to light the seams that no end needs (small foams): {pattern: sign}."""
    s = Signs(x, "reading")
    W = [s.ring(w) for w in range(x.ns)]
    out, todo = {0: 1}, [0]
    while todo:
        p = todo.pop()
        for a in W:                                     # i^p X^x Z^z on a pattern: sign from Z first, then the switches
            q, sign = p ^ a[0], (-1) ** (a[1] & p).bit_count() * {0: 1, 2: -1}[a[2]]
            if q in out:
                assert out[q] == out[p] * sign, "the rings do not agree"
            else:
                out[q] = out[p] * sign
                todo.append(q)
    return out


def local(x, y):
    """Foam x has turned into y. Does the sign that has to be put in hang on nothing but the seams at the corners that changed?
    Returns the number of nearby patterns, and how many of them would need to know more."""
    old, new = vacuum(x), vacuum(y)
    assert len(old) == 2 ** (x.nw - x.n + 1) and len(new) == 2 ** (y.nw - y.n + 1)       # one vacuum each: every pattern once
    near = [f for f, e in x.seam.items() if any(x.tets[c] not in y.tets for c in x.ends[e])]
    there = [f for f, e in y.seam.items() if any(y.tets[c] not in x.tets for c in y.ends[e])]
    stay = [f for f in x.seam if f in y.seam]
    lit = lambda z, p, fs: tuple(p >> z.seam[f] & 1 for f in fs)
    by_stay = {lit(x, p, stay): (p, s) for p, s in old.items()}
    seen = {}
    for q, s in new.items():
        p, before = by_stay[lit(y, q, stay)]
        seen.setdefault((lit(x, p, near), lit(y, q, there)), set()).add(s * before)
    return len(seen), sum(len(v) > 1 for v in seen.values())


if __name__ == "__main__":
    out = {}
    foam_angle = np.arccos(-1 / 3)
    print("Q1868, one corner. Largest miss of 'half a turn' and of 'trades places with minus':")
    for off in (0., 1., 5., 10.):
        half, minus, order = corner(foam_angle + np.radians(off))
        out[f"angle_off_{off:g}"] = dict(half=half, minus=minus)
        print(f"  {np.degrees(foam_angle) + off:7.2f} degrees between seams: {half:.1e}, {minus:.1e};", "the two orders of two ways, by the number of seams they share:" if off == 0 else "", order if off == 0 else "")
    print("Q1869 and Q1870, whole foams:")
    for which in FOAMS:
        x = net(which, 54)
        rows = [whole(x, r) for r in ("part", "reading")]
        odd = sum(len(r) % 2 for r in x.rings)
        clash = {}
        for name, corners, tied in (("both", "part", True), ("part alone", "part", False), ("footprints alone", "none", True), ("neither", "none", False)):
            s = Signs(x, corners, tied)
            clash[name] = [w for w in range(x.ns) if s.ring(w) != s.ring(w, True)]
        assert all(sorted(clash[k]) == [w for w in range(x.ns) if len(x.rings[w]) % 2] for k in ("part alone", "footprints alone"))
        out[which] = dict(rows=rows, odd=odd, clash={k: len(v) for k, v in clash.items()})
        for r in rows:
            print(f"  {which:7s}", r)
        print(f"  {which:7s} walls with an odd number of corners: {odd} of {x.ns}; walls that close with opposite signs forward and backward:", {k: len(v) for k, v in clash.items()})
    print("Q1871, swaps, and new voxels at a corner:")
    rng = np.random.default_rng(155)
    count = {"swap": [0, 0], "new voxel": [0, 0]}
    sizes = set()
    for _ in range(12):                                 # closed foams grow from the five corners of four bubbles in a cluster
        x = Cells(itertools.combinations(range(5), 4))
        while x.n <= 13:
            ways = [y for y in map(x.swap, list(x.seam)) if y]
            kind = "swap" if ways and rng.random() < .8 else "new voxel"
            y = ways[rng.integers(len(ways))] if kind == "swap" else x.born(int(rng.integers(x.n)))
            if y.n > 14:
                break
            count[kind][0] += 1
            count[kind][1] += local(x, y)[1]
            x = y
            sizes.add(x.n)
    print(f"  closed foams of 5 to {max(sizes)} corners, one vacuum before and one after each time:", {k: f"{v[0]} times, {v[1]} nearby patterns whose sign hangs on something farther off" for k, v in count.items()})
    out["local"] = {k: dict(tried=v[0], far=v[1]) for k, v in count.items()}
    for which in FOAMS[1:]:
        f = net(which, 54).foam
        x = Cells(f.voxels.tolist())
        assert x.nw == f.ns and x.ns == f.nw
        good, done = 0, 0
        for seam in [list(x.seam)[i] for i in rng.permutation(x.nw)]:
            y = x.swap(seam)
            if y is None:
                continue
            r, part = whole(y, "reading"), whole(y, "part")
            done += 1
            good += r["rings_that_disagree"] == r["steps_that_disagree"] == r["squares_not_one"] == r["voxels_not_plus_one"] == 0 and r["left_over"] == 3 and part["left_over"] == y.n + 3
            if done == 5:
                break
        out[f"swaps_{which}"] = dict(tried=done, good=good)
        print(f"  foam {which}: {done} swaps, {good} with all signs in agreement after, nothing over with the reading rule (three for the box), one two-state part a corner more with the part")
    save("rule.json", out)
