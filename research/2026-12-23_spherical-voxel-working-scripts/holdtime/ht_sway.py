"""Q1457 and Q1458, first halves: how far do voxels of the settled uneven foams sway about their places?

A foam's lowest state is taken as a Gaussian round a settled pattern: each bubble strays by u in each direction. Its energy is the noise averaged
over that sway and the sway's own cost, tr(M^-1)/(8 u^2), with M the inertia that the waves lend to all bubbles together (section 9WC). The even
drift of all bubbles costs nothing and is left out. The best u is the sway (*standard*, a trial state, so the energy is a most). If no u is best, the
bubbles have no places: a liquid.
One width u for all, so the state is a poorer one than that of ht_solid.py, which is for foams in good order. The inertia is a mean of tr(M^-1) over
draws of the sway. Foams: the settled uneven ones of ht_swaps.py. Writes out/sway.json."""
import json
import os
import sys
import time
from multiprocessing import Pool

import ht_lib as ht
import numpy as np

US = (0.0, 0.03, 0.045, 0.06, 0.075, 0.09, 0.11, 0.14, 0.18, 0.24, 0.32)
MASS_AT = (0.045, 0.09, 0.18, 0.32)
TIES = [("area", 0.3), ("area", 0.81), ("area", 1.5), ("gap", 0.3), ("gap", 0.5), ("gap", 0.7)]


def look(a):
    what, x, side = a
    t0 = time.time()
    x = np.array(x)
    n = len(x)
    rng = np.random.default_rng(11)
    V, dV, inv = [], [], {}
    ways = np.eye(3 * n).reshape(3 * n, n, 3)

    def draw(u):
        """a foam swayed both ways; one that can not be cut into cells is drawn anew"""
        while True:
            xi = rng.standard_normal(x.shape)
            xi -= xi.mean(0)
            try:
                return [ht.Foam(x + s * max(u, 1e-7) * xi, side) for s in (1, -1)]
            except RuntimeError:
                pass
    for u in US:
        rows, drags = [], []
        for k in range(1 if u == 0 else 16):
            two = draw(u)
            rows += [[ht.light(f, False), ht.plain(f, False)] + [ht.sea(f, t, False) for t in TIES] for f in two]
            if u in MASS_AT and k < 4:
                q = ht.drag(two[0], ways, dict(light=1, plain=1))
                Ms = [q["light"], q["plain"]] + [ht.drag(two[0], ways, dict(seas=1, tie=t))["seas"] for t in TIES]
                drags.append([trace(Ms[0], n)] + [trace(12 * Ms[0] + 4 * Ms[1] + 24 * M, n) for M in Ms[2:]])
        rows = np.array(rows) / n
        V.append(rows.mean(0).tolist())
        dV.append((rows.std(0) / np.sqrt(len(rows))).tolist())
        if drags:
            inv[u] = dict(zip(["light"] + [f"{t[0]}{t[1]}" for t in TIES], np.mean(drags, 0).tolist()))
    d = ht.Foam(x, side)
    near = np.full(n, 9.0)
    np.minimum.at(near, d.a, d.L)
    np.minimum.at(near, d.b, d.L)
    return what, dict(n=n, V=V, dV=dV, inv=inv, near=float(near.mean()), neighbors=2 * len(d.neighbors()) / n, seconds=time.time() - t0)


def trace(M, n):
    w = np.linalg.eigvalsh(0.5 * (M + M.T))
    return float((1 / w[3:]).sum() / n)


def best(r):
    """for each mix the best sway, its stray over the nearest neighbor, and the energy a bubble"""
    u = np.array(US[1:])
    out = {}
    for name in ["light"] + [f"{t[0]}{t[1]}" for t in TIES]:
        num = np.zeros(2 + len(TIES))
        if name == "light":
            num[0] = 1
        else:
            num[0], num[1], num[2 + [f"{t[0]}{t[1]}" for t in TIES].index(name)] = 12, 4, 24
        V = np.array(r["V"])[1:] @ num
        at = sorted(float(k) for k in r["inv"])
        T = np.interp(u, at, [r["inv"][k][name] for k in (r["inv"] if not isinstance(next(iter(r["inv"])), str) else map(str, at))]) / (8 * u ** 2)
        fine = np.linspace(u[0], u[-1], 800)
        E = np.interp(fine, u, V) + np.interp(fine, u, T * u ** 2) / fine ** 2
        k = int(E.argmin())
        out[name] = dict(u=float(fine[k]), stray=float(np.sqrt(3) * fine[k] / r["near"]), energy=float(E[k]), at_edge=bool(k == len(fine) - 1),
                         still=float(np.array(r["V"])[0] @ num), swayed=float(np.interp(fine[k], u, V)))
    # added after: how many waves like light, and nothing else, does it take to give the bubbles places? And light with some electrons' seas?
    out["how many like light"] = rows = []
    at = sorted(float(k) for k in r["inv"])
    T1 = np.interp(u, at, [r["inv"][k]["light"] for k in (r["inv"] if not isinstance(next(iter(r["inv"])), str) else map(str, at))]) / 8
    for m in range(1, 13):
        fine = np.linspace(u[0], u[-1], 800)
        E = m * np.interp(fine, u, np.array(r["V"])[1:, 0]) + np.interp(fine, u, T1) / m / fine ** 2
        k = int(E.argmin())
        rows.append(dict(waves=m, u=float(fine[k]), stray=float(np.sqrt(3) * fine[k] / r["near"]), at_edge=bool(k == len(fine) - 1), energy=float(E[k])))
    out["light with seas"] = rows = []
    j = 2 + [f"{t[0]}{t[1]}" for t in TIES].index("area0.81")
    for m in (0, 1, 2, 3, 4):                                                # the seas' drag is left out: it is a tenth of light's and would slow the sway a little
        E = np.interp(fine, u, np.array(r["V"])[1:, 0] + m * np.array(r["V"])[1:, j]) + np.interp(fine, u, T1) / fine ** 2
        k = int(E.argmin())
        rows.append(dict(seas=m, u=float(fine[k]), stray=float(np.sqrt(3) * fine[k] / r["near"]), at_edge=bool(k == len(fine) - 1), energy=float(E[k])))
    return out


if __name__ == "__main__":
    jobs = []
    for name in ("area0.3", "area0.81", "light", "light-wide"):
        for seed in (1, 2, 3):
            f = os.path.join(ht.OUT, f"swaps_{name}_{seed}.json")
            if os.path.exists(f):
                d = json.load(open(f))
                if "x" in d:
                    jobs.append((f"uneven, settled for {name}, {seed}", d["x"], d["side"]))
    out = {}
    with Pool(int(sys.argv[1]) if len(sys.argv) > 1 else 4) as pool:
        for what, r in pool.imap_unordered(look, jobs):
            r["best"] = best(r)
            out[what] = r
            print(f"{what} ({r['n']} bubbles, {r['neighbors']:.2f} neighbors, nearest at {r['near']:.2f}; {r['seconds']:.0f} s)")
            print("   waves like light and their stray:", ", ".join(f"{q['waves']}: {q['stray']:.2f}{' and more' if q['at_edge'] else ''}" for q in r["best"]["how many like light"]))
            for k, v in r["best"].items():
                if k in ("how many like light", "light with seas"):
                    continue
                print(f"   {k:9s} sway u {v['u']:.3f}{' and more' if v['at_edge'] else ''}, stray {v['stray']:.3f}, energy {v['energy']:.2f} beats a bubble (noise swayed {v['swayed']:.2f}, still {v['still']:.2f})", flush=True)
    json.dump(out, open(os.path.join(ht.OUT, "sway.json"), "w"), indent=1)
