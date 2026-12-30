"""Two electrons on a voxel with a ring of six neighbors (7 voxels, 12 walls, 6 seams), lines free to move."""
import sys, itertools
import numpy as np
import mk
from mk import Piece
from makes import Mixed, low
old = mk.piece
def piece(name):
    if name != "7": return old(name)
    x = np.array([(0, 0, 0), (2, 0, 0), (1, 1, -1), (0, 2, 0), (-1, 1, 1), (0, 0, 2), (1, -1, 1)], float)
    walls = [(i, j) for i, j in itertools.combinations(range(7), 2) if np.sum((x[i] - x[j]) ** 2) < 4.5]
    idx = {w: k for k, w in enumerate(walls)}
    seams = [(idx[(i, j)], idx[(j, k)], idx[(i, k)]) for i, j, k in itertools.combinations(range(7), 3) if (i, j) in idx and (j, k) in idx and (i, k) in idx]
    return x, walls, seams
mk.piece = piece
if __name__ == "__main__":
    rng = np.random.default_rng(3)
    cnt = lambda e: int(np.sum(e < e[0] + 1e-6))
    for make in sys.argv[1]:
        p = Mixed("7", make).build(2)
        print("make", make, "walls", len(p.walls), "seams", len(p.seams), "states", p.size, flush=True)
        for n in range(int(sys.argv[2])):
            t = rng.uniform(.5, 1.5, len(p.walls)); g = rng.uniform(.5, 1.5, len(p.seams))
            line = []
            for x in (0., .3, 1., 3.):
                e, f = low(p, x * g, t, False), low(p, x * g, t, True)
                line.append("%.1f: %d state(s) %.4f next %.4f (extra minus %d, %.4f)" % (x, cnt(e), e[0], e[min(cnt(e), 7)], cnt(f), f[0]))
            print("   " + " | ".join(line), flush=True)
