"""Q1418, its count, and closer figures for the fog of the longest waves (Q1419, Q1420, Q1428).

Count: levels of the two halves up to 0.4, 0.6, 0.8 and 1 beat on nets with the second tie at strength 1, beside two free halves in the same box;
each box wrapped with a random turn of phase, so that the count does not jump with the few waves of a box.
Fog: C_ij of cl_long at strength 1 on many boxes. Writes out/count.json."""
import json
import os
import sys
import time
from multiprocessing import Pool

for v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS"):
    os.environ[v] = "1"
import numpy as np                                                                                            # noqa: E402
import scipy.sparse.linalg as spla                                                                            # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import cl_long as lo                                                                                          # noqa: E402
import cl_net as cl                                                                                           # noqa: E402

TOPS = (0.4, 0.6, 0.8, 1.0)


def count(a):
    kind, n, seed = a
    net = cl.make(n, seed, kind)
    N, s, L = net["N"], net["s"], net["side"]
    th = np.random.default_rng(100 + seed).uniform(-0.5, 0.5, 3)
    G = np.stack(np.meshgrid(*[np.arange(-8, 9)] * 3, indexing="ij"), -1).reshape(-1, 3)
    free = np.linalg.norm((G + th) * 2 * np.pi / L, axis=1) * s
    want = int(2 * np.sum(free < 1.0) * 1.35) + 12
    Q, lu = lo.factor(net, 1.0, k=th * 2 * np.pi / L)
    op = spla.LinearOperator((2 * N, 2 * N), matvec=lambda v: lu.solve(lu.solve(v, trans="H")), dtype=complex)
    w = spla.eigsh(op, k=want, which="LA", tol=1e-8, v0=np.random.default_rng(1).standard_normal(2 * N) + 0j, return_eigenvectors=False)
    lev = np.sort(1 / np.sqrt(w)) * s
    assert lev[-1] > 1.0
    return [int(np.sum(lev < t)) for t in TOPS], [int(2 * np.sum(free < t)) for t in TOPS]


def fogs(a):
    kind, n, seed = a
    net = cl.make(n, seed, kind)
    return net["N"], lo.second(net, 1.0)


if __name__ == "__main__":
    t = time.time()
    out = {}
    with Pool(4) as p:
        for kind, n, c in (("ports", 216, 32), ("foam", 343, 48), ("foam", 1000, 32)):
            got = np.array(p.map(count, [(kind, n, s) for s in range(c)], chunksize=1)).sum(0)
            out[f"{kind}{n}"] = dict(nets=c, tops=TOPS, net=got[0].tolist(), free=got[1].tolist(), ratio=(got[0] / got[1]).tolist())
            print(kind, n, "levels up to", TOPS, "beats:", got[0], "free", got[1], "ratio", np.round(got[0] / got[1], 3), flush=True)
        for kind, n, c in (("ports", 64, 96), ("ports", 125, 64), ("ports", 216, 48), ("ports", 343, 24), ("foam", 64, 192), ("foam", 216, 96), ("foam", 512, 48)):
            got = p.map(fogs, [(kind, n, s) for s in range(c)], chunksize=1)
            N = np.mean([g[0] for g in got])
            w, e = lo.fog(np.array([g[1] for g in got]), N)
            out[f"fog_{kind}{n}"] = [w, e, c]
            print(f"{kind} {n}: w0 {w:.3e} +- {e:.1e} from {c} boxes", flush=True)
    for kind in ("ports", "foam"):
        x = np.array([v[:2] for q, v in out.items() if q.startswith("fog_" + kind)])
        m = (x[:, 0] / x[:, 1] ** 2).sum() / (1 / x[:, 1] ** 2).sum()
        out["w0_" + kind] = [float(m), float((1 / x[:, 1] ** 2).sum() ** -0.5), float((((x[:, 0] - m) / x[:, 1]) ** 2).sum())]
        print(kind, "all boxes together:", out["w0_" + kind])
    json.dump(out, open(os.path.join(HERE, "out", "count.json"), "w"), indent=1)
    print(f"{time.time()-t:.0f} s")
