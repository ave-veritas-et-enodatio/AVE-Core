"""Rows without exclusion: what gets light where the vacuum breaks up, and is it an electron? (Added after section 9CU, on a remark by the thread
"Test phase handover in foam swaps", whose row-end/re_brink.py lets the pattern differ from cell to cell.)

Two ways round exclusion. Left or right: walls treat their two sides alike, a step counts a quarter turn, and every wall has a sign s, +1 for one
way and -1 for the other. Heads: steps are plain, every wall has a head and a tail, and s says which way it points; only the pairs feel it.
On a voxel sit four numbers: a loose end, two states of its half unit, and a missing opposite end, two states. The table at price E is E + H, with
H = - sum over walls of (move from i to j) + its reverse, and with Q = n.sigma i sigma_y
    move = strength * wave * s [[i, Q], [Q+, -i]]   (left or right)        strength * wave * (1 + s [[0, Q], [Q+, 0]])   (heads)
The vacuum holds as long as E + H has no level under nought. Left or right: it breaks up at the latest at the largest value, over all states u, of
the sum over walls of s g(u). For a given state the best s of every wall is known at once, for given signs the best state is the lowest level: in
turns these two only go up. Then the wave is followed, then single walls are turned round. By hand: g is at most twice |P(n) u_i|^2 + |P(-n) u_j|^2
with P(n) one half of 1 + n.Gamma and three Gamma that turn over against each other, so where a voxel's walls balance the price is at most the sum
of its walls' strengths, whatever the pattern. On Kelvin's foam that is 14, the price at which the electron with exclusion is light.

search   Kelvin's foam, a box of 16 voxels, walls alike and by area
uneven   ten foams without order of 16 voxels (those of row-end/), the same; usage: sm_box.py uneven <first> <last>
order    all 8,192 patterns that repeat in every cell of Kelvin's foam: where two states are alike and have a partner, their speeds and their magnet;
         usage: sm_box.py order <alike|area>
larger   patterns in the box of 16 that end with two states alike: the same
heads    walls with heads, 1,500 of the 16,384 patterns that repeat in every cell: the same; usage: sm_box.py heads <alike|area>
field    the magnet by brute force: a sheet of 14 x 14 cells in a real field, without exclusion (the first pattern of `order`) and with it
sm_box.py <part> > out/<part>.txt       half a minute to two minutes each"""
import itertools
import sys
from pathlib import Path

import numpy as np
from scipy.optimize import minimize

from sm_common import IY, SIGMA

SORT = np.array([1., 1, -1, -1])                                                 # a loose end counts plus, a missing opposite end minus


def kelvin(m, area=False):
    """m x m x m cells of Kelvin's foam, two voxels in each: walls (i, j), ways, strengths, side, voxels"""
    ends, way, t = [], [], []
    at = lambda c, a: 2 * int(np.ravel_multi_index(np.mod(c, m), (m,) * 3)) + a
    for c in itertools.product(range(m), repeat=3):
        for d in itertools.product((0, 1), repeat=3):
            ends.append((at(c, 0), at(np.add(c, d) - 1, 1))); way.append(np.array(d) - .5); t.append(3 * np.sqrt(3) / 2)
        for a, d in itertools.product((0, 1), np.eye(3, dtype=int)):
            ends.append((at(c, a), at(np.add(c, d), a))); way.append(d); t.append(1.)
    t = np.array(t)
    return np.array(ends), np.array(way, float), t / t.mean() if area else np.ones(len(t)), float(m), 2 * m ** 3


class Box:
    def __init__(self, ends, way, strength, side, voxels, heads=False):
        self.i, self.j = np.asarray(ends).T
        self.way, self.t, self.side, self.n, self.walls = np.asarray(way), strength, side, voxels, len(strength)
        n = self.way / np.linalg.norm(self.way, axis=1)[:, None]
        Q, one = np.einsum("wa,axy->wxy", n, SIGMA) @ IY, np.eye(2)
        i, back = np.tile((0j if heads else 1j) * one, (self.walls, 1, 1)), Q.conj().transpose(0, 2, 1)
        self.plain, self.turn = np.eye(4) * heads, np.block([[i, Q], [back, -i]])
        most = np.zeros((voxels, 4, 4), complex)
        for v, out in ((self.i, n), (self.j, -n)):
            Q = np.einsum("wa,axy->wxy", out, SIGMA) @ IY
            np.add.at(most, v, strength[:, None, None] * np.block([[np.tile(one, (self.walls, 1, 1)), -1j * Q], [1j * Q.conj().transpose(0, 2, 1), np.tile(one, (self.walls, 1, 1))]]))
        self.at_most = np.linalg.eigvalsh(most)[:, -1].max()

    def moves(self, s, k, *along):
        """for every wall its move at wave k, or the slope of that along the axes given"""
        f = self.t * np.exp(-1j * self.way @ k)
        for a in along:
            f = f * -1j * self.way[:, a]
        return f[:, None, None] * (self.plain + s[:, None, None] * self.turn)

    def H(self, s, k, *along):
        h, x = np.zeros((self.n, self.n, 4, 4), complex), self.moves(s, k, *along)
        np.add.at(h, (self.j, self.i), x)
        np.add.at(h, (self.i, self.j), x.conj().transpose(0, 2, 1))
        return -h.transpose(0, 2, 1, 3).reshape(4 * self.n, -1)

    def least(self, s, k):
        w, v = np.linalg.eigh(self.H(s, k))
        return -w[0], v[:, 0].reshape(self.n, 4)

    def follow(self, s, k):
        """the wave nearby at which these signs break up first"""
        def f(q):
            p, u = self.least(s, q)
            g = np.einsum("wx,wxy,wy->w", u[self.j].conj(), self.moves(s, q), u[self.i])
            return -p, -(2 * (-1j * g).real) @ self.way
        r = minimize(f, k, jac=True, method="BFGS", options=dict(maxiter=60, gtol=1e-9))
        return (-r.fun, r.x) if -r.fun > self.least(s, k)[0] else (self.least(s, k)[0], k)

    def climb(self, rng, s=None):
        """left or right only"""
        k = rng.uniform(-np.pi, np.pi, 3) / self.side
        s = rng.choice((-1., 1.), self.walls) if s is None else s
        now = -np.inf
        while True:
            p, u = self.least(s, k)
            while True:                                                         # signs and state in turns
                g = np.einsum("wx,wxy,wy->w", u[self.j].conj(), self.moves(s, k), u[self.i]).real
                new = np.where(g >= 0, s, -s)
                q, v = self.least(new, k)
                if q <= p + 1e-10:
                    break
                p, s, u = q, new, v
            p, k = self.follow(s, k)
            p, s = self.single(p, s, k)
            if p < now + 1e-9:
                return now, s, k
            now = p

    def single(self, p, s, k):
        """turn single walls round as long as that helps, those first that promise most (to second order)"""
        while True:
            w, v = np.linalg.eigh(self.H(s, k))
            v, x = v.reshape(self.n, 4, -1), -self.moves(s, k)
            to = np.einsum("wx,wxy,wym->wm", v[self.j, :, 0].conj(), x, v[self.i]) + np.einsum("wx,wyx,wym->wm", v[self.i, :, 0].conj(), x.conj(), v[self.j])
            promise = 2 * to[:, 0].real + (4 * np.abs(to[:, 1:]) ** 2 / (w[1:] - w[0] + 1e-9)).sum(1)
            for a in np.argsort(-promise)[:12]:
                t = s.copy()
                t[a] *= -1
                q = -np.linalg.eigvalsh(self.H(t, k))[0]
                if q > p + 1e-9:
                    p, s = q, t
                    break
            else:
                return p, s

    def levels(self, s, k, E):
        """levels of the ends and of the opposite ends at price E"""
        low, sort = np.linalg.cholesky(E * np.eye(4 * self.n) + self.H(s, k)), np.tile(SORT, self.n)
        w = np.linalg.eigvalsh(low.conj().T @ (sort[:, None] * low))
        return np.sort(w[w > 0]), np.sort(-w[w < 0])

    def slow(self, s, k):
        """Where the vacuum breaks up in two states u at once: level squared = (gap + A p p + e B.K) / Z for a slow end, by second order in the
        momentum p = k - eA. None if there are not two states, or no partner for them."""
        H = self.H(s, k)
        w, v = np.linalg.eigh(H)
        u, rest, sort = v[:, :2], v[:, 2:], np.tile(SORT, self.n)[:, None]
        if w[1] - w[0] > 1e-6 or w[2] - w[1] < 1e-3 or np.abs(u.conj().T @ (sort * u)).max() > 1e-4:
            return None
        G = rest @ ((1 / (w[2:] - w[0]))[:, None] * rest.conj().T)
        D = [self.H(s, k, a) for a in range(3)]
        T = np.array([[-u.conj().T @ D[a] @ G @ D[b] @ u for b in range(3)] for a in range(3)])
        A = np.array([[np.trace(u.conj().T @ self.H(s, k, a, b) @ u + T[a, b] + T[b, a]).real / 4 for b in range(3)] for a in range(3)])
        K = np.array([[np.trace(.5j * (T[a, b] - T[b, a]) @ x).real / 2 for x in SIGMA] for a, b in ((1, 2), (2, 0), (0, 1))])
        return A, K, np.trace(u.conj().T @ (sort * (G @ (sort * u)))).real / 2

    def magnet(self, s, k):
        """the three speeds, and the magnet's three sizes along its own axes. An electron has K = A for a field along any axis: 2, 2, 2"""
        got = self.slow(s, k)
        if got is None or np.linalg.eigvalsh(got[0])[0] <= 0:
            return None
        A, K, Z = got
        level = np.linalg.cholesky(np.linalg.det(A) * np.linalg.inv(A))         # what the turning in a field along n costs: |level+ n|
        return np.sqrt(np.linalg.eigvalsh(A) / Z), 2 * np.linalg.svd(np.linalg.solve(level, K))[1]


def show(name, box, climbs, seed):
    rng, found, second, share = np.random.default_rng(seed), [], [], []
    for _ in range(climbs):
        p, s, k = box.climb(rng)
        e, _ = box.levels(s, k, p + 1e-3)
        found.append(p); second.append(e[1]); share.append((np.abs(box.least(s, k)[1][:, 2:]) ** 2).sum())
    found = np.array(found)
    top = int(np.argmax(found))
    print("%s: at most %.2f by hand. %d climbs: the vacuum breaks up at %.4f at the latest (found %d times), median %.3f. A thousandth above: second state %.2f, over all climbs %.2f at the least; missing opposite ends are %.3f of the light state" % (
        name, box.at_most, climbs, found[top], (found > found[top] - 1e-4).sum(), np.median(found), second[top], min(second), share[top]), flush=True)


def kinds(rows, heading):
    print(heading)
    seen = {}
    for p, speeds, sizes in rows:
        key = (round(float(p), 3), tuple(np.round(speeds, 2).tolist()), tuple(np.round(sizes, 2).tolist()))
        seen[key] = seen.get(key, 0) + 1
    for key in sorted(seen, reverse=True):
        print("   breaks up at %.3f, speeds %s, magnet %s: %d" % (*key, seen[key]))
    print("   largest magnet %.3f, largest across that axis %.3f, least spread of the speeds %.2f" % (
        max(r[2][0] for r in rows), max(r[2][1] for r in rows), min(r[1][2] / r[1][0] for r in rows)), flush=True)


def part_search():
    for area in (False, True):
        show("Kelvin's foam, 16 voxels, walls %s" % ("by area" if area else "alike"), Box(*kelvin(2, area)), 200, 11)


def part_uneven(first="0", last="9"):
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "row-end"))
    import re_common as re
    for seed in range(int(first), int(last) + 1):
        f = re.foam(seed)
        for area in (False, True):
            show("foam %d without order, walls %s" % (seed, "by area" if area else "alike"), Box(f.ends, f.way, f.area / f.area.mean() if area else np.ones(f.nw), f.side, f.n), 60, seed)


def part_order(walls):
    signs = np.array([(1.,) + x for x in itertools.product((1., -1.), repeat=13)])
    waves = np.r_[np.array(list(itertools.product((0, .5, 1, 1.5), repeat=3))) * np.pi, np.random.default_rng(1).uniform(0, 2 * np.pi, (36, 3))]
    box = Box(*kelvin(1, walls == "area"))
    one = np.array([[box.H(np.eye(14)[a], k) for a in range(14)] for k in waves])
    price = np.concatenate([-np.linalg.eigvalsh(np.einsum("pa,kaxy->pkxy", part, one))[..., 0] for part in np.array_split(signs, 16)])
    rows, tops = [], []
    for s, p in zip(signs, price):
        best = max((box.follow(s, waves[a] + 1e-3) for a in np.argsort(-p)[:2]), key=lambda b: b[0])
        got = box.magnet(s, best[1])
        tops.append(best[0])
        if got:
            rows.append((best[0], *got))
    kinds(rows, "walls %s: of %d patterns %d have two states alike and a partner where they break up. (The first of all breaks up at %.4f)" % (walls, len(signs), len(rows), max(tops)))


def part_heads(walls):
    box, rng = Box(*kelvin(1, walls == "area"), heads=True), np.random.default_rng(4)
    signs = np.array(list(itertools.product((1., -1.), repeat=14)))[rng.permutation(1 << 14)[:1500]]
    waves = np.r_[np.array(list(itertools.product((0, 1.), repeat=3))) * np.pi, rng.uniform(0, 2 * np.pi, (24, 3))]
    rows, tops = [], []
    for s in signs:
        price = [-np.linalg.eigvalsh(box.H(s, k))[0] for k in waves]
        best = max((box.follow(s, waves[a] + 1e-4) for a in np.argsort(price)[::-1][:2]), key=lambda b: b[0])
        whole = np.round(best[1] / np.pi) * np.pi
        got = box.magnet(s, whole if np.abs(whole - best[1]).max() < 1e-2 else best[1])
        tops.append(best[0])
        if got:
            rows.append((best[0], *got))
    sizes = np.array([r[2] for r in rows])
    print("walls %s with heads: %d patterns break up between %.3f and %.3f, %d of them with two states alike and a partner, from %.3f on. Magnet: under 0.001 in %d, largest %.3f, largest across that axis %.3f" % (
        walls, len(signs), min(tops), max(tops), len(rows), min(r[0] for r in rows), (sizes[:, 0] < 1e-3).sum(), sizes[:, 0].max(), sizes[:, 1].max()))


def part_larger():
    for area in (False, True):
        box, rng, rows, no = Box(*kelvin(2, area)), np.random.default_rng(3), [], 0
        for c in range(400):
            s = None
            if c % 2:                                                           # a pattern of one cell with up to eleven walls turned round
                s = np.tile(rng.choice((-1., 1.), 14), 8)
                s[rng.permutation(112)[:rng.integers(0, 12)]] *= -1
            p, s, k = box.climb(rng, s)
            got = box.magnet(s, k)
            rows += [(p, *got)] if got else []
        kinds(rows, "walls %s: of 400 climbs in the box of 16 voxels %d end with two states alike and a partner" % ("by area" if area else "alike", len(rows)))


def sheet(turn, strength, k, side):
    """sum over walls of turn and its reverse on side x side cells, one cell thick along the field, one quantum of flux through the whole sheet"""
    ends, way, _, _, _ = kelvin(1)
    field, half = 2 * np.pi / side ** 2, np.array([[0, 0, 0], [.5, .5, .5]])
    at = lambda c, a: 2 * ((c[0] % side) * side + c[1] % side) + a
    M = np.zeros((2 * side ** 2, 2 * side ** 2, 4, 4), complex)
    for c in itertools.product(range(side), range(side), (0,)):
        for (a, b), d, t, x in zip(ends, way, strength, turn):
            here = np.array(c) + half[a]
            to = np.floor(here + d - half[b] + 1e-9).astype(int)
            wave = k @ d + field * (here[0] + d[0] / 2) * d[1] - field * side * (to[0] // side) * (here[1] + d[1])
            M[at(to, b), at(c, a)] += t * np.exp(-1j * wave) * x
    M = M.transpose(0, 2, 1, 3).reshape(8 * side ** 2, -1)
    return M + M.conj().T, field


def part_field(side=14, gap=1e-3):
    box = Box(*kelvin(1, True))
    s = np.array([1, -1, -1, 1, -1, 1, 1, -1, -1, -1, 1, 1, 1, -1.])
    price, k = box.follow(s, np.pi * np.ones(3) + 1e-3)
    A, K, Z = box.slow(s, k)
    M, field = sheet(box.turn, s * box.t, k, side)
    sort = np.tile(SORT, 2 * side ** 2)[:, None]
    low = np.linalg.cholesky((price + gap) * np.eye(len(M)) - M)
    e = np.linalg.eigvalsh(low.conj().T @ (sort * low))
    flat, tilt = np.sqrt(np.linalg.det(A[:2, :2])), np.linalg.norm(K[2])
    print("no exclusion, breaks up at %.4f, field along z: levels squared over field %s | from the magnet %.3f by second order: %s" % (
        price, np.round(np.sort(e[e > 0])[:4] ** 2 / field, 3), 2 * tilt / flat, np.round(sorted((gap / field + flat * n + x) / Z for n in (1, 3) for x in (tilt, -tilt)), 3)), flush=True)
    n = box.way / np.linalg.norm(box.way, axis=1)[:, None]
    Q, one = np.einsum("wa,axy->wxy", n, SIGMA), np.tile(np.eye(2), (14, 1, 1))
    M, field = sheet(np.block([[-one, Q], [-Q, one]]), box.t, np.zeros(3), side)
    e = np.sort(np.abs(np.linalg.eigvalsh(14 * np.diag(sort[:, 0]) + M)))
    speed = box.t @ (box.way[:, 0] * n[:, 0])
    print("with exclusion, light at 14, field along z: levels squared over field and speed squared %s | a magnet of 2 asks for 0, 0, 2, 2, 2, 2, 4, 4" % np.round(e[:8] ** 2 / field / speed ** 2, 3))


if __name__ == "__main__":
    {"search": part_search, "uneven": part_uneven, "order": part_order, "larger": part_larger, "heads": part_heads, "field": part_field}[sys.argv[1]](*sys.argv[2:])
