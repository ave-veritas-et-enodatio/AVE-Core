"""Three voxels round a seam in the other thread's full model, contact set so that a closed ring neither pays nor costs."""
import sys
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import re_both as R
from scipy.optimize import brentq

tri = {"Kelvin's seam": None, "even seam": None}
def ways(points):
    p = np.array(points, float)
    return [p[1] - p[0], p[2] - p[1], p[0] - p[2]]
kel = ways([[-.5, 0, 0], [.5, 0, 0], [0, .5, .5]])
eq = ways([[0, 0, 0], [1, 0, 0], [.5, np.sqrt(3) / 2, 0]])
cases = [("Kelvin's seam", kel), ("even seam", eq)] + [("no order %d" % k, n) for k, n, a in R.triangles(4, 85, seed=9500)]
if __name__ != "__main__":
    cases = []
for name, w in cases:
    net = R.Net(3, [(0, 1, w[0]), (1, 2, w[1]), (2, 0, w[2])])
    full = slice(net.start[7], net.start[7] + 27)
    ring = np.linalg.eigvalsh(net.contacts[full, full].toarray())[0]
    M = {r: net.moving(net.rule(r)) for r in ("plain", "port")}
    for E in (1., 4., 14.):
        out = []
        for x in (0., .5, .9, 1., 1.1):
            J = x * 3 / -ring                                  # x = 1: the ring's three units are just paid
            row = []
            for g in (.1, .3, 1.):
                H = net.still(E, 1., J)
                e = {r: net.lowest(H - g * M[r], tol=1e-12)[0][0] for r in M}
                row.append(e["port"] - e["plain"])
            out.append("x %.1f: %s" % (x, " ".join("%+.1e" % r for r in row)))
        print("%-14s ring %.3f J, balance at J %.3f | price %4.1f | port minus plain, moves .1 .3 1 | %s" % (name, ring, 3 / -ring, E, " | ".join(out)), flush=True)
