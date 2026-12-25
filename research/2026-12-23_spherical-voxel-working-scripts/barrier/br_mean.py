"""A second way to what the jitter does to a row: only its mean, and a smaller net. Added after; see br_jitter.py.

mean      Every crossing is weakened by one factor z = <cos A>, from the draws' own angles on 54 voxels at each half's strength. The loss of the row so
          weakened, for the row's own number of waves and as the mean over that number and its neighbors, since the light half swings as it falls.
small     The draws once more on 16 voxels.
Writes out/mean.json."""
import json, math, os, sys, time
from multiprocessing import Pool

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(HERE, "..", "openlanes")]
import ol_draws                                              # noqa: E402
from br_jitter import HALVES                                 # noqa: E402
from br_loads import inside                                  # noqa: E402
from oh_load import parts                                    # noqa: E402

ROWS = {"wound": (2.05, 1.232, 16), "plain": (2.447, 1.236, 14), "ports": (2.556, 1.52, 14)}
setting = lambda more: {k: x for k, x in inside(1., *ROWS[more][:2], more).items() if k != "j"}


def loss(more, z, N):
    """Between the light half at the outer end and its twin at the inner one, on one side with every crossing weakened to z."""
    ol_draws.ROW = setting(more)
    P = ol_draws.rest(1, N)[0]
    T = parts(N, gap=False, **setting(more))
    T[1:] *= z
    M = np.linalg.inv(P.conj().T @ np.linalg.solve(T.sum(0), P))
    return -math.log(np.linalg.svd(M[:2, 2:], compute_uv=False)[0])


def small(job):
    more, a, seed = job
    ol_draws.ROW = setting(more)
    return -math.log(max(ol_draws.one((2, ROWS[more][2], a, seed))["joint between the halves"]))


if __name__ == "__main__":
    out, start = {}, time.time()
    blur = {k: float(np.mean([np.mean(np.cos(ol_draws.angles(3, a, np.random.default_rng([934, s])))) for s in range(1, 13)])) for k, a in HALVES.items()}
    out["crossings weakened to"] = blur
    with Pool(4) as pool:
        for more in ROWS:
            N = ROWS[more][2]
            still = [loss(more, 1., n) for n in (N, N + 2)]
            row = {"still": still[0]}
            for k, a in HALVES.items():
                near = [loss(more, blur[k], n) for n in range(N - 3, N + 5)]
                fall = (still[1] - still[0]) / 2             # nepers for each wave of the still row, to bring the neighbors to N waves
                row[k] = {"the mean alone, own number of waves": near[3], "the mean alone, over the neighbors": float(np.mean([x + (N - n) * fall for x, n in zip(near, range(N - 3, N + 5))])),
                          "draws on 16 voxels": float(np.mean(pool.map(small, [(more, a, s) for s in range(1, 13)], chunksize=3)))}
                print(more, k, {i: round(x, 2) for i, x in row[k].items()}, round(time.time() - start), flush=True)
            out[more] = row
    json.dump(out, open(os.path.join(HERE, "out", "mean.json"), "w"), indent=1)
