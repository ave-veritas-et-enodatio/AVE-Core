"""Largest gain by exclusion on three voxels when the contact is let to find the true balance (the second order shifts it a little)."""
import sys
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import re_both as R
from scipy.optimize import minimize_scalar
from ring_balance import kel
net = R.Net(3, [(0, 1, kel[0]), (1, 2, kel[1]), (2, 0, kel[2])])
full = slice(net.start[7], net.start[7] + 27)
J0 = 3 / -np.linalg.eigvalsh(net.contacts[full, full].toarray())[0]
M = {r: net.moving(net.rule(r)) for r in ("plain", "port")}
for E in (1., 4., 14.):
    for g in (.1, .3, 1.):
        def d(x):
            H = net.still(E, 1., x * J0)
            return float(net.lowest(H - g * M["port"], tol=1e-13)[0][0] - net.lowest(H - g * M["plain"], tol=1e-13)[0][0])
        xs = 1 - np.r_[0, np.geomspace(1e-5, .4, 60)]
        v = np.array([d(x) for x in xs]); i = int(np.argmin(v))
        lo, hi = xs[min(i + 1, len(xs) - 1)], xs[max(i - 1, 0)]
        r = minimize_scalar(d, bounds=(lo, hi), method="bounded", options=dict(xatol=1e-12))
        w = [x for x, y in zip(xs, v) if y < 0]
        print("price %4.1f moves %.1f: best balance %.6f, port minus plain %.3e, over moves cubed %.4f; lower between x = %.5f and 1" % (E, g, r.x, min(r.fun, v[i]), min(r.fun, v[i]) / g ** 3, min(w) if w else np.nan), flush=True)
