"""Q1446, Q1447 and the second half of Q1448: what light's noise costs when the same foams, in flat space, are slid.

bd_slide.py thrown           corners as they fell, none nearer than 0.8
bd_slide.py stirred A ...    corners stirred as balls of size A until they are a liquid

A rate of shear of one slides each of two axes by a half. There are five ways to do that in space, all of the same size, and their mean is taken for
each foam. The plain formula of section 9WC runs off at walls that are about to close. As there, a wall narrower than a cut is taken out and put back
by itself with whole lines on it. Writes out/slide_<name>.json."""
import json
import sys
import time
from multiprocessing import Pool

import bd_lib as bd
import numpy as np
import scipy.linalg as sla
import scipy.sparse as sp

wh = bd.wh
CUTS = (0.15, 0.2, 0.25, 0.3)
R3 = 1 / (2 * np.sqrt(3))
WAYS = [np.array(g, float) for g in ([[0, .5, 0], [.5, 0, 0], [0, 0, 0]], [[0, 0, .5], [0, 0, 0], [.5, 0, 0]], [[0, 0, 0], [0, 0, .5], [0, .5, 0]],
                                     [[.5, 0, 0], [0, -.5, 0], [0, 0, 0]], [[R3, 0, 0], [0, R3, 0], [0, 0, -2 * R3]])]


def table(N=60):
    """a wall by itself, H/k = (r/2) n^2 + 1 - cos: what it costs, times k, when ln(r) changes at the rate one"""
    n = np.arange(-N, N + 1)
    r = np.logspace(-3, 8, 331)
    out = []
    for q in r:
        e, v = np.linalg.eigh(np.diag(0.5 * q * n * n + 1) - 0.5 * (np.eye(2 * N + 1, k=1) + np.eye(2 * N + 1, k=-1)))
        a = v[:, 1:].T @ (0.5 * q * n * n * v[:, 0])
        out.append(2 * float((a ** 2 / (e[1:] - e[0]) ** 3).sum()))
    return np.log(r), np.array(out)


LOGR, PRICE = table()


def alone(C, around, rate):
    k = around / bd.E2
    r = bd.E2 / C / k
    return rate ** 2 / k * np.where(r < 1e-3, 1 / (32 * np.sqrt(r)), np.interp(np.log(r), LOGR, PRICE))


class Rest(wh.Light):
    def __init__(self, C, K, R):
        v, s, uh = sla.svd((sp.diags(np.sqrt(K)) @ R @ sp.diags(1 / np.sqrt(C))).toarray(), full_matrices=False, check_finite=False, lapack_driver="gesdd")
        on = s > 1e-7
        self.w, self.U, self.V = s[on], uh[on].T, v[:, on]


def look(pts):
    f = bd.Flat(pts)
    gs = [wh.by_strain(f.raw, G) for G in WAYS]
    width = np.sqrt(f.area * 4 / np.sqrt(3))
    around = np.asarray(abs(f.ring).T @ f.K).ravel()
    row = []
    for cut in CUTS:
        small = width < cut
        keep = np.asarray(abs(f.ring[:, small]).sum(1)).ravel() == 0
        L = Rest(f.C[~small], f.K[keep], f.ring[keep][:, ~small])
        M = np.diag(L.cost(*[dict(len=g["len"][~small], dual_area=g["dual_area"][~small], dual_len=g["dual_len"][keep], area=g["area"][keep]) for g in gs]))
        put = [alone(f.C[small], around[small], (g["len"] - g["dual_area"])[small]
                     - np.asarray(abs(f.ring[:, small]).T @ (f.K * (g["dual_len"] - g["area"]))).ravel() / around[small]).sum() for g in gs]
        row += [(M.mean() + np.mean(put)) / f.n, np.mean(put) / f.n, small.sum() / f.n]
    return row


def one(job):
    n, seed, a = job
    return look(bd.throw("flat", n, 200000 + seed, a))


def many(job):
    n, seed, a, m = job
    start = min(a, 0.8)
    sets = [bd.throw("flat", n, 300000 + 1000 * seed + i, start) for i in range(m)]
    return [look(p) for p in bd.stir("flat", sets, a, seed + 31 * n + 5)[0]]


def report(name, got):
    out = {}
    for n, v in got.items():
        v = np.array(v)
        m, e = v.mean(0), v.std(0, ddof=1) / np.sqrt(len(v))
        out[str(n)] = dict(foams=len(v), **{f"cut {c}": dict(cost=float(m[3 * i]), error=float(e[3 * i]), middle=float(np.median(v[:, 3 * i])), on_small_walls=float(m[3 * i + 1]),
                                                          small_walls_a_voxel=float(m[3 * i + 2])) for i, c in enumerate(CUTS)})
        print(f"  {n} voxels, {len(v)} foams: " + "; ".join(f"cut {c}: {m[3*i]:.3f}({e[3*i]:.3f}), of it {m[3*i+1]:.3f} on {m[3*i+2]:.2f} small walls" for i, c in enumerate(CUTS)), flush=True)
    json.dump(out, open(f"{bd.OUT}/slide_{name}.json", "w"), indent=1)


if __name__ == "__main__":
    t0 = time.time()
    if sys.argv[1] == "thrown":
        got = {}
        with Pool(4) as p:
            for n, m in ((125, 320), (216, 80)):
                got[n] = p.map(one, [(n, i, 0.8) for i in range(m)], chunksize=1)
        report("thrown", got)
    else:
        for A in sys.argv[2:]:
            with Pool(4) as p:
                rows = p.map(many, [(125, i, float(A), 12) for i in range(8)], chunksize=1)
            print("stirred, a =", A)
            report("stirred_" + A, {125: sum(rows, [])})
    print(f"{time.time()-t0:.0f} s")
