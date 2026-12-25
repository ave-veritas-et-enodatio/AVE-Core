"""Q645, Q649, Q650: swaps of neighbors.

Q645  every place on nets with no order where two voxels can become three, or three two: can
      whole-number lines be handed on?
Q649  the ordered four-port net with like contacts and like rings after a few random swaps: the
      fog that one swap makes, by the spread of the lowest twelve waves and by steady fields.
Q650  many random swaps that nothing minds: how many voxels lie within six steps.
Writes swaps.json. Under a minute on four cores.
"""
import os
os.environ.setdefault("OMP_NUM_THREADS", "1")
from concurrent.futures import ProcessPoolExecutor

import numpy as np
import scipy.sparse as sp
import scipy.sparse.linalg as spla

import fn_common as fn

UP = np.array([(1, 1, 1), (1, -1, -1), (-1, 1, -1), (-1, -1, 1)]) / 4


class Net4:
    """The ordered four-port net in a box of m cells a side, with swaps.
    ports[v] is a list of [neighbor, image shift, contact number]."""

    def __init__(self, m):
        self.m = m
        base = np.array([(0, 0, 0), (0, .5, .5), (.5, 0, .5), (.5, .5, 0)])
        cells = np.array([(i, j, k) for i in range(m) for j in range(m) for k in range(m)], float)
        a = (cells[:, None] + base[None]).reshape(-1, 3)
        self.pos = np.vstack([a, a + 0.25])
        self.n = len(self.pos)
        half = self.n // 2
        index = {tuple(np.round(4 * p).astype(int)): half + i for i, p in enumerate(self.pos[half:])}
        self.ports = [[] for _ in range(self.n)]
        c = 0
        for i in range(half):
            for u in UP:
                p = self.pos[i] + u
                s = np.floor(p / m + 1e-9).astype(int)
                j = index[tuple(np.round(4 * (p - m * s)).astype(int))]
                self.ports[i].append((j, tuple(int(q) for q in s), c))
                self.ports[j].append((i, tuple(int(-q) for q in s), c))
                c += 1
        self.contacts = c

    def swap(self, count, rng):
        """count random swaps: a-c and b-d let go, a-d and b-c made, a and b in contact."""
        done = 0
        while done < count:
            a = int(rng.integers(self.n))
            pa = self.ports[a]
            b, sab, _ = pa[rng.integers(4)]
            c, sac, kc = pa[rng.integers(4)]
            pb = self.ports[b]
            d, sbd, kd = pb[rng.integers(4)]
            if c == b or d == a or len({a, b, c, d}) < 4:
                continue
            if any(q[0] == d for q in pa) or any(q[0] == c for q in pb):
                continue
            sad = tuple(x + y for x, y in zip(sab, sbd))
            sbc = tuple(y - x for x, y in zip(sab, sac))
            neg = lambda t: tuple(-x for x in t)
            self.ports[a] = [q for q in pa if q[2] != kc] + [(d, sad, kd)]
            self.ports[b] = [q for q in pb if q[2] != kd] + [(c, sbc, kc)]
            self.ports[c] = [q for q in self.ports[c] if q[2] != kc] + [(b, neg(sbc), kc)]
            self.ports[d] = [q for q in self.ports[d] if q[2] != kd] + [(a, neg(sad), kd)]
            done += 1

    def links(self):
        """Contacts as rows: from, to, way."""
        one = [None] * self.contacts
        for v in range(self.n):
            for j, s, c in self.ports[v]:
                if one[c] is None:
                    one[c] = (v, j, s)
        fro = np.array([o[0] for o in one])
        to = np.array([o[1] for o in one])
        way = self.pos[to] + self.m * np.array([o[2] for o in one]) - self.pos[fro]
        return fro, to, way

    def rings(self):
        """The shortest rings through each pair of ports of each voxel, each ring once, as
        {contact numbers}: [(contact, sign), ...], with the area it spans."""
        fro, _, way = self.links()
        found = {}
        for v in range(self.n):
            for i in range(4):
                for j in range(i + 1, 4):
                    p, q = self.ports[v][i], self.ports[v][j]
                    start, goal = (p[0], p[1]), (q[0], q[1])
                    prev = {start: []}
                    front = [start]
                    bad = (v, (0, 0, 0))
                    while front and goal not in prev and len(front) < 4000:
                        new = {}
                        for node in front:
                            w, s = node
                            for x, t, c in self.ports[w]:
                                nn = (x, (s[0] + t[0], s[1] + t[1], s[2] + t[2]))
                                if nn == bad or nn in prev:
                                    continue
                                new.setdefault(nn, []).append((node, c))
                        prev.update(new)
                        front = list(new)
                    if goal not in prev:
                        continue
                    stack = [(goal, [q[2]])]
                    while stack:
                        node, path = stack.pop()
                        if node == start:
                            ring = path + [p[2]]
                            key = tuple(sorted(ring))
                            if key not in found:
                                found[key] = self._signed(v, ring[::-1], fro, way)
                        for before, c in prev[node]:
                            stack.append((before, path + [c]))
        return list(found.values())

    def _signed(self, v, ring, fro, way):
        """Walk the ring from v; signs of its contacts and its area as a vector."""
        out, x, area, at = [], np.zeros(3), np.zeros(3), v
        for c in ring:
            sgn = 1 if fro[c] == at else -1
            step = sgn * way[c]
            area += np.cross(x, x + step) / 2
            x = x + step
            out.append((c, sgn))
            for j, _, k in self.ports[at]:
                if k == c:
                    at = j
                    break
        return out, area


def waves(m, swaps, seed, eig=True):
    """One net: the fog per voxel by the twelve and by steady fields."""
    rng = np.random.default_rng(seed)
    net = Net4(m)
    net.swap(int(round(swaps * net.n)), rng)
    fro, to, way = net.links()
    nl = net.contacts
    inc = sp.csr_matrix((np.concatenate([np.ones(nl), -np.ones(nl)]),
                         (np.concatenate([fro, to]), np.tile(np.arange(nl), 2))), shape=(net.n, nl))
    v = float(m) ** 3
    eps = fn.even_part(inc, np.ones(nl), way) / v
    rings = net.rings()
    rows = np.concatenate([[i] * len(r[0]) for i, r in enumerate(rings)])
    cols = np.concatenate([[c for c, _ in r[0]] for r in rings])
    vals = np.concatenate([[s for _, s in r[0]] for r in rings]).astype(float)
    D = sp.csr_matrix((vals, (rows, cols)), shape=(len(rings), nl))
    assert abs(D @ inc.T).max() < 1e-12
    S = np.array([r[1] for r in rings])
    K = (D.T @ D).tocsr()
    a = np.stack([spla.cg(K, -(D.T @ S[:, i]), rtol=1e-11, maxiter=4000)[0] for i in range(3)], 1)
    f = S + D @ a
    inv_mu = f.T @ f / v
    out = dict(m=m, voxels=net.n, swaps=swaps, seed=seed, rings=len(rings),
               ring_size=float(np.mean([len(r[0]) for r in rings])),
               eps=eps.tolist(), inv_mu=inv_mu.tolist())
    if eig:
        k2 = (2 * np.pi / m) ** 2
        guess = k2 * np.trace(inv_mu) / np.trace(eps)
        w, _ = fn.lowest(K, sp.identity(nl), guess, want=36, extra=10)
        x = w[:12] / w[:12].mean() - 1
        out.update(g_twelve=float(net.n * (x ** 2).mean() / 4), rate2=float(w[:12].mean() / k2),
                   box=float(guess / k2), clear=bool(w[12] > w[11]),
                   ratio=float(np.sqrt(w[12:36]).mean() / np.sqrt(w[:12]).mean()))
    return out


def near(m, swaps, seed, steps=6, sample=120):
    """Mean number of voxels within so many steps after so many swaps."""
    rng = np.random.default_rng(seed)
    net = Net4(m)
    net.swap(int(round(swaps * net.n)), rng)
    got = np.zeros(steps + 1)
    for v in rng.choice(net.n, sample, replace=False):
        seen = {(int(v), (0, 0, 0))}
        front = list(seen)
        got[0] += 1
        for r in range(1, steps + 1):
            new = set()
            for w, s in front:
                for x, t, _ in net.ports[w]:
                    nn = (x, (s[0] + t[0], s[1] + t[1], s[2] + t[2]))
                    if nn not in seen:
                        new.add(nn)
            seen |= new
            front = list(new)
            got[r] += len(seen)
    return dict(voxels=net.n, swaps=swaps, within=(got / sample).tolist())


def hand_on(n, seed):
    """Every swap place of a net with no order, with whole numbers on its contacts."""
    rng = np.random.default_rng(seed)
    net = fn.no_order(n, seed)
    lines = np.rint(net["ring"].T @ rng.integers(-3, 4, net["ne"])).astype(int)
    port = net["port"].tocsc()
    out = np.zeros((net["nt"], 4), int)                       # lines out of each voxel by face
    for c in range(4):
        fc = net["f_of_t"][:, c]
        out[:, c] = lines[fc] * np.asarray(port[fc, np.arange(net["nt"])]).ravel().astype(int)
    assert abs(out.sum(1)).max() == 0
    far = [({0, 1, 2, 3} - set(f)).pop() for f in net["ftrip"]]
    by_face = [[] for _ in range(net["nf"])]
    for t in range(net["nt"]):
        for c in range(4):
            by_face[net["f_of_t"][t, c]].append((t, c))
    two = three = bad = 0
    free = set()
    for f, ((t1, c1), (t2, c2)) in enumerate(by_face):
        # the two far corners, seen from the shared face: does the way between them cross it?
        f1, f2 = net["ftrip"][c1], net["ftrip"][c2]
        p = net["x"][t1, list(f1)]
        up = net["x"][t1, far[c1]]
        dn = net["x"][t2, far[c2]] - net["x"][t2, f2[0]] + p[0]
        A = np.array([p[1] - p[0], p[2] - p[0], up - dn]).T
        u, w, s = np.linalg.solve(A, up - p[0])
        if not (u > 0 and w > 0 and u + w < 1):
            continue
        two += 1
        # the three edges of the shared face; each new voxel takes one, with one old face of each
        sums = []
        for i, j in ((0, 1), (1, 2), (2, 0)):
            tot = 0
            for t, c, ff in ((t1, c1, f1), (t2, c2, f2)):
                want = set((ff[i], ff[j], far[c]))
                cc = [k for k, g in enumerate(net["ftrip"]) if set(g) == want][0]
                tot += out[t, cc]
            sums.append(tot)
        # x[i] goes from new voxel i to the next one round: x[i] - x[i-1] + sums[i] = 0
        x = np.array([0, -sums[1], -sums[1] - sums[2]])
        ok = all(x[i] - x[i - 1] + sums[i] == 0 for i in range(3))
        rank = np.linalg.matrix_rank(np.array([[1, 0, -1], [-1, 1, 0], [0, -1, 1]]))
        free.add(3 - int(rank))
        bad += not ok
    ring_of = [[] for _ in range(net["ne"])]
    for t in range(net["nt"]):
        for k in range(6):
            ring_of[net["e_of_t"][t, k]].append((t, k))
    for e, r in enumerate(ring_of):
        if len(r) != 3:
            continue
        three += 1
        # the faces that touch the edge's first end only go to one new voxel, the rest to the other
        tot = [0, 0]
        for t, k in r:
            i, j = net["epairs"][k]
            for c, ff in enumerate(net["ftrip"]):
                if i in ff and j not in ff:
                    tot[0] += out[t, c]
                if j in ff and i not in ff:
                    tot[1] += out[t, c]
        bad += tot[0] + tot[1] != 0
    return dict(corners=n, voxels=net["nt"], two_to_three=two, three_to_two=three, failed=bad,
                left_free=sorted(free), largest=int(abs(lines).max()))


def tensor_g(rows, key):
    """Fog per voxel of the steady stores: N (A + 4 B), from the spread of a 3 x 3 store."""
    t = np.array([r[key] for r in rows])
    t = t / (np.trace(t, axis1=1, axis2=2).mean() / 3)
    d = t - np.eye(3)
    return rows[0]["voxels"] * float((d ** 2).sum((1, 2)).mean()) / 3


def job(a):
    kind, args = a
    return kind, dict(hand=hand_on, waves=waves, near=near)[kind](*args)


if __name__ == "__main__":
    plan = [("hand", (n, s)) for n, s in ((216, 1), (343, 2), (512, 3))]
    plan += [("near", (8, s, 1)) for s in (0, 1, 3, 10, 30)]
    levels = {0.02: 14, 0.05: 14, 0.1: 12, 0.3: 10, 1.0: 10}
    plan += [("waves", (5, s, 100 * i + int(1000 * s))) for s, k in levels.items() for i in range(k)]
    plan += [("waves", (5, 0, 0)), ("waves", (4, 0.1, 7)), ("waves", (4, 0.1, 8))]
    with ProcessPoolExecutor(4) as pool:
        done = list(pool.map(job, plan))
    res = dict(hand_on=[r for k, r in done if k == "hand"], near=[r for k, r in done if k == "near"])
    w = [r for k, r in done if k == "waves"]
    order = [r for r in w if r["swaps"] == 0][0]
    res["ordered"] = order
    table = []
    for s in levels:
        r = [q for q in w if q["swaps"] == s and q["m"] == 5]
        g = np.array([q["g_twelve"] for q in r])
        table.append(dict(swaps=s, nets=len(r), voxels=r[0]["voxels"], g_twelve=float(g.mean()),
                          g_err=float(g.std() / np.sqrt(len(g))), per_swap=float(g.mean() / s),
                          g_eps=tensor_g(r, "eps"), g_inv_mu=tensor_g(r, "inv_mu"),
                          rate2=float(np.mean([q["rate2"] for q in r])),
                          ratio=float(np.mean([q["ratio"] for q in r])),
                          ring_size=float(np.mean([q["ring_size"] for q in r])),
                          clear=sum(q["clear"] for q in r)))
    res["table"] = table
    fn.save("swaps.json", res)
    print("handing on:", *res["hand_on"], sep="\n  ")
    print("within six steps:", *[(r["swaps"], np.round(r["within"], 1).tolist()) for r in res["near"]], sep="\n  ")
    print("ordered:", {k: order[k] for k in ("voxels", "rings", "ring_size", "rate2", "box", "ratio", "g_twelve")})
    for a in table:
        print("  %(swaps).2f swaps/voxel %(nets)d nets  g %(g_twelve).3f+-%(g_err).3f per swap %(per_swap).2f "
              "steady: eps %(g_eps).3f 1/mu %(g_inv_mu).3f  rate2 %(rate2).4f ratio %(ratio).4f rings %(ring_size).2f" % a)
