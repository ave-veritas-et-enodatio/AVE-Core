"""Q2743, a second look: does the own field's push on the level of one half average out over long distances, or is it a push without memory?
In each box one voxel is moved by a quarter of a voxel, then another one half a box away, then both. If the box's sum changes, and the two changes add up, then
every region of a foam as it fell brings its own share by chance, and the scatter a voxel can not vanish for long waves. Writes out/move.json."""
import json
import os
import time
from multiprocessing import Pool

import lf_box as lb
import numpy as np

sb, E2 = lb.sb, lb.E2


def total(x, side):
    g = lb.row_push(sb.foam(x % side, side), 2)
    return len(x) * E2 * g["level"], len(x) * E2 * g["level_parts"][0]


def job(a):
    n, seed = a
    box = sb.bubbles(n, 1000 + seed)
    x, side = box["x"], box["side"]
    rng = np.random.default_rng(seed)
    i = rng.integers(n)
    d = x - x[i]
    d -= side * np.round(d / side)
    j = int(np.argmax((d ** 2).sum(1)))
    mv = rng.standard_normal((2, 3))
    mv *= 0.25 / np.linalg.norm(mv, axis=1)[:, None]
    y, z, both = x.copy(), x.copy(), x.copy()
    y[i] += mv[0]
    z[j] += mv[1]
    both[i] += mv[0]
    both[j] += mv[1]
    t = [total(q, side) for q in (x, y, z, both)]
    s = np.array(t)
    return dict(n=n, seed=seed, apart=float(np.sqrt((d[j] ** 2).sum())), first=(s[1] - s[0]).tolist(), second=(s[2] - s[0]).tolist(), both=(s[3] - s[0]).tolist(), before=s[0].tolist())


if __name__ == "__main__":
    t0 = time.time()
    with Pool(4) as p:
        got = p.map(job, [(216, s) for s in range(12)] + [(125, s) for s in range(24)] + [(64, s) for s in range(48)], chunksize=1)
    out = {}
    for n in (64, 125, 216):
        g = [x for x in got if x["n"] == n]
        one = np.array([x[k][0] for x in g for k in ("first", "second")])
        miss = np.array([x["both"][0] - x["first"][0] - x["second"][0] for x in g])
        far = np.mean([x["apart"] for x in g])
        out[n] = dict(boxes=len(g), one=float(np.sqrt((one ** 2).mean())), pm=float(np.sqrt((one ** 2).mean()) / np.sqrt(2 * len(one))), miss=float(np.sqrt((miss ** 2).mean())), apart=float(far))
        print(f"{n} bubbles, {len(g)} boxes: one voxel moved by a quarter changes the box's sum by {out[n]['one']:.2e} +- {out[n]['pm']:.0e} beats (root of the mean square); two that are {far:.1f} s apart miss the sum of the two changes by {out[n]['miss']:.1e}")
    json.dump(dict(table=out, all=got), open(os.path.join(lb.HERE, "out", "move.json"), "w"), indent=1)
    print(f"{time.time()-t0:.0f} s")
