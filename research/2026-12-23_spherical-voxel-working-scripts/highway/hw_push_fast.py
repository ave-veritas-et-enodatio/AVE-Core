"""A second way to the speeds of Q1204: waves whose wave number p is far above their weight m, instead of waves nearly at rest.

A pair of parts (upper with beat +, lower with beat -) with weights M+ and M- and the speed v has E = (M+ - M-)/2 + sqrt(((M+ + M-)/2)^2 + v^2 p^2).
From the first-order shift of E at p and the two weights, the shift of v follows. It has to come out as in hw_push.py. Run: hw_push_fast.py "voxel to contact" | "contact to window" | "window to gap"
"""
import json, os, sys
import numpy as np
from hw_push import Shared, Fine, IDX, E2, OUT, grid, shift, state

KINDS = {"voxel to contact": ((), (2,)), "window to gap": ((0, 1), (0, 1, 2)), "contact to window": ((0, 2), (0,))}
eye = np.eye(8, dtype=complex); res = {}
name = sys.argv[1]; up, dn = KINDS[name]; a, b = eye[IDX[up]], eye[IDX[dn]]
for m, p in ((.02, .08), (.01, .06), (.01, .04)):
    G = grid(m, 60, 24); Mu = shift(Shared, [0, 0, 0], a, m, m, G)["sum"]; Md = -shift(Shared, [0, 0, 0], b, -m, m, G)["sum"]
    u, E = state(Shared, [0, 0, p], m, a); dE = shift(Shared, [0, 0, p], u, E, m, G)["sum"]; ph = 2 * np.sin(p / 2)
    v = (E * (dE - (Mu - Md) / 2) - m * (Mu + Md) / 2) / ph ** 2; res["m = %g, p = %g" % (m, p)] = float(E2 * v); print(name, m, p, "%.6f" % (E2 * v), flush=True)
json.dump(res, open(os.path.join(OUT, "push_fast_%s.json" % name.replace(" ", "_")), "w"), indent=1)
