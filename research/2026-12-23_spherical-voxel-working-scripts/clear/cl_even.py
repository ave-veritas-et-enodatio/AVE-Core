"""Q1415: an even wave on nets with no order, with a weight by room.

Rules 1 and 2 on whole nets, every level worked out. With a weight of 0.05 beats there have to be two levels at + and two at - that weight, and
the wave that belongs to them has to be the even one. For comparison all hops alike instead of by area. Writes out/even.json."""
import json
import os
import sys

os.environ.setdefault("OMP_NUM_THREADS", "4")
import numpy as np                                                                                            # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import cl_net as cl                                                                                           # noqa: E402

out = {}
for kind, n in (("ports", 64), ("foam", 125)):
    rows = []
    for seed in range(4):
        net = cl.make(n, seed, kind)
        N, beat = net["N"], 1 / net["s"]
        m = 0.05 * beat
        e = cl.even(net)
        Z = np.zeros((2 * N, 2))
        Z[0::2, 0] = Z[1::2, 1] = e
        rec = dict(seed=seed, voxels=N, smallest_room_over_mean=float(net["room"].min() / net["room"].mean()),
                   smallest_gap=float(net["gap"].min() / net["s"]))
        for name, P, r in (("rule1", cl.bare(net), 0.0), ("rule2", cl.bare(net), 1.0), ("alike", cl.bare(net, like=True), 0.0)):
            W = cl.tie(net, r).toarray() + m * np.eye(N)
            H = np.block([[P.toarray(), np.kron(W, np.eye(2))], [np.kron(W, np.eye(2)), -P.toarray()]])
            w, v = np.linalg.eigh(H)
            at = [float(np.sort(np.abs(w - s * m))[:2].max() / beat) for s in (1, -1)]   # how far the two nearest levels are from +-m
            plus = np.vstack([Z, Z]) / np.sqrt(2)
            near = np.argsort(np.abs(w - m))[:2]
            share = float(np.linalg.norm(v[:, near].conj().T @ plus) ** 2 / 2)          # share of the even wave in those two
            left = float(np.linalg.norm(P @ Z, axis=0).max() / beat)
            rec[name] = dict(miss_plus=at[0], miss_minus=at[1], even_share=share, left_over=left)
        P0 = cl.bare(net, like=True).toarray()
        rec["alike"]["lowest_without_weight"] = float(np.abs(np.linalg.eigvalsh(P0)).min() / beat)
        rows.append(rec)
        print(kind, n, json.dumps(rec))
    out[kind] = rows
json.dump(out, open(os.path.join(HERE, "out", "even.json"), "w"), indent=1)
