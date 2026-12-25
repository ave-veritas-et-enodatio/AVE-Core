"""Q1431 and Q1432: where do the net's own odd waves start?

For a reach mu the levels of the two halves tied by T - mu are the singular values of K + i (T - mu). A level moves by no more than mu does. So from a mu
at which the least one is x, all up to mu + x - 0.05 can be passed over without missing a level within 0.05 beat of nought, and the first such mu, the
start, is found in some fifteen steps. The even wave's own level is mu itself and never counts, since mu begins at 0.3.

Parts, each to out/start_<part>.json:
sets     the fixed sets: 48 nets of 216 bubbles and 24 of 64 corners (10,000 voxels each) with the trial's ties, and fewer at r = 0.6 and 1.2
curve    levels within 0.2 beat of nought a voxel, and the least level, by reach
order    the same start in good order: four ports, and the plain cubic net as a check (2 r)
rare     added after: 12,000 nets of 64 bubbles, for the odd voxel that turns up once in many thousand; only starts under a reach of 2 (tie by area) or
         1.6 (area over gap) are looked for
hole     added after: one bubble made large by taking out all corners round it
ports    added after: 1,500 nets of 27 corners, four ports each, up to a reach of 1.6, and what the voxel is like on which the lowest odd wave sits"""
import json
import os
import sys
import time
from multiprocessing import Pool

import st_lib as st
import numpy as np
from scipy.optimize import minimize

cl = st.cl
MU = np.round(np.arange(0.3, 3.0001, 0.1), 3)
NEAR = 0.05


def march(least, top=6.0, start=0.3):
    """the first mu from `start` on at which least(mu) is under NEAR"""
    mu = start
    while mu < top:
        x = least(mu)
        if x < NEAR + 0.002:
            return float(mu)
        mu += x - NEAR
    return None


def of(parts):
    K, T = parts
    A, one = K + 1j * T, 1j * np.eye(len(K))
    return lambda mu: np.linalg.svd(A - mu * one, compute_uv=False)


def job(a):
    kind, n, seed, how, r, curve, top = a
    net = cl.make(n, seed, kind)
    lev = of(st.kernel(net, how, r))
    out = dict(kind=kind, n=n, how=how, r=r, N=net["N"], start=march(lambda mu: lev(mu)[-1], top), at_reach=float(lev(st.REACH)[-1]), biggest=float(net["room"].max() / net["room"].mean()))
    if curve:
        w = [lev(mu) for mu in MU]
        out["least"], out["wide"] = [float(x[-1]) for x in w], [int(np.sum(x < 0.2)) for x in w]
    return out


def in_order(net, r):
    """least level over all wave numbers: a grid, then downhill from its eight best places"""
    span = 2 * np.pi if net is st.six else 4 * np.pi
    g = (np.arange(14) + 0.37) / 14 * span - span / 2
    ks = np.stack(np.meshgrid(g, g, g, indexing="ij"), -1).reshape(-1, 3)
    parts = [net(k, r) for k in ks]
    Q = np.array([K + 1j * T for K, T in parts])

    def least(mu):
        one = 1j * mu * np.eye(Q.shape[1])
        w = np.linalg.svd(Q - one, compute_uv=False)[:, -1]
        f = lambda k: np.linalg.svd(net(k, r)[0] + 1j * net(k, r)[1] - one, compute_uv=False)[-1]
        return min([float(w.min())] + [float(minimize(f, ks[i], method="Nelder-Mead", options=dict(xatol=1e-7, fatol=1e-9)).fun) for i in np.argsort(w)[:8]])
    return least


def hole(a):
    """all corners nearer than R to the middle one taken out; the rest thrown as always"""
    R, seed, how, r = a
    n = 216
    pts, side = cl.fn.throw(n, 1000 * n + seed)
    d = pts - pts[0]
    d -= side * np.round(d / side)
    keep = (np.linalg.norm(d, axis=1) > R) | (np.arange(n) == 0)
    net = cl.make(int(keep.sum()), seed, "foam", net=cl.fn.blocks(pts[keep], side))
    scale = (side ** 3 / n) ** (1 / 3) / net["s"]                              # beats as before the hole was made
    K, T = st.kernel(net, how, r)
    lev = of((K * scale, T * (scale if how == "area" else scale ** 2)))
    return R, how, float(net["room"][0] / (side ** 3 / n)), march(lambda mu: lev(mu)[-1])


def odd_voxel(a):
    seed, how, r = a
    net = cl.make(27, 5000 + seed, "ports")
    K, T = st.kernel(net, how, r)
    lev = of((K, T))
    mu = march(lambda x: lev(x)[-1], top=1.6)
    out = dict(seed=seed, N=net["N"], start=mu, at_reach=float(lev(st.REACH)[-1]))
    if mu is not None:
        _, _, vh = np.linalg.svd(K + 1j * (T - mu * np.eye(len(K))))
        p = (np.abs(vh[-1]) ** 2).reshape(-1, 2).sum(1)
        v = int(np.argmax(p))
        on = (net["a"] == v) | (net["b"] == v)
        out.update(share=float(p[v]), spread=float(1 / (p ** 2).sum()), room=float(net["room"][v] / net["room"].mean()), area=float(net["area"][on].sum() / net["s"] ** 2),
                   gaps=(np.sort(net["gap"][on]) / net["s"]).tolist(), own_tie=float(T[2 * v, 2 * v].real))
    return out


def ports():
    out = []
    for how, r in (("area", st.R_AREA), ("gap", st.R_GAP)):
        with Pool(4) as p:
            g = p.map(odd_voxel, [(s, how, r) for s in range(1500)], chunksize=4)
        low = sorted([x for x in g if x["start"] is not None], key=lambda x: x["start"])
        N = sum(x["N"] for x in g)
        out.append(dict(how=how, r=r, nets=len(g), voxels=N, under=[[c, sum(x["start"] < c for x in low)] for c in (0.891, 1.0, 1.2, 1.4, 1.6)], at_reach=min(x["at_reach"] for x in g), lowest=low[:20]))
        print(f"four ports, tie by {how}: {N} voxels; nets with an odd wave under a reach of", out[-1]["under"], f"; least level at the trial's reach {out[-1]['at_reach']:.3f}")
        for x in low[:8]:
            print("   ", {k: (round(v, 3) if isinstance(v, float) else [round(q, 3) for q in v] if isinstance(v, list) else v) for k, v in x.items()}, flush=True)
    return out


def sets():
    A, G = st.R_AREA, st.R_GAP
    PLAN = [("foam", 216, 48, "area", A), ("foam", 216, 48, "gap", G), ("ports", 64, 24, "area", A), ("ports", 64, 24, "gap", G)]
    for how in ("area", "gap"):
        for r in (0.6, 1.2):
            PLAN += [("foam", 216, 20, how, r), ("ports", 27, 24, how, r)]
    out = dict(mu=MU.tolist(), reach=st.REACH, sets=[])
    jobs = [(kind, n, s, how, r, s < 12 and r in (A, G), 6.0) for kind, n, m, how, r in PLAN for s in range(m)]
    with Pool(4) as p:
        got = p.map(job, sorted(jobs, key=lambda j: -j[1] * (6 if j[0] == "ports" else 1)), chunksize=1)
    for kind, n, m, how, r in PLAN:
        g = [x for x in got if (x["kind"], x["n"], x["how"], x["r"]) == (kind, n, how, r)]
        first = np.array([x["start"] for x in g])
        c = [x for x in g if "least" in x]
        rec = dict(kind=kind, how=how, r=r, nets=len(g), voxels=sum(x["N"] for x in g), start=float(first.min()), middle=float(np.median(first)), over_r=float(first.min() / r),
                   at_reach=[float(min(x["at_reach"] for x in g)), float(np.median([x["at_reach"] for x in g]))])
        if c:
            rec["least"] = np.min([x["least"] for x in c], 0).tolist()
            rec["wide"] = (np.sum([x["wide"] for x in c], 0) / sum(x["N"] for x in c)).tolist()
        out["sets"].append(rec)
        print(f"{kind:5s} tie by {how:4s} r {r:.3f}: {len(g)} nets, {rec['voxels']} voxels; start {rec['start']:.2f} ({rec['over_r']:.2f} r), middle net {rec['middle']:.2f};"
              f" at the trial's reach the least level {rec['at_reach'][0]:.3f}, middle net {rec['at_reach'][1]:.3f}", flush=True)
    return out


def rare():
    out = []
    for how, r, top in (("area", st.R_AREA, 2.0), ("gap", st.R_GAP, 1.6)):
        with Pool(4) as p:
            g = p.map(job, [("foam", 64, 5000 + s, how, r, False, top) for s in range(12000)], chunksize=20)
        low = sorted([[x["start"], x["biggest"]] for x in g if x["start"] is not None])
        rec = dict(how=how, r=r, top=top, bubbles=64 * len(g), found=len(low), lowest=low[:20], at_reach=min(x["at_reach"] for x in g), biggest=max(x["biggest"] for x in g))
        out.append(rec)
        print(f"rare, tie by {how}: {rec['bubbles']} bubbles, {len(low)} nets with a start under {top}: {np.round(low[:6],2).tolist()} (start, biggest bubble of the net); least level at the"
              f" trial's reach {rec['at_reach']:.3f}; biggest bubble of all {rec['biggest']:.2f}", flush=True)
    return out


def holes():
    RS = (0.0, 1.2, 1.5, 1.8, 2.1, 2.4)
    jobs = [(R, s, how, r) for how, r in (("area", st.R_AREA), ("gap", st.R_GAP)) for R in RS for s in range(12)]
    with Pool(4) as p:
        g = p.map(hole, jobs, chunksize=1)
    out = []
    for how in ("area", "gap"):
        for R in RS:
            x = np.array([[z[2], z[3]] for z in g if z[0] == R and z[1] == how])
            out.append(dict(how=how, R=R, room=float(np.median(x[:, 0])), start=float(np.median(x[:, 1])), least=float(x[:, 1].min())))
            print(f"hole of {R}, tie by {how}: the bubble's room {np.median(x[:,0]):.1f} times the mean, start {np.median(x[:,1]):.2f}, least {x[:,1].min():.2f}", flush=True)
    return out


def order():
    out = {}
    for name, net, rs in (("four", st.four, (st.R_AREA, 0.6, 1.2)), ("six", st.six, (st.R_AREA,))):
        for r in rs:
            least = in_order(net, r)
            out[f"{name} {r:.3f}"] = dict(start=march(least), at_reach=least(st.REACH))
            print(f"good order, {name} ports, r {r:.3f}:", out[f"{name} {r:.3f}"], flush=True)
    return out


if __name__ == "__main__":
    for part in sys.argv[1:] or ("order", "hole", "ports", "rare", "sets"):
        t = time.time()
        got = dict(sets=sets, rare=rare, hole=holes, order=order, ports=ports)[part]()
        json.dump(got, open(os.path.join(st.OUT, f"start_{part}.json"), "w"), indent=1)
        print(f"{part}: {time.time()-t:.0f} s", flush=True)
