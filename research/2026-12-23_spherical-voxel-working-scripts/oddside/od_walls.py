"""Two opposite loads in an uneven foam at rest: what does one more voxel of distance cost, for walls of different sorts?
Test note: research/2026-12-25_can-a-quarks-odd-side-..._prereg.md, line Q1513. Usage: od_walls.py <foam number> <law>. Writes walls_<foam>_<law>.json, and lines_<law>.json for the picture.
A wall of area A and gap l that passes the flow D (load per area) has the voltage l * E(D) and stores A * l * (the sum of E over D). Least energy with all load kept that enters a voxel."""
import json
import os
import sys
import time

import numpy as np
from scipy.sparse import coo_matrix, diags
from scipy.sparse.linalg import cg
from scipy.spatial import Voronoi, cKDTree

HERE = os.path.dirname(os.path.abspath(__file__))
SIDE = 24       # the box holds SIDE**3 voxels, one to a unit of volume, and repeats
APART = 0.75    # no two of the points that make the voxels are closer than this
FAR = (2, 4, 6, 8)
STRONG = 0.03   # flow at which a saturating wall leaves the plain law; next to a load it is some six times as much
SHUT = 0.05     # voltage per length that a shut wall keeps however weak the flow


def law(name, d, soft):
    """Voltage per length E at the flow d, its slope, and the energy stored. soft rounds off what happens at no flow."""
    a = np.abs(d)
    if name == "plain":
        return d, np.ones_like(d), d ** 2 / 2
    if name == "closing":
        return d * (1 + (d / STRONG) ** 2), 1 + 3 * (d / STRONG) ** 2, d ** 2 / 2 + d ** 4 / (4 * STRONG ** 2)
    if name == "opening":
        r = np.sqrt(1 + (d / STRONG) ** 2)
        return d / r, 1 / r ** 3, STRONG ** 2 * (r - 1)
    if name == "shut":
        r = np.sqrt(d ** 2 + soft ** 2)
        return SHUT * d / r + d, SHUT * soft ** 2 / r ** 3 + 1, SHUT * (r - soft) + d ** 2 / 2
    power = {"square root": 0.5, "fourth root": 0.25}[name]
    r2 = d ** 2 + soft ** 2
    e = r2 ** ((power - 1) / 2)
    return d * e, e * (1 + (power - 1) * d ** 2 / r2), (r2 ** ((power + 1) / 2) - soft ** (power + 1)) / (power + 1)


def foam(number):
    """Flat walls half way between points thrown at random: for every wall its two voxels, its area and its gap."""
    rng = np.random.default_rng(1513 + number)
    count, cell = SIDE ** 3, {}
    points = []
    while len(points) < count:
        p = rng.random(3) * SIDE
        key = tuple((p // 1).astype(int))
        near = [q for i in (-1, 0, 1) for j in (-1, 0, 1) for k in (-1, 0, 1) for q in cell.get(((key[0] + i) % SIDE, (key[1] + j) % SIDE, (key[2] + k) % SIDE), [])]
        if all(np.sum((abs(p - q + SIDE / 2) % SIDE - SIDE / 2) ** 2) >= APART ** 2 for q in near):
            cell.setdefault(key, []).append(p)
            points.append(p)
    points = np.array(points)
    shifts = np.array([(i, j, k) for i in (0, -1, 1) for j in (0, -1, 1) for k in (0, -1, 1)]) * SIDE
    every = (points[None] + shifts[:, None]).reshape(-1, 3)
    owner = np.tile(np.arange(count), len(shifts))
    keep = np.all((every > -3) & (every < SIDE + 3), axis=1)
    first = np.arange(len(every)) < count
    keep |= first
    every, owner, first = every[keep], owner[keep], first[keep]
    v = Voronoi(every)
    a, b, area, gap = [], [], [], []
    for (p, q), ring in zip(v.ridge_points, v.ridge_vertices):
        if (first[q] and not first[p]) or (first[p] and first[q] and owner[p] > owner[q]):
            p, q = q, p
        if not first[p] or -1 in ring or owner[p] >= owner[q]:
            continue
        x = v.vertices[ring]
        n = sum(np.cross(x[i - 1] - x[0], x[i] - x[0]) for i in range(2, len(x)))
        a.append(owner[p])
        b.append(owner[q])
        area.append(np.linalg.norm(n) / 2)
        gap.append(np.linalg.norm(every[p] - every[q]))
    a, b, area, gap = np.array(a), np.array(b), np.array(area), np.array(gap)
    whole = area > 1e-9
    return points, a[whole], b[whole], area[whole], gap[whole]


def solve(name, load, walls, start=None):
    """The flow through every wall with the least energy. Newton's way on voltages and flows together, with the rounding made smaller step by step."""
    n, a, b, area, gap = walls
    flow = np.zeros(len(a)) if start is None else start
    volt = np.zeros(n)
    soft_steps = [1e-2, 1e-3, 1e-4] if name in ("shut", "square root", "fourth root") else [0]
    for soft in soft_steps:
        old = np.inf
        for turn in range(200):
            e, slope, _ = law(name, flow, soft)
            g = area / (gap * slope)
            # flow_new = flow + ((volt_a - volt_b) / gap - e) / slope has to keep the load
            left = load - np.bincount(a, area * (flow - e / slope), n) + np.bincount(b, area * (flow - e / slope), n)
            diagonal = np.bincount(a, g, n) + np.bincount(b, g, n)
            m = coo_matrix((np.concatenate([-g, -g, diagonal]), (np.concatenate([a, b, np.arange(n)]), np.concatenate([b, a, np.arange(n)]))), shape=(n, n)).tocsr()[1:, 1:]
            part, info = cg(m, left[1:], x0=volt[1:] - volt[0], rtol=1e-10, atol=0, maxiter=20000, M=diags(1 / diagonal[1:]))
            volt = np.concatenate([[0], part])
            assert info == 0, info
            aim = flow + ((volt[a] - volt[b]) / gap - e) / slope
            energy = lambda f: float(np.sum(area * gap * law(name, f, soft)[2]))
            step = 1.0
            if turn:
                now = energy(flow)
                while step > 1e-4 and energy(flow + step * (aim - flow)) > now + 1e-13:
                    step /= 2
            flow = flow + step * (aim - flow)
            new = energy(flow)
            if step == 1.0 and abs(old - new) < 1e-10 * max(new, 1e-3):
                break
            old = new
    lost = np.bincount(a, area * flow, n) - np.bincount(b, area * flow, n) - load
    return flow, new, float(np.abs(lost).max()), turn


def main():
    number, name = int(sys.argv[1]), sys.argv[2]
    began = time.time()
    points, a, b, area, gap = foam(number)
    n = len(points)
    walls = (n, a, b, area, gap)
    tree = cKDTree(points)
    middle = np.full(3, SIDE / 2)
    out = {"foam": number, "law": name, "voxels": n, "walls of a voxel": 2 * len(a) / n, "even flow kept": float(np.sum(area * gap) / (3 * n)), "pairs": [], "worst load lost": 0.0}
    alone = {}

    def single(p):
        if p not in alone:
            load = np.full(n, -1.0 / n)
            load[p] += 1
            _, w, lost, _ = solve(name, load, walls)
            out["worst load lost"] = max(out["worst load lost"], lost)
            alone[p] = w
        return alone[p]

    for axis in range(3):
        for far in FAR:
            way = np.eye(3)[axis] * far / 2
            p, q = int(tree.query(middle - way)[1]), int(tree.query(middle + way)[1])
            load = np.zeros(n)
            load[p], load[q] = 1, -1
            flow, w, lost, turns = solve(name, load, walls)
            out["worst load lost"] = max(out["worst load lost"], lost)
            out["pairs"].append({"axis": axis, "far": far, "distance": float(np.linalg.norm(points[p] - points[q])), "energy": w, "each alone": [single(p), single(q)], "turns": turns})
            if number == 1 and axis == 0 and far == 8 and name in ("plain", "shut"):
                near = np.abs(points[:, 2] - middle[2]) < 1.2
                here = near[a] & near[b] & (np.abs(points[a] - points[b]).max(axis=1) < SIDE / 2)
                json.dump({"voxels": [p, q], "places": {int(i): [round(float(x), 4) for x in points[i]] for i in np.nonzero(near)[0]},
                           "walls": [[int(i), int(j), round(float(s * f), 6)] for i, j, s, f in zip(a[here], b[here], area[here], flow[here])]}, open(os.path.join(HERE, "lines_%s.json" % name), "w"))
    out["seconds"] = round(time.time() - began, 1)
    json.dump(out, open(os.path.join(HERE, "walls_%d_%s.json" % (number, name.replace(" ", "_"))), "w"), indent=1)
    steps = {}
    for far, near in ((4, 2), (8, 6)):
        cost = [(two["energy"] - sum(two["each alone"]) - one["energy"] + sum(one["each alone"])) / (two["distance"] - one["distance"])
                for one, two in ((next(r for r in out["pairs"] if (r["axis"], r["far"]) == (k, near)), next(r for r in out["pairs"] if (r["axis"], r["far"]) == (k, far))) for k in range(3))]
        steps[far] = float(np.mean(cost))
    print(number, name, "a step at 2 to 4 and at 6 to 8:", steps, "share:", steps[8] / steps[4], "load lost", out["worst load lost"], "even flow", out["even flow kept"], "seconds", out["seconds"], flush=True)


if __name__ == "__main__":
    main()
