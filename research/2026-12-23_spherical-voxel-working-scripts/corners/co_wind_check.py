"""After the independent check of question 157k (its points R2, R6 and R8), tried again with sums of my own.

Usage: co_wind_check.py tilt                 how far two ports of a corner stop short of right angles if turning costs something or a crossing loses strength by turning; by hand, and by numbers (R2)
       co_wind_check.py two net              electrons and positrons with ring signs of their own (a turn of their own at each port, a full turn apart or not): the lowest level of free ends that
                                             exclude over all sets of signs, against one set for both. net: four, ports4 or whole (R8)
       co_wind_check.py own net start seed   no half unit at a corner: an end that crosses at a port turns its own half unit once for each lit seam that stands before this one at the corner. A full
                                             turn there is the exact rule. All these turns are dials, let go from start degrees about axes by lot; one kind in full. net: four or ports4 (R6)
       co_wind_check.py table                all of it in words
Unit: a pair, 1,769 J at a voxel distance of 3.5e-29 m. A corner, one kind, step 0.75, price 3.
"""
import itertools
import sys
from concurrent.futures import ProcessPoolExecutor

import numpy as np
import scipy.sparse as sp
from scipy.optimize import minimize, minimize_scalar
from scipy.sparse.linalg import LinearOperator, eigsh

from co_angle import NETS
from co_common import OUT, load, save
from co_settle import SIGMA, even, exclude

SEAMS = np.array([(1, 1, 1), (1, -1, -1), (-1, 1, -1), (-1, -1, 1)]) / np.sqrt(3)


# ---------------------------------------------------------------- a port that costs something to turn

def turned(deg, axes=SEAMS):
    """What an end does to half a unit at each of the four ports: four numbers whose squares add up to one."""
    x = np.radians(deg) / 2
    return np.c_[np.full(4, np.cos(x)), np.sin(x) * axes]


def times(p, q):
    return np.r_[p[0] * q[0] - p[1:] @ q[1:], p[0] * q[1:] + q[0] * p[1:] + np.cross(p[1:], q[1:])]


def trade(v):
    """Two ends at a corner change places by three ports: what the half unit goes through, as an angle whose cosine is what the trade counts (180 is a plain minus)."""
    back = v * [1, -1, -1, -1]
    p = v[0]
    for q in (back[1], v[2], back[0], v[1], back[2]):                               # out by one port, in by the next, each of the three passed once each way
        p = times(q, p)
    return float(np.degrees(np.arccos(np.clip(p[0], -1, 1))))


def tilt():
    rows = []
    for name, cost, strength in (("costs", lambda d, c: 4 * c * (1 - np.cos(np.radians(d) / 2)), lambda d, c: 1.),
                                 ("loses", lambda d, c: 0., lambda d, c: 1 - c * (1 - np.cos(np.radians(d))) / 2)):
        for c in (.004, .04, .08, .16, .32) if name == "costs" else (.05, .1, .2):                          # cost in pulls of one port; share of strength lost by half a turn
            got = minimize_scalar(lambda d: cost(d, c) - strength(d, c) * np.linalg.svd(turned(d), compute_uv=False).sum(), bounds=(60, 150), method="bounded", options=dict(xatol=1e-9))
            v = turned(got.x)
            rows.append(dict(what=name, much=c, degrees=float(got.x), overlap=float(v[0] @ v[1]), apart=float(np.degrees(2 * np.arccos(v[0] @ v[1]))), trade=trade(v)))
            print(rows[-1])
    save("wind_check_tilt.json", rows)


# ---------------------------------------------------------------- two sets of ring signs

def lots(job):
    """The lowest level among many sets of signs: for each seam one for electrons' steps, one for positrons' steps, one each for the pairs (electron at its first or its second corner)."""
    name, first, many = job
    net = NETS[name]()
    n, (step, pair, _), price = net.n, even(net, .75), np.full(net.n, 3.)
    parts = np.zeros((4, len(net.seams), 4 * n, 4 * n), complex)
    for e, (a, b) in enumerate(net.seams):
        A, B, C, D = (slice(o + 2 * c, o + 2 * c + 2) for o, c in ((0, a), (0, b), (2 * n, a), (2 * n, b)))
        for which, i, j, m in ((0, B, A, -step[e] * np.eye(2)), (1, D, C, step[e] * np.eye(2)), (2, A, D, pair[e] * net.turn[e]), (3, B, C, -pair[e] * net.turn[e])):
            parts[which, e, i, j] = m
            parts[which, e, j, i] = np.conj(m).T
    tree, seen = [], {0}
    while len(tree) < n - 1:                                                        # the signs that only name a corner's state anew are left at plus
        e = next(e for e, (a, b) in enumerate(net.seams) if (a in seen) != (b in seen))
        tree.append(e)
        seen |= set(net.seams[e])
    free = [(0, e) for e in range(len(net.seams)) if e not in tree] + [(1, e) for e in range(len(net.seams)) if e not in tree] + [(2, e) for e in range(len(net.seams)) if e != tree[0]]
    best, still = (9., None), np.diag(np.r_[np.repeat(price, 2), -np.repeat(price, 2)])
    for lo in range(first, min(first + many, 1 << len(free)), 4096):
        code = np.arange(lo, min(lo + 4096, first + many, 1 << len(free)))
        s = np.ones((len(code), 4, len(net.seams)))
        for bit, (which, e) in enumerate(free):
            s[:, which, e] = 1 - 2. * (code >> bit & 1)
        s[:, 3] = s[:, 0] * s[:, 1] * s[:, 2]                                       # a turn is the port's: the fourth sign follows from the other three
        h = still + np.tensordot(s.reshape(len(code), -1), parts.reshape(-1, 4 * n, 4 * n), 1)
        w = np.linalg.eigvalsh(h)
        level = (np.where(w < 0, w, 0).sum(1) + 2 * price.sum()) / n
        i = int(level.argmin())
        if level[i] < best[0] - 1e-12:
            best = float(level[i]), s[i].tolist()
    return best, len(free)


def two(name):
    net = NETS[name]()
    (step, pair, _), price = even(net, .75), np.full(net.n, 3.)
    one = min(exclude(net, u, step, pair, price)[0] for u in net.choices())
    bits = 3 * len(net.seams) - 2 * net.n + 1
    many = max(1 << bits - 6, 1 << 12)
    with ProcessPoolExecutor(3) as pool:
        got = list(pool.map(lots, [(name, i, many) for i in range(0, 1 << bits, many)]))
    assert got[0][1] == bits
    level, signs = min(x[0] for x in got)
    print(name, "one set of signs", round(float(one), 5), "two sets", round(level, 5), "of", 1 << bits)
    save(f"wind_check_two_{name}.json", dict(net=name, one=float(one), two=level, sets=1 << bits, signs=signs))


# ---------------------------------------------------------------- no half unit at a corner

class Own:
    """One kind in full, ends and lit seams: at each corner two ends count a minus for a trade, between corners nothing. What a crossing does to the end's own half unit is a table for each
    pattern of the seams before it, at the corner it leaves and at the one it comes to."""

    def __init__(self, name, step=.75):
        self.net = net = NETS[name]()
        n, E = net.n, len(net.seams)
        (self.step, self.pair, _), price = even(net, step), np.full(n, 3.)
        ends = np.arange(1 << 4 * n, dtype=np.int64)
        many = sum((1 if k % 4 < 2 else -1) * (ends >> k & 1).astype(np.int8) for k in range(4 * n))
        ends = ends[many == 0]
        parity = sum((np.bitwise_count(ends >> 4 * c & 15).astype(np.int64) & 1) << c for c in range(n))
        lit = np.arange(1 << E, dtype=np.int64)
        shut = sum((sum((lit >> e & 1) for e, s in enumerate(net.seams) if c in s) & 1) << c for c in range(n))
        self.states = np.sort(np.concatenate([ends[parity == p][:, None] + (lit[shut == p][None] << 4 * n) for p in np.unique(parity)], axis=None))
        st, N = self.states, len(self.states)
        self.still = sum((st >> k & 1) * price[k // 4] for k in range(4 * n)).astype(np.float32)
        self.row = [[e for e, s in enumerate(net.seams) if c in s] for c in range(n)]                      # the seams of a corner, in their order
        self.pairs = [(c, i, j) for c in range(n) for i in range(len(self.row[c])) for j in range(i)]     # a dial: at corner c, crossing seam i, lit seam j before it
        self.items = []
        for e, (a, b) in enumerate(net.seams):
            before = [self.row[c][: self.row[c].index(e)] for c in (a, b)]
            pa, pb = (sum(((st >> 4 * n + z & 1) << i for i, z in enumerate(x)), 0 * st) for x in before)
            # which of four moves, the two states' numbers k (at a) and l (at b), the mode at a and at b, does the end at a come (or go)?
            for what, moda, modb, come_a, come_b in ((0, 0, 0, 0, 1), (1, 2, 2, 0, 1), (2, 0, 2, 1, 1), (3, 2, 0, 1, 1)):
                for k, l in itertools.product((0, 1), repeat=2):
                    x, y = 4 * a + moda + k, 4 * b + modb + l
                    i = np.flatnonzero((st >> x & 1 == 1 - come_a) & (st >> y & 1 == 1 - come_b))
                    s = st[i]
                    low = lambda z: s & ((1 << z) - (1 << 4 * (z // 4)))                                  # the modes before it at the same corner
                    sign = 1 - 2. * ((np.bitwise_count(low(x)) + np.bitwise_count(low(y))) & 1)
                    to = np.searchsorted(st, s ^ (1 << x) ^ (1 << y) ^ (1 << 4 * n + e))
                    self.items.append((e, what, k, l, to.astype(np.int32), i.astype(np.int32), sign.astype(np.float32), pa[i].astype(np.int16), pb[i].astype(np.int16)))
        rows, cols = (np.concatenate([x[c] for x in self.items]) for c in (4, 5))
        self.order = np.lexsort((cols, rows))
        self.cols, self.ptr = cols[self.order], np.r_[0, np.cumsum(np.bincount(rows, minlength=N))]
        self.n_states = N

    def tables(self, dials):
        """For each seam and each pattern before it: the end's own turn at its first and at its second corner."""
        R = {}
        for (c, i, j), v in zip(self.pairs, dials.reshape(-1, 3)):
            x = np.linalg.norm(v)
            R[c, i, j] = np.cos(x / 2) * np.eye(2) - 1j * np.sin(x / 2) * np.tensordot(v / max(x, 1e-300), SIGMA, 1)
        out = []
        for e, s in enumerate(self.net.seams):
            sides = []
            for c in s:
                i = self.row[c].index(e)
                V = np.array([np.eye(2, dtype=complex)] * (1 << i))
                for p in range(1 << i):
                    for j in range(i):
                        if p >> j & 1:
                            V[p] = V[p] @ R[c, i, j]
                sides.append(V)
            out.append(sides)
        return out

    def moves(self, dials):
        """The strength of each move by seam, kind of move and pattern: [e][what][pattern at a, pattern at b, k, l]."""
        out = []
        for e, (Va, Vb) in enumerate(self.tables(dials)):
            X, t = self.net.turn[e] * self.pair[e], self.step[e]
            hop = 1j * t * np.einsum("bsl,ask->abkl", Vb.conj(), Va)
            out.append((hop, hop, 1j * np.einsum("ask,st,btl->abkl", Va.conj(), X, Vb.conj()), 1j * np.einsum("bsl,st,atk->abkl", Vb.conj(), X, Va.conj())))
        return out

    def level(self, dials, first=None, tol=1e-5):
        T = self.moves(dials)
        data = np.concatenate([T[e][w][pa, pb, k, l] * sign for e, w, k, l, _, _, sign, pa, pb in self.items]).astype(np.complex64)[self.order]
        F = sp.csr_matrix((data, self.cols, self.ptr), shape=(self.n_states,) * 2)
        G = F.conj().T.tocsr()
        first = np.random.default_rng(157).normal(size=self.n_states) / (1 + self.still) if first is None else first
        E, x = eigsh(LinearOperator((self.n_states,) * 2, lambda v: self.still * v.ravel() + F @ v.ravel() + G @ v.ravel(), dtype=np.complex64), k=1, which="SA", v0=first.astype(np.complex64), tol=tol, ncv=16)
        x = x[:, 0]
        see = [[np.zeros_like(t) for t in row] for row in T]                        # what each move brings, to be met by its strength
        for e, w, k, l, to, i, sign, pa, pb in self.items:
            m = see[e][w].shape[1]
            z = x[to].conj() * x[i] * sign
            see[e][w][:, :, k, l] += (np.bincount(pa * m + pb, z.real, see[e][w].shape[0] * m) + 1j * np.bincount(pa * m + pb, z.imag, see[e][w].shape[0] * m)).reshape(-1, m)
        return float(E[0]) / self.net.n, x, see

    def bring(self, dials, see):
        return sum(2 * float(np.sum(t * s).real) for row, seen in zip(self.moves(dials), see) for t, s in zip(row, seen)) / self.net.n


def own(name, start, seed, rounds=60):
    net = Own(name)
    (step, pair, _), price = even(net.net, .75), np.full(net.net.n, 3.)
    rule = min(exclude(net.net, u, step, pair, price)[0] for u in net.net.choices())
    rng = np.random.default_rng([157, 26, seed])
    axes = rng.normal(size=(len(net.pairs), 3))
    axes /= np.linalg.norm(axes, axis=1)[:, None]
    full = net.level(2 * np.pi * axes)[0]
    print(name, net.n_states, "states; exact rule", round(float(rule), 5), "with a full turn at each lit seam", round(full, 5), flush=True)
    keep, path = {}, []

    def f(v):
        E, x, see = net.level(v, keep.get("x"))
        keep["x"], g = x, np.zeros(len(v))
        for i in range(len(v)):
            d = np.zeros(len(v))
            d[i] = 1e-5
            g[i] = (net.bring(v + d, see) - net.bring(v - d, see)) / 2e-5
        path.append(E)
        if len(path) % 5 == 1:
            print("   round", len(path), "level", round(E, 5), flush=True)
            save(f"wind_check_own_{name}_{start:g}_{seed}.json", dict(net=name, start=start, seed=seed, rule=float(rule), full=full, path=path))
        return E, g
    got = minimize(f, (np.radians(start) * axes).ravel(), jac=True, method="L-BFGS-B", options=dict(maxfun=rounds, ftol=1e-8, gtol=1e-5))
    print(name, "start", start, "seed", seed, "ends at", round(float(got.fun), 5), "after", got.nfev, flush=True)
    save(f"wind_check_own_{name}_{start:g}_{seed}.json", dict(net=name, start=start, seed=seed, rule=float(rule), full=full, path=path, end=float(got.fun), dials=got.x.tolist()))


def table():
    lines = []
    for r in load("wind_check_tilt.json"):
        lines.append(f"R2  a crossing {r['what']} {r['much']:g}: ports stop at {r['degrees']:.1f} degrees, overlap {r['overlap']:.3f}, {r['apart']:.1f} degrees apart, a trade turns by {r['trade']:.1f}")
    for p in sorted(OUT.glob("wind_check_two_*.json")):
        r = load(p.name)
        lines.append(f"R8  {r['net']}: one set of ring signs for both {r['one']:.5f}, one for each {r['two']:.5f}, all {r['sets']} sets tried")
    for p in sorted(OUT.glob("wind_check_own_*.json")):
        r = load(p.name)
        lines.append(f"R6  {r['net']}, no half unit at a corner, dials let go at {r['start']:g} degrees, start {r['seed']}: rule {r['rule']:.5f} (a full turn at each lit seam {r['full']:.5f}); from {r['path'][0]:.4f} to {r.get('end', min(r['path'])):.4f}")
    print("\n".join(lines))
    (OUT / "table_wind_check.txt").write_text("\n".join(lines) + "\n")


if __name__ == "__main__":
    what, arg = sys.argv[1], sys.argv[2:]
    if what == "own":
        own(arg[0], float(arg[1]), int(arg[2]))
    else:
        dict(tilt=tilt, two=two, table=table)[what](*arg)
