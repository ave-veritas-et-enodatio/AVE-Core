"""Q1454 to Q1456: how long may a pattern hold before gravity or the fastest electrons object?

Part 1. The spring of the pattern: what a shear of one costs each voxel, times two, as long as neighbors are kept. For three foams in good order
(body-centered; the A15 order of Weaire and Phelan; the cubic Laves order C15) and for the settled uneven foams that ht_swaps.py left behind, with the
noise averaged over the bubbles' sway. Uneven foams twice: all bubbles carried along evenly, and let settle under the shear ("eased").
Part 2. A swap that passes there and back in N beats without loss answers a slow shear with the inertia G (N/2 pi)^2 (checked here on a swap of two
levels). Set against gravity's own, 1/f with f = 16 pi (l_P/s)^2, that is a share. The most that is allowed: 1/8 by the light elements, 0.0035 by the
oldest light (Frusciante and Benetti, 2020), if bending is matched by hand and the growth of space is not; and 1 if all three are matched.
Part 3. Fog: up to what size electrons of 3.7 PeV pass a foam that stands still for good (the law and the numbers of section 9UB, clear/).

ht_gravity.py [names] [processes] [seeds of the uneven foams]      writes out/gravity.json, and keeps the springs that are in it"""
import itertools
import json
import os
import sys
from multiprocessing import Pool

import ht_lib as ht
import numpy as np
from scipy.linalg import expm

LP = 1.616255e-35
SIZES = (3.5e-29, 1e-31, 2e-32, LP)
LIMITS = {"light elements, 1/8": 1 / 8, "oldest light, 0.0035": 0.0035, "all three matched, 1": 1.0}
R3 = 1 / (2 * np.sqrt(3))
WAYS = [np.array(g, float) for g in ([[0, .5, 0], [.5, 0, 0], [0, 0, 0]], [[0, 0, .5], [0, 0, 0], [.5, 0, 0]], [[0, 0, 0], [0, 0, .5], [0, .5, 0]],
                                     [[.5, 0, 0], [0, -.5, 0], [0, 0, 0]], [[R3, 0, 0], [0, R3, 0], [0, 0, -2 * R3]])]
CELLS = dict(bcc=[(0, 0, 0), (.5, .5, .5)], fcc=[(0, 0, 0), (.5, .5, 0), (.5, 0, .5), (0, .5, .5)],
             A15=[(0, 0, 0), (.5, .5, .5), (.25, 0, .5), (.75, 0, .5), (.5, .25, 0), (.5, .75, 0), (0, .5, .25), (0, .5, .75)])
# the cubic Laves order: 8 large bubbles with 16 neighbors on a diamond net, 16 small ones with 12
CELLS["C15"] = [tuple((np.array(a) + b) % 1) for a in ((0, 0, 0), (.25, .25, .25), (5 / 8, 5 / 8, 5 / 8), (3 / 8, 7 / 8, 1 / 8), (7 / 8, 1 / 8, 3 / 8), (1 / 8, 3 / 8, 7 / 8))
                for b in ((0, 0, 0), (.5, .5, 0), (.5, 0, .5), (0, .5, .5))]


def order(kind, m):
    base = np.array(list(itertools.product(range(m), repeat=3)), float)
    p = np.vstack([base + np.array(q) for q in CELLS[kind]])
    a = len(CELLS[kind]) ** (1 / 3)
    return p * a + 0.123 + 1e-7 * np.random.default_rng(0).standard_normal(p.shape), m * a


H = 0.08
MIXES = 24, 100                                                              # pairs of draws for a foam in good order, for an uneven one


def spring(x, side, mix, u, eased, seed=0):
    """G by kind for all bubbles carried along, mean over the five ways to shear; and in all when they ease. By second differences at a shear of H, with
    neighbors found anew: a shear that small moves walls by less than the sway does. The same draws of the sway for every shear, and for easing the same
    fresh draws step by step"""
    n, tie = len(x), [mix["tie"]] if "tie" in mix else []
    levels = lambda y, F: ht.table_of_levels([y], side, u, MIXES[eased], seed, tie, F, only_light=not tie)[0] * ht.numbers(mix, tie)[:2 + len(tie) if tie else 1]
    names = ["light", "plain", "seas"] if tie else ["light"]

    def ease(F):
        w = ht.Swayed(n, side, mix, u, seed=500 + seed)
        w.F = F
        y = w.run(x, np.geomspace(4e-5, 1e-5, 200))
        return w.run(y, np.full(300, 1e-5), keep=300)
    flat = levels(x, None)
    if eased:
        soft_flat = levels(ease(None), None).sum(1)
    G, err, soft, soft_err = [], [], [], []
    for W in WAYS:
        two = [levels(x, expm(s * H * W)) - flat for s in (1, -1)]
        q = (two[0] + two[1]) / H ** 2 / n
        G.append(q.mean(0))
        err.append(q.sum(1).std() / np.sqrt(len(q)))
        if eased:
            two = [levels(ease(F), F).sum(1) - soft_flat for F in (expm(s * H * W) for s in (1, -1))]
            q = (two[0] + two[1]) / H ** 2 / n
            soft.append(q.mean())
            soft_err.append(q.std() / np.sqrt(len(q)))
    G = np.array(G)
    out = dict(by_kind={c: float(v) for c, v in zip(names, G.mean(0))}, ways=G.sum(1).tolist(), carried=float(G.sum(1).mean()),
               carried_error=float(np.sqrt((np.array(err) ** 2).sum()) / 5), level=float(flat.sum(1).mean() / n))
    if eased:
        out.update(eased=float(np.mean(soft)), eased_error=float(np.sqrt((np.array(soft_err) ** 2).sum()) / 5), eased_ways=[float(q) for q in soft], eased_level=float(soft_flat.mean() / n))
    return out


def job(a):
    name, what, x, side, mix, u, eased, seed = a
    try:
        return name, what, spring(np.array(x), side, mix, u, eased, seed)
    except ht.RunsAway:
        return name, what, None


def two_levels():
    """a swap of two levels with a hop, pulled by a shear g: H = -(split/2) sx - (g D/2) sz. Its spring when shaken fast and its inertia when slow"""
    D = 1.7
    rows = []
    for N in (3.0, 30.0, 300.0):
        split = 2 * np.pi / N
        lam, v = np.linalg.eigh(np.array([[0, -split / 2], [-split / 2, 0]]))
        to = v[:, 1] @ np.diag([-D / 2, D / 2]) @ v[:, 0]
        G, M = 2 * to ** 2 / (lam[1] - lam[0]), 2 * to ** 2 / (lam[1] - lam[0]) ** 3
        rows.append(float(M / (G * (N / 2 / np.pi) ** 2)))
    return rows


if __name__ == "__main__":
    from ht_swaps import SETTINGS
    file = os.path.join(ht.OUT, "gravity.json")
    out = dict(two_levels=two_levels(), spring=json.load(open(file))["spring"] if os.path.exists(file) else {}, most={}, fog={})      # springs worked before are kept
    print("inertia over G (N/2 pi)^2 for a swap of two levels:", out["two_levels"])
    jobs = []
    wanted = sys.argv[1].split(",") if len(sys.argv) > 1 else list(SETTINGS)
    seeds = [int(q) for q in sys.argv[3].split(",")] if len(sys.argv) > 3 else (1, 2)
    for name, (mix, u) in SETTINGS.items():
        if name not in wanted:
            continue
        for kind, m in (("bcc", 3), ("A15", 2), ("C15", 1)):
            p, side = order(kind, m)
            jobs.append((name, kind, p.tolist(), side, mix, u, False, 0))
        for seed in seeds:
            f = os.path.join(ht.OUT, f"swaps_{name}_{seed}.json")
            if os.path.exists(f):
                d = json.load(open(f))
                if "x" in d:
                    jobs.append((name, f"uneven {seed}", d["x"], d["side"], mix, u, True, seed))
    with Pool(int(sys.argv[2]) if len(sys.argv) > 2 else 4) as pool:
        for name, what, r in pool.imap_unordered(job, jobs, chunksize=1):
            if r is None:
                print(f"{name:9s} {what:9s} runs away under a shear", flush=True)
                continue
            out["spring"].setdefault(name, {})[what] = r
            json.dump(out, open(file, "w"), indent=1)
            print(f"{name:9s} {what:9s} noise {r['level']:.2f} beats a voxel, G = {r['carried']:.1f} +- {r['carried_error']:.1f} carried along" + (f", {r['eased']:.1f} +- {r['eased_error']:.1f} eased" if "eased" in r else ""),
                  {k: round(v, 2) for k, v in r["by_kind"].items()}, "ways", np.round(r["ways"], 1).tolist(), flush=True)
    print("\nthe most beats a pattern may hold, for springs of", end=" ")
    Gs = (4, 8, 16, 32, 64, 128)
    print(Gs)
    for s in SIZES:
        f = 16 * np.pi * (LP / s) ** 2
        out["most"][f"{s:.3g}"] = dict(f=f, beats={k: [2 * np.pi * np.sqrt(lim / f / G) for G in Gs] for k, lim in LIMITS.items()})
        for k, v in out["most"][f"{s:.3g}"]["beats"].items():
            print(f"   {s:.2e} m, {k:24s}", [f"{q:.3g}" for q in v])
    out["springs_tried"] = Gs
    long = json.load(open(os.path.join(ht.HERE, "..", "clear", "out", "long.json")))
    K0, R0 = 2.3e15 / 1.973269804e-7, 2.3e15 / (299792458.0 * 112e-10)
    for E in (2.3e15, 3.7e15):
        q = E / 2.3e15
        w0 = np.interp((0.3, 0.5, 0.81, 1.0), long["r"], long["foam343"]["w0"])
        out["fog"][f"{E:.2g}"] = ((6 * np.pi / ((K0 * q) ** 6 * w0 * R0 * q)) ** 0.2).tolist()
        print(f"electrons of {E/1e15:.1f} PeV pass a still foam up to", [f"{v:.2e} m" for v in out["fog"][f"{E:.2g}"]], "for a tie (area over gap) of 0.3, 0.5, 0.81, 1")
        out["fog"][f"{E:.2g} at 1e-31"] = [float((v / 1e-31) ** 5) for v in out["fog"][f"{E:.2g}"]]
    print("   at 1e-31 m they fly that many times further than they have to:", [f"{v:.1e}" for v in out["fog"]["3.7e+15 at 1e-31"]])
    json.dump(out, open(file, "w"), indent=1)
