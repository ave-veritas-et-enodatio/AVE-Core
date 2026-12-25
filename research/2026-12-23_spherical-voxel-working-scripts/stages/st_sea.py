"""Q1438 to Q1440, and Q1437: the filled levels of a row, place by place, and what they do to the voxels.

In a long row the levels follow from the net's alone: for an angle q from place to place they are +- root(w^2 + ((a - b) sin q)^2), w running over the levels
of the two halves tied by T - (a + b) cos q. The mean over q, all levels below nought filled, is the sea of one place. Checked on a whole row of 14.

level    the sea of a place, a voxel, on nets as they fell, beside that of a single electron with the direct tie (Q1438)
spring   one bubble of the body-centered foam moved by 0.02 along three ways: second change of the sea (Q1439). With a weaker tie the steps are made
         weaker in step, or the reach would pass the start of the odd waves
close    the way in of one new corner, from clear/cl_new.py: the sea on both sides of each change of neighbors, where a gap closes on four ports;
         the sea of a bubble that has just come up; and the lowest level at the trial's reach at every size of it (Q1440, Q1437)
ends     added after: what is left of a row's sea, and of its push, once a like row with its ends tied into a ring is taken off. Runs of the strong
         force put that counterweight in by hand
jolt     added after: do an electron's lowest levels jump where voxels change neighbors, if it is tied by area alone? (With area over gap they do not,
         section 9UB.) One electron with the direct tie at r = 1, and the trial's reach
Writes out/sea_<part>.json."""
import json
import os
import sys
import time
from multiprocessing import Pool

import st_lib as st
import numpy as np

sys.path.insert(0, os.path.join(st.HERE, "..", "whirl"))
import cl_new as cn                                                                                           # noqa: E402
import wh_lib as wh                                                                                           # noqa: E402
cl = st.cl
Q = (np.arange(12) + 0.5) * np.pi / 12                                        # q and -q are alike


def seas(net, how, r, scale=1.0, qs=Q, direct=True):
    """beats in the whole box: one electron with the direct tie, and one place of a long row"""
    K, T = st.kernel(net, how, r)
    one = np.eye(len(K))
    sv = lambda mu: np.linalg.svd(K + 1j * (T - mu * one), compute_uv=False)
    a, b = scale * st.A1, scale * st.B1
    row = np.mean([np.sqrt(sv((a + b) * np.cos(q)) ** 2 + ((a - b) * np.sin(q)) ** 2).sum() for q in qs])
    return (-float(sv(0.0).sum()) if direct else 0.0), -float(row)


def whole_row(net, how, r, N):
    K, T = st.kernel(net, how, r)
    n = len(K)
    J = st.A1 * np.eye(N, k=1) + st.B1 * np.eye(N, k=-1)
    W = np.kron(np.eye(N), T) - np.kron(J, np.eye(n))
    KK = np.kron(np.eye(N), K)
    return -0.5 * float(np.abs(np.linalg.eigvalsh(np.block([[KK, W.conj().T], [W, -KK]]))).sum())


def level_job(a):
    kind, n, seed = a
    net = cl.make(n, seed, kind)
    out = dict(kind=kind, N=net["N"])
    for how, r in (("area", st.R_AREA), ("gap", st.R_GAP)):
        out[how] = [x / net["N"] for x in seas(net, how, r)]
    return out


def level():
    jobs = [("foam", 125, s) for s in range(12)] + [("ports", 64, s) for s in range(12)]
    with Pool(4) as p:
        got = p.map(level_job, jobs[::-1], chunksize=1)
    out = {}
    for kind in ("foam", "ports"):
        for how in ("area", "gap"):
            x = np.array([g[how] for g in got if g["kind"] == kind])
            out[f"{kind} {how}"] = dict(direct=x[:, 0].tolist(), place=x[:, 1].tolist())
            print(f"{kind:5s} tie by {how:4s}: direct tie {np.median(x[:,0]):7.2f} beats a voxel ({x[:,0].min():.1f} to {x[:,0].max():.1f}); a place of the row {np.median(x[:,1]):7.2f}"
                  f" ({x[:,1].min():.1f} to {x[:,1].max():.1f}); row over direct {np.min(x[:,1]/x[:,0]):.3f} to {np.max(x[:,1]/x[:,0]):.3f}", flush=True)
    net = cl.make(27, 0, "foam")
    place = seas(net, "area", st.R_AREA, qs=(np.arange(48) + 0.5) * np.pi / 48)[1]
    few = seas(net, "area", st.R_AREA)[1]
    w14, w8 = whole_row(net, "area", st.R_AREA, 14), whole_row(net, "area", st.R_AREA, 8)
    out["check"] = dict(place=place, with_12_angles=few, from_rows_of_14_and_8=(w14 - w8) / 6)
    print("check, 27 bubbles: a place from angles", place, few, "and from whole rows of 14 less 8", (w14 - w8) / 6)
    return out


def spring_job(a):
    m, how, r, way, h = a
    raw = wh.good_order(m)[2]
    d = np.zeros((raw["n"], 3))
    d[0] = np.array(way) / np.linalg.norm(way) * h
    return seas(cl.make(raw["n"], 0, "foam", net=wh.moved(raw, d)), how, r, scale=r / (st.R_AREA if how == "area" else st.R_GAP))


def spring():
    ways = ((1, 0, 0), (1, 1, 0), (1, 1, 1))
    ties = [("gap", 1.0), ("gap", st.R_GAP), ("gap", 0.3), ("gap", 0.1), ("area", 1.0), ("area", st.R_AREA), ("area", 0.3), ("area", 0.1)]
    out = {}
    with Pool(4) as p:
        for m in (3, 4):
            use = ties if m == 3 else [t for t in ties if t[1] not in (0.3,)]
            jobs = [(m, how, r, (1, 0, 0), 0.0) for how, r in use] + [(m, how, r, w, h) for how, r in use for w in ways for h in (0.02, -0.02)]
            got = dict(zip([(j[1], j[2], j[3], j[4]) for j in jobs], p.map(spring_job, jobs, chunksize=1)))
            for how, r in use:
                e0 = np.array(got[(how, r, (1, 0, 0), 0.0)])
                k = np.array([(np.array(got[(how, r, w, 0.02)]) + np.array(got[(how, r, w, -0.02)]) - 2 * e0) / 0.02 ** 2 for w in ways])
                out[f"{2*m**3} bubbles, {how} {r:.3f}"] = dict(direct=k[:, 0].tolist(), place=k[:, 1].tolist())
                print(f"{2*m**3} bubbles, tie by {how:4s} {r:.3f}: spring from one direct sea {k[:,0].mean():7.2f}, from one place of the row {k[:,1].mean():7.2f} (by way {np.round(k[:,1],2)})", flush=True)
    return out


def close_job(a):
    way = a
    n, seed = way["n"], way["seed"]
    base = cl.fn.no_order(n, 1000 * n + seed)
    side = base["side"]
    pts0, _ = cl.fn.throw(n, 1000 * n + seed)
    x, c = base["x"], base["cen"]
    q = x[:, 1:] - x[:, :1]
    bary = np.linalg.solve(np.transpose(q, (0, 2, 1)), (c - x[:, 0])[..., None])[..., 0]
    v = int(np.argmax(np.minimum(bary.min(1), 1 - bary.sum(1))))
    rho2 = ((c[v] - x[v, 0]) ** 2).sum()
    pts = np.vstack([pts0, c[v] % side])
    at = lambda f: cn.nets(pts, np.append(np.zeros(n), -rho2 * (1 - f)), side)
    p0, f0, _ = cn.nets(pts, np.append(np.zeros(n), -2 * rho2), side)
    sp_, sf_ = p0["s"], f0["s"]
    few = (np.arange(6) + 0.5) * np.pi / 6

    def fixed(net, s):                                                       # s is held along the way
        return dict(net, s=s)
    out = dict(n=n, seed=seed, changes=[], sizes=[])
    for ch in way["changes"] if n < 64 else []:
        rec = dict(at=ch["at"], step=ch["step"], gap=ch["gap"], area=[], gap_tie=[])
        for h in ch["step"][1:]:
            two = [fixed(at(ch["at"] + z * h)[0], sp_) for z in (-1, 1)]
            rec["area"].append([seas(w, "area", st.R_AREA, qs=few, direct=False)[1] for w in two])
            rec["gap_tie"].append([seas(w, "gap", st.R_GAP, qs=few, direct=False)[1] for w in two])
        out["changes"].append(rec)
    b0 = [seas(fixed(f0, sf_), how, r, qs=few, direct=False)[1] for how, r in (("area", st.R_AREA), ("gap", st.R_GAP))]
    for f in (1e-3, 1e-2, 0.03, 0.06, 0.1, 0.15, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9, 1.0):
        P, F, _ = at(f)
        F, P = fixed(F, sf_), fixed(P, sp_)
        width = float(F["room"][F["N"] - 1] ** (1 / 3) / sf_)
        e = [seas(F, how, r, qs=few, direct=False)[1] - b for (how, r), b in zip((("area", st.R_AREA), ("gap", st.R_GAP)), b0)]
        low = {}
        for name, net in (("foam", F), ("ports", P)):
            for how, r in (("area", st.R_AREA), ("gap", st.R_GAP)):
                K, T = st.kernel(net, how, r)
                low[f"{name} {how}"] = float(np.linalg.svd(K + 1j * (T - st.REACH * np.eye(len(K))), compute_uv=False)[-1])
        out["sizes"].append(dict(f=f, width=width, area=e[0], gap_tie=e[1], lowest=low))
    return out


def close():
    d = json.load(open(os.path.join(st.HERE, "..", "clear", "out", "new.json")))
    with Pool(4) as p:
        got = p.map(close_job, d["ways"], chunksize=1)
    drift = {"area": [], "gap_tie": []}
    for g in got:
        for c in g["changes"]:
            gap = np.array(c["gap"][1:])
            for side in (0, 1):
                if gap[-1, side] < 0.1 * gap[0, side]:                       # the gap closes on this side
                    for k in drift:
                        e = np.array(c[k])[:, side]
                        drift[k].append(float(e[-1] - e[0]))
    out = dict(boxes=got, closing={k: dict(least=min(v), most=max(v), middle=float(np.median(v)), count=len(v)) for k, v in drift.items()})
    print("as a gap closes a hundredfold the sea of one place changes by, whole box:", out["closing"])
    for k in ("area", "gap_tie"):
        x = [[round(z["width"] * z[k], 2) for z in g["sizes"][:4]] for g in got]
        print(f"a new bubble's sea times its width, tie by {k}:", x)
    lows = {k: min(z["lowest"][k] for g in got for z in g["sizes"]) for k in got[0]["sizes"][0]["lowest"]}
    out["lowest_over_all_sizes"] = lows
    print("lowest level at the trial's reach over all sizes:", lows)
    return out


def jolt():
    d = json.load(open(os.path.join(st.HERE, "..", "clear", "out", "new.json")))
    top = {(kind, how): [] for kind in ("ports", "foam") for how in ("area", "gap")}
    for way in d["ways"][:3]:
        n, seed = way["n"], way["seed"]
        base = cl.fn.no_order(n, 1000 * n + seed)
        side, x, c = base["side"], base["x"], base["cen"]
        q = x[:, 1:] - x[:, :1]
        bary = np.linalg.solve(np.transpose(q, (0, 2, 1)), (c - x[:, 0])[..., None])[..., 0]
        v = int(np.argmax(np.minimum(bary.min(1), 1 - bary.sum(1))))
        rho2 = ((c[v] - x[v, 0]) ** 2).sum()
        pts = np.vstack([cl.fn.throw(n, 1000 * n + seed)[0], c[v] % side])
        at = lambda f: cn.nets(pts, np.append(np.zeros(n), -rho2 * (1 - f)), side)
        for ch in way["changes"]:
            h = ch["step"][-1]
            two = [at(ch["at"] + z * h)[:2] for z in (-1, 1)]
            for i, kind in enumerate(("ports", "foam")):
                for how in ("area", "gap"):
                    lev = []
                    for w in two:
                        K, T = st.kernel(dict(w[i], s=two[0][i]["s"]), how, 1.0)
                        lev.append(np.sort(np.linalg.svd(K + 1j * T, compute_uv=False))[:16])
                    top[(kind, how)].append(float(np.abs(lev[0] - lev[1]).max()))
    out = {f"{kind} {how}": dict(changes=len(v), least=min(v), middle=float(np.median(v)), most=max(v)) for (kind, how), v in top.items()}
    for k, v in out.items():
        print("jump of the sixteen lowest levels at a change of neighbors, in beats,", k, v)
    return out


def ends_job(a):
    how, r, h = a
    raw = wh.good_order(3)[2]
    d = np.zeros((raw["n"], 3))
    d[0, 0] = h
    net = cl.make(raw["n"], 0, "foam", net=wh.moved(raw, d))
    return whole_row(net, how, r, st.PLACES), st.PLACES * seas(net, how, r, qs=(np.arange(st.PLACES) + 0.5) * 2 * np.pi / st.PLACES, direct=False)[1]


def ends():
    jobs = [(how, r, h) for how, r in (("area", st.R_AREA), ("gap", st.R_GAP)) for h in (0.0, 0.02, -0.02)]
    with Pool(4) as p:
        got = dict(zip(jobs, p.map(ends_job, jobs, chunksize=1)))
    out = {}
    for how, r in (("area", st.R_AREA), ("gap", st.R_GAP)):
        e0, up, dn = (np.array(got[(how, r, h)]) for h in (0.0, 0.02, -0.02))
        k = (up + dn - 2 * e0) / 0.02 ** 2
        out[how] = dict(row=float(e0[0] / 54), ring=float(e0[1] / 54), spring_row=float(k[0]), spring_ring=float(k[1]))
        print(f"tie by {how}: a row of {st.PLACES} {e0[0]/54:.3f} beats a bubble, a ring of as many {e0[1]/54:.3f}, left {(e0[0]-e0[1])/54:+.4f}; springs {k[0]:.2f} and {k[1]:.2f}, left {k[0]-k[1]:+.3f}")
    return out


if __name__ == "__main__":
    for part in sys.argv[1:] or ("level", "spring", "ends", "close", "jolt"):
        t = time.time()
        got = dict(level=level, spring=spring, close=close, ends=ends, jolt=jolt)[part]()
        json.dump(got, open(os.path.join(st.OUT, f"sea_{part}.json"), "w"), indent=1)
        print(f"{part}: {time.time()-t:.0f} s", flush=True)
