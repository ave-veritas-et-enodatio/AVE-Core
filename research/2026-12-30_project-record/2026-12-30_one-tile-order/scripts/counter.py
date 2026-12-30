"""Counter-cases to two of the "no"s.
A. "Light must feel the order's hand." Try: links that feel only the outline of the shape (which cubes belong together), not its
   keys. The outline is its own mirror image, so its strengths are the same after the six turns and mirrors that keep it.
B. "The order sets no strength." Try: let the order repeat itself block by block and see which strengths survive the grouping."""
import sys, json, itertools, numpy as np; sys.path.insert(0, '/mnt/project-files/one-tile-order/scripts')
from chair_light import *
KEEP = [np.array([[1 if p[i] == j else 0 for j in range(3)] for i in range(3)]) for p in itertools.permutations(range(3))]    # they keep the missing corner (1,1,1)
def outline_strengths(r):
    """random strengths, made alike under the six turns and mirrors of the outline"""
    cap, coil = 2.0**r.uniform(-1, 1, (7, 6)), 2.0**r.uniform(-1, 1, (7, 12)); C, L = np.zeros_like(cap), np.zeros_like(coil); mid = 2 * CELLS - 1
    for M in KEEP:
        for q in range(7):
            q2 = int(np.nonzero((mid == M @ mid[q]).all(1))[0][0])
            for s in range(6): C[q2, int(np.nonzero((SIDES == M @ SIDES[s]).all(1))[0][0])] += np.log(cap[q, s]) / 6
            for e in range(12): L[q2, EDGEV[tuple(M @ edge_vec(*EDGES[e]))]] += np.log(coil[q, e]) / 6
    return np.exp(C), np.exp(L)
if __name__ == '__main__':
    if sys.argv[1] == 'A':
        seed, m = int(sys.argv[2]), int(sys.argv[3]); r = np.random.default_rng(seed); cap, coil = outline_strengths(r); full = np.random.default_rng(seed); c2, l2 = 2.0**full.uniform(-1, 1, (7, 6)), 2.0**full.uniform(-1, 1, (7, 12)); U = dirs(6, 7)
        for nm, c, l in (('feels only the outline', cap, coil), ('feels the keys, too', c2, l2)):
            H = []
            for g in range(0, 24, 4):                                    # six starting turns, so that the border of the box averages out
                a, p, _ = labels(m, seed_cell=0, seed_turn=g); b = build(a, p, c, l, 'x'); b.pace2(); x = tensor(b, U=U[:3]); H += list(x[:, 3] / (x[:, 0] + x[:, 1]))
            print(json.dumps(dict(case=nm, seed=seed, m=m, hand=float(np.mean(H)), error=float(np.std(H) / len(H)**.5), contrast=float(c.max() / c.min()))), flush=True)
    else:
        from chair_even import grow_block, networks, bulk
        out = []
        for seed in range(1, 9):
            r = np.random.default_rng(seed); cap = 2.0**r.uniform(-1, 1, (7, 6)); coil = 2.0**r.uniform(-1, 1, (7, 12)); row = []
            for m in (3, 4, 5): C, L = networks(*grow_block(m, 0, 0), cap, coil); e, u = np.trace(bulk(C)) / 3, np.trace(bulk(L)) / 3; row.append((1 / (e * u)**.5, (u / e)**.5))
            out.append(row); print('strengths drawn', seed, ' pace', [round(x[0], 5) for x in row], ' coil over capacitor (root)', [round(x[1], 5) for x in row], flush=True)
