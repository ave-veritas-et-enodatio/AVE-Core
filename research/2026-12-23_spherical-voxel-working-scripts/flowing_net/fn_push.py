"""After the lines: do long gravity waves get lost on nets with flat voxels, or only drowned in number?

A net with no order is pushed with a smooth sideways stress as long as the box, twelve ways, and
asked at which rates it answers. All is worked under the second rule, with ordinary inertia, for
nets with flat voxels and for nets without. Writes push.json. About a minute on four cores;
`python fn_push.py long` adds a net of 1,728 corners and takes two and a half.
"""
import os
os.environ.setdefault("OMP_NUM_THREADS", "1")
import sys
from concurrent.futures import ProcessPoolExecutor

import numpy as np
import scipy.sparse as sp
import scipy.sparse.linalg as spla

import fn_common as fn
import fn_round as rd
import fn_shape as sh

FOUR = (0.5854101966249685, 0.1381966011250105)               # four places in a block, exact to second order


def pushes(net):
    """Forces on the edges from twelve smooth sideways stresses, two for each axis and phase."""
    x, k, B, out = net["x"], 2 * np.pi / net["side"], sh.stretch(net), []
    pts = np.stack([sum(FOUR[0 if j == i else 1] * x[:, j] for j in range(4)) for i in range(4)], 1)
    for d in range(3):
        a, b = [q for q in range(3) if q != d]
        for ph in (np.cos, np.sin):
            amp = 0.5 * net["vol"] * ph(k * pts[:, :, d]).mean(1)
            plus, cross = np.zeros(6), np.zeros(6)
            plus[a], plus[b] = 1 / np.sqrt(2), -1 / np.sqrt(2)
            cross[{(0, 1): 3, (0, 2): 4, (1, 2): 5}[(a, b)]] = np.sqrt(2)
            for T in (plus, cross):
                g = np.zeros(net["ne"])
                np.add.at(g, net["e_of_t"], amp[:, None] * np.einsum("a,tai->ti", T, B))
                out.append(g)
    return np.array(out).T


def answer(job):
    flat, n, seed, want = job
    net = fn.no_order(n, 9000 * n + seed) if flat else rd.rounded(n, 11000 * n + seed)
    K, M, X, C, blk, l = sh.matrices(net)
    ne, k2, C1, nought = net["ne"], (2 * np.pi / net["side"]) ** 2, C[1:], np.zeros(n - 1)
    P = pushes(net)
    lu = spla.splu(sp.bmat([[M, C1.T], [C1, -1e-9 * sp.identity(n - 1)]]).tocsc())
    whole = np.array([p @ lu.solve(np.concatenate([p, nought]))[:ne] for p in P.T])
    lu = spla.splu(sp.bmat([[K - k2 * M, C1.T], [C1, None]]).tocsc())
    op = spla.LinearOperator(K.shape, matvec=lambda b: lu.solve(np.concatenate([b.ravel(), nought]))[:ne])
    w, v = spla.eigsh(K.tocsc(), k=want, M=M.tocsc(), sigma=k2, OPinv=op, which="LM", tol=1e-8,
                      v0=np.random.default_rng(1).standard_normal(ne))
    w = w / k2
    part = ((v.T @ P) ** 2 / whole).mean(1)
    reach = min(abs(w - 1).max(), 0.3)
    near = abs(w - 1) < reach
    mid = (w * part)[near].sum() / part[near].sum()
    q = part[near] / part[near].sum()
    return dict(flat_voxels=flat, corners=n, voxels=net["nt"], seed=seed, reach=float(reach), waves=int(near.sum()),
                share=float(part[near].sum()), middle=float(mid), spread=float(np.sqrt((q * (w[near] - mid) ** 2).sum())),
                carried_by=float(1 / (q ** 2).sum()))


if __name__ == "__main__":
    jobs = [(True, 1000, 0, 120), (True, 1000, 1, 120), (False, 1000, 0, 40), (True, 512, 0, 90), (True, 512, 1, 90),
            (False, 512, 0, 40), (True, 216, 0, 110), (True, 216, 1, 150)]
    if "long" in sys.argv:
        jobs.insert(0, (True, 1728, 0, 150))
    with ProcessPoolExecutor(4) as pool:
        rows = list(pool.map(answer, jobs))
    fn.save("push.json", rows)
    for r in rows:
        print("%-16s %4d corners: %3d waves within %.2f of k^2 carry %.3f of the answer; middle %.3f, spread %.3f, carried by %.0f waves"
              % ("flat voxels" if r["flat_voxels"] else "no flat voxel", r["corners"], r["waves"], r["reach"], r["share"], r["middle"],
                 r["spread"], r["carried_by"]))
