"""Added after: does the cost of the sway across a way change the hump of a swap?

ht_swaps.py weighs the noise along a way, swayed across it. The sway across costs energy of its own, tr(M^-1)/(8 u^2), and that may change along the way as
well. Here it is worked at the nine points of the ways found, with the same draws at all of them, for all directions but the one along the way and the even
drift. Then the exponent again with it. With light alone twelve draws leave errors of 5 to 7 beats, for a foam then sways far and some ways hardly drag any
light along. So `tops` works only the two ends and the highest point between them, with many more draws.
ht_across.py names seeds [draws] [processes]            writes out/across.json
ht_across.py names seeds draws processes tops           writes out/across_tops.json"""
import json
import os
import sys
import time
from multiprocessing import Pool

import ht_lib as ht
import numpy as np
from ht_lib import even
from ht_swaps import SETTINGS, exponent, path_of


def cost(x, k, xi, side, mix, u, ways, drift):
    """tr(M^-1)/(8 u^2) at point k of a way, for all directions but the one along it and the even drift, at the two sways +xi and -xi"""
    t = even(x[min(k + 1, len(x) - 1)] - x[max(k - 1, 0)])
    t /= np.linalg.norm(t)
    Q = np.linalg.svd(np.hstack([drift, t.reshape(-1, 1)]), full_matrices=True)[0][:, 4:]
    z, out = xi - (xi * t).sum() * t, []
    for s in (1, -1):
        m = sum(ht.drag(ht.Foam(x[k] + s * u * z, side), ways, mix).values())
        out.append(np.trace(np.linalg.inv(Q.T @ (0.5 * (m + m.T)) @ Q)) / (8 * u ** 2))
    return out


def every(n):
    """a push on each voxel along each axis, and the even drift of all"""
    return np.eye(3 * n).reshape(3 * n, n, 3), np.kron(np.ones((n, 1)) / np.sqrt(n), np.eye(3))


def tops(a):
    name, seed, i, path, side, draws, V, M, part = a
    mix, u = SETTINGS[name]
    x = np.array(path)
    ways, drift = every(x.shape[1])
    top = 1 + int(np.argmax(V[1:-1]))
    rng = np.random.default_rng(790000 + 1000 * seed + 100 * i + part)
    rows = []
    for _ in range(draws // 2):
        xi = even(rng.standard_normal(x[0].shape))
        rows += np.array([cost(x, k, xi, side, mix, u, ways, drift) for k in (0, top, len(x) - 1)]).T.tolist()
    return (name, seed, i), top, rows


def job(a):
    name, seed, i, path, side, draws, V, M = a
    t0 = time.time()
    mix, u = SETTINGS[name]
    x = np.array(path)
    ways, drift = every(x.shape[1])
    rng, T = np.random.default_rng(770000 + 100 * seed + i), np.zeros((len(x), draws))
    for d in range(draws // 2):
        xi = even(rng.standard_normal(x[0].shape))
        for k in range(len(x)):
            T[k, 2 * d:2 * d + 2] = cost(x, k, xi, side, mix, u, ways, drift)
    rise = T - T[0]
    M = sum(np.array(v) for v in M.values())
    new = exponent(np.array(V) + rise.mean(1), M)
    return dict(name=name, seed=seed, i=i, cost=T.mean(1).tolist(), rise=rise.mean(1).tolist(), error=(rise.std(1) / np.sqrt(draws)).tolist(), S=new["S"], hump=new["hump"],
                mismatch=float(V[-1] + rise[-1].mean()), S_before=exponent(np.array(V), M)["S"], hump_before=exponent(np.array(V), M)["hump"], mismatch_before=float(V[-1]), seconds=time.time() - t0)


if __name__ == "__main__":
    names, seeds = sys.argv[1].split(","), sys.argv[2].split(",")
    draws, procs = int(sys.argv[3]) if len(sys.argv) > 3 else 16, int(sys.argv[4]) if len(sys.argv) > 4 else 4
    jobs = []
    for n in names:
        for s in seeds:
            d = json.load(open(path_of(n, int(s)))) if os.path.exists(path_of(n, int(s))) else dict(swaps=[])
            jobs += [(n, int(s), r["i"], r["path"], d["side"], draws, r["V"], r["M"]) for r in d["swaps"] if "S" in r]
    if len(sys.argv) > 5:
        PARTS, got = 6, {}
        with Pool(procs) as pool:
            for key, top, rows in pool.imap_unordered(tops, [(*j[:5], draws // PARTS, *j[6:], part) for part in range(PARTS) for j in jobs], chunksize=1):
                got.setdefault(key, (top, []))[1].extend(rows)
        out, err = [], lambda v: float(np.std(v, ddof=1) / np.sqrt(len(v)))
        for (name, seed, i), (top, rows) in sorted(got.items()):
            T = np.array(rows)
            higher = T[:, 1] - 0.5 * (T[:, 0] + T[:, 2])
            V = next(j[6] for j in jobs if (j[0], j[1], j[2]) == (name, seed, i))
            out.append(dict(name=name, seed=seed, i=i, draws=len(T), cost=float(T.mean()), top=[float(higher.mean()), err(higher)], far_side=[float((T[:, 2] - T[:, 0]).mean()), err(T[:, 2] - T[:, 0])],
                            noise_top=float(V[top] - 0.5 * (V[0] + V[-1])), noise_far_side=float(V[-1] - V[0])))
            print("{name} {seed} way {i}: cost of the sway across {cost:.0f} beats, higher at the top by {top[0]:.1f} +- {top[1]:.1f} (the noise there by {noise_top:.1f}), at the far side by {far_side[0]:.1f} +- {far_side[1]:.1f} (the noise by {noise_far_side:.1f})".format(**out[-1]), flush=True)
        m = np.array([r["top"][0] for r in out])
        print(f"all ways: higher at the top by {m.mean():.2f} +- {m.std(ddof=1) / np.sqrt(len(m)):.2f} beats")
        json.dump(out, open(os.path.join(ht.OUT, "across_tops.json"), "w"), indent=1)
        sys.exit()
    rows = []
    with Pool(procs) as pool:
        for r in pool.imap_unordered(job, jobs, chunksize=1):
            rows.append(r)
            print("{name} {seed} way {i}: cost of the sway across {0:.1f} beats, its rise along the way {1}, +- {2:.1f}; S {S_before:.1f} -> {S:.1f}, hump {hump_before:.1f} -> {hump:.1f}, sides {mismatch_before:.1f} -> {mismatch:.1f}; {seconds:.0f} s".format(
                r["cost"][0], np.round(r["rise"], 1).tolist(), max(r["error"]), **r), flush=True)
    json.dump(rows, open(os.path.join(ht.OUT, "across.json"), "w"), indent=1)
