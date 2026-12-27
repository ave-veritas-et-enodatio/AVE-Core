"""Own trials of four points of the independent check of section 9MG (2026-12-27): the rule at one and the same corner (S3), an electron that shares in a foam without order (S4), the positron's step (S9).

    place RULE NET WHAT WIRE..   level of a small closed net before and after a change, all states of the ends in full; the new seams are wires of the given strength
    grow FOAM HOW                level of one sharing electron while a foam grows from 24 to 72 voxels, new seams' quarters by lot or the best that can be had
    one M HOW TRIES              one new voxel in Kelvin's foam (M^3 x 2 voxels) where a sharing electron has every wall right: bare, or swelled with all the swaps it brings
    reach N FOAM HOW             over how many corners its lowest wave goes in a foam without order
    positron                     the positron's step turned over at one of the new seams
    gather                       all runs in one file, recut_check.json

Pairs throughout; step 0.75, pull 1, price 3 for an end with four seams. Rest only, nothing in time, nothing sampled but the foams and the quarters."""
import itertools
import json
import os
import sys

import numpy as np
import scipy.sparse as sp
from scipy.sparse.linalg import eigsh
from scipy.spatial import Delaunay

S = np.array([[[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]]])
IMAGES = np.array(list(itertools.product((0, -1, 1), repeat=3)))
STEP = .75


def unit(rng):
    x = rng.normal(size=3)
    return x / np.linalg.norm(x)


# ---------------------------------------------------------------- S3: small closed nets, every state

def full(n, seams, price, rule):
    """Lowest level with as many electrons as positrons. seams: (v, w, step, pull, direction). Places: electron 2v + spin, positron 2n + 2v + spin (its spin already turned over).
    flip: all ends anticommute. plus_ep, plus_ud, plus_all: an electron with a positron, or up with down, or both, trade with a plus at ONE corner, all else minus.
    one: ends share, room for one end at a corner. oneeach: they share, room for one electron and one positron."""
    N, st = 2 * n, np.arange(1 << 4 * n, dtype=np.int64)
    st = st[np.bitwise_count(st & (1 << N) - 1) == np.bitwise_count(st >> N)]
    share = rule in ("one", "oneeach")
    if share:
        here = [(np.bitwise_count(st >> 2 * v & 3), np.bitwise_count(st >> N + 2 * v & 3)) for v in range(n)]
        st = st[np.all([(e + p <= 1) if rule == "one" else ((e <= 1) & (p <= 1)) for e, p in here], 0)]

    def sign(now, k):
        if share:
            return np.ones(len(now))
        s, v, positron = 1. - 2 * (np.bitwise_count(now & (1 << k) - 1) & 1), k % N // 2, k >= N
        if rule in ("plus_ep", "plus_all") and positron:
            s = s * (1. - 2 * (np.bitwise_count(now >> 2 * v & 3) & 1))
        if rule in ("plus_ud", "plus_all") and k % 2:
            s = s * (1. - 2 * (now >> k - 1 & 1))
        return s
    R, C, V = [], [], []

    def term(ops, amount):
        if abs(amount) < 1e-12:
            return
        ok, now, s = np.ones(len(st), bool), st.copy(), np.ones(len(st))
        for k, comes in ops:
            ok &= (now >> k & 1) == (0 if comes else 1)
            s, now = s * sign(now, k), now ^ (1 << k)
        c = np.flatnonzero(ok)
        r = np.minimum(np.searchsorted(st, now[c]), len(st) - 1)
        good = st[r] == now[c]
        R.append(r[good])
        C.append(c[good])
        V.append(amount * s[c][good])
    for v, w, step, pull, d in seams:
        for k, off in itertools.product(range(2), (0, N)):
            a, b = off + 2 * v + k, off + 2 * w + k
            term([(a, False), (b, True)], -step)
            term([(b, False), (a, True)], -step)
        M = np.tensordot(d, S, 1) * pull
        for x, y, m in ((w, v, M), (v, w, -M)):
            for k, l in itertools.product(range(2), repeat=2):
                term([(N + 2 * y + l, True), (2 * x + k, True)], m[k, l])
                term([(2 * x + k, False), (N + 2 * y + l, False)], np.conj(m[k, l]))
    H = sp.csr_matrix((np.concatenate(V), (np.concatenate(R), np.concatenate(C))), shape=(len(st),) * 2)
    H = H + sp.diags(sum(price[v] * (np.bitwise_count(st >> 2 * v & 3) + np.bitwise_count(st >> N + 2 * v & 3)).astype(float) for v in range(n)))
    assert abs(H - H.getH()).max() < 1e-12
    return float(eigsh(H, 1, which="SA", v0=np.ones(len(st)) + .1 * np.sin(np.arange(len(st))), ncv=60, tol=1e-9, maxiter=200000)[0][0])


def free(n, rows, price):
    """The same for ends that all anticommute, from one matrix. rows: v, w, step of the electron, of the positron, pull, direction."""
    A = np.diag(np.repeat(price, 2)).astype(complex)
    B, D = A.copy(), 0 * A
    for v, w, a, b, pull, d in rows:
        V, W, M = slice(2 * v, 2 * v + 2), slice(2 * w, 2 * w + 2), pull * np.tensordot(d, S, 1)
        for X, t in ((A, a), (B, b)):
            X[V, W] -= t * np.eye(2)
            X[W, V] -= t * np.eye(2)
        D[W, V] += M
        D[V, W] -= M
    H = np.block([[A, D], [D.conj().T, -B]])
    return float(((np.trace(A) + np.trace(B)).real - np.abs(np.linalg.eigvalsh(H)).sum()) / 2)


def place(rule, net, what, wires):
    rng = np.random.default_rng([157, 77, net])
    d, rows = [unit(rng) for _ in range(12)], []

    def outer(x, y, i, far):
        return x, y, STEP * far, 1. * far, d[i]
    for T in wires:
        if what == "voxel":                                  # one corner with four seams to the rest becomes four corners with a seam each
            old = 2, [outer(0, 1, i, 1) for i in range(4)], [3., 3.]
            new = 5, [outer(i, 4, i, 2) for i in range(4)] + [(i, j, T, 1., d[6 + q]) for q, (i, j) in enumerate(itertools.combinations(range(4), 2))], [3 + 3 * T] * 4 + [3.]
        else:                                                # two corners at the ends of a very short wire become a ring of three; six seams to the rest
            old = 3, [outer(q, 2, i + 3 * q, 2 ** .5) for q in (0, 1) for i in range(3)] + [(0, 1, T, 1., d[6])], [3 + T] * 2 + [4.5]
            new = 4, [outer(i, 3, i + 3 * q, 3 ** .5) for q in (0, 1) for i in range(3)] + [(i, (i + 1) % 3, T, 1., d[7 + i]) for i in range(3)], [3 + 2 * T] * 3 + [4.5]
        a, b = full(*old, rule), full(*new, rule)
        if rule == "flip":
            for (n, seams, price), e in ((old, a), (new, b)):
                assert abs(free(n, [(v, w, t, t, p, q) for v, w, t, p, q in seams], price) - e) < 1e-6
        rows.append((T, a, b - a))
        print(f"{rule:8s} {what:5s} net {net}, wire {T:7g}: level before {a:+.5f}, jump {b - a:+.5f} pairs", flush=True)
    return rows


# ---------------------------------------------------------------- foams: corners, seams and walls with the images between them

def cut(p, L):
    """n corners, seams {three voxels: (corner on the side to which their order points, corner on the other)}, names of the corners (four voxels)."""
    n = len(p)
    q = (p[None] + IMAGES[:, None] * L).reshape(-1, 3)
    T = Delaunay(q).simplices
    corner, seam = {}, {}

    def name(ids):
        v = sorted((int(i % n), *IMAGES[i // n]) for i in ids)
        return tuple((a, *(np.array(b) - v[0][1:]).tolist()) for a, *b in v)
    for t in T[(T < n).any(1)]:
        k = name(t)
        if k in corner:
            continue
        corner[k] = len(corner)
        for d in t:
            rest = sorted([i for i in t if i != d], key=lambda i: (int(i % n), *IMAGES[i // n]))
            a, b, c = q[rest]
            side = (name(rest), bool(np.dot(np.cross(b - a, c - a), q[d] - a) > 0))
            assert side not in seam
            seam[side] = corner[k]
    out = {f: (seam[f, True], seam[f, False]) for f, s in seam if s}
    assert 2 * len(out) == 4 * len(corner) == len(seam)
    return len(corner), out, list(corner)


def walls(seams):
    """Each wall, that is two voxels with the image between them: its seams in a ring and the way each is passed. Every ring is walked once and has to close."""
    at = {}
    for f in seams:
        for i, j in itertools.combinations(range(3), 2):
            k = f[i][0], f[j][0], *(np.array(f[j][1:]) - f[i][1:]).tolist()
            at.setdefault(k, []).append((f, 1 if (i, j) != (0, 2) else -1))
    for ring in at.values():
        step = {seams[f][::w][0]: seams[f][::w][1] for f, w in ring}
        x = start = next(iter(step))
        for m in range(1, len(ring) + 1):
            x = step[x]
            assert (x == start) == (m == len(ring))
    return at


def right(at, s):
    """Share of the walls with an even number of corners that a round trip leaves as it was, and share of walls with an odd number."""
    ok = [np.prod([1j * s[f] * w for f, w in r]).real > 0 for r in at.values() if len(r) % 2 == 0]
    return float(np.mean(ok)), 1 - len(ok) / len(at)


def best(at, s, those, rng):
    """Quarters left or right on the given seams so that as many even walls as can be are right: one line for each wall over the two-valued field, taken in turn by lot unless it clashes."""
    no = {f: i for i, f in enumerate(those)}
    for f in no:
        s[f] = int(rng.choice([1, -1]))
    lines, rows = [r for r in at.values() if len(r) % 2 == 0 and any(f in no for f, _ in r)], []
    for r in [lines[i] for i in rng.permutation(len(lines))]:
        x, y = 0, int(np.prod([1j * s[f] * w for f, w in r]).real < 0)
        for f, _ in r:
            if f in no:
                x ^= 1 << no[f]
        for p, b, c in rows:
            if x >> p & 1:
                x ^= b
                y ^= c
        if x:
            rows.append((x.bit_length() - 1, x, y))
    z = 0
    for p, b, c in reversed(rows):
        if (bin(b & z & ~(1 << p)).count("1") + c) & 1:
            z |= 1 << p
    for f, i in no.items():
        if z >> i & 1:
            s[f] = -s[f]


def lowest(n, seams, s, many=1):
    """Levels and waves of one electron, steps only: with a quarter on each seam if it shares, plain (s is None) under the flip rule."""
    a, b = np.array(list(seams.values())).T
    v = -STEP * (np.ones(len(a), complex) if s is None else 1j * np.array([s[f] for f in seams]))
    H = sp.csc_matrix((np.r_[v, v.conj()], (np.r_[a, b], np.r_[b, a])), shape=(n, n)) + 4 * STEP * sp.eye(n)
    if n < 700:
        w, U = np.linalg.eigh(H.toarray())
    else:
        w, U = eigsh(H, many, sigma=-1e-3, which="LM", v0=np.ones(n) + .1 * np.cos(np.arange(n)), tol=1e-11)
    o = np.argsort(w)[:many]
    return w[o], U[:, o]


def evened(p, rounds):
    rng = np.random.default_rng(1)
    for _ in range(rounds):
        x = rng.random((400 * len(p), 3))
        d = x[:, None] - p[None]
        d -= np.rint(d)
        k = (d ** 2).sum(-1).argmin(1)
        d = d[np.arange(len(x)), k]
        p = (p + np.array([d[k == i].mean(0) for i in range(len(p))])) % 1
    return p


def far_from(p, rng, tries):
    c = rng.random((tries, 3))
    d = c[:, None] - p[None]
    d -= np.rint(d)
    return np.vstack([p, c[(d ** 2).sum(-1).min(1).argmax()]])


def grow(foam, how):
    rng = np.random.default_rng([157, 4, foam])
    p = evened(rng.random((24, 3)), 12)
    n, seams, _ = cut(p, 1.)
    at, s, out = walls(seams), {}, []
    best(at, s, seams, rng)
    plain = lowest(n, seams, None)[0][0]
    assert abs(plain) < 1e-12
    while True:
        if len(p) % 8 == 0:
            a, o = right(at, s)
            out.append((len(p), n / len(p), a, o, float(lowest(n, seams, s)[0][0])))
            print("foam %d, new quarters %s: %d voxels, %.2f corners a voxel, even walls right %.2f, odd walls %.2f, level %.3f pairs" % (foam, how, *out[-1]), flush=True)
        if len(p) == 72:
            return out
        for _ in range(4):
            for state in (0, 1):                             # a new voxel where there is most room, then all move a little
                p = far_from(p, rng, 3000) if state == 0 else evened(p, 3)
                n, seams, _ = cut(p, 1.)
                s, fresh = {f: v for f, v in s.items() if f in seams}, [f for f in seams if f not in s]
                if how == "lot":
                    s.update({f: int(rng.choice([1, -1])) for f in fresh})
                else:
                    best(walls(seams), s, fresh, rng)
        at = walls(seams)


def one(m, how, tries):
    rng = np.random.default_rng([157, 5, m, tries])
    L, g = float(m), np.array(list(itertools.product(range(m), repeat=3)), float)
    p = np.vstack([g, g + .5])
    p = p + rng.normal(size=p.shape) * 1e-4
    n, seams, names = cut(p, L)
    at, s, x = walls(seams), {}, []
    best(at, s, seams, rng)
    assert right(at, s) == (1., 0.)
    for k in names:
        y = np.array([p[v] + L * np.array(i) for v, *i in k])
        x.append(np.linalg.solve(2 * (y[1:] - y[0]), (y[1:] ** 2).sum(1) - (y[0] ** 2).sum()) % L)
    x = np.array(x)
    for flips in itertools.product((0, 1), repeat=3):        # every wall is right, the three ways across the box still have to be
        t = {f: v * np.prod([-1 if flips[d] and abs(x[a, d] - x[b, d]) > L / 2 else 1 for d in range(3)]) for (f, v), (a, b) in zip(s.items(), (seams[f] for f in s))}
        if abs(lowest(n, seams, t)[0][0]) < 1e-9:
            break
    else:
        raise AssertionError("no way to put the box right")
    assert right(at, t) == (1., 0.)
    res = []
    for _ in range(tries):
        c = int(rng.integers(n))
        if how == "bare":
            four, new, u, i = [c, n, n + 1, n + 2], {}, {}, 0
            for f, ends in seams.items():
                ends = list(ends)
                if c in ends:
                    ends[ends.index(c)] = four[i]
                    i += 1
                new[f], u[f] = tuple(ends), t[f]
            for i, j in itertools.combinations(range(4), 2):
                new["new", i, j], u["new", i, j] = (four[i], four[j]), int(rng.choice([1, -1]))
            size = n + 3
        else:
            size, new, _ = cut(np.vstack([p, x[c] + rng.normal(size=3) * .02]), L)
            u = {f: t[f] if f in t else int(rng.choice([1, -1])) for f in new}
        res.append((size - n, float(lowest(size, new, u)[0][0] * size)))
    r = np.array(res)
    print(f"Kelvin's foam, {n} corners, one new voxel {how}, {tries} times: {r[:, 0].mean():.1f} corners more, level times corners {r[:, 1].mean():.2f} pairs ({r[:, 1].min():.2f} to {r[:, 1].max():.2f})", flush=True)
    return res


def reach(N, foam, how):
    rng = np.random.default_rng([157, 6, N, foam])
    p = rng.random((1, 3))
    while len(p) < N:
        p = far_from(p, rng, 60)
    n, seams, _ = cut(p, 1.)
    at, s = walls(seams), {f: int(rng.choice([1, -1])) for f in seams}
    if how == "best":
        best(at, s, seams, rng)
    w, U = lowest(n, seams, s, 4)
    r = 1 / (abs(U) ** 4).sum(0)
    flat = 1 / (abs(lowest(n, seams, None)[1]) ** 4).sum()
    print(f"foam {foam}, {N} voxels, {n} corners, quarters {how}, even walls right {right(at, s)[0]:.2f}: lowest levels {np.round(w, 3)}, over {np.round(r).astype(int)} corners; under the flip rule over {flat:.0f}", flush=True)
    return dict(corners=n, levels=w.tolist(), reach=r.tolist(), flip=float(flat))


def positron():
    rng, res = np.random.default_rng([157, 9]), {}
    p = evened(rng.random((24, 3)), 8)
    n, seams, _ = cut(p, 1.)
    base = []
    for f, (a, b) in seams.items():
        x = np.array([p[v] + np.array(i) for v, *i in f])
        w = np.cross(x[1] - x[0], x[2] - x[0])
        base.append((a, b, STEP, STEP, 1., -w / np.linalg.norm(w)))
    at = {}
    for i, (a, b, *_) in enumerate(base):
        at.setdefault(a, []).append(i)
        at.setdefault(b, []).append(i)
    print(f"a foam of {n} corners, all seams alike, level {free(n, base, [3.] * n) / n:.4f} pairs a corner")
    for name, c in itertools.product(("new voxel", "swap"), (3, 40)):
        i0 = at[c][0] if name == "swap" else None
        old = [c] if i0 is None else list(base[i0][:2])
        legs = [[i] for i in at[c]] if i0 is None else [list(x) for x in zip(*[[i for i in at[v] if i != i0] for v in old])]
        goes, inner = {i: n + k for k, l in enumerate(legs) for i in l}, list(itertools.combinations(range(len(legs)), 2))
        dirs, far, costs = [unit(rng) for _ in inner], (len(legs) / len(old)) ** .5 if i0 is None else 3 ** .5, []
        keep = {k: j for j, k in enumerate(k for k in range(n + len(legs)) if k not in old)}
        for T in (1., 10., 100., 1e4):
            def level(turned):
                rows = []
                for i, (v, w, a, b, pull, d) in enumerate(base):
                    if i == i0:
                        continue
                    if i in goes:
                        v, w = (goes[i] if v in old else v), (goes[i] if w in old else w)
                        a, b, pull = a * far, b * far, pull * far
                    rows.append((keep[v], keep[w], a, b, pull, d))
                for k, (g, h) in enumerate(inner):
                    rows.append((keep[n + g], keep[n + h], T, -T if k == 0 and turned else T, 1., dirs[k]))
                price = np.array([3.] * n + [3 + (len(legs) - 1) * T] * len(legs))
                return free(len(keep), rows, price[list(keep)])
            costs.append(level(True) - level(False))
        res[f"{name} {c}"] = costs
        print(f"{name} at corner {c}: the positron's step turned over at one new seam costs " + ", ".join(f"{x:.2f}" for x in costs) + " pairs at 1, 10, 100, 10,000 times the step", flush=True)
    return res


if __name__ == "__main__":
    part, *a = sys.argv[1:]
    folder = os.environ.get("CO_OUT", os.path.join(os.path.dirname(os.path.abspath(__file__)), "out"))
    if part == "gather":                                     # all runs in one file
        runs = {p[len("recutcheck_"):-5]: json.load(open(os.path.join(folder, p))) for p in sorted(os.listdir(folder)) if p.startswith("recutcheck_")}
        with open(os.path.join(folder, "recut_check.json"), "w") as f:
            json.dump(runs, f, indent=0)
        sys.exit()
    out = {"place": lambda: place(a[0], int(a[1]), a[2], [float(x) for x in a[3:]]), "grow": lambda: grow(int(a[0]), a[1]), "one": lambda: one(int(a[0]), a[1], int(a[2])),
           "reach": lambda: reach(int(a[0]), int(a[1]), a[2]), "positron": positron}[part]()
    with open(os.path.join(folder, "recutcheck_" + "_".join([part, *a]) + ".json"), "w") as f:
        json.dump(out, f)
