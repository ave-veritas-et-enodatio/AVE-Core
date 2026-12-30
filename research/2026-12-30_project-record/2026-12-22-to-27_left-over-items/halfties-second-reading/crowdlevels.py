"""Two electrons on a small piece whose voxels are also passed by other lines that stand still. Is the lowest level one state (they exclude) or three (they share)?"""
import sys, time
import numpy as np
import scipy.sparse as sp
from scipy.sparse.linalg import eigsh
from mk import Piece
ALL = np.array([(x, y, z) for x in (1, -1) for y in (1, -1) for z in (1, -1)] + [(2, 0, 0), (-2, 0, 0), (0, 2, 0), (0, -2, 0), (0, 0, 2), (0, 0, -2)], float)
ALL /= np.linalg.norm(ALL, axis=1)[:, None]

class Crowded(Piece):
    def __init__(self, name, make, extra, rng):
        super().__init__(name, make)
        self.frozen = {}
        for v in range(self.N):
            used = [self.dir[v, w] for w in self.ports[v]]
            free = [k for k in range(14) if all(np.linalg.norm(ALL[k] - u) > 1e-6 for u in used)]
            pick = sorted(rng.permutation(free)[:2 * extra])
            ids = []
            for k in pick:
                self.dir[v, 100 + int(k)] = ALL[k]; ids.append(100 + int(k))
            self.frozen[v] = tuple(ids)
    def space(self, v, lit):
        lit = tuple(sorted(set(lit) | set(self.frozen[v])))
        return super().space(v, lit)
    def gate(self, v, lit, flip):
        return super().gate(v, tuple(sorted(set(lit) | set(self.frozen[v]))), flip)

def low(p, g, t, k=7):
    s = np.concatenate([g, t])
    h = sp.csr_matrix((-p.D * s[p.L], (p.R, p.C)), shape=(p.size,) * 2)
    if p.size < 3000: return np.linalg.eigvalsh(h.toarray())[:k]
    return np.sort(eigsh(h, k=k, which="SA", tol=1e-8, ncv=70)[0])

if __name__ == "__main__":
    name, make, extras, draws = sys.argv[1], sys.argv[2], [int(z) for z in sys.argv[3].split(",")], int(sys.argv[4])
    rng = np.random.default_rng(int(sys.argv[5]) if len(sys.argv) > 5 else 11)
    cnt = lambda e: int(np.sum(e < e[0] + 1e-6))
    for m in extras:
        tally = {x: {} for x in (0., .3, 1., 3.)}
        t0 = time.time()
        for n in range(draws):
            p = Crowded(name, make, m, rng).build(2)
            t = rng.uniform(.5, 1.5, len(p.walls)); g = rng.uniform(.5, 1.5, len(p.seams))
            line = []
            for x in tally:
                e = low(p, x * g, t); c = cnt(e); tally[x][c] = tally[x].get(c, 0) + 1
                line.append("%.1f: %d state(s) %.4f, next %.4f" % (x, c, e[0], e[c]))
            if n < 3: print("   %s make %s, %d more lines, states %d | " % (name, make, m, p.size) + " | ".join(line), flush=True)
        print("%s make %s, %d more lines at every voxel, %d draws; how many states lie lowest, by ring moves over steps:" % (name, make, m, draws), tally, "%.0f s" % (time.time() - t0), flush=True)
