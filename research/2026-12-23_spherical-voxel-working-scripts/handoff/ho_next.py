"""Second looks for Q2728, Q2730 and Q2732. Writes out/next.json.

next     the next level over the even waves, and how many levels lie under 0.8 of the lowest wave that fits, on waves of all lengths: does anything get stuck?
pull     what a weight does to the pace: E^2 = E0^2 + k^2 [1 + p E0 s - b (ks)^2]"""
import json
import os
import sys
import time
from multiprocessing import Pool

import ho_fog as hf
import ho_net as ho
import numpy as np


def below(net, name, E, k):
    """how many levels lie between nought and E: every eigenvalue of D falls with E, so count the signs"""
    neg = lambda e: int((np.linalg.eigvalsh(hf.D(net, name, e, k).toarray()) < 0).sum())
    return neg(E) - neg(1e-6)


def look(a):
    kind, vox, seed = a
    net = ho.foam(kind, vox, seed)
    L = net["side"]
    out = dict(kind=kind, seed=seed, corners=net["N"])
    for name in ("stop", "through"):
        lo, hi = 0.3, 2.2 * np.pi / L                                                             # next level at rest, by halving
        assert below(net, name, lo, np.zeros(3)) == 0 and below(net, name, hi, np.zeros(3)) > 0
        for _ in range(9):
            mid = (lo + hi) / 2
            lo, hi = (mid, hi) if below(net, name, mid, np.zeros(3)) == 0 else (lo, mid)
        out[name] = dict(next=hi, over_longest=hi / (2 * np.pi / L), stuck={})
        rng = np.random.default_rng(seed)
        for t in ([0.5, 0, 0], [0.5, 0.5, 0], [0.5, 0.5, 0.5], [0.25, 0.25, 0], rng.random(3) - 0.5):
            k = 2 * np.pi / L * np.array(t, float)
            out[name]["stuck"][str(np.round(t, 2).tolist())] = below(net, name, 0.8 * np.linalg.norm(k), k)
    return out


def weight(a):
    """p, by a small weight that sits at the corners in step with their stores"""
    kind, vox, seed = a
    net = ho.foam(kind, vox, seed)
    out = {}
    plain = hf.D
    for name in ("stop", "through"):
        tie, t, store = hf.parts(net, name)
        m = store.copy()
        np.add.at(m, net["a"], 0.5 * net["w"] * t), np.add.at(m, net["b"], 0.5 * net["w"] * t)
        s, k = net["cube"], 0.02 / net["cube"]
        put = 0.01 / s
        extra = hf.sp.kron(hf.sp.diags(put * m), hf.TXS).tocsc()

        def level(E, k):                                                                          # lowest level over nought by the signs of D's lowest vectors
            N = net["N"]
            V = np.kron(np.ones((N, 1)) / np.sqrt(N), np.eye(4)) + 0j
            for _ in range(6):
                M = plain(net, name, E, k) + extra
                lu = hf.spla.splu(M + 1e-9 * abs(M.diagonal()).mean() * hf.sp.identity(4 * N), permc_spec="MMD_AT_PLUS_A", diag_pivot_thresh=0.01, options=dict(SymmetricMode=True))
                for _ in range(3):
                    V = np.linalg.qr(lu.solve(V))[0]
                hf.slope.k = k
                d = np.linalg.eigvals(np.linalg.solve(hf.slope(net, name, E, V), V.conj().T @ (M @ V))).real
                d = np.sort(d)[-2:]                                                                # the two at +E, the others lie at -E
                E = E + d.mean()
                if abs(d).max() < 1e-12:
                    break
            return E
        E0 = level(put, np.zeros(3))
        ps = []
        for way in (np.array([1.0, 0, 0]), np.array([1.0, 1, 1]) / np.sqrt(3)):
            E = level(np.hypot(E0, k), k * way)
            b = (1 - (hf.level(net, name, k * way).mean() / k) ** 2)
            ps.append((E ** 2 - E0 ** 2 - k ** 2 * (1 - b)) / (k ** 2 * E0 * s))
        out[name] = [float(np.mean(ps)), float(E0 / put)]
    return out


if __name__ == "__main__":
    t = time.time()
    out = {}
    with Pool(4) as p:
        looks = p.map_async(look, [(kind, 40, 700 + s) for s in range(2) for kind in ("evened", "fell")], chunksize=1)
        pulls = {kind: p.map_async(weight, [(kind, 64, s) for s in range(4)], chunksize=1) for kind in ("evened", "fell")}
        out["next"] = looks.get()
        for r in out["next"]:
            print(json.dumps(r), flush=True)
        for kind, r in pulls.items():
            x = r.get()
            out[f"pull {kind}"] = {name: [float(np.mean([y[name][0] for y in x])), float(np.std([y[name][0] for y in x], ddof=1) / 2), float(np.mean([y[name][1] for y in x]))] for name in ("stop", "through")}
            print("pull", kind, out[f"pull {kind}"], f"{time.time()-t:.0f} s", flush=True)
    json.dump(out, open(os.path.join(ho.OUT, "next.json"), "w"), indent=1)
