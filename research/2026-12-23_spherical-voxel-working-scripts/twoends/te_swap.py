"""Q1817: does a swap of two double ends count minus on a real foam?

Three double ends come to one corner from three directions. A move takes the line's end through walls and the partner's end
through seams; the partner's end shifts the phase of every wall as the field at rest asks. Doing crossing j before or after
crossing k then differs by  l_j . a^k - l_k . a^j  (l: the walls the line's end goes through, a: the shifts the partner's end
leaves). The sum over the three pairs is the phase of a swap (Levin and Wen's test with three arms).
Usage: te_swap.py <foam> <voxels or cells> <arm> <corners to try>. Writes out/swap_<foam>_<voxels>_<arm>.json."""
import itertools
import sys

import numpy as np
import scipy.sparse.csgraph as graph

import te_common as te


def arm(foam, links, start, goal):
    """The way of a partner's end from corner to corner along seams, and of a line's end beside it through walls."""
    dist, before = graph.dijkstra(links, indices=goal, return_predecessors=True)
    way = [start]
    while way[-1] != goal:
        way.append(before[way[-1]])
    seams, signs, walls, wsign, at = [], [], [], [], foam.voxels[start][0]
    for a, b in zip(way[:-1], way[1:]):
        shared = [f for f in foam.seams[a] if f in foam.seams[b]]
        assert len(shared) == 1
        seams.append(shared[0])
        signs.append(foam.d2[a, shared[0]])                     # plus if it leaves the corner the way the seam counts
        if at not in foam.voxels[b]:                            # step aside, inside the corner it is still at
            common = [v for v in foam.voxels[a] if v in foam.voxels[b]]
            w, s = te.wall(foam, a, at, common[0])
            walls.append(w)
            wsign.append(s)
            at = common[0]
    return np.array(seams), np.array(signs), walls, wsign, foam.voxels[start][0], at


def one_swap(foam, field, links, goal, starts):
    """Off half a turn, for each choice of the voxels in which the three line ends start and in which they arrive."""
    arms = [arm(foam, links, s, goal) for s in starts]
    a = [field.shift(x[0], x[1]) for x in arms]

    def along(j, k, first, last):
        """l_j . a^k, with the line's end starting in voxel `first` of its corner and arriving in voxel `last`."""
        _, _, walls, wsign, v0, v1 = arms[j]
        total = sum(s * a[k][w] for w, s in zip(walls, wsign))
        for corner, p, q in ((starts[j], first, v0), (goal, v1, last)):
            if p != q:
                w, s = te.wall(foam, corner, p, q)
                total += s * a[k][w]
        return total

    off = np.empty((4, 4, 4, 4))
    begin = [foam.voxels[s] for s in starts]
    for x, last in enumerate(foam.voxels[goal]):
        tab = {(j, k): [along(j, k, v, last) for v in begin[j]] for j in range(3) for k in range(3) if j != k}
        for y in itertools.product(range(4), repeat=3):
            c = sum(tab[j, k][y[j]] - tab[k, j][y[k]] for j, k in ((0, 1), (1, 2), (2, 0)))
            off[(x, *y)] = np.angle(np.exp(1j * (c - np.pi)))
    return off


if __name__ == "__main__":
    name, size, length, tries = sys.argv[1], int(sys.argv[2]), float(sys.argv[3]), int(sys.argv[4])
    foam = te.Foam(*(te.kelvin(size) if name == "Kelvin" else te.evened(size, int(name))))
    field = te.Field(foam)
    links = te.along_seams(foam)
    rng = np.random.default_rng(7)
    rows = []
    for _ in range(tries):
        goal = int(rng.integers(foam.nc))
        turn = np.linalg.qr(rng.normal(size=(3, 3)))[0]         # three directions at right angles, turned at random
        away = foam.middle - foam.middle[goal]
        away -= foam.side * np.round(away / foam.side)
        r = np.linalg.norm(away, axis=1)
        starts = [int(np.argmin(np.where(r >= length, np.linalg.norm(away - length * u, axis=1), 9e9))) for u in turn]
        off = one_swap(foam, field, links, goal, starts)
        rows.append({"arms": [float(r[s]) for s in starts], "off half a turn, mean over the voxels, in shares of half a turn": float(off.mean() / np.pi),
                     "one choice of voxels: middle and most": [float(np.median(np.abs(off)) / np.pi), float(np.abs(off).max() / np.pi)]})
    mean = np.array([x["off half a turn, mean over the voxels, in shares of half a turn"] for x in rows])
    data = {"voxels": foam.n, "side of the box": foam.side, "arm at least": length, "swaps": rows, "mean off, all swaps": float(mean.mean()),
            "worst swap": float(np.abs(mean).max()), "line ends alone, partner ends alone": [0.0, 0.0]}
    te.save("swap_%s_%d_%g.json" % (name, foam.n, length), data)
    print(name, foam.n, "side %.2f" % foam.side, "arm", length, "| off half a turn, in shares of it: mean %.4f, worst swap %.4f" % (mean.mean(), np.abs(mean).max()),
          "| one choice of voxels: middle %.3f, most %.3f" % (np.median([x["one choice of voxels: middle and most"][0] for x in rows]), max(x["one choice of voxels: middle and most"][1] for x in rows)))
