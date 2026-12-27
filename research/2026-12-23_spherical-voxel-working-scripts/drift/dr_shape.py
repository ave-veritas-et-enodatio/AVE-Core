"""Test 13, ADDED AFTER the lines were fixed and the first fits were seen (say so wherever these numbers are told):
 1. the most that ANY history can gain whose level only falls, or only rises, or does as it likes: a cap for every make there is
 2. matter that fills an empty vacuum, so that the level is never under nought ('fed' has it under nought before redshift 14),
    and the two makes at once: that, and what the vacuum holds leaks
 3. Union3.1 comes in 22 steps of redshift, so its near ones sit on the first two: both left free
Writes out/shape.json."""
import json
import math
import os
import sys
import time
from multiprocessing import Pool

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from dr_fit import dated                                             # noqa: E402
from dr_sky import NEW, OG, ONU, ONU0, OREST, Sky, fill, shape       # noqa: E402
import numpy as np                                                   # noqa: E402

NODES = np.array([0, 0.03, 0.06, 0.1, 0.15, 0.22, 0.3, 0.4, 0.5, 0.65, 0.8, 1.0, 1.3, 1.7, 2.33])
XN = np.log1p(NODES)
K = len(NODES) - 1


def broken(d, a):
    """a level drawn through 15 posts, straight in ln(1+z) between them and flat beyond the last; d are the climbs from post to post"""
    return np.interp(-np.log(a), XN, 1 + np.concatenate([[0.0], np.cumsum(d)]))


def start(name, near=0.0):
    s = Sky(name, True, near=near)
    f = s.best("steady")
    return s, {"chi2": f["chi2"], "p": f["p"]}


def cap(job):
    name, near, kind = job
    t = time.time()
    s, base = start(name, near)
    lo, hi = {"falls": (0.0, np.inf), "rises": (-np.inf, 0.0), "any": (-np.inf, np.inf)}[kind]
    x0 = {"falls": np.full(K, 0.005), "rises": np.where(NODES[1:] < 1, -1e-3, -0.1), "any": np.zeros(K)}[kind]
    f = s.best(broken, x0, p0=base["p"], low=np.full(K, lo), high=np.full(K, hi), most=300)
    return {"what": kind, "set": name, "near": near, "gain": base["chi2"] - f["chi2"], "level": [float(v) for v in 1 + np.concatenate([[0.0], np.cumsum(f["dials"])])],
            "seconds": time.time() - t}


def pair(job):
    name, near, _ = job
    t = time.time()
    s, base = start(name, near)
    two = s.best("two", (-0.8, -0.6), p0=base["p"])
    alone = s.best("fill", (0.008,), p0=base["p"], low=[1e-5], high=[0.3])
    best = None
    for x0 in ((0.01, 0.3), (0.004, 0.1)):
        f = s.best("fill", x0, p0=base["p"], low=[1e-5, 0.0], high=[0.3, 20.0])
        if best is None or f["chi2"] < best["chi2"]:
            best = f
    e = np.sqrt(np.diag(best["cov"]))
    d, x = best["dials"]
    p = best["p"]
    h2 = p[0] ** 2
    rec = fill(float(x), float((p[1] + ONU0) / h2), float((OG + 2 * ONU) / h2), float((h2 - p[1] - OREST) / h2), float((p[1] - p[2]) / h2), float(d))
    first = math.exp(rec[0, 0])
    z = np.array([0.25, 0.5, 1.0, 1.5, 2.0])
    return {"what": "pair", "set": name, "near": near, "gain": base["chi2"] - best["chi2"], "two": base["chi2"] - two["chi2"], "share": float(d), "share_err": float(e[3]),
            "leak": float(x), "leak_err": float(e[4]), "p": [float(v) for v in p], "given": 1 - first ** d, "begins": 1 / first - 1, "tc": 9.7779 / p[0] / x if x > 0 else None,
            "heat": float(rec[-1, 3] / rec[-1, 1]), "level": [float(v) for v in shape("fill", (d, x), p, z)],
            "alone": {"gain": base["chi2"] - alone["chi2"], "share": float(alone["dials"][0]), "err": float(math.sqrt(alone["cov"][3, 3])), "p": [float(v) for v in alone["p"]]},
            "seconds": time.time() - t}


def nodes(_):
    s, base = start("Union3.1", 0.1001)
    g = s.best("two", (-0.8, -0.6), p0=base["p"])
    o, e = s.offsets(base["p"], "steady", ())
    y = dated(s, base)
    return {"what": "nodes", "young": {k: y[k] for k in ("gain", "zs", "ratio")}, "at": [float(v) for v in s.z], "free": int(np.sum(s.z < 0.1001)), "gain": base["chi2"] - g["chi2"], "offset": float(o[1]), "err": float(e[1])}


def run(job):
    return {"pair": pair, "nodes": nodes}.get(job[2], cap)(job)


if __name__ == "__main__":
    jobs = [(n, q, k) for n in [None] + NEW for q in ((0.0,) if n is None else (0.0, 0.1)) for k in ("falls", "rises", "any", "pair")] + [(None, 0.0, "nodes")]
    with Pool(4) as pool:
        got = pool.map(run, jobs, chunksize=1)
    with open(os.path.join(HERE, "out", "shape.json"), "w") as f:
        json.dump({"posts": list(NODES), "fits": got}, f, indent=1, sort_keys=True)
    for r in got:
        if r["what"] == "nodes":
            print(f"\nUnion3.1's first two steps left free ({r['free']} of {len(r['at'])}, at {r['at'][0]:.2f} and {r['at'][1]:.2f}): gain {r['gain']:.2f}, offset {r['offset']:.4f} +- {r['err']:.4f}; young unlike old then gains {r['young']['gain']:.2f} (since z {r['young']['zs']:.2f}, ratio {r['young']['ratio']:.2f})")
            continue
        head = f"{r['set'] or 'no supernovae':14s} {'near ones free' if r['near'] else '              '}"
        if r["what"] == "pair":
            print(f"{head} matter fills an empty vacuum: alone gain {r['alone']['gain']:.2f} (share {r['alone']['share']:.4f} +- {r['alone']['err']:.4f}); with a leak {r['gain']:.2f} against {r['two']:.2f} for two numbers; "
                  f"share {r['share']:.4f} +- {r['share_err']:.4f}, begins at redshift {r['begins']:.1f}, {100 * r['given']:.1f} % of that matter's energy in all, "
                  f"leak {r['leak']:.3f} +- {r['leak_err']:.3f} (" + (f"{r['tc']:.0f} billion years" if r["tc"] else "none") + f"), heat {100 * r['heat']:.1f} % of the level; level at z 0.25 0.5 1 1.5 2 " + " ".join(f"{v:.3f}" for v in r["level"])
                  + f"  ({r['seconds']:.0f} s)")
        else:
            print(f"{head} a level that {r['what']:5s} gains at most {r['gain']:6.2f}: " + " ".join(f"{v:.3f}" for v in r["level"]) + f"  ({r['seconds']:.0f} s)")
