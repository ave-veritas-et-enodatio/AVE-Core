"""One voxel with all its walls, no seams: which rule lies lower, exclusion read from the lines or none? Their model in full (every state of lines and units)."""
import sys, os
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import re_both as R
import itertools

tetra = np.array([[1, 1, 1], [1, -1, -1], [-1, 1, -1], [-1, -1, 1]]) / np.sqrt(3)
cube6 = np.r_[np.eye(3), -np.eye(3)]
corners8 = np.array(list(itertools.product((1, -1), repeat=3))) / np.sqrt(3)
# three walls as at a corner of Kelvin's foam, and as in an even corner
acute = np.array([[1, 0, 0], [1, 1, 1], [1, -1, 1]], float); acute /= np.linalg.norm(acute, axis=1)[:, None]
even = np.array([[0, 1, 1], [1, 0, 1], [1, 1, 0]]) / np.sqrt(2)
rng = np.random.default_rng(4)
def closed(z, rng):
    "z ways whose sum is nought, otherwise without order"
    from scipy.optimize import least_squares
    x = rng.normal(size=(z, 3))
    f = lambda x: (x.reshape(z, 3) / np.linalg.norm(x.reshape(z, 3), axis=1)[:, None]).sum(0)
    x = least_squares(f, x.ravel(), xtol=1e-15, ftol=1e-15, gtol=1e-15).x.reshape(z, 3)
    return x / np.linalg.norm(x, axis=1)[:, None]
stars = {"3 walls, Kelvin's corner": acute, "3 walls, even corner": even, "4 walls all round": tetra, "5 walls all round, no order": closed(5, rng), "6 walls all round": cube6, "6 walls all round, no order": closed(6, rng)}
for name, n in (stars.items() if __name__ == "__main__" else ()):
    z = len(n)
    c = n @ n.T
    net = R.Net(z + 1, [(0, k + 1, n[k]) for k in range(z)])
    bare = R.Net(z + 1, [(0, k + 1, n[k]) for k in range(z)], False)
    M = {r: net.moving(net.rule(r)) for r in ("plain", "port")}
    B = {r: bare.moving(bare.rule(r)) for r in ("plain", "port")}
    print("%s: size %d, sum of the cosines over pairs %+.3f" % (name, net.size, (c.sum() - z) / 2), flush=True)
    for E, U in ((1., 1.), (0., 1.), (4., 1.), (14., 1.)):
        line = []
        for J in (0., .7, 1.5, 5.):
            H = net.still(E, U, J)
            for g in (.3, 1.):
                d = float(net.lowest(H - g * M["port"], tol=1e-11)[0][0] - net.lowest(H - g * M["plain"], tol=1e-11)[0][0])
                line.append("%+.1e" % d)
        H = bare.still(E, 0, 0.)
        b = ["%+.1e" % float(bare.lowest(H - g * B["port"], tol=1e-11)[0][0] - bare.lowest(H - g * B["plain"], tol=1e-11)[0][0]) for g in (.3, 1.)]
        print("   E %4.1f U %.0f | port minus plain at J 0, .7, 1.5, 5 (moves .3 and 1 each): %s | no units %s" % (E, U, " ".join(line), " ".join(b)), flush=True)
