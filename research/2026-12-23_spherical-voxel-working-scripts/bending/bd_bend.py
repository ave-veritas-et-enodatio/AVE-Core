"""Q1443, Q1444, Q1445 and the first half of Q1448: light's noise on foams thrown into a closed bent space and into a flat one.

bd_bend.py thrown            corners as they fell, none nearer than 0.8, at six strengths of bending and in two flat boxes
bd_bend.py stirred A ...     corners stirred as balls of size A until they are a liquid (A = 0.6, 0.8, 0.9, 0.95)

Kept for each foam: the blocks a voxel (light has one wave for each block, give or take three in the whole box), the noise a voxel, the same with
time cut into ticks, and the noise with whole lines on each wall (each wall by itself). Writes out/bend_<name>.json."""
import json
import sys
import time
from multiprocessing import Pool

import bd_lib as bd
import numpy as np
from scipy.linalg import eigh_tridiagonal

TICKS = (0.0, 0.25, 0.5, 1.0, 1.5, 2.0)
SMALL = 0.2


def table(N=90):
    """one wall by itself with whole lines on it, everything beside it held: H/k = (r/2) n^2 + 1 - cos. Its least energy less half its plain rate, over k,
    for r from 1e-4 on; under that it is -r/32"""
    n = np.arange(-N, N + 1)
    r = np.logspace(-4, 9, 521)
    e = [eigh_tridiagonal(0.5 * q * n * n + 1, np.full(2 * N, -0.5), eigvals_only=True, select="i", select_range=(0, 0))[0] for q in r]
    return np.log(r), np.array(e) - 0.5 * np.sqrt(r)


LOGR, GAIN = table()


def alone(C, around):
    """what whole lines add to a wall's noise, for each wall. Past r = 1e6 by the closed form, 1 - 1/r less half the plain rate. (Mended 2026-12-28: the table was
    used there too, and it stops at r = 1e9, so a wall under about 1e-4 across kept noise that it doesn't have; one such wall made a whole foam up to 40 beats a voxel too loud.)"""
    k = around / bd.E2
    r = bd.E2 / C / k
    return k * np.where(r < 1e-4, -r / 32, np.where(r > 1e6, 1 - 1 / r - 0.5 * np.sqrt(r), np.interp(np.log(r), LOGR, GAIN)))


def look(space, pts):
    f = bd.FOAM[space](pts)
    w = bd.rates(f)
    width = np.sqrt(f.area * 4 / np.sqrt(3))
    whole = alone(f.C, np.asarray(abs(f.ring).T @ f.K).ravel())
    small = width < SMALL
    return [f.nt / f.n] + [bd.noise(w, t) / f.n for t in TICKS] + [(bd.noise(w) + whole.sum()) / f.n, whole[small].sum() / f.n, small.sum() / f.n]


def one(job):
    space, n, seed, a = job
    return look(space, bd.throw(space, n, seed, a))


def many(job):
    space, n, seed, a, m = job
    start = min(a, 0.8)
    sets = [bd.throw(space, n, 100000 + 1000 * seed + i, start) for i in range(m)]
    return [look(space, p) for p in bd.stir(space, sets, a, seed + 77 * n)[0]]


def slope(x, y, e, power=2):
    """least squares y = y0 + k x + q x^2 with weights; returns the numbers and their errors"""
    A = np.vander(np.array(x), power + 1, increasing=True)
    W = 1 / np.array(e)
    cov = np.linalg.inv((A * W[:, None]).T @ (A * W[:, None]))
    b = cov @ ((A * W[:, None]).T @ (np.array(y) * W))
    chi = float((((A @ b - y) * W) ** 2).sum())
    return b, np.sqrt(np.diag(cov)), chi


def report(name, got):
    """got: dict (space, n) -> list of rows"""
    x, rows = [], []
    for (space, n), v in got.items():
        v = np.array(v)
        x.append(0.0 if space == "flat" else bd.bend_of(n))
        rows.append(dict(space=space, n=n, Rs2=x[-1], foams=len(v), mean=v.mean(0).tolist(), error=(v.std(0, ddof=1) / np.sqrt(len(v))).tolist(), spread=v.std(0, ddof=1).tolist(),
                         **{t + q: float(g(v[:, c] / v[:, 0] ** (4 / 3))) for t, c in (("even", 1), ("even_whole", 1 + len(TICKS)))
                            for q, g in (("", np.mean), ("_error", lambda z: z.std(ddof=1) / np.sqrt(len(z))))}))
    M, E = np.array([r["mean"] for r in rows]), np.array([r["error"] for r in rows])
    names = ["blocks a voxel"] + [f"noise, tick {t}" for t in TICKS] + ["noise, whole lines", "of that on small walls", "small walls a voxel"]
    out = dict(rows=rows, names=names, fits={})
    for c, nm in enumerate(names):
        b, db, chi = slope(x, M[:, c], np.maximum(E[:, c], 1e-9))
        out["fits"][nm] = dict(flat=float(b[0]), slope=float(b[1]), slope_error=float(db[1]), second=float(b[2]), chi=chi, points=len(x))
    nu = out["fits"]["blocks a voxel"]
    for tag, nm in (("even", "noise, tick 0.0"), ("even_whole", "noise, whole lines")):
        b, db, chi = slope(x, np.array([r[tag] for r in rows]), np.array([r[tag + "_error"] for r in rows]))
        e0 = out["fits"][nm]
        out["split of the " + nm] = dict(from_count=4 / 3 * e0["flat"] / nu["flat"] * nu["slope"], at_given_count=float(b[1] * nu["flat"] ** (4 / 3)),
                                         at_given_count_error=float(db[1] * nu["flat"] ** (4 / 3)), chi=chi)
    json.dump(out, open(f"{bd.OUT}/bend_{name}.json", "w"), indent=1)
    for r in rows:
        print(f"  {r['space']:5s} {r['n']:4d}  R s^2 {r['Rs2']:.3f}  {r['foams']:5d} foams: blocks {r['mean'][0]:.4f}({r['error'][0]:.4f}), noise {r['mean'][1]:.4f}({r['error'][1]:.4f}), with whole lines {r['mean'][-3]:.4f}({r['error'][-3]:.4f})")
    for nm, f in out["fits"].items():
        print(f"  {nm:36s} flat {f['flat']:.4f}  for each R s^2 {f['slope']:+.4f} +- {f['slope_error']:.4f}  (second {f['second']:+.3f}, chi^2 {f['chi']:.1f} on {f['points']} points)")
    for q in out:
        if q.startswith("split"):
            print(" ", q + ":", {k: round(v, 3) for k, v in out[q].items()}, flush=True)


if __name__ == "__main__":
    t0 = time.time()
    if sys.argv[1] == "thrown":
        plan = [("bent", 700, 48), ("bent", 400, 160), ("bent", 250, 400), ("bent", 150, 800), ("bent", 100, 1200), ("bent", 70, 1600), ("flat", 216, 480), ("flat", 400, 120)]
        with Pool(4) as p:
            rows = p.map(one, [(s, n, i, 0.8) for s, n, m in plan for i in range(m)], chunksize=2)
        got, k = {}, 0
        for s, n, m in plan:
            got[(s, n)] = rows[k:k + m]
            k += m
        report("thrown", got)
    else:
        for A in sys.argv[2:]:
            a = float(A)
            plan = [("bent", 400, 3, 24), ("bent", 250, 8, 24), ("bent", 150, 12, 24), ("bent", 100, 20, 24), ("flat", 216, 10, 16)]
            jobs = [(s, n, i, a, m) for s, n, sets, m in plan for i in range(sets)]
            with Pool(4) as p:
                rows = p.map(many, jobs, chunksize=1)
            got = {}
            for j, r in zip(jobs, rows):
                got.setdefault(j[:2], []).extend(r)
            print("stirred, a =", A)
            report("stirred_" + A, got)
            print(f"  {time.time()-t0:.0f} s", flush=True)
    print(f"{time.time()-t0:.0f} s")
