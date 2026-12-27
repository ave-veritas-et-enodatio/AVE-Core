"""Does the flip rule still win where walls have five sides? (question 157m, Q2464 to Q2470)

Usage: co_five.py nets                                        the nets with five-sided walls: corners, seams, walls, angles
       co_five.py hand step ...                               an electron that costs much to make: what one five-sided wall brings at 1/x^4, against the formula (Q2464)
       co_five.py wall sides [=way] price ...                 one flat, even wall by itself, all ways (or one, like =pmp), both ring signs, with the quarter of a cycle and without (Q2465)
       co_five.py wall 6 =way chair price ...                 the same for the ring of six on the net of four ports, which is bent like a chair (added after: the sums of section 9CX stop before it)
       co_five.py carried price ...                           one five-sided wall as it lies on the closed space, seams at 109.47 degrees, spins carried along straight, all ways (added after)
       co_five.py exact price ...                             the flip rule on 120 voxels with twelve five-sided walls each, and on Weaire and Phelan's foam
       co_five.py pieces way most part of price ...           all connected pieces of the foam with five-sided walls only (Q2466, Q2467, Q2469)
       co_five.py real way 4 part of price ...                the same for Weaire and Phelan's foam as it stands, up to four seams and the closed five-sided walls (Q2470)
       co_five.py closed way part of price                    one such voxel closed on itself, all sets of ring signs (Q2468)
A way is three signs as in co_signs.py. The word other: positrons step with the other sign than electrons. The word plain: a crossing counts no quarter of a cycle.
Unit: a pair. One kind of particle and its opposite.
"""
import collections
import itertools
import sys

import numpy as np
import scipy.sparse as sp

from co_common import OUT, load, save
from co_settle import SIGMA, FLIP, Net, even, exclude
from co_signs import Ends, ring

GOLD = (1 + np.sqrt(5)) / 2
FAIR = ("---", "--+", "+--", "+-+")


# ---------------------------------------------------------------- the nets

def times(p, q):
    """Product of two quaternions (rows of four numbers)."""
    p, q = np.asarray(p), np.asarray(q)
    a, b, u, v = p[..., :1], q[..., :1], p[..., 1:], q[..., 1:]
    return np.concatenate([a * b - (u * v).sum(-1, keepdims=True), a * v + b * u + np.cross(u, v)], -1)


def back(p):
    return p * np.array([1, -1, -1, -1])


def icosians():
    """The 120 ways to turn a ball by which an icosahedron comes back to itself, two full turns counted as home: 120 places on a closed space."""
    out = {tuple(np.eye(4)[k] * s) for k in range(4) for s in (1, -1)} | set(itertools.product((.5, -.5), repeat=4))
    even_ = [p for p in itertools.permutations(range(4)) if sum(p[i] > p[j] for i, j in itertools.combinations(range(4), 2)) % 2 == 0]
    for s in itertools.product((1, -1), repeat=3):
        x = (0, s[0] / 2, s[1] * GOLD / 2, s[2] / GOLD / 2)
        out |= {tuple(x[p[k]] for k in range(4)) for p in even_}
    out = np.array(sorted(out)) + 0.
    assert len(out) == 120 and np.allclose((out ** 2).sum(1), 1)
    return out


def name_of(v):
    return tuple(np.round(v, 6) + 0.)


class Foam:
    """The foam with nothing but five-sided walls: 120 voxels with twelve walls each on a closed space. A corner is a unit quaternion x. A seam's way is
    seen in the frame that goes along with x from the left; there it is the same from both its ends. closed: one such voxel closed on itself."""

    def __init__(self, closed=False):
        g = icosians()
        close = np.isclose(g @ g.T, GOLD / 2)
        near = [set(np.flatnonzero(r)) for r in close]
        corner = sorted({tuple(sorted((a, b, c, d))) for a in range(120) for b in near[a] for c in near[a] & near[b] for d in near[a] & near[b] & near[c]})
        assert len(corner) == 600
        place = np.array([g[list(c)].sum(0) for c in corner])
        self.place = place = place / np.linalg.norm(place, axis=1)[:, None]
        seams, walls = collections.defaultdict(list), collections.defaultdict(list)
        for k, c in enumerate(corner):
            for three in itertools.combinations(c, 3):
                seams[three].append(k)                  # two corners that share three voxels
            for two in itertools.combinations(c, 2):
                walls[two].append(k)                    # five corners that share two voxels
        seams, touch = sorted(seams.values()), collections.defaultdict(set)
        for a, b in seams:
            touch[a].add(b), touch[b].add(a)
        self.length = 2 * np.arcsin(np.linalg.norm(place[seams[0][0]] - place[seams[0][1]]) / 2)
        home = np.arange(600)
        if closed:                                      # corners that go into each other when all is turned from the left by one of the 120
            index = {name_of(x): k for k, x in enumerate(g)}
            name = {c: k for k, c in enumerate(corner)}
            turned = np.array([[index[name_of(y)] for y in times(h, g)] for h in g])
            home = np.array([min(name[tuple(sorted(t[list(c)]))] for t in turned) for c in corner])
        number = {c: k for k, c in enumerate(sorted(set(home.tolist())))}
        self.n, out, found = len(number), [], {}
        for a, b in [(int(x), int(y)) for s in seams for x, y in (s, s[::-1])]:
            v, p, q = self.way(a, b), number[home[a]], number[home[b]]
            if (p, q, name_of(v)) in found:
                continue
            if (q, p, name_of(-v)) in found:
                found[p, q, name_of(v)] = (found[q, p, name_of(-v)][0], -1)
            else:
                found[p, q, name_of(v)] = (len(out), 1)
                out.append((p, q, v))
        rings = {}
        for w in walls.values():
            at = [w[0]]
            while len(at) < 5:
                at.append(next(x for x in w if x in touch[at[-1]] and x not in at))
            assert at[0] in touch[at[-1]]
            r = [found[number[home[i]], number[home[j]], name_of(self.way(i, j))] for i, j in zip(at, at[1:] + at[:1])]
            rings.setdefault(tuple(sorted(e for e, _ in r)), r)
        self.seams, self.ways, self.walls = [(a, b) for a, b, _ in out], [v for _, _, v in out], list(rings.values())

    def way(self, a, b):
        d = times(back(self.place[a]), self.place[b])[1:]
        return d / np.linalg.norm(d)

    def net(self):
        return Net(self.n, self.seams, self.ways, self.walls)

    def straight(self, v, sign=1):
        """What a spin goes through on a seam of this way if it is carried along straight, seen in the frame that goes along from the left."""
        return np.cos(self.length / 2) * np.eye(2) + sign * 1j * np.sin(self.length / 2) * np.tensordot(v, SIGMA, 1)


def turn_about(v, angle):
    c = np.cross(v, np.eye(3)).T
    return np.eye(3) + np.sin(angle) * c + (1 - np.cos(angle)) * c @ c


def weaire_phelan():
    """Weaire and Phelan's foam with straight seams, one cube that repeats: 46 corners, 92 seams, 48 walls with five sides and 6 with six. The places that lie
    nearer to one voxel's middle than to all others; the middles are those of the A15 metals. Returns corners, seams with their way and the cubes they lead to, walls."""
    from scipy.spatial import Voronoi
    mid = np.array([(0, 0, 0), (2, 2, 2), (1, 2, 0), (3, 2, 0), (0, 1, 2), (0, 3, 2), (2, 0, 1), (2, 0, 3)]) / 4
    V = Voronoi(np.concatenate([mid + c for c in itertools.product((-2, -1, 0, 1, 2), repeat=3)]))
    places, home = [], {}
    for k, p in enumerate(V.vertices):
        if np.all(np.abs(p) < 1.7):
            q = np.round(np.mod(np.round(p, 7), 1), 6) % 1
            home[k] = (tuple(q), np.round(p - q).astype(int))
            places.append(tuple(q))
    places = sorted(set(places))
    seams, walls = {}, {}
    for face in V.ridge_vertices:
        if -1 in face or any(k not in home for k in face):
            continue
        at = [(places.index(home[k][0]), home[k][1]) for k in face]
        steps = [(i, j, tuple(d - c)) for (i, c), (j, d) in zip(at, at[1:] + at[:1])]
        for i, j, d in steps:
            if (j, i, tuple(-np.array(d))) not in seams:
                seams.setdefault((i, j, d), len(seams))
        name = [(seams[s], 1) if s in seams else (seams[s[1], s[0], tuple(-np.array(s[2]))], -1) for s in steps]
        walls.setdefault(tuple(sorted(e for e, _ in name)), name)
    P = np.array(places)
    out = [(i, j, np.array(d), P[j] + d - P[i]) for i, j, d in seams]
    many = np.bincount([x for i, j, _, _ in out for x in (i, j)])
    assert len(P) == 46 and len(out) == 92 and set(many) == {4} and collections.Counter(map(len, walls.values())) == {5: 48, 6: 6}
    return P, out, list(walls.values())


# ---------------------------------------------------------------- the flip rule, exact

def free(n, seams, step, price, mirror=1):
    """Level for a corner of ends that exclude. seams: (from, to, way, what a spin goes through, what else the seam counts)."""
    h = np.diag(np.r_[np.full(2 * n, price), np.full(2 * n, -price)]).astype(complex)
    for a, b, v, U, go in seams:
        turn = np.tensordot(np.array(v) / np.linalg.norm(v), SIGMA, 1) @ FLIP
        A, B, C, D = (slice(2 * x, 2 * x + 2) for x in (a, b, n + a, n + b))
        m = np.zeros_like(h)
        m[B, A] += -step * np.conj(go) * U
        m[D, C] += mirror * step * np.conj(go) * U.conj()       # the lower half are the places that positrons leave
        m[A, D] += go * U.conj().T @ turn
        m[B, C] += -np.conj(go) * U @ turn
        h += m + m.conj().T
    w = np.linalg.eigvalsh(h)
    return (w[w < 0].sum() + 2 * n * price) / n


# ---------------------------------------------------------------- pieces of the foam with five-sided walls only

def shape(foam, piece):
    """One name for all pieces that are alike up to a turn and a mirror."""
    at = sorted({c for s in piece for c in s})
    P, k = foam.place[at], len(at)
    G = np.round(P @ P.T, 5) + 10. * np.array([[tuple(sorted((a, b))) in piece for b in at] for a in at])
    order = np.array(list(itertools.permutations(range(k))))
    all_ = G[order[:, :, None], order[:, None, :]].reshape(len(order), -1)
    return tuple(all_[np.lexsort(all_.T[::-1])[0]])


def pieces(foam, most):
    """For each number of seams: (one piece, how many of its shape there are for a corner, the shapes of its own smaller pieces with their numbers)."""
    touch = collections.defaultdict(list)
    for a, b in foam.seams:
        touch[a].append((min(a, b), max(a, b))), touch[b].append((min(a, b), max(a, b)))
    now, known, out = {frozenset([s]) for s in touch[0]}, {}, []

    def name(x):
        if x not in known:
            known[x] = shape(foam, x)
        return known[x]
    for size in range(1, most + 1):
        many, first = collections.Counter(), {}
        for x in now:                                   # all pieces that hold corner 0; every corner is like every other
            many[name(x)] += 1 / len({c for s in x for c in s})
            first.setdefault(name(x), x)
        for k in sorted(many):
            x = sorted(first[k])
            smaller = collections.Counter(name(frozenset(p)) for m in range(1, size) for p in itertools.combinations(x, m) if joined(p))
            out.append(dict(piece=x, many=many[k], name=k, smaller=dict(smaller)))
        now = {x | {s} for x in now for c in {c for s in x for c in s} for s in touch[c] if s not in x}
    return out


def pieces_of_weaire_phelan():
    """The same for Weaire and Phelan's foam as it stands, straight seams between its own places: up to four seams, and the closed five-sided walls."""
    P, seams, _ = weaire_phelan()
    touch = collections.defaultdict(list)
    for i, j, d, _ in seams:
        touch[i].append((j, tuple(int(x) for x in d))), touch[j].append((i, tuple(-int(x) for x in d)))
    go = lambda c: [(j, tuple(int(x) for x in np.add(c[1], d))) for j, d in touch[c[0]]]
    where = lambda c: P[c[0]] + c[1]

    def name(x):
        at = sorted({c for s in x for c in s})
        X = np.array([where(c) for c in at])
        G = np.round(np.linalg.norm(X[:, None] - X[None], axis=2), 4) + 10. * np.array([[tuple(sorted((a, b))) in x for b in at] for a in at])
        order = np.array(list(itertools.permutations(range(len(at)))))
        all_ = G[order[:, :, None], order[:, None, :]].reshape(len(order), -1)
        return tuple(all_[np.lexsort(all_.T[::-1])[0]])
    known, out = {}, []

    def named(x):                                       # a piece and the same piece one cube on have one name
        first = min(c for s in x for c in s)[1]
        y = frozenset(tuple(sorted((c[0], tuple(int(k) for k in np.subtract(c[1], first))) for c in s)) for s in x)
        if y not in known:
            known[y] = name(y)
        return known[y]
    now = {i: {frozenset([tuple(sorted(((i, (0, 0, 0)), b)))]) for b in go((i, (0, 0, 0)))} for i in range(46)}
    for size in range(1, 6):
        many, first = collections.Counter(), {}
        for i in now:
            for x in now[i]:
                corners = len({c for s in x for c in s})
                if size < 5 or corners == 5:
                    many[named(x)] += 1 / corners / 46
                    first.setdefault(named(x), x)
        for k in sorted(many):
            x = sorted(first[k])
            smaller = collections.Counter(named(frozenset(q)) for m in range(1, size) for q in itertools.combinations(x, m) if joined(q))
            out.append(dict(piece=x, many=many[k], name=k, smaller=dict(smaller)))
        if size < 4:
            now = {i: {x | {t} for x in v for c in {c for s in x for c in s} for b in go(c) for t in [tuple(sorted((c, b)))] if t not in x} for i, v in now.items()}
        elif size == 4:                                 # only the seam that closes a wall
            now = {i: {x | {t} for x in v for at in [{c for s in x for c in s}] for c in at for b in go(c) if b in at for t in [tuple(sorted((c, b)))] if t not in x} for i, v in now.items()}

    def net(piece):
        at = sorted({c for s in piece for c in s})
        return Net(len(at), [(at.index(a), at.index(b)) for a, b in piece], [where(b) - where(a) for a, b in piece])
    return out, net


def joined(bonds):
    todo, seen = [bonds[0]], {bonds[0]}
    while todo:
        x = todo.pop()
        for y in bonds:
            if y not in seen and set(x) & set(y):
                seen.add(y), todo.append(y)
    return len(seen) == len(bonds)


def as_net(foam, piece):
    """A piece as a net in flat space: its seams' ways, carried along straight to one corner. A closed wall is drawn flat and even."""
    at = sorted({c for s in piece for c in s})
    if len(at) == len(piece):
        assert len(at) == 5
        return flat(5)
    frame, todo, ways = {at[0]: np.eye(3)}, [at[0]], {}
    while todo:
        a = todo.pop()
        for s in piece:
            if a in s:
                b = s[0] + s[1] - a
                if b not in frame:
                    v = foam.way(a, b)
                    ways[s] = frame[a] @ v * (1 if a == s[0] else -1)
                    frame[b] = frame[a] @ turn_about(v, foam.length)
                    todo.append(b)
    return Net(len(at), [(at.index(a), at.index(b)) for a, b in piece], [ways[s] for s in piece])


def flat(sides):
    a = 2 * np.pi * np.arange(sides) / sides
    return ring(np.c_[np.cos(a), np.sin(a), 0 * a])


def chair():
    a, b, c = np.array([(1, 1, 1), (1, -1, -1), (-1, 1, -1)])
    return ring(np.cumsum([0 * a, a, -b, c, -a, b], 0))


class Bare(Ends):
    """Two ends at two corners trade places with a plus, and a crossing counts no quarter of a cycle beside that. What is left looks alike whichever way a seam's
    arrow is drawn: turned about, the arrow gives a pair a minus, and so does the place of the electron at its other end."""

    def crossings(self, s, step, pair, mirror=1):
        amp = np.array([s[e] * (pair[e] * self.net.turn[e][k, l] * (1 if forward else -1) if name == "pair" else -step[e] * (mirror if name == "positron" else 1)) for _, _, e, name, forward, (k, l) in self.moves])
        amp = np.r_[amp, -amp].astype(self.kind)
        half = sp.csr_matrix((amp[self.code], self.place, self.start), shape=(len(self.states),) * 2)
        return half + half.getH().tocsr()


class Carried(Ends):
    """One five-sided wall of the closed space. Up and down are told apart along the wall's own middle line, so an end keeps its spin on the way round. The corners'
    frames are carried along straight from the first one; each seam is turned by 180 less 109.47 degrees against the one before. After a round a frame has turned by what is
    left to 360, 7.36 degrees. The seam at `last` has it: an end that crosses it forward gets half of it as a phase, up one way and down the other."""

    def __init__(self, way, plain=False, last=4):
        bend = np.arccos(1 / 3)
        self.gap, self.last, self.plain = 2 * np.pi - 5 * bend, last, plain
        at = bend * np.arange(5) + self.gap * (np.arange(5) > last) + self.gap / 2 * (np.arange(5) == last)
        super().__init__(Net(5, [(k, (k + 1) % 5) for k in range(5)], list(np.c_[np.cos(at), np.sin(at), 0 * at])), way)

    def crossings(self, s, step, pair, mirror=1):
        plus, amp = self.way[0] == "+" and not self.plain, []
        for one, _, e, name, forward, (k, l) in self.moves:
            x = pair[e] * self.net.turn[e][k, l] * (1 if plus or forward else -1) if name == "pair" else -step[e] * (mirror if name == "positron" else 1)
            if name != "pair" and e == self.last:
                x = x * np.exp(-.5j * self.gap * (1 - 2 * (one % 2)))
            amp.append(s[e] * (1j if plus else 1) * x)
        amp = np.r_[amp, -np.array(amp)].astype(self.kind)
        half = sp.csr_matrix((amp[self.code], self.place, self.start), shape=(len(self.states),) * 2)
        return half + half.getH().tocsr()


def table_of(net, way, plain=False):
    out = Bare(net, way) if plain and way[0] == "+" else Ends(net, way)
    out.kind = np.complex128                            # Ends takes short numbers for six corners. They are off by 1e-5 a piece, and there are 403 a corner
    return out


# ---------------------------------------------------------------- an electron that costs much to make

def fifth(net, step, way, s, mirror=1, plain=False):
    """What stands before one over the price to the fourth power, by five crossings one after the other. Only a ring of five has any."""
    table = table_of(net, way, plain)
    V, ends = table.crossings(np.array(s), np.full(len(net.seams), step), np.ones(len(net.seams)), mirror), sum(table.at).astype(float)
    over = np.where(ends > 0, 1 / np.maximum(ends, 1), 0.)
    empty = np.zeros(len(ends), complex)
    empty[np.flatnonzero(ends == 0)[0]] = 1
    two = over * (V @ (over * (V @ empty)))
    return complex(np.vdot(two, V @ two))


if __name__ == "__main__":
    words = [a for a in sys.argv[1:] if a not in ("plain", "other", "chair")]
    what, arg, mirror, plain = words[0], words[1:], -1 if "other" in sys.argv else 1, "plain" in sys.argv
    said = (", positrons step with the other sign" if mirror < 0 else "") + (", no quarter" if plain else "")
    name, rows = f"five_{'_'.join(sys.argv[1:])}.json".replace("+", "p").replace("---", "mmm").replace("--", "mm"), []
    if what == "nets":
        for closed in (True, False):
            foam = Foam(closed)
            out = [[] for _ in range(foam.n)]
            for (a, b), v in zip(foam.seams, foam.ways):
                out[a].append(v), out[b].append(-v)
            angles = [np.degrees(np.arccos(np.clip(x @ y, -1, 1))) for o in out for x, y in itertools.combinations(o, 2)]
            twist = []                                  # the other seams at both ends of a seam, seen along it, carried along straight
            for (a, b), v in list(zip(foam.seams, foam.ways))[:50]:
                e1 = np.cross(v, [.3, .5, .8])
                e1 /= np.linalg.norm(e1)
                e2, R = np.cross(v, e1), turn_about(v, foam.length)
                look = [sorted(np.degrees(np.arctan2(w @ e2, w @ e1)) % 120 for w in ws if abs(abs(w @ v) - 1) > 1e-6) for ws in (out[a], [R @ w for w in out[b]])]
                twist.append((look[0][0] - look[1][0] + 60) % 120 - 60)
            round_ = []                                 # what a spin has gone through after one round of a wall
            for w in foam.walls:
                U = np.eye(2)
                for e, d in w:
                    U = foam.straight(d * foam.ways[e]) @ U
                round_.append(np.trace(U).real / 2)
            rows.append(dict(closed=closed, corners=foam.n, seams=len(foam.seams), walls=dict(collections.Counter(map(len, foam.walls))), angle=(min(angles), max(angles)), length=np.degrees(foam.length),
                             twist=max(map(abs, twist)), round=(min(round_), max(round_))))
            print(rows[-1], flush=True)
        P, seams, walls = weaire_phelan()
        angles = [np.degrees(np.arccos(np.clip(x @ y, -1, 1))) for c in range(46) for x, y in itertools.combinations([v / np.linalg.norm(v) * s for i, j, _, v in seams for k, s in ((i, 1), (j, -1)) if k == c], 2)]
        rows.append(dict(foam="Weaire and Phelan", corners=len(P), seams=len(seams), walls=dict(collections.Counter(map(len, walls))), angle=(min(angles), max(angles)), spread=float(np.std(angles))))
        print(rows[-1], flush=True)
    elif what == "hand":
        net = flat(5)
        for t in map(float, arg):
            told = -5 / 4 * (3 * GOLD * t + GOLD ** 3 * t ** 3)
            for way, m, bare in itertools.product(FAIR, (1, -1), (False, True)):
                if bare and way[0] == "-":
                    continue
                got = [fifth(net, t, way, np.r_[1, 1, 1, 1, s], m, bare) for s in (1, -1)]
                rows.append(dict(step=t, way=way, mirror=m, plain=bare, got=[x.real for x in got], imaginary=max(abs(x.imag) for x in got), told=told))
                print(f"step {t:g}, ({way}), positrons {m:+d}{', no quarter' if bare else ''}: {got[0].real:.10f} and {got[1].real:.10f}; the formula {told:.10f}", flush=True)
    elif what == "wall":
        bent = "chair" in sys.argv
        sides, net = int(arg[0]), chair() if bent else flat(int(arg[0]))
        step, pair, _ = even(net, .75)
        ways = [w for w in FAIR if len(arg) < 2 or "=" not in arg[1] or w == arg[1][1:].replace("p", "+").replace("m", "-")]
        for way, bare in itertools.product(ways, (False, True)):
            if bare and (way[0] == "-" or bent):
                continue
            table, paths = table_of(net, way, bare), {}
            for x, m, s in itertools.product([float(a) for a in arg[1:] if "=" not in a], (1, -1), (1, -1)):
                signs, price = np.r_[np.ones(sides - 1), s], np.full(sides, x)
                level = table.energy(signs, step, pair, price, m) * sides
                open_ = 0.                              # a path of k seams stands in the ring sides times
                for k in range(1, sides):
                    if (k, x, m) not in paths:
                        part = Net(k + 1, [(j, j + 1) for j in range(k)], net.way[:k])
                        full = table_of(part, way, bare).energy(np.ones(k), np.full(k, .75), np.ones(k), np.full(k + 1, x), m) * (k + 1)
                        paths[k, x, m] = full - sum((k + 1 - j) * paths[j, x, m] for j in range(1, k))
                    open_ += sides * paths[k, x, m]
                check = float(exclude(net, signs, step, pair, price, m)[0] * sides)
                rows.append(dict(sides="chair" if bent else sides, way=way, price=x, mirror=m, plain=bare, sign=s, level=level, open=open_, brings=level - open_, exclude=check))
                print(f"{sides} sides{', a chair' if bent else ''}, price {x:g}, ({way}), positrons {m:+d}{', no quarter' if bare else ''}, ring {s:+d}: level {level:.5f}, open pieces {open_:.5f}, the wall brings {level - open_:.5f}" + (f"; exact {check:.5f}" if way == "---" else ""), flush=True)
            save(name, rows)
    elif what == "carried":
        foam = Foam()
        w = foam.walls[0]                                   # the same wall out of the foam itself, for the flip rule
        at = [foam.seams[e][0 if d > 0 else 1] for e, d in w]
        for way, bare in itertools.product(FAIR, (False, True)):
            if bare and way[0] == "-":
                continue
            table, again = Carried(way, bare), Carried(way, bare, last=1)
            for x, m, s in itertools.product(map(float, arg), (1, -1), (1, -1)):
                told = lambda t: t.energy(np.r_[1, 1, 1, 1, s], np.full(5, .75), np.ones(5), np.full(5, x), m) * 5
                level = told(table)
                own = free(5, [(at.index(foam.seams[e][0]), at.index(foam.seams[e][1]), foam.ways[e], foam.straight(foam.ways[e]), s if k == 0 else 1) for k, (e, _) in enumerate(w)], .75, x, m) * 5 if way == "---" else None
                rows.append(dict(way=way, price=x, mirror=m, plain=bare, sign=s, level=level, off=level - told(again), exact=own))
                print(f"on the closed space, price {x:g}, ({way}), positrons {m:+d}{', no quarter' if bare else ''}, ring {s:+d}: level {level:.6f}, frames cut at another seam {rows[-1]['off']:.0e}" + (f", out of the foam itself {own:.6f}" if own is not None else ""), flush=True)
            save(name, rows)
    elif what == "exact":
        foam = Foam()
        P, wp, _ = weaire_phelan()
        for x in map(float, arg):
            for m in (1, -1):
                carried = free(600, [(a, b, v, foam.straight(v), 1) for (a, b), v in zip(foam.seams, foam.ways)], .75, x, m)
                left = free(600, [(a, b, v, np.eye(2), 1) for (a, b), v in zip(foam.seams, foam.ways)], .75, x, m)
                waves = []
                for L in (1, 2, 3):
                    grid = [2 * np.pi * (np.array(k) + .5) / L for k in itertools.product(range(L), repeat=3)]
                    waves.append(float(np.mean([free(46, [(i, j, v, np.eye(2), np.exp(1j * k @ d)) for i, j, d, v in wp], .75, x, m) for k in grid])))
                rows.append(dict(price=x, mirror=m, five=carried, five_left=left, weaire_phelan=waves))
                print(f"price {x:g}, positrons {m:+d}, the flip rule: five-sided walls only {carried:.6f} (spins not carried straight {left:.6f}); Weaire and Phelan's foam, three grids {np.round(waves, 6).tolist()}", flush=True)
                save(name, rows)
    elif what in ("pieces", "real"):
        way, most, part, of, prices = arg[0], *map(int, arg[1:4]), list(map(float, arg[4:]))
        if what == "pieces":
            foam = Foam()
            todo, build = [p for p in pieces(foam, 5) if len(p["piece"]) <= most or len({c for s in p["piece"] for c in s}) == 5], lambda x: as_net(foam, x)       # the closed wall always
        else:
            todo, build = pieces_of_weaire_phelan()
        rows = load(name) if (OUT / name).exists() else []                                   # what a run that was stopped has stored is not worked again
        for k, p in enumerate(todo):
            if k % of != part or list(p["name"]) in [r["name"] for r in rows]:
                continue
            net, got = build(p["piece"]), {}
            m, table = len(net.seams), table_of(net, way, plain) if way != "---" else None
            both = [np.ones(m)] + [np.r_[np.ones(m - 1), -1]] * (m == net.n)               # a closed wall may choose its sign, each way for itself
            for x in prices:
                price = np.full(net.n, x)
                got[f"{x:g}"] = [min(table.energy(s, np.full(m, .75), np.ones(m), price, mirror) * net.n for s in both) if table else None] + [
                    min(float(exclude(net, s, np.full(m, .75), np.ones(m), price, sort)[0] * net.n) for s in both) for sort in (1, -1)]
            rows.append(dict(way=way, mirror=mirror, plain=plain, seams=m, corners=net.n, many=p["many"], name=p["name"], smaller=[[list(a), b] for a, b in p["smaller"].items()], energy=got))
            print(f"({way}){said}, {m} seams, {net.n} corners, {p['many']:.3f} a corner:", {a: [None if v is None else round(v, 6) for v in b] for a, b in got.items()}, flush=True)
            save(name, rows)
    elif what == "closed":
        way, part, of, x = arg[0], int(arg[1]), int(arg[2]), float(arg[3])
        net = Foam(True).net()
        step, pair, _ = even(net, .75)
        table, price = table_of(net, way, plain) if way != "---" else None, np.full(net.n, x)
        for w, s in list(enumerate(net.choices()))[part::of]:
            s = np.array(s)
            walls = [int(np.prod([s[e] for e, _ in r])) for r in net.walls]
            own = [float(exclude(net, s, step, pair, price, m)[0]) for m in (1, -1)]
            rows.append(dict(way=way, mirror=mirror, plain=plain, price=x, set=w, walls=walls, level=table.energy(s, step, pair, price, mirror) if table else own[0], exclude=own))
            save(name, rows)
        low = min(rows, key=lambda r: r["level"])
        print(f"one voxel closed on itself, price {x:g}, ({way}){said}, {len(rows)} sets of ring signs, part {part} of {of}: lowest {low['level']:.5f} (walls {low['walls']}), highest {max(r['level'] for r in rows):.5f}; the flip rule on the same sets, lowest {min(r['exclude'][0] for r in rows):.5f}, positrons with the other sign {min(r['exclude'][1] for r in rows):.5f}", flush=True)
    save(name, rows)
