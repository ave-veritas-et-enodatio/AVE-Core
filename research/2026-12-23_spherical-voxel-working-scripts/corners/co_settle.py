"""Does a vacuum of half units settle on exclusion by itself? (question 156, Q1887 to Q1892)

Usage: co_settle.py box step mirror part of     one Kelvin voxel closed on itself, ends that share: all sets of wall signs (Q1887; part 0 to of - 1)
       co_settle.py ways step mirror set part of     the same, all ways to close for one set of wall signs, as a string like +++----  (Q1887, Q1890)
       co_settle.py uneven draw mirror set      the same with uneven seams (Q1892)
       co_settle.py adding seams mirror part of      connected pieces of the endless net (Q1888, Q1889)
       co_settle.py whole mirror part of price ...   the smallest whole foam (Q1891, and before the lines); four: one voxel by itself, three seams at a corner
One kind of particle and its opposite, two spins, pairs of any number, nothing turning. Unit: a pair. Energies for one corner.
Exclude: crossings turn the corner's part. The ends are then free, and a wall's sign is + or -.
Share:   crossings are plain and leave a footprint, never two of one sort (electron or positron, up or down) at one corner. A crossing one way counts i,
         the other way -i, so a wall with an even number of corners has + or -, and one with an odd number a quarter of a cycle, one way or the other.
Mirror:  1, a positron steps with the electron's sign; -1, with the other one, as a hole would among charges that share.
"""
import collections
import itertools
import sys

import numpy as np
import scipy.sparse as sp

from co_common import save

SIGMA = np.array([[[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]]])
FLIP = np.array([[0, 1], [-1, 0]])
FOUR = np.array([[1, 1, 1], [1, -1, -1], [-1, 1, -1], [-1, -1, 1]]) / np.sqrt(3)


def turned(way):
    """How a pair on a seam is made: turned half a turn about the seam."""
    return [np.tensordot(np.array(v) / np.linalg.norm(v), SIGMA, 1) @ FLIP for v in way]


# ---------------------------------------------------------------- the nets

class Net:
    def __init__(self, n, seams, way, walls=()):
        self.n, self.seams, self.way, self.turn, self.walls = n, seams, way, turned(way), list(walls)
        self.tips = [(v, v) for v in (np.array(w) / np.linalg.norm(w) for w in way)]          # the seam's way as it leaves its first corner and as it comes to its second
        tree, seen = [], {0}
        while len(seen) < n:                            # signs on these seams can be had from the corners
            e = next(e for e, (a, b) in enumerate(seams) if (a in seen) != (b in seen))
            tree.append(e)
            seen |= set(seams[e])
        self.free = [e for e in range(len(seams)) if e not in tree]

    def choices(self):
        for u in itertools.product((1, -1), repeat=len(self.free)):
            s = np.ones(len(self.seams), int)
            s[self.free] = u
            yield tuple(int(x) for x in s)

    def wall_signs(self, s, unit):
        """Product of the crossings round each wall; unit 1 for ends that exclude, i for ends that share."""
        return "".join("+" if np.prod([unit * s[e] if d > 0 else np.conj(unit * s[e]) for e, d in w]).real > 0 else "-" for w in self.walls)

    def sorted(self, unit):
        out = {}
        for s in self.choices():
            out.setdefault(self.wall_signs(s, unit), []).append(s)
        return out


def four():
    seams = list(itertools.combinations(range(4), 2))
    return Net(4, seams, [FOUR[b] - FOUR[a] for a, b in seams])


def whole():
    """Five corners, each joined to the four others, on a closed space: corners as unit quaternions, directions as seen from the corner."""
    q = [np.r_[1, 0, 0, 0]] + [np.r_[-.25, np.sqrt(15) / 4 * v] for v in FOUR]
    seams = list(itertools.combinations(range(5), 2))
    return Net(5, seams, [q[a][0] * q[b][1:] - q[b][0] * q[a][1:] - np.cross(q[a][1:], q[b][1:]) for a, b in seams])


STEPS = [np.array(d) for d in itertools.product((-1, 0, 1), repeat=3) if sorted(map(abs, d)) == [0, 1, 1]]


def corner(p):
    """Kelvin's foam, lengths in quarters of its cube: is this a corner?"""
    return sorted(x % 4 for x in p) in ([0, 1, 2], [0, 2, 3])


def near(p):
    return [tuple(int(x) for x in p + d) for d in STEPS if corner(p + d)]


def kelvin():
    """One voxel closed on itself: 6 corners, 12 seams, 7 walls."""
    def home(p):                                        # the same corner in one fixed place, up to steps of the lattice (2, 2, 2) and (4, 0, 0)
        return min(tuple(int(x) % 4 for x in np.array(p) + t) for t in ((0, 0, 0), (2, 2, 2)))
    places = sorted({home(p) for p in itertools.product(range(4), repeat=3) if corner(p)})
    seams, way, name = [], [], {}
    for i, p in enumerate(places):
        for d in STEPS:
            if corner(p + d):
                j = places.index(home(p + d))
                if (i, tuple(d)) < (j, tuple(-d)):
                    name[i, tuple(d)], name[j, tuple(-d)] = (len(seams), 1), (len(seams), -1)
                    seams.append((i, j)), way.append(d)
    walls = {}
    for i, p in enumerate(places):
        for path in itertools.chain(itertools.product(range(len(STEPS)), repeat=4)):
            around(i, np.array(p), [STEPS[k] for k in path], places, home, name, walls)
        for a, b in itertools.permutations(range(len(STEPS)), 2):         # a flat six-sided wall: a, b, b - a, and back
            around(i, np.array(p), [STEPS[a], STEPS[b], STEPS[b] - STEPS[a], -STEPS[a], -STEPS[b], STEPS[a] - STEPS[b]], places, home, name, walls)
    walls = sorted(walls.values(), key=lambda w: (len(w), sorted(e for e, _ in w)))
    assert (len(places), len(seams), [len(w) for w in walls]) == (6, 12, [4] * 3 + [6] * 4)
    net = Net(6, seams, way, walls)
    net.tips = bent(6, seams, way)
    return net


def bent(n, seams, way):
    """Straight seams meet at 90 and 120 degrees in Kelvin's foam. A real foam bends them a little, so that four meet at 109.47 degrees at every corner."""
    frame = []
    for c in range(n):
        out = np.array([np.array(v, float) * (1 if a == c else -1) for (a, b), v in zip(seams, way) for c_ in (a, b) if c_ == c])
        w, v = np.linalg.eigh(out.T @ out)
        frame.append(v / np.sqrt(w) @ v.T)
        x = out @ frame[c]
        x = x @ x.T / (x @ x.T)[0, 0]
        assert len(out) == 4 and np.allclose(x, 4 / 3 * np.eye(4) - 1 / 3)
    tips = [(frame[a] @ np.array(v), frame[b] @ np.array(v)) for (a, b), v in zip(seams, way)]
    return [tuple(x / np.linalg.norm(x) for x in t) for t in tips]


def around(i, p, path, places, home, name, walls):
    """If this closed walk goes round a wall, note its seams with the way each is crossed."""
    if np.any(sum(path)):
        return
    seen, out = [], []
    for d in path:
        if not corner(p + d) or tuple(p) in seen or (places.index(home(p)), tuple(d)) not in name:
            return
        seen.append(tuple(p))
        out.append(name[places.index(home(p)), tuple(d)])
        p = p + d
    walls.setdefault(tuple(sorted(e for e, _ in out)), out)


# ---------------------------------------------------------------- the two vacua

def exclude(net, s, step, pair, price, mirror=1):
    """Energy of the lowest state of free ends, and the least that one more end costs."""
    n = net.n
    h = np.diag(np.r_[np.repeat(price, 2), -np.repeat(price, 2)]).astype(complex)     # electrons, and the places that positrons leave
    for e, (a, b) in enumerate(net.seams):
        for f, t in ((0, -step[e]), (2 * n, mirror * step[e])):
            for i, j in ((a, b), (b, a)):
                h[f + 2 * j:f + 2 * j + 2, f + 2 * i:f + 2 * i + 2] += t * s[e] * np.eye(2)
        for i, j, sign in ((a, b, 1), (b, a, -1)):
            x = sign * s[e] * pair[e] * net.turn[e]
            h[2 * i:2 * i + 2, 2 * n + 2 * j:2 * n + 2 * j + 2] += x
            h[2 * n + 2 * j:2 * n + 2 * j + 2, 2 * i:2 * i + 2] += x.conj().T
    assert abs(h - h.conj().T).max() < 1e-12
    w = np.linalg.eigvalsh(h)
    return (w[w < 0].sum() + 2 * np.sum(price)) / n, np.abs(w).min()


class Share:
    """All states with as many electrons as positrons, never two of a sort at a corner. The moves are listed once; strengths and signs are filled in."""

    def __init__(self, net):
        self.net, n, N = net, net.n, 4 * net.n
        state = np.arange(1 << N, dtype=np.int64)
        many = [sum((state >> k & 1).astype(np.int8) for k in range(f, f + 2 * n)) for f in (0, 2 * n)]
        self.states = state[many[0] == many[1]]
        where = np.full(1 << N, -1, np.int32)
        where[self.states] = np.arange(len(self.states), dtype=np.int32)
        self.at = [sum((self.states >> k & 1).astype(np.int8) for k in (2 * c, 2 * c + 1, 2 * n + 2 * c, 2 * n + 2 * c + 1)) for c in range(n)]
        self.moves = []                                 # (ends that go, ends that come, seam, what)
        for e, (a, b) in enumerate(net.seams):
            for f, name in ((0, "electron"), (2 * n, "positron")):
                for k in (0, 1):
                    self.moves += [((f + 2 * a + k,), (f + 2 * b + k,), e, (name, 0, 0, 0)), ((f + 2 * b + k,), (f + 2 * a + k,), e, (name, 1, 0, 0))]
            for i, j in ((a, b), (b, a)):               # an electron at i and a positron at j, or both gone
                for k, l in itertools.product((0, 1), repeat=2):
                    if abs(net.turn[e][k, l]) > 1e-12:
                        both = (2 * i + k, 2 * n + 2 * j + l)
                        self.moves += [((), both, e, ("pair", 0, k, l)), (both, (), e, ("pair", 1, k, l))]
        place, code, many = [], [], []
        for lo in range(0, len(self.states), 100000):
            st, r, c, d = self.states[lo:lo + 100000], [], [], []
            for q, (gone, new, _, _) in enumerate(self.moves):
                ok = np.ones(len(st), bool)
                for k in gone:
                    ok &= st >> k & 1 == 1
                for k in new:
                    ok &= st >> k & 1 == 0
                r.append(np.flatnonzero(ok).astype(np.int32))
                c.append(where[st[ok] - sum(1 << k for k in gone) + sum(1 << k for k in new)])
                d.append(np.full(len(r[-1]), q, np.uint16))
            r = np.concatenate(r)
            o = np.argsort(r, kind="stable")
            place.append(np.concatenate(c)[o]), code.append(np.concatenate(d)[o]), many.append(np.bincount(r, minlength=len(st)))
        self.place, self.code = np.concatenate(place), np.concatenate(code)
        self.start = np.r_[0, np.cumsum(np.concatenate(many))].astype(np.int32)
        self.kind = np.complex64 if n > 5 else np.complex128

    def energy(self, s, step, pair, price, mirror=1):
        amp = np.zeros(len(self.moves), complex)
        for q, (_, _, e, (name, back, k, l)) in enumerate(self.moves):
            cross = 1j * s[e]
            amp[q] = {"electron": -step[e] * cross, "positron": -mirror * step[e] * cross, "pair": pair[e] * self.net.turn[e][k, l] * cross}[name]
            if back:
                amp[q] = np.conj(amp[q])
        H = sp.csr_matrix((np.conj(amp).astype(self.kind)[self.code], self.place, self.start), shape=(len(self.states),) * 2)     # read by rows, so conjugate
        still = sum(p * a for p, a in zip(price, self.at)).astype(np.float32 if self.kind == np.complex64 else float)
        return lowest(H, still, self.kind) / self.net.n


def lowest(H, still, kind, most=400, close=None):
    """Lanczos' way with three vectors. The level is off by the square of what is left over (close), divided by the next gap."""
    if H.shape[0] < 1000:
        return float(np.linalg.eigvalsh(H.toarray() + np.diag(still))[0])
    close = close or (1e-3 if kind == np.complex64 else 1e-6)
    rng = np.random.default_rng(5)
    v = (rng.normal(size=H.shape[0]) + 1j * rng.normal(size=H.shape[0])).astype(kind)
    v /= np.linalg.norm(v)
    old, a, b = np.zeros_like(v), [], []
    for k in range(most):
        u = H @ v
        u += still * v
        a.append(float(np.vdot(v, u).real))
        u -= a[-1] * v
        if b:
            u -= b[-1] * old
        b.append(float(np.linalg.norm(u)))
        if k > 15 and k % 4 == 0:
            e, x = np.linalg.eigh(np.diag(a) + np.diag(b[:-1], 1) + np.diag(b[:-1], -1))
            if b[-1] * abs(x[-1, 0]) < close:
                return float(e[0])
        old, v = v, (u / b[-1]).astype(kind)
    raise RuntimeError("no level found")


def even(net, step):
    """Seams all alike, the price of a light wave: the steps of a corner's seams added up."""
    many = np.bincount(np.ravel(net.seams), minlength=net.n)
    return np.full(len(net.seams), step), np.ones(len(net.seams)), step * many


# ---------------------------------------------------------------- the endless net, piece by piece

TURNS = [(p, np.array(g)) for p in itertools.permutations(range(3)) for g in itertools.product((1, -1), repeat=3)]


def shape(piece):
    """One name for all pieces that are alike up to a turn, a mirror and a shift."""
    pts = sorted({p for x in piece for p in x})
    bonds, best = [(pts.index(a), pts.index(b)) for a, b in piece], None
    for p, g in TURNS:
        q = np.array(pts)[:, p] * g
        q = [tuple(int(y) for y in x) for x in q - q.min(0)]
        name = tuple(sorted(tuple(sorted((q[a], q[b]))) for a, b in bonds))
        best = name if best is None or name < best else best
    return best


def connected(bonds):
    todo, seen = [bonds[0]], {bonds[0]}
    while todo:
        x = todo.pop()
        for y in bonds:
            if y not in seen and set(x) & set(y):
                seen.add(y)
                todo.append(y)
    return len(seen) == len(bonds)


def pieces(most):
    """For each number of seams: shape -> how many such pieces there are for each corner."""
    def norm(bonds):
        first = min(p for x in bonds for p in x)
        s = tuple(4 * (x // 4) for x in first)
        return frozenset(tuple(sorted(tuple(x - y for x, y in zip(p, s)) for p in b)) for b in bonds)
    homes = [p for p in itertools.product(range(4), repeat=3) if corner(p)]
    now, out = {norm([(h, q)]) for h in homes for q in near(np.array(h))}, []
    for size in range(1, most + 1):
        out.append({k: v / len(homes) for k, v in collections.Counter(shape(sorted(x)) for x in now).items()})
        if size < most:
            now = {norm(list(x) + [y]) for x in now for p in {p for b in x for p in b} for q in near(np.array(p)) for y in [tuple(sorted((p, q)))] if y not in x}
    return out


def as_net(name):
    pts = sorted({p for x in name for p in x})
    seams = [(pts.index(a), pts.index(b)) for a, b in name]
    way = [np.subtract(b, a) for a, b in name]
    walls = []
    if len(pts) == len(name) and len(name) >= 4:        # one closed ring in it: the seams that are left when loose ends are cut off
        left = list(range(len(name)))
        while True:
            many = np.bincount([c for e in left for c in seams[e]], minlength=len(pts))
            keep = [e for e in left if min(many[c] for c in seams[e]) > 1]
            if keep == left:
                break
            left = keep
        at, ring, rest = seams[left[0]][0], [], left[:]
        while rest:
            e = next(e for e in rest if at in seams[e])
            ring.append((e, 1 if seams[e][0] == at else -1))
            at = seams[e][1] if seams[e][0] == at else seams[e][0]
            rest.remove(e)
        walls = [ring]
    return Net(len(pts), seams, way, walls)


if __name__ == "__main__":
    what, arg = sys.argv[1], sys.argv[2:]
    name = f"settle_{'_'.join(sys.argv[1:])}.json".replace("+", "p").replace("---", "mmm")
    if what in ("box", "ways", "uneven"):
        net = kelvin()
        table, by = Share(net), net.sorted(1j)
        if what == "uneven":
            draw, mirror, sets = int(arg[0]), int(arg[1]), arg[2:]
            rng = np.random.default_rng([156, draw])
            step, pair = .75 * rng.uniform(.7, 1.3, 12), rng.uniform(.7, 1.3, 12)
            price = np.array([sum(step[e] for e, x in enumerate(net.seams) for c in x if c == k) for k in range(6)])
            todo = [(k, w) for k in sets for w in range(8)]
        else:
            mirror, part, of = int(arg[1]), int(arg[-2]), int(arg[-1])
            step, pair, price = even(net, float(arg[0]))
            todo = [(k, w) for k in sorted(by) for w in (0, 5)] if what == "box" else [(arg[2], w) for w in range(8)]
            todo = todo[part::of]
        free = {k: [exclude(net, s, step, pair, price)[0] for s in v] for k, v in net.sorted(1).items()}
        best = min(free, key=lambda k: np.mean(free[k]))
        print(f"exclude: walls {best}, {np.mean(free[best]):.4f} (mean over {len(free[best])} ways to close, {min(free[best]):.4f} to {max(free[best]):.4f})", flush=True)
        rows = []
        for k, w in todo:
            E = table.energy(by[k][w], step, pair, price, mirror)
            rows.append(dict(walls=k, way=w, share=E))
            print(f"share: walls {k}, way {w}, positrons step {mirror:+d}: {E:.4f}", flush=True)
        save(name, dict(step=list(step), pair=list(pair), price=list(price), mirror=mirror, exclude=dict(walls=best, each=free[best]), rows=rows))
    elif what == "adding":
        most, mirror, part, of = map(int, arg)
        rows = []
        for k, (piece, many) in enumerate(x for size in pieces(most) for x in sorted(size.items())):
            if k % of != part:
                continue
            net = as_net(piece)
            step, pair, _ = even(net, .75)
            price = np.full(net.n, 3.)                  # the price of the endless net, not that of the piece
            got = {}
            table = Share(net)
            for (signs, s), (_, t) in zip(sorted((a, b[0]) for a, b in net.sorted(1j).items()), sorted((a, b[0]) for a, b in net.sorted(1).items())):
                got[signs] = dict(share=table.energy(s, step, pair, price, mirror) * net.n, exclude=exclude(net, t, step, pair, price)[0] * net.n)
            rows.append(dict(piece=piece, many=many, seams=len(piece), corners=net.n, energy=got))
            print(len(piece), "seams,", net.n, "corners,", round(many, 3), "a corner:", {a: {b: round(float(c), 6) for b, c in x.items()} for a, x in got.items()}, flush=True)
        save(name, rows)
    else:
        net, mirror, part, of = whole() if what == "whole" else four(), int(arg[0]), int(arg[1]), int(arg[2])
        table, rows = Share(net), []
        for x in map(float, arg[3:]):
            step, pair, light = even(net, .75)
            price = np.full(net.n, x)
            E = min(exclude(net, s, step, pair, price)[0] for s in net.choices())
            got = [table.energy(s, step, pair, price, mirror) for s in list(net.choices())[part::of]]
            rows.append(dict(price=x, light=float(light[0]), exclude=E, share=min(got), share_worst=max(got)))
            print(f"{what}, price {x:g} (light at {light[0]:g}), positrons step {mirror:+d}: exclude {E:.4f}, share {min(got):.4f} (to {max(got):.4f}); excluding lies lower by {min(got) - E:.4f}", flush=True)
        save(name, rows)
