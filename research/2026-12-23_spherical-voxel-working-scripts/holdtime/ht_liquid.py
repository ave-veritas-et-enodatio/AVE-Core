"""Added after, for Q1457: solid or liquid? Two trial states for the same 24 bubbles in the same box, and which of them has less energy.

liquid  no bubble has a place; every pair keeps apart by a factor exp(-(b/r)^5/2) (*published* as a trial for liquid helium, McMillan 1965, from memory).
        Drawn by Metropolis steps, which need no noise at all; then the noise and the inertia are worked at places far apart in the run.
solid   the best Gaussian round the cubic Laves order C15 or the body-centered one, as ht_solid.py left it.
For both the energy is <V> + <grad ln psi . M^-1 . grad ln psi>/2 (*standard*), V the noise and M the inertia at the drawn places themselves, as for slow
walls. Both are a most, so the lower one is only the better guess. Reads the solids that ht_solid.py left with "slow".
b = 0 is the state without any hold at all: voxels lie anywhere, each pattern as likely as the next, and moving costs nothing.
ht_liquid.py mix,mix draws [processes] [b,b]      writes out/liquid_<mix>.json; with b's given it works only those and adds them"""
import json
import os
import sys
import time
from multiprocessing import Pool

import ht_lib as ht
import numpy as np
from ht_gravity import order
from ht_solid import MIXES, SIZE, power

BS = (0.30, 0.45, 0.58, 0.70, 0.80, 0.92)


def around(x, side):
    d = x[:, None] - x[None]
    return d - side * np.rint(d / side)


def liquid(n, side, b, count, seed):
    """places drawn from the square of the state, `count` of them, 40 sweeps apart"""
    rng = np.random.default_rng(seed)
    x, _ = ht.throw(n, 500 + seed)
    out, step, took, tried = [], 0.35, 0, 0
    reach = side / 2

    def load(i, p):
        d = x - p
        d -= side * np.rint(d / side)
        r2 = (d ** 2).sum(1)
        r2[i] = 1e9
        return (b ** 5 * np.maximum(r2, 1e-4) ** -2.5)[r2 < reach ** 2].sum()
    for sweep in range(400 + 40 * count):
        for i in range(n):
            p = x[i] + step * (rng.random(3) - 0.5)
            tried += 1
            if rng.random() < np.exp(min(0.0, load(i, x[i]) - load(i, p))):
                x[i] = p
                took += 1
        if sweep < 400 and sweep % 20 == 19:
            step = min(1.5, step * (1.15 if took > 0.45 * tried else 0.87))
            took = tried = 0
        if sweep >= 400 and (sweep - 399) % 40 == 0:
            out.append(x.copy() % side)
    return out


def push(x, side, b):
    d = around(x, side)
    r = np.sqrt((d ** 2).sum(-1)) + np.eye(len(x)) * 1e9
    f = 2.5 * b ** 5 * r ** -7 * (r < side / 2)
    return (f[..., None] * d).sum(1)                                         # slope of ln psi


def energy(x, grad, side, mix, Q, moving):
    f = ht.Foam(x, side)
    V = ht.total(f, mix, False)
    if not moving:
        return V, None
    n = len(x)
    M = sum(ht.drag(f, np.eye(3 * n).reshape(3 * n, n, 3), mix).values())
    g = Q.T @ grad.ravel()
    return V, 0.5 * float(g @ np.linalg.solve(Q.T @ (0.5 * (M + M.T)) @ Q, g))


def job(a):
    name, what, count, seed = a
    t0 = time.time()
    mix = MIXES[name]
    tag = name.replace(" ", "-")
    x0, side = order("C15", 1) if not isinstance(what, str) else order(what, SIZE[what])
    n = len(x0)
    w, v = np.linalg.eigh(np.eye(3 * n) - np.kron(np.ones((n, n)) / n, np.eye(3)))
    Q = v[:, w > 0.5]
    rows = []
    if isinstance(what, str):
        d = json.load(open(os.path.join(ht.OUT, f"solid_{tag}_{what}_slow.json")))
        C = np.array(d["C"])
        L, _ = power(C, 0.5, Q)
        inv, _ = power(C, -1, Q)
        rng = np.random.default_rng(seed)
        for k in range(count):
            xi = (L @ rng.standard_normal(3 * n)).reshape(n, 3)
            rows.append(energy(x0 + xi, -0.5 * (inv @ xi.ravel()).reshape(n, 3), side, mix, Q, k % 3 == 0))
    else:
        for k, x in enumerate(liquid(n, side, what, count, seed)):
            try:
                rows.append(energy(x, push(x, side, what), side, mix, Q, k % 3 == 0 and what > 0) if what else (ht.total(ht.Foam(x, side), mix, False), 0.0))
            except RuntimeError:                                             # so uneven that it can not be cut into cells
                pass
    V = np.array([r[0] for r in rows]) / n
    T = np.array([r[1] for r in rows if r[1] is not None]) / n
    return name, what, V, T, time.time() - t0


if __name__ == "__main__":
    names, count = sys.argv[1].split(","), int(sys.argv[2]) if len(sys.argv) > 2 else 60
    procs = int(sys.argv[3]) if len(sys.argv) > 3 else 4
    only = [float(b) for b in sys.argv[4].split(",")] if len(sys.argv) > 4 else None
    jobs = [(n, w, count, s) for n in names for w in (only or ("C15",) + BS) for s in (1, 2)]
    got = {}
    with Pool(procs) as pool:
        for name, what, V, T, t in pool.imap_unordered(job, jobs, chunksize=1):
            g = got.setdefault(name, {}).setdefault(str(what), [[], []])
            g[0].extend(V)
            g[1].extend(T)
    for name, g in got.items():
        file = os.path.join(ht.OUT, f"liquid_{name.replace(' ', '-')}.json")
        out = json.load(open(file)) if only else {}
        for what, (V, T) in g.items():
            V, T = np.array(V), np.array(T)
            out[what] = dict(noise=float(V.mean()), noise_error=float(V.std() / np.sqrt(len(V))), moving=float(T.mean()), moving_error=float(T.std() / np.sqrt(len(T))), moving_median=float(np.median(T)), draws=len(V))
        for what in sorted(out):
            q = out[what]
            print(f"{name:18s} {'solid, ' + what if what[0].isalpha() else 'liquid, b = ' + what:18s} noise {q['noise']:.2f} +- {q['noise_error']:.2f}, moving {q['moving']:.2f} +- {q['moving_error']:.2f}, together {q['noise']+q['moving']:.2f} beats a bubble", flush=True)
        json.dump(out, open(file, "w"), indent=1)
