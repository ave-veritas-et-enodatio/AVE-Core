"""What a changing number of voxels adds (after the lines were fixed). Writes out/count.json.

The boxes of the other scripts hold a fixed number of voxels. In the open the number in a large room varies, by var N = G N. That adds to every sum that
goes with the number: S^2 (open) = S^2 (fixed) + G (how the sum changes as the room gets denser)^2, exactly, for sums over places without a far memory.

G          read off the middles' own pattern at the longest waves of boxes of 1,000 and 4,000 voxels. "evened" starts from points without any memory and is moved by
           less than a voxel, so its G is 1 for waves much longer than that; "fell" keeps a least distance, which makes it more even
denser     the same foams with 1/8 more and 1/8 fewer voxels in the same room, the rule's own lengths and prices left as they are
W          of ho_fog, for the two rules, and how much G adds
ticks      one tick alike for all seams: S = root [fixed^2 + G (d ln store / d ln number)^2], and beside it straight from the longest waves
plain      a plain wave with all seams alike, stiffness and store
alike      an electron with all seams alike: the push on its weight"""
import json
import os
import sys
import time
from multiprocessing import Pool

import ho_box as hb
import ho_fog as hf
import ho_net as ho
import numpy as np

UP = 1 / 8
KINDS = ("evened", "fell")


def middles(kind, vox, seed):
    return ho.te.evened(vox, 5000 + seed) if kind == "evened" else ho.fn.throw(vox, 91000 + 1000 * vox + seed)


def waves(side, top):
    r = int(np.sqrt(top))
    g = np.array([x for x in np.ndindex(*(2 * r + 1,) * 3)]) - r
    q2 = (g ** 2).sum(1)
    pick = (q2 > 0) & (q2 <= top) & ((g @ np.array([1, 1e-2, 1e-4])) > 0)                              # one of each pair q, -q
    return g[pick], q2[pick], 2 * np.pi / side * np.sqrt(q2[pick])


def even_out(a):
    """|sum over middles of e^(iqx)|^2 / N at the longest waves, and the same for the store with one tick alike"""
    kind, vox, seed, stores = a
    pts, side = middles(kind, vox, seed)
    g, q2, q = waves(side, 4)
    out = dict(q=q.tolist(), G=(abs(np.exp(-2j * np.pi / side * pts @ g.T).sum(0)) ** 2 / vox).tolist())
    if stores:
        net = ho.foam(kind, vox, seed)
        m = np.zeros(net["N"])
        np.add.at(m, net["a"], net["w"] / 2), np.add.at(m, net["b"], net["w"] / 2)
        F = np.exp(-2j * np.pi / net["side"] * net["place"] @ g.T)
        out["ticks"] = (abs(F.T @ m) ** 2 * net["V"] / m.sum() ** 2).tolist()
    return out


def box(a):
    kind, vox, seed = a
    net = ho.foam(kind, vox, seed, dense=vox / 64)
    out = {name: hf.amplitude(net, name)[:3] for name in ("stop", "through")}
    out["w"] = float(net["w"].sum() / net["V"])
    k, r = hb.plain(net, np.ones(net["M"]), np.ones(net["N"]))
    out["plain"] = (np.trace(k) / 3, r)
    R = ho.rule(net, "alike")
    R.update(w=np.full(net["M"], 1.0), t=np.full(net["M"], 0.5 * ho.STEP), store=np.ones(net["N"]))          # one strength and one store for the whole foam
    z = ho.pushed(net, R, 0.0)[0]
    out["push"] = z.real
    return out


def adds(up, dn):
    """what a denser foam does to the amplitude k -> k', squared, summed as in ho_fog.cloud, less what chance adds; its error; and what mere scaling with the length gives"""
    rng = np.random.default_rng(3)
    k, q = rng.standard_normal((2, 3000, 3))
    k /= np.linalg.norm(k, axis=1)[:, None]
    q /= np.linalg.norm(q, axis=1)[:, None]
    u, v = hf.waves(q).conj(), hf.waves(k)

    def amp(C, S, G):
        A = np.einsum("pi,pj,pxs,...ijst,pyt->...pxy", q, k, u, C, v, optimize=True) + np.einsum("pxs,...st,pyt->...pxy", u, S, v, optimize=True)
        return A + np.einsum("pi,...ij,pxs,jst,pyt->...pxy", q - k, G, u, hf.TZN, v, optimize=True)
    A = amp(*[np.array([x[i] for x in up]) for i in range(3)])
    B = amp(*[np.array([x[i] for x in dn]) for i in range(3)])
    d = (A.mean(0) - B.mean(0)) / (2 * UP)
    noise = (A.var(0, ddof=1) / len(A) + B.var(0, ddof=1) / len(B)) / (2 * UP) ** 2
    size = lambda x: 6 * x.sum((1, 2)).mean()
    got, off = size(abs(d) ** 2), size(noise)
    return float(got - off), float(2 * np.sqrt(got * off / 10)), float(size(abs((A.mean(0) + B.mean(0)) / 6) ** 2))      # some ten numbers make up a mean amplitude


if __name__ == "__main__":
    t = time.time()
    res = {}
    many = int(sys.argv[1]) if len(sys.argv) > 1 else 64
    with Pool(4) as p:
        g = {(kind, vox): p.map_async(even_out, [(kind, vox, 300 + s, vox < 4000) for s in range(n)], chunksize=1) for kind in KINDS for vox, n in ((4000, 6), (1000, 24))}
        b = {(kind, vox): p.map_async(box, [(kind, vox, 2000 + s) for s in range(many)], chunksize=4) for kind in KINDS for vox in (56, 72)}
        for kind in KINDS:
            row = {}
            for vox in (1000, 4000):
                x = g[kind, vox].get()
                q = np.array(x[0]["q"])
                for what in ("G", "ticks"):
                    if what in x[0]:
                        y = np.array([z[what] for z in x])
                        row[f"{what} {vox}"] = {f"{Q:.3f}": [float(y[:, abs(q - Q) < 1e-9].mean()), float(y[:, abs(q - Q) < 1e-9].mean() / np.sqrt(y[:, abs(q - Q) < 1e-9].size))] for Q in np.unique(np.round(q, 12))}
            up, dn = b[kind, 72].get(), b[kind, 56].get()
            for name in ("stop", "through"):
                row[f"W for G = 1, {name}"] = adds([x[name] for x in up], [x[name] for x in dn])
            lnr = np.log(72 / 56)
            slope = lambda f: float(np.log(np.mean([f(x) for x in up]) / np.mean([f(x) for x in dn])) / lnr)
            row["d ln / d ln number"] = dict(ticks=slope(lambda x: x["w"]), stiffness=slope(lambda x: x["plain"][0]), store=slope(lambda x: x["plain"][1]), push=slope(lambda x: x["push"]))
            row["w fixed"] = float(np.sqrt((np.var([x["w"] for x in up], ddof=1) / np.mean([x["w"] for x in up]) ** 2 * 72 + np.var([x["w"] for x in dn], ddof=1) / np.mean([x["w"] for x in dn]) ** 2 * 56) / 2))
            res[kind] = row
            print(kind, json.dumps(row, indent=1), f"{time.time()-t:.0f} s", flush=True)
    json.dump(res, open(os.path.join(ho.OUT, "count.json"), "w"), indent=1)
