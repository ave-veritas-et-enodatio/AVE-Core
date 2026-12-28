"""Q2657 to Q2661, Q2664, Q2669: what walls, spans, light's noise and a plain wave come to for a voxel, in six strengths of bending and in two flat boxes.

gs_even.py 0         the foams of section 9UD as they fell (none nearer than 0.8, the same seeds), without light, whose noise on them is saved in bending/out
gs_even.py K         the first of them, each corner moved K times to the middle of its room, with light
gs_even.py K again   the fits once more from the rows that are saved

Each number is fitted as y0 + k x + q x^2 over the eight points, x = R s^2, and once more without the strongest bending. Writes out/even_K.json, out/even_K.txt
and the rows of all foams, out/rows_K.npz."""
import json
import sys
import time
from multiprocessing import Pool

import gs_lib as gs
import numpy as np

PLAN = {0: [("bent", 700, 48), ("bent", 400, 160), ("bent", 250, 400), ("bent", 150, 800), ("bent", 100, 1200), ("bent", 70, 1600), ("flat", 216, 480), ("flat", 400, 120)],
        10: [("bent", 700, 12), ("bent", 400, 48), ("bent", 250, 120), ("bent", 150, 240), ("bent", 100, 480), ("bent", 70, 640), ("flat", 216, 120), ("flat", 400, 24)],
        35: [("bent", 700, 12), ("bent", 400, 48), ("bent", 250, 100), ("bent", 150, 200), ("bent", 100, 320), ("bent", 70, 400), ("flat", 216, 72), ("flat", 400, 20)],
        60: [("bent", 700, 12), ("bent", 400, 48), ("bent", 250, 100), ("bent", 150, 200), ("bent", 100, 320), ("bent", 70, 400), ("flat", 216, 72), ("flat", 400, 20)],
        200: [("bent", 700, 12), ("bent", 400, 32), ("bent", 250, 64), ("bent", 150, 120), ("bent", 100, 240), ("bent", 70, 320), ("flat", 216, 40), ("flat", 400, 12)]}


def one(job):
    space, n, seed, k = job
    return gs.weigh(space, gs.even(space, gs.bd.throw(space, n, seed, 0.8), k), light=k > 0)


def report(k, rows):
    plan = PLAN[k]
    say = gs.Say(f"even_{k}.txt")
    say(f"corners moved {k} times to the middle of their rooms")
    x, M, E, at = [], [], [], 0
    for s, n, m in plan:
        v = rows[at:at + m]
        at += m
        x.append(0.0 if s == "flat" else gs.bd.bend_of(n))
        M.append(v.mean(0))
        E.append(v.std(0, ddof=1) / np.sqrt(m))
        say(f"  {s:5s} {n:4d}  x {x[-1]:.3f}  {m:5d} foams:", " ".join(f"{a:.4f}({b:.4f})" for a, b in zip(M[-1], E[-1])))
    x, M, E = np.array(x), np.array(M), np.array(E)
    out = dict(names=gs.NAMES, x=x.tolist(), mean=M.tolist(), error=E.tolist(), fits={})
    for c, nm in enumerate(gs.NAMES):
        if np.isnan(M[:, c]).any():
            if not np.isnan(M[-1, c]):
                w = 1 / E[-2:, c] ** 2
                out["fits"][nm] = dict(flat=float((w * M[-2:, c]).sum() / w.sum()), flat_error=float(w.sum() ** -.5))
                say(f"  {nm:32s} flat {out['fits'][nm]['flat']:.4f}({out['fits'][nm]['flat_error']:.4f})")
            continue
        e = np.maximum(E[:, c], 1e-7)
        b, db, chi = gs.fit(x, M[:, c], e)
        weak = x < 2.5
        b2, db2, chi2 = gs.fit(x[weak], M[weak, c], e[weak])
        out["fits"][nm] = dict(flat=float(b[0]), flat_error=float(db[0]), slope=float(b[1]), slope_error=float(db[1]), second=float(b[2]), chi=chi, points=len(x),
                               slope_without_strongest=float(b2[1]), slope_without_strongest_error=float(db2[1]), flat_without_strongest=float(b2[0]), chi_without_strongest=chi2)
        say(f"  {nm:32s} flat {b[0]:.4f}  for each x = 1 {b[1]:+.4f} +- {db[1]:.4f}  (second {b[2]:+.4f}, chi^2 {chi:.1f} on {len(x)} points; without the strongest bending {b2[1]:+.4f} +- {db2[1]:.4f}, chi^2 {chi2:.1f} on {weak.sum()})")
    json.dump(out, open(f"{gs.OUT}/even_{k}.json", "w"), indent=1)
    say.keep()


if __name__ == "__main__":
    t0 = time.time()
    k = int(sys.argv[1])
    if len(sys.argv) > 2:
        rows = np.load(f"{gs.OUT}/rows_{k}.npz")["rows"]
    else:
        jobs = [(s, n, i, k) for s, n, m in PLAN[k] for i in range(m)]
        order = np.argsort([-n for _, n, _, _ in jobs], kind="stable")
        with Pool(4) as p:
            got = p.map(one, [jobs[i] for i in order], chunksize=1 if k else 8)
        rows = [None] * len(jobs)
        for i, r in zip(order, got):
            rows[i] = r
        rows = np.array(rows, float)
        np.savez_compressed(f"{gs.OUT}/rows_{k}.npz", rows=rows, space=[j[0] for j in jobs], n=[j[1] for j in jobs])
    report(k, rows)
    print(f"{time.time() - t0:.0f} s")
