import numpy as np
from d1 import *
from d1_free import run
bad = 0; tot = 0; worst = 9
for name in ('fcc','bcc','sc','diamond','srs'):
    for kappa in ((0.0, 0.01, 1.0) if name in ('fcc','bcc','sc') else (0.01, 1.0)):
        for r in (0.25, 0.5, 2/3, 0.8235, 1.0):
            res, rho, z, N = run(name, r, kappa)
            for kh, e, info, nz, first in res:
                trav = sorted([x for x in info if x[0] > 1e-9], key=lambda x: x[0])
                if len(trav) != 3: bad += 1; continue
                tot += 1
                # fastest branch should be the mostly-along-k one
                if trav[2][2] < 0.5: bad += 1
                worst = min(worst, trav[2][0]/trav[1][0])
print("cases", tot, "violations (not 3 branches, or fastest not push-pull)", bad, "smallest v_fast^2 / v_next^2", worst)
