"""Q1433 and Q1434: what light's noise leaves of the isolation, on voxels as they fell, for even and twisted rows of 14 and 28 places.

One draw of light's lowest state on every net, held still, at two strengths: 1/137, and 0.0213 for all known forces on the electron's left half together.
The miss is what the draw does to the tie of an even wave, in beats. As a reference the body-centered foam of 54 bubbles in good order.
rare     added after: 4,000 draws at the stronger noise on 500 nets of 64 bubbles: where the electron's own level lies, and where the first odd one comes
         (st_start.py), for the odd draw that a mean over 24 does not show
Writes out/noise.json."""
import json
import os
import sys
import time
from multiprocessing import Pool

import st_lib as st
import numpy as np

from st_start import march, of
sys.path.insert(0, os.path.join(st.HERE, "..", "whirl"))
cl = st.cl
ROWS = {"even 14": st.Row(14), "even 28": st.Row(28), "twisted 14": st.Row(14, b=-st.B1), "twisted 28": st.Row(28, b=-st.B1)}


def net_of(kind, n, seed):
    if kind != "order":
        return cl.make(n, seed, kind)
    import wh_lib as wh
    raw = wh.good_order(n)[2]
    return cl.make(raw["n"], 0, "foam", net=raw)


def job(a):
    kind, n, seed, how, r = a
    net = net_of(kind, n, seed)
    modes = st.light_modes(net)
    e = np.kron(cl.even(net), [1, 0])
    out = dict(kind=kind, n=n, seed=seed, how=how, N=net["N"], strengths={})
    for name, al in (("light", st.LIGHT), ("left half", st.LEFT)):
        th = st.jitter(modes, al, np.random.default_rng(143300 + seed))
        parts = st.kernel(net, how, r, th=th)
        rec = dict(miss=float((e @ parts[1] @ e).real))
        for k, row in ROWS.items():
            L, q, off = st.leak(net, how, r, row, whole=True, parts=parts)
            rec[k] = dict(dB=float(st.dB(L)), off=off)
        out["strengths"][name] = rec
    return out


def rare(a):
    seed, how, r = a
    net = cl.make(64, 5000 + seed, "foam")
    modes = st.light_modes(net)
    rng = np.random.default_rng(770000 + seed)
    e = np.kron(cl.even(net), [1, 0])
    got = []
    for _ in range(8):
        parts = st.kernel(net, how, r, th=st.jitter(modes, st.LEFT, rng))
        lev, miss = of(parts), float((e @ parts[1] @ e).real)
        own = min(np.arange(0.0, st.REACH + 0.3, 0.05), key=lambda mu: lev(mu)[-1])            # the electron's own level as the noise dresses it
        got.append([miss, float(own), march(lambda mu: lev(mu)[-1], start=own + 0.3), float(lev(st.REACH)[-1])])
    return got


if __name__ == "__main__":
    t = time.time()
    PLAN = [("foam", 125, 24, "area", st.R_AREA), ("foam", 64, 24, "area", st.R_AREA), ("ports", 27, 24, "area", st.R_AREA), ("order", 3, 24, "area", st.R_AREA),
            ("foam", 125, 24, "gap", st.R_GAP), ("ports", 27, 24, "gap", st.R_GAP)]
    jobs = [(kind, n, s, how, r) for kind, n, m, how, r in PLAN for s in range(m)]
    with Pool(4) as p:
        got = p.map(job, jobs, chunksize=1)
    out = dict(still={k: float(st.dB(row.still)) for k, row in ROWS.items()}, sets=[])
    print("still:", {k: round(v, 1) for k, v in out["still"].items()})
    for kind, n, m, how, r in PLAN:
        g = [x for x in got if (x["kind"], x["n"], x["how"]) == (kind, n, how)]
        rec = dict(kind=kind, n=n, how=how, r=r, draws=len(g), voxels=float(np.mean([x["N"] for x in g])))
        for name in ("light", "left half"):
            q = [x["strengths"][name] for x in g]
            rec[name] = dict(miss=float(np.mean([z["miss"] for z in q])), miss_spread=float(np.std([z["miss"] for z in q])),
                             **{k: dict(mean=float(np.mean([z[k]["dB"] for z in q])), least=float(min(z[k]["dB"] for z in q)), spread=float(np.std([z[k]["dB"] for z in q])),
                                        all=[z[k]["dB"] for z in q], off=float(max(z[k]["off"] for z in q))) for k in ROWS})
            x = rec[name]
            print(f"{kind:5s} {rec['voxels']:.0f} voxels, tie by {how:4s}, {name:9s}: miss {x['miss']:.3f} +- {x['miss_spread']:.3f}; "
                  + "; ".join(f"{k} {x[k]['mean']:.1f} (least {x[k]['least']:.1f}, spread {x[k]['spread']:.1f})" for k in ROWS), flush=True)
        out["sets"].append(rec)
    out["rare"] = []
    for how, r in (("area", st.R_AREA), ("gap", st.R_GAP)):
        with Pool(4) as p:
            x = np.array(sum(p.map(rare, [(s, how, r) for s in range(500)], chunksize=4), []), float)
        rec = dict(how=how, draws=len(x), bubbles=64 * len(x), miss=[float(x[:, 0].mean()), float(x[:, 0].max())], own=[float(x[:, 1].mean()), float(x[:, 1].max())],
                   start=float(np.nanmin(x[:, 2])), at_quantiles={q: float(np.nanquantile(x[:, 2], q)) for q in (1e-3, 1e-2, 0.1, 0.5)}, least_at_reach=float(x[:, 3].min()))
        out["rare"].append(rec)
        print(f"rare, tie by {how}, noise 0.0213, {rec['bubbles']} bubbles: the electron's own level lies at {rec['own'][0]:.2f}, at most {rec['own'][1]:.2f}; the first odd wave comes at"
              f" {rec['start']:.2f} at the least, {rec['at_quantiles']}; least level at the trial's reach {rec['least_at_reach']:.3f}", flush=True)
    json.dump(out, open(os.path.join(st.OUT, "noise.json"), "w"), indent=1)
    print(f"{time.time()-t:.0f} s")
