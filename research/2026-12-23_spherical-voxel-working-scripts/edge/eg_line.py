"""Q1768 (its part on the net) and Q1769: paces that differ from voxel to voxel, and when light's line goes dead.

The ordered four-port net (class Net4 of section 9EE).  H = (U/2) sum over contacts of n^2 - K sum over six-rings of cos(ring).
paces   every voxel at a pace of its own, a factor e up or down: speed and impedance of long waves
carry   from the carrying side: every ring a spring whose strength is worn down by its own jitter; where that gives out
dead    from the dead side, to second order in K: ground energy, the cost of a straight line for each contact, the lightest ring
cage    the second-order numbers against four rings that close a cage, worked exactly
Usage: python eg_line.py        (half a minute; writes out/line.json)
"""
import itertools
import sys
from collections import defaultdict
from pathlib import Path

import numpy as np
import scipy.sparse as sp
import scipy.sparse.linalg as spla
from scipy.optimize import brentq

from eg_common import math, save

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "flowing_net"))
import fn_common as fn                                                 # noqa: E402
from fn_swaps import Net4                                              # noqa: E402

OHMS, OURS = 376.730313668, 1 / 137.035999
S = math.sqrt(3) / 4                                                  # contact over cell side
BEAT = 1 / S                                                          # hbar c/s in units of sqrt(U K), c = sqrt(U K) a cell


def matrices(net):
    fro, to, way = net.links()
    n = net.contacts
    inc = sp.csr_matrix((np.concatenate([np.ones(n), -np.ones(n)]), (np.concatenate([fro, to]), np.tile(np.arange(n), 2))), shape=(net.n, n))
    rings = net.rings()
    rows = np.concatenate([[i] * len(r[0]) for i, r in enumerate(rings)])
    cols = np.concatenate([[c for c, _ in r[0]] for r in rings])
    vals = np.concatenate([[s for _, s in r[0]] for r in rings]).astype(float)
    return fro, to, way, inc, sp.csr_matrix((vals, (rows, cols)), shape=(len(rings), n)), np.array([r[1] for r in rings]), rings


# ---------------------------------------------------------------- paces

def paces(m=8, seeds=6):
    fro, to, way, inc, D, area, rings = matrices(Net4(m))
    where = [sorted({v for c, _ in r[0] for v in (fro[c], to[c])}) for r in rings]
    v3 = float(m) ** 3

    def response(p):
        """Store of an even field and spring of an even flux when voxel v runs at pace p[v]."""
        cost = (p[fro] + p[to]) / 2
        eps = fn.even_part(inc, 1 / cost, way) / v3
        q = np.array([p[w].mean() for w in where])
        K = (D.T @ sp.diags(q) @ D).tocsr()
        a = np.stack([spla.cg(K, -(D.T @ (q[:, None] * area)[:, i]), rtol=1e-11, maxiter=6000)[0] for i in range(3)], 1)
        f = area + D @ a
        return np.trace(eps) / 3, np.trace(f.T @ (q[:, None] * f) / v3) / 3
    e0, m0 = response(np.ones(8 * m**3))
    rows = []
    for s in range(seeds):
        p = np.exp(np.random.default_rng(s).standard_normal(8 * m**3))
        e, i = response(p)
        speed, ohms = math.sqrt(i / e) / math.sqrt(m0 / e0), math.sqrt(1 / (i * e)) / math.sqrt(1 / (m0 * e0))
        rows.append(dict(seed=s, speed_over_mean_pace=speed / p.mean(), speed_over_middle_pace=speed, ohms=OHMS * ohms))
    keys = [k for k in rows[0] if k != "seed"]
    mean = {k: float(np.mean([r[k] for r in rows])) for k in keys}
    return dict(cells=m, nets=seeds, mean=mean, spread={k: float(np.std([r[k] for r in rows], ddof=1)) for k in keys},
                back_from_a_sudden_edge=((mean["ohms"] - OHMS) / (mean["ohms"] + OHMS)) ** 2)


# ---------------------------------------------------------------- from the carrying side

def mean_rate(n=24, m=4):
    """Rates of all waves in units of sqrt(U K), summed over a cell of the zone and shared out among the rings."""
    net = Net4(m)
    _, _, _, _, D, _, rings = matrices(net)
    K = (D.T @ D).tocsr()
    x, half = net.pos[: net.n // 2], net.n // 2
    stencil = []
    for j in range(4):
        row = K[j]                                                    # contact j of corner 0, which sits at the origin
        for c, val in zip(row.indices, row.data):
            d = x[c // 4] - x[0]
            stencil.append((j, c % 4, d - m * np.round(d / m), val))
    b = 2 * np.pi * np.array([(-1, 1, 1), (1, -1, 1), (1, 1, -1)])
    g = (np.arange(n) + 0.5) / n
    k = np.stack(np.meshgrid(g, g, g, indexing="ij"), -1).reshape(-1, 3) @ b
    M = np.zeros((len(k), 4, 4), complex)
    for j, i, d, val in stencil:
        M[:, j, i] += val * np.exp(1j * (k @ d))
    w = np.sqrt(np.clip(np.linalg.eigvalsh(M), 0, None))
    return float(w.sum(1).mean() / (len(rings) / (half // 1) * 1.0)), len(rings) / half


def carry(w):
    """x^2 is what is left of a ring's spring: x^2 = exp(-(w/4) g / x), g = sqrt(U/K). It has an answer up to g = 8/(e w)."""
    g = 8 / (math.e * w)
    left = lambda h: brentq(lambda x: -8 / w * x * math.log(x) - h, 1 / math.e, 1 - 1e-12)

    def energy(k):
        """Per ring, in units of U, at k = K/U: half the rest noise in the walls, and the rings with their jitter."""
        x = left(1 / math.sqrt(k))
        return math.sqrt(k) * x * w / 4 - k * x * x
    return dict(w=w, gives_out_at=1 / g**2, strength=g / (4 * math.pi), spring_left_there=math.exp(-2)), energy


# ---------------------------------------------------------------- from the dead side

def dead(m=4):
    """Second order in K. All numbers in units of U, with k = K/U: a + b k^2."""
    net = Net4(m)
    fro, to, way, inc, D, _, rings = matrices(net)
    D = D.tocsr()
    over = (D @ D.T).tocsr()                                          # signed overlap of two rings
    n = D.shape[0]
    count = defaultdict(int)
    row = over[0]
    for i, q in zip(row.indices, row.data):
        count[int(round(q))] += 1
    shift = lambda q: -(1 / (3 + q) + 1 / (3 - q) - 2 / 3) / 4 if abs(q) < 3 else None
    # a straight line: a zigzag of two directions, closed on itself round the box
    line, v, prev = {}, 0, None
    start = 0
    for step in range(4 * m):
        want = (1, 1, 1) if step % 2 == 0 else (1, -1, -1)
        for j, s, c in net.ports[v]:
            sgn = 1 if fro[c] == v else -1
            if tuple(np.round(4 * sgn * way[c] * (1 if step % 2 == 0 else -1)).astype(int)) == want:
                line[c] = sgn
                v = j
                break
        if v == start:
            break
    n0 = np.zeros(net.contacts)
    for c, s in line.items():
        n0[c] = s
    q = (D @ n0).round().astype(int)
    per = sum(shift(x) for x in q if x) / len(line)
    # the lightest ring: 2n states (ring, way round), second order among them
    sums = {}
    for r in range(n):
        for s in (1, -1):
            sums[tuple(sorted((int(c), int(s * x)) for c, x in zip(D[r].indices, D[r].data)))] = (r, s)
    H = np.zeros((2 * n, 2 * n))
    at = lambda r, s: 2 * r + (0 if s == 1 else 1)
    diag = sum(shift(int(round(x))) for i, x in zip(row.indices, row.data) if i != 0) - (1 / 9 - 1 / 3 - 2 / 3) / 4
    cages = 0
    for r in range(n):
        ro = over[r]
        near = [(int(i), int(round(x))) for i, x in zip(ro.indices, ro.data) if i != r]
        for s in (1, -1):
            H[at(r, s), at(r, s)] += diag
            H[at(r, -s), at(r, s)] += 1 / 12                          # undone and made again the other way round, by way of nought
            for i, x in near:
                for t in (1, -1):
                    H[at(i, t), at(r, s)] += (1 / 3 - 1 / (3 + s * t * x)) / 4
            two = [(i, -int(np.sign(x)) * s) for i, x in near if abs(x) == 2]    # rings that shorten or keep the loop when added
            base = dict(zip(D[r].indices.tolist(), (s * D[r].data).astype(int).tolist()))
            for (i, t), (j, u) in itertools.permutations(two, 2):
                tot = defaultdict(int, base)
                for ring, sign in ((i, t), (j, u)):
                    for c, x in zip(D[ring].indices.tolist(), D[ring].data.astype(int).tolist()):
                        tot[c] += sign * x
                key = tuple(sorted((c, x) for c, x in tot.items() if x))
                if key in sums:
                    f = sums[key]
                    H[at(*f), at(r, s)] += -1 / 4 / 1.0                # by way of a loop of eight, one U above
                    cages += 1
    assert abs(H - H.T).max() < 1e-12
    w = np.linalg.eigvalsh(H)
    return dict(overlaps=dict(count), ring=[3.0, float(w[0])], ring_highest=float(w[-1]), line=[0.5, float(per)], line_length=len(line),
                line_overlaps={int(x): int((abs(q) == x).sum()) for x in (1, 2, 3)}, cage_moves_per_ring_and_way=cages / (2 * n), ground=[0.0, -1 / 6])


def cage(ks=(0.02, 0.04, 0.08), top=4):
    """Four rings that close a cage: n on each of its 12 contacts is the difference of two whole numbers. Worked exactly and
    against second order with the same rules as above."""
    pairs = list(itertools.combinations(range(4), 2))                 # each pair of faces shares two contacts
    states = [(0, *h) for h in itertools.product(range(-top, top + 1), repeat=3)]
    index = {}
    for i, h in enumerate(states):
        index[h] = i
    e0 = np.array([sum((h[a] - h[b]) ** 2 for a, b in pairs) for h in states], float)      # (U/2) * 2 contacts
    rows, cols = [], []
    for h, i in index.items():
        for f in range(4):
            g = list(h)
            g[f] += 1
            low = g[0]
            g = tuple(x - low for x in g)
            if g in index:
                rows += [i, index[g]]
                cols += [index[g], i]
    V = sp.csr_matrix((np.full(len(rows), -0.5), (rows, cols)), shape=(len(states),) * 2)
    out = []
    for k in ks:
        w = np.linalg.eigvalsh(np.diag(e0) + k * V.toarray())
        out.append(dict(k=k, ground=float(w[0] / k**2), ring=float((w[1] - w[0] - 3) / k**2)))
    # by the rules: 4 rings; each overlaps the other 3 by -2 when all face outward
    d = 3 * (-(1 / 5 + 1 / 1 - 2 / 3) / 4) - (1 / 9 - 1 / 3 - 2 / 3) / 4
    M = np.zeros((8, 8))
    for r in range(4):
        for s in (0, 1):
            M[2 * r + s, 2 * r + s] += d
            M[2 * r + 1 - s, 2 * r + s] += 1 / 12
            for i in range(4):
                if i != r:
                    for t in (0, 1):
                        x = -2 if s == t else 2
                        M[2 * i + t, 2 * r + s] += (1 / 3 - 1 / (3 + x)) / 4
                    M[2 * i + 1 - s, 2 * r + s] += -2 / 4
    return dict(exact=out, rules=dict(ground=-4 / 6, ring=float(np.linalg.eigvalsh(M)[0])))


if __name__ == "__main__":
    w, per_corner = mean_rate()
    c, energy = carry(w)
    d = dead()
    beats = lambda u, k: u / (BEAT * math.sqrt(k))                    # an energy in units of U, in beats
    val = lambda p, k: p[0] + p[1] * k * k
    crude = brentq(lambda k: -k + math.sqrt(k) * w / 2 + k * k / 6, 0.3, 1.5)
    cross = brentq(lambda k: energy(k) + k * k / 6, c["gives_out_at"] * 1.0001, 2.5)
    strength = lambda k: 1 / math.sqrt(k) / (4 * math.pi)
    slope = lambda f, k, h=1e-5: (f(k + h) - f(k - h)) / (2 * h)
    out = dict(rate_per_ring=w, rings_per_corner=per_corner, carrying=c, dead=d, cage=cage(),
               energies_meet=dict(plain=dict(k=crude, strength=strength(crude)), with_jitter=dict(k=cross, strength=strength(cross)),
                                  slopes=[slope(energy, cross), -cross / 3], published_and_9TD=dict(k=0.836**2, strength=0.0951)),
               ring_goes_soft_at=math.sqrt(-d["ring"][0] / d["ring"][1]),
               at={str(round(k, 3)): dict(strength=strength(k), over_ours=strength(k) / OURS, ring_beats=beats(val(d["ring"], k), k), line_beats=beats(val(d["line"], k), k))
                   for k in (0.4, 0.5, 0.6, 0.836**2, 0.76, crude, cross)},
               ours=dict(k=1 / (4 * math.pi * OURS) ** 2, line_beats_if_dead=None), paces=paces())
    save("line.json", out)
    import json
    print(json.dumps(out, indent=1, default=float))
