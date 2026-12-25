"""Second ways, and why the fog is thinner than counted beforehand (added after).

1. The leftover of a slope, T_ij at a voxel = half the sum over its contacts of area times gap times n_i n_j, less its room, adds up like the
   stress of forces along the contacts, each as large as the contact's area: at every voxel the forces balance (closed surface) and there is no
   turn on it (they run along the line between two middles). A field that is symmetrical, balanced and local has no part at long waves up to q,
   its first is q^2. Here: the mean square of its part at the box's longest waves, over (qs)^4 and over (qs)^2.
2. The fog from the shells of cl_shell against w0 of the longest waves: w = w0' + w1 (ks)^2.
3. b from the shells, brought to ks = 0, against b of cl_long.
4. Slow states at weaker ties: levels up to half a beat beside two free halves, r = 0.25, 0.5 and 0.84.
Writes out/balance.json."""
import json
import os
import sys

for v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS"):
    os.environ[v] = "1"
from multiprocessing import Pool                                                                              # noqa: E402

import numpy as np                                                                                            # noqa: E402
import scipy.sparse.linalg as spla                                                                            # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import cl_long as lo                                                                                          # noqa: E402
import cl_net as cl                                                                                           # noqa: E402


def places(net):
    if net["kind"] == "ports":
        return net["place"]
    x, seen, todo = np.zeros((net["N"], 3)), np.zeros(net["N"], bool), [0]
    seen[0] = True
    nb = [[] for _ in range(net["N"])]
    for i, (p, q) in enumerate(zip(net["a"], net["b"])):
        w = net["dir"][i] * net["gap"][i]
        nb[p].append((q, w)), nb[q].append((p, -w))
    while todo:
        p = todo.pop()
        for q, w in nb[p]:
            if not seen[q]:
                seen[q], x[q] = True, x[p] + w
                todo.append(q)
    return x


def balance(a):
    kind, n, seed = a
    net = cl.make(n, seed, kind)
    T, x, s = lo.leftover(net) / net["s"] ** 3, places(net), net["s"]
    r = []
    for ax in range(3):
        q = np.zeros(3)
        q[ax] = 2 * np.pi / net["side"]
        r.append((np.abs(np.einsum("a,aij->ij", np.exp(-1j * x @ q), T)) ** 2).sum() / net["N"])
    return (T ** 2).sum((1, 2)).mean(), np.mean(r), 2 * np.pi / net["side"] * s


def count(a):
    kind, n, seed, r, top = a
    net = cl.make(n, seed, kind)
    N, s, L = net["N"], net["s"], net["side"]
    th = np.random.default_rng(100 + seed).uniform(-0.5, 0.5, 3)
    G = np.stack(np.meshgrid(*[np.arange(-6, 7)] * 3, indexing="ij"), -1).reshape(-1, 3)
    free = np.linalg.norm((G + th) * 2 * np.pi / L, axis=1) * s
    Q = (cl.bare(net, k=th * 2 * np.pi / L) + 1j * cl.sp.kron(cl.tie(net, r, k=th * 2 * np.pi / L), cl.sp.identity(2))).toarray()
    w = np.linalg.svd(Q, compute_uv=False) * s
    return int(np.sum(w < top)), int(2 * np.sum(free < top)), float(w.min())


if __name__ == "__main__":
    out = {}
    with Pool(4) as p:
        for kind, sizes in (("foam", (64, 216, 512, 1000)), ("ports", (64, 216, 512))):
            rows = []
            for n in sizes:
                g = np.array(p.map(balance, [(kind, n, s) for s in range(24)], chunksize=1)).mean(0)
                rows.append(dict(n=n, local=g[0], long=g[1], qs=g[2], over4=g[1] / g[2] ** 4, over2=g[1] / g[2] ** 2))
                print(kind, n, f"qs {g[2]:.3f} local {g[0]:.4f} long {g[1]:.2e} over (qs)^2 {g[1]/g[2]**2:.2e} over (qs)^4 {g[1]/g[2]**4:.2e}", flush=True)
            out["balance_" + kind] = rows
        for kind, n, r, c in (("ports", 125, 0.25, 12), ("ports", 125, 0.5, 12), ("ports", 125, 0.84, 12), ("foam", 343, 0.25, 24), ("foam", 343, 0.5, 24), ("foam", 343, 0.86, 24)):
            top = 0.6 if r > 0.4 else 0.3
            g = np.array(p.map(count, [(kind, n, s, r, top) for s in range(c)], chunksize=1))
            out[f"count_{kind}_{r}"] = [top, int(g[:, 0].sum()), int(g[:, 1].sum())]
            print(kind, "r", r, "levels up to", top, "beats:", int(g[:, 0].sum()), "free:", int(g[:, 1].sum()), flush=True)
    shell, long = json.load(open(os.path.join(HERE, "out", "shell.json"))), json.load(open(os.path.join(HERE, "out", "long.json")))
    for kind in ("ports", "foam"):
        x = np.array([[q["ks"] ** 2, q["w"], q["w_pm"], q["b"], q["b_pm"]] for q in shell[kind]])
        for name, c, deg in (("w", 1, 1 if kind == "ports" else 2), ("b", 3, 1 if kind == "ports" else 2)):
            X = np.vander(x[:, 0], deg + 1, increasing=True) / x[:, c + 1][:, None]
            V = np.linalg.inv(X.T @ X)
            q = V @ X.T @ (x[:, c] / x[:, c + 1])
            chi = float(((X @ q - x[:, c] / x[:, c + 1]) ** 2).sum())
            out[f"shell_{name}_{kind}"] = dict(fit=q.tolist(), pm=np.sqrt(np.diag(V)).tolist(), chi2=chi, points=len(x))
            print(kind, name, "at ks = 0 from the shells:", f"{q[0]:.5f} +- {np.sqrt(V[0, 0]):.5f}, next {q[1]:.4f}, chi2 {chi:.1f} for {len(x)} sizes")
    json.dump(out, open(os.path.join(HERE, "out", "balance.json"), "w"), indent=1)
