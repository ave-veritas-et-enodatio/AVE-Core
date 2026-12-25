"""Q663, first half: the electron's lowest level on sheets as they fell, against the box's own mean bend.

The sheets of about 36 voxels whose mean bend is over 0.03 over the voxel radius (from light.json). The levels come from the rate
itself, laid out in waves up to cap / R (`electron_direct`); the way of up_rest.py, by the square of the rate, closes in too slowly
where the film is much bent.
Usage: up_fell.py CAP SEED... Writes fell_CAP_FIRST_LAST.json. About ten seconds a sheet at cap 4.
"""
import os
os.environ.setdefault("OMP_NUM_THREADS", "1")
import sys
import time

import numpy as np

import up_common as up
from up_light import fallen

if __name__ == "__main__":
    cap, seeds = float(sys.argv[1]), [int(x) for x in sys.argv[2:]]
    rows = []
    for seed in seeds:
        t0 = time.time()
        f, s, t = fallen("small", seed, 34)
        N = -up.handles(s, t)[0] / 2
        R = .5 * N ** (-1 / 3)
        X, n, w, bend = up.on_film(f, s, t)
        S = w.sum()
        lev, miss, waves, pair = up.electron_direct(X, n, w, bend, f.A, R, cap=cap)
        rows.append(dict(seed=seed, cap=cap, voxels=N, waves=waves, mean_bend=float(w @ bend / S * R), bend_rms=float(np.sqrt(w @ bend ** 2 / S) * R),
                         levels=pair["levels"], misses=pair["misses"], all_levels=lev, all_misses=miss))
        print(seed, "cap", cap, "waves", waves, "mean bend %.4f" % rows[-1]["mean_bend"], "pair", np.round(pair["levels"], 4), "ratio %.3f" % (pair["levels"].mean() / abs(rows[-1]["mean_bend"])),
              "misses", np.round(pair["misses"][0], 2), "next level %.3f" % lev[lev > .33][0], "%.0fs" % (time.time() - t0), flush=True)
    up.save("fell_%g_%d_%d.json" % (cap, seeds[0], seeds[-1]), rows)
