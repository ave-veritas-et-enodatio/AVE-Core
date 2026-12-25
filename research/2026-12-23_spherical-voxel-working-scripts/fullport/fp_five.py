"""The same layers worked in a second, leaner way that also reaches five voxels a layer. Usage: fp_five.py <voxels: 2, 4 or 5> <nodes: 1 or 0> <flow> <weights>
Appends to five_<voxels>_<nodes>_<flow>.json.

What a voxel lets through depends only on the flow that comes in from below, up to a node. So between two layers it is enough to know, for each voxel, that flow; the two contacts
below it that make the flow can be summed over, and so can the two above. The cell for five voxels is the square with sides (6,2) and (-2,6)."""
import json, os, sys, time
import numpy as np
import fp_layers as L

HERE = os.path.dirname(os.path.abspath(__file__))
L.SIDES[5] = ((6, 2), (-2, 6))


def fillings(m, flow, nodes):
    """All fillings of m contacts with the flow asked for, up to whole nodes if they are allowed, put together from two halves. One small number for each contact."""
    half = m // 2
    side = []
    for c in (half, m - half):
        d = np.indices((9,) * c).reshape(c, -1).astype(np.int8)
        f = L.UP[d].sum(0)                                   # flow of each filling of this half
        side.append((d, f - f.min(1)[:, None] if nodes else f))
    goal = np.array(flow) - (min(flow) if nodes else 0)
    second = {}
    for i, f in enumerate(map(tuple, side[1][1])):
        second.setdefault(f, []).append(i)
    first = {}
    for i, f in enumerate(map(tuple, side[0][1])):
        first.setdefault(f, []).append(i)
    a, b = [], []
    for f, ones in first.items():
        g = goal - np.array(f)
        others = second.get(tuple(g - g.min() if nodes else g))
        if others:
            a.append(np.repeat(np.array(ones, np.int32), len(others)))
            b.append(np.tile(np.array(others, np.int32), len(ones)))
    a, b = np.concatenate(a), np.concatenate(b)
    return [side[0][0][c][a] for c in range(half)] + [side[1][0][c][b] for c in range(m - half)]


def steps(n, nodes, flow):
    """For each of the four kinds of layer: for every filling of the contacts above it, which set of flows it goes out from and which one it arrives at. And the number of taken contacts."""
    m = 2 * n
    digits = fillings(m, flow, nodes)
    taken = np.zeros(len(digits[0]), np.int8)
    for d in digits:
        taken += d > 0
    pair, names = np.empty((9, 9), np.int32), {}             # the flow of two contacts, as one number; flows that differ by a node are one if nodes are allowed
    for a in range(9):
        for b in range(9):
            f = L.UP[a] + L.UP[b]
            pair[a, b] = names.setdefault(tuple(f - f.min() if nodes else f), len(names))

    def number(order):
        key = np.zeros(len(taken), np.int32)
        for v in range(n):
            key *= len(names)
            key += pair[digits[order[2 * v]], digits[order[2 * v + 1]]]
        return key
    low = number(list(range(m)))
    there = np.zeros(len(names) ** n, bool)
    there[low] = True
    place = np.cumsum(there, dtype=np.int32) - 1
    out, offset, low = [], np.array((0, 0)), place[low]
    for k in range(4):
        order, offset = L.carry(n, k, offset)
        high = number(order)
        assert there[high].all()
        out.append((low, place[high]))
    return out, taken, int(there.sum()), len(taken)


def factor(kinds, taken, size, x, v=None, tol=1e-11, most=100):
    w = (float(x) ** np.arange(taken.max() + 1))[taken]
    v = np.ones(size) if v is None else v
    old = None
    for rounds in range(most):
        grown = 1.0
        for low, high in kinds:
            v = np.bincount(high, w * v[low], size)
            s = np.linalg.norm(v)
            grown *= s
            v = v / s
        if old is not None and abs(grown / old - 1) < tol:
            break
        old = grown
    return grown ** .25, v, rounds + 1


if __name__ == "__main__":
    n, nodes, flow = int(sys.argv[1]), sys.argv[2] == "1", tuple(int(f) for f in sys.argv[3].split(","))
    begun = time.time()
    kinds, taken, size, count = steps(n, nodes, flow)
    print("ready", size, "sets of flows,", count, "fillings, %.0f s" % (time.time() - begun), flush=True)
    name = os.path.join(HERE, "five_%d_%s_%s.json" % (n, sys.argv[2], sys.argv[3].replace(",", "_")))
    done = json.load(open(name)) if os.path.exists(name) else {"voxels in a layer": n, "nodes": nodes, "flow": flow, "sets of flows": size, "fillings of a cut": count, "factor": {}}
    v = None
    for x in sys.argv[4].split(","):
        lam, v, rounds = factor(kinds, taken, size, float(x), v)
        done["factor"][x] = lam
        print(n, nodes, flow, "x", x, "factor %.12f" % lam, "rounds", rounds, "%.0f s" % (time.time() - begun), flush=True)
        json.dump(done, open(name, "w"), indent=1)
