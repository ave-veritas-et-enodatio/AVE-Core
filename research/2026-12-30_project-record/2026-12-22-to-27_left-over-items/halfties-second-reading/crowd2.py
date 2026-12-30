"""Sums over many choices of ports: does the second way help the first (plus) or hinder it (minus), for spins opposite and for spins alike."""
import sys
import numpy as np
from crowd import Voxel, way
rng = np.random.default_rng(int(sys.argv[3]) if len(sys.argv) > 3 else 4)
make, spec = sys.argv[1], [tuple(int(q) for q in z.split(":")) for z in sys.argv[2].split(",")]
up, dn = np.array([0, 1, -1, 0]) / np.sqrt(2), np.array([1, 0, 0, 0.])
vx = Voxel(make)
for m, draws in spec:
    o = []
    for n in range(draws):
        q = [int(z) for z in rng.permutation(14)[:3 + 2 * m]]
        a, b, c = q[:3]; crowd = tuple(q[3:])
        A = way(vx, a, b, c, crowd); B = way(vx, c, b, a, crowd).transpose(0, 2, 1, 3, 4)
        row = []
        for s in (up, dn):
            x = np.einsum("WPRXQ,PR->WXQ", A, s.reshape(2, 2)).ravel(); y = np.einsum("WPRXQ,PR->WXQ", B, s.reshape(2, 2)).ravel()
            row += [np.real(np.vdot(x, y)), np.vdot(x, x).real, np.vdot(y, y).real]
        o.append(row)
        if len(vx.V) > 4000: vx.V.clear()
    o = np.array(o)
    f = lambda k: 2 * o[:, k].sum() / (o[:, k + 1] + o[:, k + 2]).sum()
    g = o[:, 0] - o[:, 3]
    print("make %s, %d more lines, %d choices: spins opposite %+.3f, alike %+.3f (excluding: +1 and -1); choices that pull the excluding way %d, the sharing way %d, neither %d; size of a trade against an empty voxel's %.3f" % (
        make, m, draws, f(0), f(3), (g > 1e-9).sum(), (g < -1e-9).sum(), (abs(g) <= 1e-9).sum(), np.sqrt((o[:, 1] + 3 * o[:, 4]).mean() / 4) * 8), flush=True)
