"""Second ways to the numbers of Q647, Q648, Q649 and Q654. Writes second.json.

a. Like contacts: the fog from steady fields alone, on many nets thrown with other gaps.
b. Contacts true to their place: the size and the fall of what is left, with other gaps.
c. One single swap in the ordered four-port net, in boxes of three sizes. There are two kinds:
   one leaves as many shortest rings as before (fives and sevens for sixes), one makes more.
d. Gravity's waves on two nets with flat voxels, counted by the signs of a factoring.
e. Gravity for blocks on a crystal (corners of a body-centered lattice), waves far longer than
   a voxel, by one cell with phases: two waves at light's speed along any direction.
Under a minute on four cores.
"""
import os
os.environ.setdefault("OMP_NUM_THREADS", "1")
from concurrent.futures import ProcessPoolExecutor

import numpy as np
import scipy.linalg as la
import scipy.sparse as sp

import fn_common as fn
import fn_round as rd
import fn_shape as sh
import fn_swaps as sw


def steady(job):
    n, seed, gap = job
    net = fn.no_order(n, 13000 * n + seed, gap)
    _, _, eps, mu = fn.light(net, False)
    return n, gap, net["nt"], eps, mu


def left(job):
    n, seed, gap = job
    net = fn.no_order(n, 17000 * n + seed, gap)
    k2 = (2 * np.pi / net["side"]) ** 2
    w = fn.light_lowest(net, True, k2)[0][:12] / k2
    return n, gap, net["nt"], float(net["nt"] * ((w / w.mean() - 1) ** 2).mean() / 4)


def one_swap(job):
    m, seed = job
    kept = {}
    real = sw.Net4.swap
    sw.Net4.swap = lambda self, count, rng: real(self, kept["n"], rng)
    try:
        kept["n"] = 0
        a = sw.waves(m, 0, seed)
        kept["n"] = 1
        b = sw.waves(m, 0, seed)
    finally:
        sw.Net4.swap = real
    nv = a["voxels"]
    return m, seed, nv, b["rings"] - a["rings"], b["g_twelve"] * nv, (b["rate2"] / a["rate2"] - 1) * nv, \
        [float(np.trace(np.array(b[q]) - np.array(a[q])) / np.trace(np.array(a[q])) * nv) for q in ("eps", "inv_mu")], \
        [float(((np.array(b[q]) / (np.trace(a[q]) / 3) - np.eye(3)) ** 2).sum() / 3 * nv ** 2) for q in ("eps", "inv_mu")]


def crystal():
    """One cell of a body-centered lattice: 1 corner, 7 edges, 6 voxels, with phases."""
    m = 4
    cells = np.array([(i, j, k) for i in range(m) for j in range(m) for k in range(m)], float)
    p = (cells[:, None] + np.array([(0, 0, 0), (.5, .5, .5)])[None]).reshape(-1, 3) * 2 ** (1 / 3)
    p += 1e-9 * np.random.default_rng(0).random(p.shape)
    net = fn.blocks(p, m * 2 ** (1 / 3))
    a = 2 ** (1 / 3)
    vec, l = sh.edges(net)
    _, _, _, _, blk, _ = sh.matrices(net)
    B = sh.stretch(net)
    mas = 0.5 * net["vol"][:, None, None] * np.einsum("tai,a,tbj,ab->tij", B, np.array([1, 1, 1, 2, 2, 2.]), B, np.eye(6))
    way = np.round(2 * vec / a).astype(int)
    flip = np.array([[1 if tuple(q) > (0, 0, 0) else -1 for q in r] for r in way])
    names = sorted({tuple(q) for q in (way * flip[..., None]).reshape(-1, 3)})
    cls = np.array([[names.index(tuple(q)) for q in r] for r in way * flip[..., None]])
    assert len(names) == 7
    mid = np.stack([(net["x"][:, i] + net["x"][:, j]) / 2 for i, j in sh.PAIRS], 1)
    share = 1 / net["n"]                                     # all voxels, averaged over the corners
    res = []
    for d in ((1, 0, 0), (1, 1, 0), (1, 1, 1), (3, 1, 2)):
        for size in (0.02, 0.5):
            k = size * np.array(d) / np.linalg.norm(d)
            K, M = np.zeros((7, 7), complex), np.zeros((7, 7), complex)
            ph = np.exp(1j * mid @ k)
            for i in range(6):
                for j in range(6):
                    f = ph[:, j] * ph[:, i].conj() * share
                    np.add.at(K, (cls[:, i], cls[:, j]), 2 * 0.5 * (blk[:, i, j] + blk[:, j, i]) * f)
                    np.add.at(M, (cls[:, i], cls[:, j]), mas[:, i, j] * f)
            X = np.array([np.linalg.norm(q) * a / 2 * np.cos(np.dot(q, k) * a / 4) for q in names])
            Z = la.null_space((X @ K)[None], rcond=1e-14)
            w = la.eigh(Z.conj().T @ K @ Z, Z.conj().T @ M @ Z, eigvals_only=True) / size ** 2
            res.append(dict(way=d, k=size, rates=np.sqrt(np.abs(w)).tolist()))
    return res


def count(job):
    n, seed = job
    return dict(corners=n, seed=seed, under_1p5=rd.below(fn.no_order(n, 9000 * n + seed), 1.5))


def run(a):
    return a[0], dict(steady=steady, left=left, swap=one_swap, count=count)[a[0]](a[1])


if __name__ == "__main__":
    plan = [("steady", (n, s, g)) for n, c in ((1000, 10), (343, 30)) for g in (0.7, 0.8, 0.85) for s in range(c)]
    plan += [("left", (n, s, g)) for n, c in ((1000, 2), (512, 5), (216, 16)) for g in (0.7, 0.85) for s in range(c)]
    plan += [("swap", (m, s)) for m, c in ((6, 4), (5, 7), (4, 7)) for s in range(c)]
    plan += [("count", (512, 0)), ("count", (216, 0))]
    with ProcessPoolExecutor(4) as pool:
        done = list(pool.map(run, plan))
    out = dict(steady=[], left=[], swap=[], crystal=crystal())
    for n in (343, 1000):
        for g in (0.7, 0.8, 0.85):
            r = [q for k, q in done if k == "steady" and q[0] == n and q[1] == g]
            tot, err = 0, 0
            for part in (3, 4):
                t = np.array([q[part] for q in r])
                t = t / (np.trace(t, axis1=1, axis2=2).mean() / 3) - np.eye(3)
                t = t - t.mean(0) * 0
                s = np.array([q[2] for q in r]) * (t ** 2).sum((1, 2)) / 3
                tot, err = tot + s.mean(), np.hypot(err, s.std() / np.sqrt(len(s)))
            out["steady"].append(dict(corners=n, gap=g, nets=len(r), g=float(tot), err=float(err)))
    for g in (0.7, 0.85):
        for n in (216, 512, 1000):
            r = [q for k, q in done if k == "left" and q[0] == n and q[1] == g]
            nv = np.mean([q[2] for q in r])
            gg = np.array([q[3] for q in r])
            kk = 2 * np.pi / n ** (1 / 3) * (n / nv) ** (1 / 3)
            out["left"].append(dict(corners=n, gap=g, nets=len(r), g=float(gg.mean()), w=float(gg.mean() / kk ** 4)))
    out["swap"] = [dict(m=q[0], seed=q[1], voxels=q[2], more_rings=q[3], own=q[4], shift=q[5],
                        all=q[4] + q[5] ** 2 / 4, steady_mean=q[6], steady=q[7]) for k, q in done if k == "swap"]
    out["count"] = [q for k, q in done if k == "count"]
    fn.save("second.json", out)
    for name in ("steady", "left", "swap", "count", "crystal"):
        for q in out[name]:
            print(name, {k: (np.round(v, 5).tolist() if isinstance(v, (float, list)) else v) for k, v in q.items()})
