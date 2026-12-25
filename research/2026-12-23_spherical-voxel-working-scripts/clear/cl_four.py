"""Q1423 and Q1424: rule 3, the electron on voxels, contacts, rings and corners alike.

The whole matrix on nets of 27 and 64 corners: count the levels at nought, and set all others beside light's rates and those of the push-pull
waves on voxels and on corners. Then the longest six push-pull waves on boxes of growing size. Writes out/four.json."""
import json
import os
import sys
import time

os.environ.setdefault("OMP_NUM_THREADS", "4")
import numpy as np                                                                                            # noqa: E402
import scipy.sparse as sp                                                                                     # noqa: E402
import scipy.sparse.linalg as spla                                                                            # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import cl_net as cl                                                                                           # noqa: E402
fn = cl.fn


def steps(net):
    """the three steps voxel to contact, contact to ring, ring to corner, each on amplitudes times the root of its own store"""
    raw = net["raw"]
    room_t, room_x = raw["vol"], np.zeros(raw["n"])
    np.add.at(room_x, raw["e_ends"].ravel(), np.repeat(raw["dual_area"] * raw["len"] / 6, 2))
    cf, ce = raw["area"] / raw["dual_len"], raw["dual_area"] / raw["len"]             # contact's store, ring's: area over gap, area over length
    d0 = sp.diags(np.sqrt(cf)) @ raw["port"].tocsr() @ sp.diags(1 / np.sqrt(room_t))
    d1 = sp.diags(1 / np.sqrt(ce)) @ raw["ring"].tocsr() @ sp.diags(1 / np.sqrt(cf))
    ne = raw["ne"]
    grad = sp.csr_matrix((np.tile([-1.0, 1.0], ne), (np.repeat(np.arange(ne), 2), raw["e_ends"].ravel())), shape=(ne, raw["n"]))
    d2 = sp.diags(1 / np.sqrt(room_x)) @ grad.T @ sp.diags(np.sqrt(ce))
    return d0, d1, d2


out = dict(whole=[], fits={})
t = time.time()
for n, seed in ((27, 0), (27, 1), (64, 0), (64, 1)):
    net = cl.make(n, seed)
    d0, d1, d2 = steps(net)
    shut = max(abs(d1 @ d0).max(), abs(d2 @ d1).max())
    H = sp.bmat([[None, d0.T, None, None], [d0, None, d1.T, None], [None, d1, None, d2.T], [None, None, d2, None]]).toarray()
    w = np.linalg.eigvalsh(H)
    vox, cor = cl.slope(net), cl.slope(cl.make(n, seed, "foam", net=net["raw"]))
    A = np.sqrt(np.clip(np.linalg.eigvalsh(vox.toarray()), 0, None))[1:]
    B = np.sqrt(np.clip(np.linalg.eigvalsh(cor.toarray()), 0, None))[1:]
    li = np.linalg.eigvalsh((d1.T @ d1).toarray())
    li = np.sqrt(li[li > 1e-9 * li.max()])
    want = np.sort(np.concatenate([A, B, li]))
    nought = int(np.sum(np.abs(w) < 1e-6))
    plus, minus = np.sort(w[w > 1e-6]), np.sort(-w[w < -1e-6])
    ok = len(plus) == len(want) == len(minus)
    rec = dict(n=n, seed=seed, size=len(w), at_nought=nought, steps_shut=float(shut), same_count=ok,
               off=float(max(np.abs(plus - want).max(), np.abs(minus - want).max()) / want.max()) if ok else None,
               lowest_other=float(plus[0] * net["side"] / (2 * np.pi)), counts=[len(A), len(li), len(B)])
    out["whole"].append(rec)
    print(json.dumps(rec), flush=True)


def longest(M, want=6):
    N = M.shape[0]
    v0 = np.random.default_rng(1).standard_normal(N)
    w = spla.eigsh(M.tocsc(), k=want + 1, sigma=-1e-3 * M.diagonal().mean(), which="LM", v0=v0, return_eigenvectors=False)
    return np.sqrt(np.sort(w)[1:])


for kind, plan in (("ports", {64: 32, 125: 28, 216: 24, 343: 16, 512: 10, 1000: 6}), ("foam", {64: 64, 125: 48, 216: 40, 343: 32, 512: 24, 1000: 16, 1728: 8})):
    rows = []
    for n, seeds in plan.items():
        rel2, bb, N, ks = [], [], [], []
        for seed in range(seeds):
            net = cl.make(n, seed, kind)
            k = 2 * np.pi / net["side"]
            w = longest(cl.slope(net)) / k
            rel2.append(((w / w.mean() - 1) ** 2).mean())
            bb.append((1 - (w ** 2).mean()) / (k * net["s"]) ** 2)
            N.append(net["N"]), ks.append(k * net["s"])
        rows.append(dict(n=n, N=float(np.mean(N)), ks=float(np.mean(ks)), spread=float(np.sqrt(np.mean(rel2))),
                         rel=float(np.std(rel2, ddof=1) / np.mean(rel2) / np.sqrt(seeds) / 2), g=float(np.mean(np.array(rel2) * N)),
                         b=float(np.mean(bb)), b_pm=float(np.std(bb, ddof=1) / np.sqrt(seeds))))
        r = rows[-1]
        print(f"push-pull on {kind} {n:5d}: ks {r['ks']:.3f} spread {r['spread']:.5f} g/(ks)^4 {r['g']/r['ks']**4:.3f} b {r['b']:+.4f} +- {r['b_pm']:.4f}", flush=True)
    L, S, e = np.log([r["n"] ** (1 / 3) for r in rows]), np.log([r["spread"] for r in rows]), np.array([r["rel"] for r in rows])
    X = np.vstack([L, np.ones(len(L))]).T / e[:, None]
    c = np.linalg.inv(X.T @ X)
    p = c @ X.T @ (S / e)
    out["fits"][kind] = [float(p[0]), float(np.sqrt(c[0, 0]))]
    out[kind] = rows
    print(f"   falls as side^{p[0]:.2f} +- {np.sqrt(c[0, 0]):.2f}")
json.dump(out, open(os.path.join(HERE, "out", "four.json"), "w"), indent=1)
print(f"{time.time()-t:.0f} s")
