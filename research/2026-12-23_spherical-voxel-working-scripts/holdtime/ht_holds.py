"""Q1462: what holds a voxel in its place, kind by kind? The spring on one bubble while all others lie still, averaged over the bubbles' own sway, over
all bubbles and directions.

For a mean over a Gaussian sway of u the mean curvature is the mean of slope times shift over u (*identity*, integration by parts), so one run over draws
of the sway gives it for every bubble at once and for each kind. For the settled uneven foams of ht_swaps.py and for three foams in good order.
ht_holds.py [names] [processes]      writes out/holds.json"""
import json
import os
import sys
import time
from multiprocessing import Pool

import ht_lib as ht
import numpy as np
from ht_gravity import order
from ht_swaps import SETTINGS


def look(a):
    name, what, x, side, seed = a
    t0 = time.time()
    mix, u = SETTINGS[name]
    x, n = np.array(x), len(x)
    rng, rows = np.random.default_rng(440000 + seed), []
    for _ in range(max(40, 7000 // n)):
        xi, k = ht.even(rng.standard_normal(x.shape)), {}
        for s in (1, -1):
            for q, v in ht.parts(ht.Foam(x + s * u * xi, side), mix).items():
                k[q] = k.get(q, 0.0) + 0.5 * s * float((v[1] * xi).sum()) / (3 * n * u)
        rows.append(k)
    return name, what, {q: (float(np.mean([r[q] for r in rows])), float(np.std([r[q] for r in rows]) / np.sqrt(len(rows)))) for q in rows[0]}, time.time() - t0


if __name__ == "__main__":
    jobs = []
    wanted = sys.argv[1].split(",") if len(sys.argv) > 1 else list(SETTINGS)
    for name in wanted:
        for kind, m in (("bcc", 3), ("A15", 2), ("C15", 1)):
            p, side = order(kind, m)
            jobs.append((name, kind, p.tolist(), side, 0))
        for seed in (1, 2, 3):
            f = os.path.join(ht.OUT, f"swaps_{name}_{seed}.json")
            if os.path.exists(f):
                d = json.load(open(f))
                if "x" in d:
                    jobs.append((name, f"uneven {seed}", d["x"], d["side"], seed))
    out = {}
    with Pool(int(sys.argv[2]) if len(sys.argv) > 2 else 4) as pool:
        for name, what, r, t in pool.imap_unordered(look, jobs, chunksize=1):
            all_ = sum(v[0] for v in r.values())
            out.setdefault(name, {})[what] = dict(by_kind=r, all=all_)
            print(f"{name:9s} {what:9s} spring on one bubble {all_:7.1f}:", {k: f"{v[0]:.1f} +- {v[1]:.1f}" for k, v in r.items()}, f"{t:.0f} s", flush=True)
    json.dump(out, open(os.path.join(ht.OUT, "holds.json"), "w"), indent=1)
