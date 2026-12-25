"""Second ways for the foam step: small boxes counted out in full, ranks over small primes, pushes by averages, shortest closed ways, and phases thrown at random.
Test note: research/2026-12-25_if-voxels-fill-space-like-foam-..._prereg.md. Reads cells.json and tubes_*.json, writes check.json."""
import json
import os
from collections import Counter, defaultdict
from functools import lru_cache

import numpy as np

import fo_cells as fo
import fo_tubes as ft

HERE = os.path.dirname(os.path.abspath(__file__))
load = lambda name: json.load(open(os.path.join(HERE, name)))


def box_of(vectors, layers):
    """The voxels of a tube closed after so many layers, as shares of the box, and the box."""
    (a, b), (c, d) = vectors
    box = np.array([(a, b, 0), (c, d, 0), (0, 0, layers)], float)
    tube = ft.Tube(vectors)
    points = [(x, y, z) for z in range(layers) for n, x, y in tube.place[z % 2].values()]
    return np.mod(np.array(points) @ np.linalg.inv(box) + 1e-12, 1), box


def count_out(what, vectors, layers):
    share, box = box_of(vectors, layers)
    f = fo.Foam(share, box)
    lists = [[c for c, _ in s[0]] for s in f.seams] if what == "seams" else [[c for c, _ in k] for k in f.corners]
    many = Counter(tuple(sorted(g)) for g in lists if len(set(g)) == len(g))
    by = defaultdict(list)
    for g, n in many.items():
        m = sum(1 << c for c in g)
        for c in g:
            by[c].append((m, n))
    full = (1 << f.count) - 1

    @lru_cache(None)
    def ways(taken):
        if taken == full:
            return 1
        first = (~taken & (taken + 1)).bit_length() - 1
        return sum(n * ways(taken | m) for m, n in by[first] if not m & taken)

    return ways(0)


def closed_table(what, vectors, layers, lib):
    """The same number from the table that goes from layer to layer: add up over all starts the ways that come back to the start."""
    tube = ft.Tube(vectors)
    N, bits = tube.N, 2 * tube.N
    groups = tube.groups(what)
    total = 0.0
    for s in range(1 << bits):
        v = np.zeros(1 << bits)
        v[s] = 1
        new = np.empty_like(v)
        for z in range(layers):
            for j in range(N):
                masks = groups[z % 2][j]
                lib.step(v, new, bits, masks, len(masks))
                v, new = new, v
        total += v[s]
    return total


def roots(what, vectors, lib):
    """All roots of the whole table for one full repeat, by plain diagonalizing, with the part each belongs to."""
    tube = ft.Tube(vectors)
    N, bits = tube.N, 2 * tube.N
    groups = tube.groups(what)
    m = np.zeros((1 << bits, 1 << bits))
    for s in range(1 << bits):
        v = np.zeros(1 << bits)
        v[s] = 1
        new = np.empty_like(v)
        for z in range(2):
            for j in range(N):
                masks = groups[z % 2][j]
                lib.step(v, new, bits, masks, len(masks))
                v, new = new, v
        m[:, s] = v
    e = np.linalg.eigvals(m)
    return np.sort(np.log(np.abs(e[np.abs(e) > 1e-9])))[::-1] / 2


def rank_mod(rows, width, p):
    """Rank of the list of units over the numbers that count round after p."""
    m = np.zeros((len(rows), width), np.int64)
    for i, r in enumerate(rows):
        for c, x in r.items():
            m[i, c] = x % p
    rank = 0
    for c in range(width):
        hit = np.nonzero(m[rank:, c])[0]
        if not len(hit):
            continue
        k = rank + hit[0]
        m[[rank, k]] = m[[k, rank]]
        m[rank] = m[rank] * pow(int(m[rank, c]), -1, p) % p
        others = np.nonzero(m[:, c])[0]
        others = others[others != rank]
        m[others] = (m[others] - m[others, c][:, None] * m[rank]) % p
        rank += 1
        if rank == len(rows):
            break
    return rank


def closed_ways(foam):
    """At every corner and for each two of its seams: how long the shortest closed way through both is. Counted in the endless net."""
    at = defaultdict(list)
    for _, ((v, h), (w, k)) in foam.seams:
        step = tuple(np.subtract(k, h))
        at[v].append((w, step))
        at[w].append((v, tuple(-x for x in step)))
    out = Counter()
    for v in range(len(foam.corners)):
        for i in range(len(at[v])):
            for j in range(i):
                start, goal = at[v][i], at[v][j]
                seen, edge, length = {start, (v, (0, 0, 0))}, [start], 1
                while goal not in seen or length == 1:
                    length += 1
                    new = []
                    for w, h in edge:
                        for u, s in at[w]:
                            n = (u, tuple(np.add(h, s)))
                            if n not in seen:
                                seen.add(n)
                                new.append(n)
                    edge = new
                    if goal in seen:
                        break
                    assert length < 30
                out[length + 1] += 1
    return {str(k): out[k] for k in sorted(out)}


def averages(foam):
    """Kelvin's foam with a unit on corners: the kinds, the arrow each unit makes for given charges, and the pushes that go with it if units were independent."""
    up = list(range(foam.count))

    def root(a):
        while up[a] != a:
            a = up[a]
        return a

    for cells, ends in foam.seams:
        far = [next(c for c, s in foam.corners[v] if (c, tuple(np.add(s, h))) not in cells) for v, h in ends]
        up[root(far[0])] = root(far[1])
    kinds = sorted({root(c) for c in range(foam.count)})
    kind = {c: kinds.index(root(c)) for c in range(foam.count)}
    m = np.zeros((4, 4))
    for corner in foam.corners:
        r = np.zeros((4, 3))
        for c, s in corner:
            r[kind[c]] = foam.places[c] + np.array(s) @ foam.box
        r -= r.mean(axis=0)
        m += r @ r.T / 3
    m /= len(foam.corners)
    v = np.linalg.pinv(m)
    cost = lambda a, b: v[a, a] + v[b, b] - 2 * v[a, b]
    costs = sorted(cost(0, k) for k in range(1, 4))
    share = sorted(-v[0, k] / v[0, 0] for k in range(1, 4))
    return {"costs of one more of one kind and one less of another, least one as 1": [float(c / costs[0]) for c in costs], "how the other three kinds answer the push of one": [float(s) for s in share]}


def levels(tube):
    """The parts of a tube as costs above the lowest one, gathered into levels, and the middle of the lowest level."""
    p = {tuple(map(int, k.split())): v for k, v in tube["ln root per layer"].items()}
    top = max(p.values())
    out = []
    for k in sorted(p, key=lambda k: -p[k]):
        if out and abs(top - p[k] - out[-1][0]) < 1e-6:
            out[-1][1].append(k)
        else:
            out.append([top - p[k], [k]])
    center = float(np.mean([k[2] for k in out[0][1]]))
    return out, center


def fitted(tube):
    """The square form cost = e + A (a^2 + b^2) + B (c - center)^2 through the three lowest levels, which fix it."""
    low, center = levels(tube)
    rows = [[1, a * a + b * b, (c - center) ** 2] for _, ks in low[:3] for a, b, c in ks]
    costs = [e for e, ks in low[:3] for _ in ks]
    e, A, B = np.linalg.lstsq(np.array(rows, float), np.array(costs), rcond=None)[0]
    return {"A": float(A), "B": float(B), "ratio": float(.5 + B / A), "worst miss": float(np.abs(np.array(rows) @ (e, A, B) - costs).max())}


def direct(tube):
    """The costs of one more of one kind and one less of another as they stand, where the lowest part is a single one."""
    low, center = levels(tube)
    if len(low[0][1]) > 1:
        return None
    cost = {k: e for e, ks in low for k in ks}
    c = int(center)
    pair = [cost[k] for k in ((2, 0, c), (-2, 0, c), (0, 2, c), (0, -2, c))]
    others = [cost[(a, b, c + d)] for a in (1, -1) for b in (1, -1) for d in (2, -2) if (a, b, c + d) in cost]
    return {"kinds that share a square window": float(np.mean(pair)), "the other two": [float(min(others)), float(max(others))], "ratio": float(np.mean(others) / np.mean(pair))}


def main():
    out = {}
    lib = ft.library()
    out["boxes counted out in full"] = {}
    for what, vectors, layers in (("seams", ((2, 2), (-2, 4)), 4), ("seams", ((2, 2), (-2, 4)), 6), ("seams", ((4, 0), (0, 6)), 4), ("corners", ((4, 0), (0, 4)), 4), ("corners", ((4, 0), (0, 4)), 6)):
        a, b = count_out(what, vectors, layers), closed_table(what, vectors, layers, lib)
        out["boxes counted out in full"]["%s %s, %d layers" % (what, vectors, layers)] = [a, b]
        assert a == b, (what, vectors, layers, a, b)
        print(what, vectors, layers, a, b, flush=True)
    out["roots"] = {}
    for what, N in (("seams", 3), ("corners", 4)):
        for t in load("tubes_%s_%d.json" % (what, N)):
            e = roots(what, tuple(map(tuple, t["vectors"])), lib)
            kept = sorted(t["ln root per layer"].values(), reverse=True)
            worst = max(np.abs(e - x).min() for x in kept)
            out["roots"]["%s %d" % (what, N)] = {"largest": [float(e[0]), kept[0]], "worst miss of any part": float(worst)}
            print(what, N, e[:4], kept[:4], worst, flush=True)
            assert abs(e[0] - kept[0]) < 1e-7 and worst < 1e-6
    packed = fo.packings()
    foams = {k: fo.Foam(*v) for k, v in packed.items()}
    out["ranks"] = {}
    for name, f in foams.items():
        C, V = f.count, len(f.corners)
        lists = {"windows": ([fo.tally(c for c, _ in w[0]) for w in f.windows], C), "seams": ([fo.tally(c for c, _ in s[0]) for s in f.seams], C), "corners": ([fo.tally(c for c, _ in k) for k in f.corners], C),
                 "seams, corners keep count too": ([fo.tally([c for c, _ in s[0]] + [C + v for v, _ in s[1]]) for s in f.seams], C + V)}
        for kind, (rows, width) in lists.items():
            r = {p: rank_mod(rows, width, p) for p in (2, 3, 5, 7, 1000003)}
            d, rank = fo.smith(rows, width)
            assert r[1000003] == rank, (name, kind, r, rank)
            for p in (2, 3, 5, 7):
                assert rank - r[p] == sum(x % p == 0 for x in d), (name, kind, p, r, d)
            out["ranks"]["%s, %s" % (name, kind)] = {str(p): n for p, n in r.items()}
    print("ranks agree on", len(out["ranks"]), "lists", flush=True)
    out["shortest closed ways of seams"] = {n: closed_ways(foams[n]) for n in ("Kelvin", "Weaire-Phelan")}
    out["shortest closed ways of the four-port net itself"] = four_port_ways()
    print(out["shortest closed ways of seams"], out["shortest closed ways of the four-port net itself"], flush=True)
    out["averages"] = averages(foams["Kelvin"])
    print(out["averages"])
    out["partners from the tubes"] = {}
    for N in (8, 10, 12):
        t = load("tubes_corners_%d.json" % N)[0]
        out["partners from the tubes"][str(N)] = {"fit": fitted(t), "direct": direct(t)}
        print(N, out["partners from the tubes"][str(N)])
    rng = np.random.default_rng(7)
    out["phases thrown at random"] = {}
    for name in ("Kelvin", "Weaire-Phelan", "random 1", "random 2", "random 3", "cubes, shaken"):
        f = foams[name]
        seen, most = Counter(), 0
        for _ in range(300):
            phase = rng.integers(0, 3, f.count)
            full = [len({phase[c] for c, _ in s[0]}) == 3 for s in f.seams]
            at = [0] * len(f.corners)
            for x, s in zip(full, f.seams):
                for v, _ in s[1]:
                    at[v] += x
            seen.update(at)
            most = max(most, sum(full) / len(full))
        out["phases thrown at random"][name] = {"seams with all three phases at a corner": {str(k): seen[k] for k in sorted(seen)}, "most in one throw": most}
        assert set(seen) <= {0, 2}
    print(out["phases thrown at random"])
    json.dump(out, open(os.path.join(HERE, "check.json"), "w"), indent=1)


def four_port_ways():
    """The net used so far (diamond's), as corners joined by nearest steps, put through the same count of shortest closed ways."""
    share, box = fo.crystal(fo.FCC + [tuple(np.add(f, .25)) for f in fo.FCC], np.eye(3), (3, 3, 3))
    n = len(share)

    class Net:
        pass

    net = Net()
    net.corners = [None] * n
    net.seams = []
    places = share @ box
    for i in range(n):
        for h in np.ndindex(3, 3, 3):
            h = tuple(int(x) - 1 for x in h)
            d = np.linalg.norm(places + np.array(h) @ box - places[i], axis=1)
            for j in np.nonzero((d > 1e-6) & (d < 3 ** .5 / 4 + 1e-6))[0]:
                if (j, h) > (i, (0, 0, 0)) and (j != i):
                    if j > i:
                        net.seams.append((None, [(i, (0, 0, 0)), (int(j), h)]))
    assert len(net.seams) == 2 * n
    return closed_ways(net)


if __name__ == "__main__":
    main()
