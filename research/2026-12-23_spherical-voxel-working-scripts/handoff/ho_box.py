"""Q2724 to Q2726: what unbalanced pulls do to the even wave on whole foams, and what a plain wave has on the same net. Writes out/box.json.

For each box: the push of the short waves on the weight and on the level of one half against the other, in all orders (ho_net.pushed), with the price set so that the
mean push is nought. From box to box the scatter times the root of the number of voxels is the strength S of an unevenness without memory. The same at the longest
waves of the box: the even wave goes over into one of wave number q, which also has what a changing number of voxels a room adds.
Plain wave: one number at each corner, the same strengths, one store each. For long waves its speed squared is stiffness over store; both differ from box to box."""
import json
import os
import sys
import time
from multiprocessing import Pool

import ho_net as ho
import numpy as np
import scipy.sparse as sp

PLAN = {54: 160, 125: 96, 216: 48}
KINDS = ("evened", "fell")
RULES = ("alike", "length")


def long_pushes(net, R, price, top=2):
    """The even wave and the waves q with q^2 up to `top` (in units of the box's longest): the block that ties q to the even wave, weight and level apart"""
    g = np.array([q for q in np.ndindex(3, 3, 3)]) - 1
    q2 = (g ** 2).sum(1)
    g = g[q2 <= top]
    q2 = (g ** 2).sum(1)
    e = np.sqrt(R["store"] / R["store"].sum())
    E = np.exp(2j * np.pi / net["side"] * net["place"] @ g.T) * e[:, None]
    P = np.kron(E, ho.S0)
    B = ho.table(net, R) - price * sp.identity(2 * net["N"])
    y = ho.factor(B).solve(P)
    O = P.conj().T @ P                                                    # the waves are not quite at right angles on corners
    z = O @ np.linalg.inv(P.conj().T @ y) @ O
    zero = int(np.flatnonzero(q2 == 0)[0])
    half = lambda i, j: z[2 * i:2 * i + 2, 2 * j:2 * j + 2].trace() / 2
    out = {}
    for s in range(1, top + 1):
        m, l = [], []
        for i in np.flatnonzero(q2 == s):
            j = int(np.flatnonzero((g == -g[i]).all(1))[0])
            u, v = half(i, zero), np.conj(half(j, zero))
            m.append(abs((u + v) / 2) ** 2), l.append(abs((u - v) / 2) ** 2)
        out[s] = (float(np.mean(m)), float(np.mean(l)))
    return out


def plain(net, w, store):
    """stiffness of the box for a plain wave, 3 x 3 over the room: a steady slope and what the corners add to it"""
    N, a, b = net["N"], net["a"], net["b"]
    way = net["length"][:, None] * net["n"]
    L = sp.csc_matrix((np.concatenate([w, w, -w, -w]), (np.concatenate([a, b, a, b]), np.concatenate([a, b, b, a]))), shape=(N, N))
    f = np.zeros((N, 3))
    np.add.at(f, a, w[:, None] * way)
    np.add.at(f, b, -w[:, None] * way)
    lu = ho.spla.splu(L + sp.csc_matrix(np.diag(np.full(N, 1e-10 * w.mean()))))
    x = lu.solve(f - f.mean(0))
    x -= x.mean(0)
    return (np.einsum("e,ei,ej->ij", w, way, way) - f.T @ x) / net["V"], store.sum() / net["V"]


def job(a):
    kind, vox, seed, price = a
    net = ho.foam(kind, vox, seed)
    out = dict(kind=kind, voxels=vox, corners=net["N"])
    for name in RULES:
        R = ho.rule(net, name)
        z, share, miss = ho.pushed(net, R, price.get(name, 0.0))
        out[name] = dict(weight=z.real + price.get(name, 0.0), level=z.imag, share=share, miss=miss, waves=long_pushes(net, R, price.get(name, 0.0)))
    R = ho.rule(net, "triangle")
    B = ho.table(net, R)
    out["triangle"] = float(abs(B @ ho.even(R)).max())
    k, r = plain(net, np.ones(net["M"]), np.ones(net["N"]))
    out["plain"] = dict(stiff=k.tolist(), store=r)
    k, r = plain(net, net["w"] / np.maximum(net["length"], 1e-9), net["room"])
    out["plain triangle"] = float(abs(k - np.eye(3)).max())
    return out


def directions(m=4000):
    k, q = np.random.default_rng(3).standard_normal((2, m, 3))
    return k / np.linalg.norm(k, axis=1)[:, None], q / np.linalg.norm(q, axis=1)[:, None]


if __name__ == "__main__":
    t = time.time()
    res = {}
    with Pool(4) as p:
        for kind in KINDS:
            first = p.map(job, [(kind, 54, 1000 + s, {}) for s in range(24)], chunksize=1)
            price = {r: float(np.mean([g[r]["weight"] for g in first])) for r in RULES}
            print(kind, "price set off by", price, flush=True)
            res[kind] = dict(price=price)
            for vox, many in PLAN.items():
                got = p.map(job, [(kind, vox, s, price) for s in range(many)], chunksize=1)
                row = dict(corners=float(np.mean([g["corners"] for g in got])), drawings=many, triangle_even_wave=max(g["triangle"] for g in got), plain_triangle=max(g["plain triangle"] for g in got))
                for name in RULES:
                    m, l = np.array([[g[name]["weight"], g[name]["level"]] for g in got]).T
                    S = lambda x: (float(x.std(ddof=1) * np.sqrt(vox)), float(x.std(ddof=1) * np.sqrt(vox) / np.sqrt(2 * (many - 1))))
                    row[name] = dict(weight=float(m.mean()), weight_pm=float(m.std(ddof=1) / np.sqrt(many)), S_weight=S(m), S_level=S(l), level=float(l.mean()), share=float(np.mean([g[name]["share"] for g in got])),
                                     miss=float(np.sqrt(np.mean([g[name]["miss"] ** 2 for g in got]))),
                                     by_wave={s: [float(np.sqrt(vox * np.mean([g[name]["waves"][s][i] for g in got]))) for i in (0, 1)] for s in (1, 2)})
                    r = row[name]
                    print(f"{kind} {vox:4d} {name:7s} push on the weight {r['weight']:+.4f} +- {r['weight_pm']:.4f}, S {r['S_weight'][0]:.4f} +- {r['S_weight'][1]:.4f}; level S {r['S_level'][0]:.4f} +- {r['S_level'][1]:.4f};"
                          f" at the longest waves {np.round(r['by_wave'][1], 4)} {np.round(r['by_wave'][2], 4)}; unbalanced pull {r['miss']:.3f} beats; the even wave's share {r['share']:.3f}", flush=True)
                K, r = np.array([g["plain"]["stiff"] for g in got]), np.array([g["plain"]["store"] for g in got])
                iso = np.trace(K.mean(0)) / 3
                k, q = directions()
                amp = np.einsum("bij,di,dj->bd", K / iso - np.eye(3) * (np.trace(K.mean(0)) / 3 / iso), k, q) - (r / r.mean() - 1)[:, None]
                amp -= amp.mean(0)
                row["plain"] = dict(S=float(np.sqrt((amp ** 2).mean() * vox * many / (many - 1))), speed=float(np.sqrt(iso / r.mean())))
                print(f"{kind} {vox:4d} plain wave, seams alike: S {row['plain']['S']:.4f}; triangle's strengths: even wave off by {row['triangle_even_wave']:.1e}, plain wave's stiffness by {row['plain_triangle']:.1e}   ({time.time()-t:.0f} s)", flush=True)
                res[kind][vox] = row
    k = ho.foam("kelvin", 54)
    res["kelvin"] = {name: abs(ho.pushed(k, ho.rule(k, name))[0]) for name in RULES}
    print("kelvin", res["kelvin"])
    json.dump(res, open(os.path.join(ho.OUT, "box.json"), "w"), indent=1)
