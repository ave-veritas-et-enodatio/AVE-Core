"""Q2707, Q2710, a second way and larger boxes: the strain's push on the weight and on the level, voxel by voxel, sorted by the length of its waves.
Usage: st_waves.py n drawings [r]. Writes out/waves_<n>_<r>.json.

One of the four even waves is enough: turning time round gives the other spin, and trading plus for minus the other half (both checked against st_box.push).
What a slow electron sees of an uneven push is its longest waves. For each wave of the box, |<wave| push |even wave>|^2 times the number of voxels is the power of an
unevenness that long; from box to box, at wave number nought, the number of voxels is fixed and the power is too small by what a changing number of voxels a room adds."""
import json
import os
import sys
import time
from multiprocessing import Pool

import st_box as sb
import numpy as np


def one(box, r):
    """push on the weight and on the level at each voxel, for the even wave of one half with its spin up; times e = root(room/all rooms) summed, the box's mean"""
    N = box["N"]
    J, E, U = sb.levels(box, r)
    Q = sb.even(box)[:, :1]
    d = sb.dressed(box, J, E, U, Q, 4, True)
    P = (d["steady on Q"] + d["link on Q"] + d["moving on Q"]).reshape(N, 4)
    S = d["steady on Q"].reshape(N, 4)
    return P[:, 2].real, P[:, 0].real, S[:, 2].real, S[:, 0].real


def job(a):
    n, seed, r = a
    box = sb.bubbles(n, seed)
    m, l, ms, ls = one(box, r)
    e = np.sqrt(box["room"] / box["room"].sum())
    top = 4
    g = np.array([q for q in np.ndindex(*(2 * top + 1,) * 3)]) - top
    g = g[(g > 0).any(1) | (g < 0).any(1)]
    q2 = (g ** 2).sum(1)
    g, q2 = g[q2 <= 12], q2[q2 <= 12]
    w = np.exp(-2j * np.pi / box["side"] * box["x"] @ g.T) * e[:, None]
    rows = {}
    for name, v in (("weight", m), ("level", l), ("weight_steady", ms), ("level_steady", ls), ("rooms", e)):
        p = abs(w.T @ v) ** 2
        rows[name] = [float(p[q2 == s].mean()) for s in sorted(set(q2))]
    return dict(mean={k: float(e @ v) for k, v in (("weight", m), ("level", l), ("weight_steady", ms), ("level_steady", ls))}, power=rows, shells=[int(s) for s in sorted(set(q2))], a_voxel_itself=float(np.std(m / e)))


if __name__ == "__main__":
    t = time.time()
    n, many = int(sys.argv[1]), int(sys.argv[2])
    r = float(sys.argv[3]) if len(sys.argv) > 3 else 1.0
    if n == 64:                                                                       # the short way against the long one
        b = sb.bubbles(64, 0)
        x, y = sb.push(b, r, steps=False), job((64, 0, r))["mean"]
        print("against st_box.push:", x["weight"] - y["weight"], x["level"] - y["level"])
    with Pool(4) as p:
        got = p.map(job, [(n, s, r) for s in range(many)], chunksize=1)
    out = dict(n=n, r=r, drawings=many, q=[2 * np.pi / n ** (1 / 3) * np.sqrt(s) for s in got[0]["shells"]])
    for k in ("weight", "level", "weight_steady", "level_steady"):
        v = sb.E2 * np.array([g["mean"][k] for g in got])
        z = sb.E2 ** 2 * n * np.array([g["power"][k] for g in got])
        out[k] = dict(mean=float(v.mean()), box_to_box=float(v.std(ddof=1) * np.sqrt(n)), pm=float(v.std(ddof=1) * np.sqrt(n) / np.sqrt(2 * (many - 1))), by_wave=np.sqrt(z.mean(0)).tolist(), by_wave_pm=(z.std(0, ddof=1) / np.sqrt(many) / 2 / np.sqrt(z.mean(0))).tolist())
        print(f"n {n} r {r} {k:14s} mean {out[k]['mean']:+.6f}  box to box {out[k]['box_to_box']:.2e} +- {out[k]['pm']:.0e};  by wave number", " ".join(f"{q:.2f}:{x:.2e}" for q, x in zip(out["q"][:8], out[k]["by_wave"][:8])))
    out["a_voxel_itself"] = float(sb.E2 * np.mean([g["a_voxel_itself"] for g in got]))
    print(f"from voxel to voxel the push on the weight differs by {out['a_voxel_itself']:.4f}; {time.time()-t:.0f} s")
    json.dump(out, open(os.path.join(sb.HERE, "out", f"waves_{n}_{r:g}.json"), "w"), indent=1)
