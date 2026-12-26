"""Added after: three neighbors of a foam in good order change places in a ring. The pattern is the same before and after, so the two sides have one level
by symmetry (*identity*), and what is left is the exponent alone. This is the hold time of the good order.

Three bubbles round one seam are turned by a third of a turn about their middle, square to it; all others follow. The way is let down as in ht_swaps.py
(points settled across the way with the same draws, spread evenly again), then weighed there: the noise at the points for the same new draws, swayed across
the way only, and the inertia of each kind piece by piece.
ht_ring.py name,name order,order      writes out/ring_<name>_<order>.json"""
import json
import os
import sys
import time
from multiprocessing import Pool

import ht_lib as ht
import numpy as np
from ht_gravity import order
from ht_lib import even
from ht_swaps import SETTINGS, exponent, inertia, let_down, spread

POINTS, PAIRS = 11, 80


def ring(foam):
    """the three bubbles round the seam with the most even triangle, as places in one image"""
    c = foam.c
    x, tri = c["x"], ht.T3
    q = x[:, tri]                                                            # blocks, faces, corners
    side = np.stack([np.linalg.norm(q[:, :, i] - q[:, :, j], axis=-1) for i, j in ((0, 1), (1, 2), (0, 2))], -1)
    score = side.std(-1) + 0.2 * side.mean(-1)                               # like sides, and short ones
    best = np.unravel_index(score.argmin(), score.shape)
    return c["t"][best[0]][tri[best[1]]], q[best], side[best]


def turned(x, who, where, angle):
    m = where.mean(0)
    n = np.cross(where[1] - where[0], where[2] - where[0])
    n /= np.linalg.norm(n)
    v = where - m
    new = v * np.cos(angle) + np.cross(n, v) * np.sin(angle) + n * (v @ n)[:, None] * (1 - np.cos(angle))
    y = x.copy()
    y[who] += new - v
    return y


def job(a):
    name, kind, m = a
    t0 = time.time()
    mix, u = SETTINGS[name]
    p, side = order(kind, m)
    n, tie = len(p), [mix["tie"]] if "tie" in mix else []
    w = ht.Swayed(n, side, mix, u, seed=31)
    x0 = w.run(p, np.geomspace(4e-5, 1e-5, 60), keep=30)                     # the order keeps to its places
    who, where, sides = ring(ht.Foam(x0, side))
    way = [turned(x0, who, where, f * 2 * np.pi / 3) for f in np.linspace(0, 1, POINTS)]
    # the end is the same pattern with the three renamed
    end = x0.copy()
    end[who] = x0[who] + (np.roll(where, -1, 0) - where)
    way[-1] = end
    try:
        x = let_down(w, spread(way, POINTS), np.geomspace(4e-5, 1e-5, 250))
    except ht.RunsAway:
        print(f"{name} {kind}: runs away on the way; {time.time()-t0:.0f} s", flush=True)
        return
    t = [even(x[min(k + 1, len(x) - 1)] - x[max(k - 1, 0)]) for k in range(len(x))]
    T = ht.table_of_levels(x, side, u, PAIRS, 7, tie, only_light=not tie, along=[q / np.linalg.norm(q) for q in t])
    E = T @ ht.numbers(mix, tie)[:T.shape[2]]
    M = inertia(x, side, mix, u, 7)
    V = E.mean(1)
    V = 0.5 * (V + V[::-1])                                                  # there and back are alike
    all_ = sum(M.values())
    all_ = 0.5 * (all_ + all_[::-1])
    e = exponent(V, all_)
    blocks = []
    for k in range(8):
        v = E[:, k::8].mean(1)
        blocks.append(exponent(0.5 * (v + v[::-1]), all_))
    err = {q: float(np.std([b[q] for b in blocks]) / np.sqrt(8)) for q in ("S", "S_quick", "hump")}
    out = dict(name=name, order=kind, bubbles=n, u=u, triangle=sides.tolist(), V=(V - V[0]).tolist(), errors=err, single_waves=T.mean(1).tolist(), M={k: v.tolist() for k, v in M.items()},
               path=np.round(x, 6).tolist(), side=side, **e)
    json.dump(out, open(os.path.join(ht.OUT, f"ring_{name}_{kind}.json"), "w"), indent=1)
    print(f"{name:9s} {kind}: ring of three, sides {np.round(sides, 2)}: S {e['S']:.1f} +- {err['S']:.1f}, at its own pace {e['S_quick']:.1f} (pace {e['pace']:.1f}), hump {e['hump']:.1f} +- {err['hump']:.1f} beats; "
          f"along the way {np.round(V - V[0], 1).tolist()}; {time.time()-t0:.0f} s", flush=True)


if __name__ == "__main__":
    names, kinds = sys.argv[1].split(","), sys.argv[2].split(",")
    size = dict(C15=1, bcc=3, A15=2, fcc=2)
    with Pool(min(4, len(names) * len(kinds))) as pool:
        pool.map(job, [(n, k, size[k]) for k in kinds for n in names], chunksize=1)
