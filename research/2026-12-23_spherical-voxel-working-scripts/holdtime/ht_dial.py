"""Q1460 and Q1461: at what strength of the tie does a foam run away, and how near to that has it to be set for a hold time in the window?

climb   Settled uneven foams, and the body-centered, A15 and C15 foams shaken a little, are followed as the tie is made stronger step by step: the foam is
        settled anew at each strength (400 steps, new draws of the sway at each). It runs away when a gap or a room falls under a tenth of the mean.
along   The ways of swapping that ht_swaps.py found, taken again at other strengths of either tie: the noise and the inertia of the seas are worked anew
        along each way, the way itself is kept, and the foam sways along the way as well. So this is rough: at their own ties the same ways come
        back with a middle exponent of 18 and not 24.
ht_dial.py climb|along      writes out/dial_climb.json, out/dial_along.json"""
import glob
import json
import os
import sys
import time
from multiprocessing import Pool

import ht_lib as ht
import numpy as np
from ht_gravity import order
from ht_lib import even
from ht_swaps import exponent

LADDER = {"gap": (0.3, 0.4, 0.5, 0.55, 0.6, 0.65, 0.7, 0.75, 0.8, 0.9, 1.0, 1.2, 1.5), "area": (0.81, 1.0, 1.25, 1.5, 1.75, 2.0, 2.5, 3.0, 3.5, 4.0, 5.0, 6.0)}
TIES = [("gap", 0.1), ("gap", 0.3), ("gap", 0.45), ("gap", 0.55), ("area", 0.3), ("area", 0.81), ("area", 1.5), ("area", 2.25)]
U, PAIRS, DRAWS = 0.075, 40, 6


def climb(a):
    kind, what, x, side, seed = a
    x, t0, rows = np.array(x), time.time(), []
    n = len(x)
    for r in LADDER[kind]:
        mix = dict(ht.KNOWN, tie=(kind, r))
        w = ht.Swayed(n, side, mix, U, seed=300 + seed)
        try:
            y = w.run(x, np.geomspace(4e-5, 1e-5, 250))
            y = w.run(y, np.full(150, 1e-5), keep=150)
        except (ht.RunsAway, RuntimeError):                                  # the second: a foam so uneven that it can no longer be cut into cells
            rows.append(dict(r=r, runs_away=True))
            break
        f = ht.Foam(y, side)
        e = ht.table_of_levels([y], side, U, 20, seed, [mix["tie"]])[0] @ ht.numbers(mix, [mix["tie"]]) / n
        rows.append(dict(r=r, level=float(e.mean()), error=float(e.std() / np.sqrt(len(e))), moved=ht.far(x, y), least_gap=float(f.L.min()), least_room=float(f.V.min()),
                         largest_room=float(f.V.max()), neighbors=2 * len(f.neighbors()) / n))
        x = y
    return kind, what, rows, time.time() - t0


def along(a):
    file, i, path, side, seed, u, name = a
    path = np.array(path)
    T = ht.table_of_levels(path, side, u, PAIRS, 100 * seed + i, TIES).mean(1)
    rng, M = np.random.default_rng(550000 + seed), []
    for p, q in zip(path[:-1], path[1:]):
        rows = []
        for _ in range(DRAWS // 2):
            d = u * even(rng.standard_normal(p.shape))
            for s in (1, -1):
                f, way = ht.Foam((p + q) / 2 + s * d, side), [even(q - p)]
                m = ht.drag(f, way, dict(light=1, plain=1))
                rows.append([m["light"][0, 0], m["plain"][0, 0]] + [ht.drag(f, way, dict(seas=1, tie=t))["seas"][0, 0] for t in TIES])
        M.append(np.mean(rows, 0))
    M = np.array(M)
    out = dict(levels=T.tolist(), drags=M.tolist(), S_light=action(T[:, 0], M[:, 0]), ties={})
    for k, t in enumerate(TIES):
        num = np.zeros(2 + len(TIES))
        num[:2], num[2 + k] = (12, 4), 24
        out["ties"][f"{t[0]}{t[1]}"] = action(T @ num, M @ num)
    return file, i, name, out


def action(V, M):
    e = exponent(V, np.repeat(np.maximum(M, 0)[:, None], 9, 1))
    return dict(S=e["S"], hump=e["hump"], mismatch=float(V[-1] - V[0]))


if __name__ == "__main__":
    what = sys.argv[1]
    if what == "climb":
        jobs = []
        for name, kind in (("area0.81", "area"), ("gap0.3", "gap")):
            for seed in (1, 2, 3):
                f = os.path.join(ht.OUT, f"swaps_{name}_{seed}.json")
                d = json.load(open(f)) if os.path.exists(f) else {}
                if "x" in d:
                    jobs.append((kind, f"uneven {seed}", d["x"], d["side"], seed))
            for cell, m in (("bcc", 2), ("A15", 1), ("C15", 1)):
                p, side = order(cell, m)
                jobs.append((kind, cell, (p + 0.02 * np.random.default_rng(1).standard_normal(p.shape)).tolist(), side, 0))
        file = os.path.join(ht.OUT, "dial_climb.json")
        out = json.load(open(file)) if os.path.exists(file) else []              # what is in there is not worked again
        jobs = [j for j in jobs if (j[0], j[1]) not in {(r["kind"], r["what"]) for r in out}]
        with Pool(4) as pool:
            for kind, what_, rows, t in pool.imap_unordered(climb, jobs, chunksize=1):
                out.append(dict(kind=kind, what=what_, rows=rows))
                json.dump(out, open(file, "w"), indent=1)
                print(f"tie by {kind}, {what_}: " + ", ".join(f"{q['r']}: runs away" if q.get("runs_away") else f"{q['r']}: {q['level']:.1f} (gap {q['least_gap']:.2f}, room {q['least_room']:.2f} to {q['largest_room']:.2f})" for q in rows) + f"; {t:.0f} s", flush=True)
    else:
        jobs = []
        for f in sorted(glob.glob(os.path.join(ht.OUT, "swaps_*.json"))):
            d = json.load(open(f))
            if not d["name"].startswith("light"):
                jobs += [(os.path.basename(f), s["i"], s["path"], d["side"], d["seed"], d["u"], d["name"]) for s in d["swaps"] if "S" in s]
        out = []
        with Pool(4) as pool:
            for f, i, name, r in pool.imap_unordered(along, jobs, chunksize=1):
                out.append(dict(r, file=f, swap=i, name=name))
        print(f"{len(out)} ways; exponent (quarter, median, three quarters), share under 9 and under 4, how much the sides differ in the median")
        for k in out[0]["ties"]:
            S, m = (np.array([r["ties"][k][q] for r in out]) for q in ("S", "mismatch"))
            print(f"   {k:9s}", np.round(np.percentile(S, (25, 50, 75)), 1).tolist(), f"{(S < 9).mean():.2f} {(S < 4).mean():.2f}   {np.median(np.abs(m)):.1f}")
        json.dump(out, open(os.path.join(ht.OUT, "dial_along.json"), "w"), indent=1)
