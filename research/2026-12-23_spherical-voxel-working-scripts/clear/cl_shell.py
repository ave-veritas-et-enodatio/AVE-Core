"""Q1418 to Q1420 and Q1428: with the second tie at strength 1, the twelve longest waves on boxes of growing size.

For every net the lowest 36 levels above the even wave (each level comes twice, once for each way of time). First shell: 12, second: 24. How
wide the twelve spread, how that falls with the box, the cloudiness g and w = g/(ks)^2, and the pace b from the mean of the twelve.
Writes out/shell.json. Light's twelve on the same nets of four-port voxels: ../flowing_net/out/light.json."""
import json
import os
import sys
import time
from multiprocessing import Pool

for v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS"):
    os.environ[v] = "1"
import numpy as np                                                                                            # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import cl_net as cl                                                                                           # noqa: E402

SEEDS = dict(ports={64: 32, 125: 24, 216: 16, 343: 12, 512: 12, 729: 6}, foam={64: 64, 125: 48, 216: 40, 343: 40, 512: 40, 1000: 32, 1728: 12})


def one(job):
    kind, n, seed = job
    net = cl.make(n, seed, kind)
    k = 2 * np.pi / net["side"]
    lev = cl.low(cl.bare(net), cl.tie(net, 1.0), net, 38) / k
    return dict(kind=kind, n=n, seed=seed, N=net["N"], ks=k * net["s"], lev=lev.tolist())


if __name__ == "__main__":
    t = time.time()
    jobs = [(kind, n, s) for kind in SEEDS for n in SEEDS[kind] for s in range(SEEDS[kind][n])]
    jobs.sort(key=lambda j: -j[1] * (6 if j[0] == "ports" else 1))
    with Pool(4) as p:
        got = p.map(one, jobs, chunksize=1)
    out = dict(nets=got, fits={})
    for kind in SEEDS:
        rows = []
        for n in SEEDS[kind]:
            g = [x for x in got if x["kind"] == kind and x["n"] == n]
            lev = np.array([x["lev"] for x in g])
            N, ks = np.mean([x["N"] for x in g]), np.mean([x["ks"] for x in g])
            first, after = lev[:, :12], lev[:, 12:36]
            mean = first.mean(1)
            rel2 = ((first / mean[:, None] - 1) ** 2).mean(1)
            cloud = np.array([x["N"] for x in g]) * rel2
            rows.append(dict(n=n, nets=len(g), N=N, ks=ks, mean=float(mean.mean()), spread=float(np.sqrt(rel2.mean())),
                             widest=float(np.abs(first / mean[:, None] - 1).max()), next=float((lev[:, 12] / mean).min()),
                             second_top=float((lev[:, 35] / mean).max()), after=float((lev[:, 36] / mean).min()),
                             g=float(cloud.mean()), g_pm=float(cloud.std(ddof=1) / np.sqrt(len(g))),
                             w=float((cloud / ks ** 2).mean()), w_pm=float((cloud / ks ** 2).std(ddof=1) / np.sqrt(len(g))),
                             b=float(((1 - (first ** 2).mean(1)) / ks ** 2).mean()),
                             b_pm=float(((1 - (first ** 2).mean(1)) / ks ** 2).std(ddof=1) / np.sqrt(len(g)))))
            r = rows[-1]
            print(f"{kind} {n:5d} corners {r['N']:6.0f} voxels {r['nets']:3d} nets ks {r['ks']:.3f} mean {r['mean']:.4f} spread {r['spread']:.5f}"
                  f" widest {r['widest']:.4f} next {r['next']:.3f} w {r['w']:.3f} +- {r['w_pm']:.3f} b {r['b']:+.4f} +- {r['b_pm']:.4f}")
        L = np.log([r["n"] ** (1 / 3) for r in rows])
        S = np.log([r["spread"] for r in rows])
        err = np.array([r["g_pm"] / r["g"] / 2 for r in rows])
        for start in (0, 1, 2):
            A = np.vstack([L[start:], np.ones(len(L) - start)]).T / err[start:, None]
            c = np.linalg.inv(A.T @ A)
            p = c @ A.T @ (S[start:] / err[start:])
            print(f"   {kind}: spread falls as side^{p[0]:.2f} +- {np.sqrt(c[0, 0]):.2f} from {rows[start]['n']} corners up")
            out["fits"][f"{kind}{rows[start]['n']}"] = [float(p[0]), float(np.sqrt(c[0, 0]))]
        out[kind] = rows
    json.dump(out, open(os.path.join(HERE, "out", "shell.json"), "w"), indent=1)
    print(f"{time.time()-t:.0f} s")
