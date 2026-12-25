"""Foams as lists: voxels, windows, seams and corners in a box that repeats, and what a whole unit on a window, a seam or a corner comes apart into.
Test note: research/2026-12-25_if-voxels-fill-space-like-foam-..._prereg.md, lines Q1500 to Q1503, Q1506 to Q1508. Counting only. Writes cells.json."""
import json
import os
from collections import defaultdict
from math import gcd

import numpy as np
from scipy.spatial import Voronoi, cKDTree

FCC = [(0, 0, 0), (.5, .5, 0), (.5, 0, .5), (0, .5, .5)]


def crystal(base, box, repeat):
    """Points of a crystal in a box of so many cells along each side, as shares of that box, and the box."""
    box, repeat = np.array(box, float), np.array(repeat)
    points = [(np.array(b) + (i, j, k)) / repeat for i in range(repeat[0]) for j in range(repeat[1]) for k in range(repeat[2]) for b in base]
    return np.mod(np.array(points), 1), box * repeat[:, None]


def srs_points():
    """The eight places of the three-port net in its cube, and their centered copies."""
    p = [(1, 1, 1), (3, 7, 5), (7, 5, 3), (5, 3, 7)]
    first = [np.array(q) / 8 for q in p]
    return [tuple(np.mod(q + s, 1)) for q in first for s in (np.zeros(3), np.full(3, .5))]


def packings():
    cube = np.eye(3)
    rng = np.random.default_rng(20261225)
    stack, box = crystal([(0, 0, 0)], cube, (4, 4, 4))
    out = {
        "Kelvin": crystal([(0, 0, 0), (.5, .5, .5)], cube, (2, 2, 2)),
        "Weaire-Phelan": crystal([(0, 0, 0), (.5, .5, .5), (.25, .5, 0), (.75, .5, 0), (0, .25, .5), (0, .75, .5), (.5, 0, .25), (.5, 0, .75)], cube, (2, 2, 2)),
        "squashed balls, fcc": crystal(FCC, cube, (2, 2, 2)),
        "squashed balls, hcp": crystal([(0, 0, 0), (1 / 3, 1 / 3, .5)], [(1, 0, 0), (.5, 3 ** .5 / 2, 0), (0, 0, (8 / 3) ** .5)], (3, 3, 2)),
        "cubes": (stack, box),
        "cubes, shaken": (np.mod(stack + rng.uniform(-1 / 20, 1 / 20, stack.shape) / 4, 1), box),
    }
    for n in (1, 2, 3):
        out["random %d" % n] = (rng.random((60, 3)), cube * 60 ** (1 / 3))
    out["four-port net, swollen"] = crystal(FCC + [tuple(np.add(f, .25)) for f in FCC], cube, (2, 2, 2))
    out["three-port net, swollen"] = crystal(srs_points(), cube, (2, 2, 2))
    return out


class Foam:
    """Windows, seams and corners of the voxels that flat walls half way between points make. Each list item carries its voxels as (number, box shift)."""

    def __init__(self, share, box):
        self.box, self.count = np.array(box), len(share)
        shifts = np.array([(i, j, k) for i in range(-1, 2) for j in range(-1, 2) for k in range(-1, 2)])
        every = (share[None] + shifts[:, None]).reshape(-1, 3)
        owner = [(n % self.count, tuple(int(x) for x in shifts[n // self.count])) for n in range(len(every))]
        v = Voronoi(every @ self.box)
        size = abs(np.linalg.det(self.box) / self.count) ** (1 / 3)
        finite = np.abs(v.vertices).max(axis=1) < 1e3 * size
        tree = cKDTree(np.where(finite[:, None], v.vertices, 1e6 * size + np.arange(len(v.vertices))[:, None] * size))
        name = list(range(len(v.vertices)))
        for a, b in sorted(tree.query_pairs(1e-6 * size)):
            name[max(a, b)] = min(name[a], name[b])
        inverse = np.linalg.inv(self.box)
        home = lambda x: tuple(int(n) for n in np.floor(np.array(x) @ inverse + 1e-7))
        at_seam, at_corner, rings = defaultdict(set), defaultdict(set), []
        for (p, q), ring in zip(v.ridge_points, v.ridge_vertices):
            if -1 in ring:
                continue
            ring = [name[n] for n in ring]
            ring = [n for i, n in enumerate(ring) if n != ring[i - 1]]
            if len(set(ring)) < 3:
                continue
            rings.append((int(p), int(q), ring))
            for i, n in enumerate(ring):
                at_seam[tuple(sorted((ring[i - 1], n)))].update((int(p), int(q)))
                at_corner[n].update((int(p), int(q)))
        less = lambda n, h: (owner[n][0], tuple(a - b for a, b in zip(owner[n][1], h)))
        place = {}
        self.corners = []
        for n, cells in sorted(at_corner.items()):
            if home(v.vertices[n]) == (0, 0, 0):
                place[tuple(np.round(v.vertices[n] / size, 5))] = len(self.corners)
                self.corners.append(sorted(owner[c] for c in cells))
        points = cKDTree([k for k in place])
        numbers = list(place.values())

        def corner(n, h):
            here = home(v.vertices[n])
            d, i = points.query((v.vertices[n] - np.array(here) @ self.box) / size)
            assert d < 1e-3, d
            return numbers[i], tuple(a - b for a, b in zip(here, h))

        self.seams, self.windows = [], []
        for (a, b), cells in sorted(at_seam.items()):
            h = home((v.vertices[a] + v.vertices[b]) / 2)
            if h == (0, 0, 0):
                self.seams.append((sorted(owner[c] for c in cells), [corner(a, h), corner(b, h)]))
        area = []
        for p, q, ring in rings:
            x = v.vertices[ring]
            h = home(x.mean(axis=0))
            if h == (0, 0, 0):
                self.windows.append((sorted((owner[p], owner[q])), len(ring)))
                area.append(float(np.linalg.norm(sum(np.cross(x[i - 1] - x[0], x[i] - x[0]) for i in range(len(x)))) / 2))
        self.area = area
        self.places = np.array([s @ self.box for s in share])
        self.corner_places = np.array([np.array(k) * size for k in place])


def smith(rows, width):
    """Plainest form over the whole numbers of a list of rows {column: number}. Gives the numbers on the diagonal that are not 1, and the rank."""
    rows = [dict(r) for r in rows if r]
    rank = 0
    where = defaultdict(set)
    for i, r in enumerate(rows):
        for c in r:
            where[c].add(i)
    live = set(range(len(rows)))
    again = True
    while again:
        again = False
        for i in sorted(live, key=lambda i: len(rows[i])):
            if i not in live:
                continue
            if not rows[i]:
                live.discard(i)
                continue
            unit = [c for c, x in rows[i].items() if abs(x) == 1]
            if not unit:
                continue
            c = min(unit, key=lambda c: len(where[c]))
            x = rows[i][c]
            for j in list(where[c]):
                if j == i:
                    continue
                f = rows[j][c] * x
                for d, y in rows[i].items():
                    new = rows[j].get(d, 0) - f * y
                    if new:
                        rows[j][d] = new
                        where[d].add(j)
                    elif d in rows[j]:
                        del rows[j][d]
                        where[d].discard(j)
            for d in rows[i]:
                where[d].discard(i)
            live.discard(i)
            rank += 1
            again = True
    rest = [rows[i] for i in live if rows[i]]
    columns = sorted({c for r in rest for c in r})
    m = [[r.get(c, 0) for c in columns] for r in rest]
    diagonal = []
    while m and any(any(r) for r in m):
        x, i, j = min((abs(m[i][j]), i, j) for i in range(len(m)) for j in range(len(m[0])) if m[i][j])
        m[0], m[i] = m[i], m[0]
        for r in m:
            r[0], r[j] = r[j], r[0]
        clean = False
        while not clean:
            clean = True
            for i in range(1, len(m)):
                f = m[i][0] // m[0][0]
                m[i] = [a - f * b for a, b in zip(m[i], m[0])]
                if m[i][0]:
                    m[0], m[i] = m[i], m[0]
                    clean = False
            for j in range(1, len(m[0])):
                f = m[0][j] // m[0][0]
                for r in m:
                    r[j] -= f * r[0]
                if m[0][j]:
                    for r in m:
                        r[0], r[j] = r[j], r[0]
                    clean = False
            if clean:
                for i in range(1, len(m)):
                    if any(a % m[0][0] for a in m[i]):
                        m[0] = [a + b for a, b in zip(m[0], m[i])]
                        clean = False
                        break
        diagonal.append(abs(m[0][0]))
        m = [r[1:] for r in m[1:]]
    return sorted(d for d in diagonal if d != 1), rank + len(diagonal)


def tally(items):
    """One row for a unit: which marks it leaves, counted."""
    row = defaultdict(int)
    for i in items:
        row[i] += 1
    return dict(row)


def light(foam, marks, rows, places):
    """How many of the rules stop being independent for an endlessly long pattern, and how fast they part again along several directions."""
    out = []
    n0 = None
    for way in [(1, 0, 0), (0, 1, 0), (0, 0, 1), (1, 1, 0), (1, -1, 1), (1, 2, 3)]:
        way = np.array(way) / np.linalg.norm(way)
        for step in (0, 1e-3, 2e-3):
            m = np.zeros((len(rows), marks), complex)
            for i, row in enumerate(rows):
                for n, shift in row:
                    m[i, n] += np.exp(1j * step * way @ (places[n] + np.array(shift) @ foam.box))
            s = np.linalg.svd(m, compute_uv=False) if len(rows) >= marks else np.zeros(1)
            if step == 0:
                n0 = int((s < 1e-9).sum())
            else:
                out.append([float(x / step) for x in sorted(s)[:n0]])
    return n0, out


def main():
    result = {}
    for name, (share, box) in packings().items():
        f = Foam(share, box)
        C, V = f.count, len(f.corners)
        r = {"voxels": C, "windows": len(f.windows), "seams": len(f.seams), "corners": V}
        r["windows of a voxel"] = 2 * len(f.windows) / C
        r["voxels at a seam"] = {str(k): sum(len(s[0]) == k for s in f.seams) for k in sorted({len(s[0]) for s in f.seams})}
        r["voxels at a corner"] = {str(k): sum(len(c) == k for c in f.corners) for k in sorted({len(c) for c in f.corners})}
        ports = [0] * V
        for s in f.seams:
            for c, _ in s[1]:
                ports[c] += 1
        r["seams at a corner"] = {str(k): ports.count(k) for k in sorted(set(ports))}
        r["sides of a window"] = {str(k): sum(w[1] == k for w in f.windows) for k in sorted({w[1] for w in f.windows})}
        r["Euler"] = C - len(f.windows) + len(f.seams) - V
        # what units come apart into
        on = {"windows": [tally(c for c, _ in w[0]) for w in f.windows], "seams": [tally(c for c, _ in s[0]) for s in f.seams], "corners": [tally(c for c, _ in k) for k in f.corners]}
        r["marks"] = {}
        for kind, rows in on.items():
            d, rank = smith(rows, C)
            r["marks"][kind] = {"free numbers": C - rank, "counts in": d}
        both = [tally([c for c, _ in s[0]] + [C + v for v, _ in s[1]]) for s in f.seams]
        d, rank = smith(both, C + V)
        r["marks"]["seams, corners keep count too"] = {"free numbers": C + V - rank, "counts in": d}
        three_four = set(r["voxels at a seam"]) == {"3"} and set(r["voxels at a corner"]) == {"4"}
        if three_four:
            charge = [-2] * C + [3] * V
            r["marks"]["seams, corners keep count too"]["3 and -2 add to nought on every seam"] = all(sum(charge[m] * n for m, n in row.items()) == 0 for row in both)
            # kinds: the two voxels at the far ends of a seam
            up = list(range(C))

            def root(a):
                while up[a] != a:
                    a = up[a]
                return a

            for cells, ends in f.seams:
                far = [next(c for c, s in f.corners[v] if (c, tuple(np.add(s, h))) not in cells) for v, h in ends]
                up[root(far[0])] = root(far[1])
            kinds = sorted({root(c) for c in range(C)})
            r["kinds of voxel by far ends"] = len(kinds)
            r["every corner has one of each kind"] = len(kinds) == 4 and all(len({root(c) for c, _ in k}) == 4 for k in f.corners)
            if len(kinds) == 4:
                phase = dict(zip(kinds, (0, 1, 2, 2)))
                full = sum(len({phase[root(c)] for c, _ in s[0]}) == 3 for s in f.seams)
                r["share of seams with all three phases"] = full / len(f.seams)
            # how a mark moves
            step = defaultdict(set)
            seams_at = defaultdict(list)
            for cells, ends in f.seams:
                for v, h in ends:
                    seams_at[v].append({(c, tuple(np.subtract(s, h))) for c, s in cells})
            for v, group in seams_at.items():
                for a in group:
                    for b in group:
                        gone, come = a - b, b - a
                        if len(gone) == 1 and len(come) == 1:
                            step[next(iter(gone))[0]].add(next(iter(come))[0])
            seen, edge = {0}, [0]
            while edge:
                new = {b for a in edge for b in step[a]} - seen
                seen |= new
                edge = list(new)
            r["voxels a third can reach"] = len(seen)
            places = np.concatenate([f.places, f.corner_places])
            rows = [[(c, s) for c, s in cells] + [(C + v, h) for v, h in ends] for cells, ends in f.seams]
            n0, slopes = light(f, C + V, rows, places)
            r["lights with ends and sides"] = {"rules that stop being independent": n0, "how fast they part, least over directions": min((min(s) for s in slopes if s), default=None)}
            n1, _ = light(f, C, [cells for cells, _ in f.seams], f.places)
            r["lights with sides only"] = n1
            n2, slopes = light(f, C, f.corners, f.places)
            r["lights with units on corners"] = {"rules that stop being independent": n2, "how fast they part, least over directions": min((min(s) for s in slopes if s), default=None)}
        if "net" in name:
            by = sorted(((a, w[1]) for a, w in zip(f.area, f.windows)), reverse=True)
            total = sum(f.area)
            sizes = defaultdict(lambda: [0, 0.0])
            for a, n in by:
                key = "%.4f with %d sides" % (a / total * len(f.windows), n)
                sizes[key][0] += 1
                sizes[key][1] += a / total
            r["windows by size, as many and their share of all wall"] = {k: [v[0] * 2 / C, round(v[1], 4)] for k, v in sizes.items()}
        result[name] = r
        print(name, json.dumps(r, indent=1), flush=True)
    here = os.path.dirname(os.path.abspath(__file__))
    json.dump(result, open(os.path.join(here, "cells.json"), "w"), indent=1)


if __name__ == "__main__":
    main()
