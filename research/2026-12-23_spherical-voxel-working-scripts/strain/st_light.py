"""Q2705: how light's own short waves lag on bubbles, and on an even net. Writes out/light.json.

Light sits on the walls (capacitor area over gap) and runs round the seams (coil: triangle of three middles over the seam's length). Its slowest twelve waves in a box that
repeats have wave number 2 pi/side; b from rate^2 = q^2 [1 - b (qs)^2]. Boxes of four sizes, several drawings each, and a straight line in q^2 to q = 0."""
import json
import os
import sys
import time
from multiprocessing import Pool

for v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS"):
    os.environ[v] = "1"
import numpy as np                                                                                            # noqa: E402
import scipy.sparse as sp                                                                                     # noqa: E402
import scipy.sparse.linalg as spla                                                                            # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "flowing_net"))
import fn_common as fn                                                                                        # noqa: E402

HBARC, ME, E0 = 1.973269804e-7, 510998.95, 2.3e15
ONE = ME / E0 ** 2 * HBARC                                               # m/k^2 of the Crab's electrons, a length


def job(a):
    n, seed = a
    net = fn.no_order(n, 77000 + 1000 * n + seed)
    cap, coil = net["dual_area"] / net["len"], net["dual_len"] / net["area"]
    curl = net["ring"].T
    assert abs(curl @ net["end"]).max() < 1e-12
    q2 = (2 * np.pi / net["side"]) ** 2
    K, M = (curl.T @ sp.diags(coil) @ curl).tocsc(), sp.diags(cap).tocsc()
    w = spla.eigsh(K, k=16, M=M, sigma=0.97 * q2, which="LM", tol=1e-10, return_eigenvectors=False, v0=np.random.default_rng(1).standard_normal(K.shape[0]))
    w = np.sort(w)
    w = w[w > 0.3 * q2]
    return n, q2, float((1 - w[:12].mean() / q2) / q2), float(w[:12].std() / q2), float(w[12] / q2) if len(w) > 12 else None


if __name__ == "__main__":
    t = time.time()
    PLAN = {125: 32, 216: 24, 343: 16, 512: 10, 729: 6}
    jobs = sorted([(n, s) for n in PLAN for s in range(PLAN[n])], key=lambda j: -j[0])
    with Pool(4) as p:
        got = p.map(job, jobs, chunksize=1)
    rows = []
    for n in PLAN:
        b = np.array([g[2] for g in got if g[0] == n])
        q2 = (2 * np.pi) ** 2 / n ** (2 / 3)
        rows.append(dict(bubbles=n, q2=q2, b=float(b.mean()), pm=float(b.std(ddof=1) / np.sqrt(len(b))), spread_of_twelve=float(np.mean([g[3] for g in got if g[0] == n]))))
        print(rows[-1], flush=True)
    x, y, e = (np.array([r[k] for r in rows]) for k in ("q2", "b", "pm"))
    c, cov = np.polyfit(x, y, 1, w=1 / e, cov="unscaled")
    b0, pm = float(c[1]), float(np.sqrt(cov[1, 1]))
    even = dict(edge=1 / 12, face=1 / 24, body=1 / 36, mean=1 / 20)
    size = lambda b: float(np.sqrt(27 / 4 / b) * ONE)
    out = dict(rows=rows, b=b0, pm=pm, even=even, one=ONE, cube_bubbles=size(b0), cube_even={k: size(v) for k, v in even.items()})
    print(f"bubbles: light's b {b0:.4f} +- {pm:.4f}; an electron with a perfect step sheds hard light on cubes over {size(b0):.2e} m; even net {out['cube_even']}")
    json.dump(out, open(os.path.join(HERE, "out", "light.json"), "w"), indent=1)
    print(f"{time.time()-t:.0f} s")
