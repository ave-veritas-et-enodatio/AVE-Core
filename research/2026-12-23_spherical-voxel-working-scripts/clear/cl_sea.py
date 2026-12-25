"""Q1426 and Q1427: what the second tie costs in energy.

Sea: the levels of the electron's two halves below nought, all filled, as for every kind of matter with a spin of one half (standard). Light's
noise: half a rate for each of light's waves. Both counted in beats (hbar c/s) a voxel, on whole nets, for a few strengths r of the tie.
Rule 3's sea is light's rates once over and those of the push-pull waves on voxels and on corners (Q1423).
How the sea's energy goes with a gap that closes is read from out/new.json, and with the width of a bubble that comes up from nothing.
Writes out/sea.json."""
import json
import os
import sys

os.environ.setdefault("OMP_NUM_THREADS", "4")
import numpy as np                                                                                            # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import cl_net as cl                                                                                           # noqa: E402

RS = [0.0, 0.25, 0.5, 1.0, 2.0]


def light(net):
    raw = net["raw"]
    cf, ce = raw["area"] / raw["dual_len"], raw["dual_area"] / raw["len"]
    X = raw["ring"].toarray() / np.sqrt(ce)[:, None] / np.sqrt(cf)[None, :]
    w = np.linalg.svd(X, compute_uv=False)
    return w[w > 1e-7 * w.max()]


out = {}
for kind, n, seeds in (("ports", 64, 12), ("foam", 125, 12)):
    sea, noise, third, least = [], [], [], []
    for seed in range(seeds):
        net = cl.make(n, seed, kind)
        N, s = net["N"], net["s"]
        P, K = cl.bare(net).toarray(), cl.slope(net).toarray()
        sea.append([-np.linalg.svd(P + 0.5j * r * s * np.kron(K, np.eye(2)), compute_uv=False).sum() * s / N for r in RS])
        li = light(net)
        noise.append(0.5 * li.sum() * s / N)
        other = cl.make(n, seed, "foam" if kind == "ports" else "ports", net=net["raw"])
        push = [np.sqrt(np.clip(np.linalg.eigvalsh(cl.slope(q).toarray()), 0, None)).sum() for q in (net, other)]
        third.append(-(li.sum() + sum(push)) * s / N)
        least.append(net["gap"].min() / s)
    sea = np.array(sea)
    out[kind] = dict(r=RS, sea=sea.tolist(), noise=noise, rule3=third, least_gap=least)
    print(kind, "sea a voxel, middle net and range, by r:")
    for c, r in enumerate(RS):
        print(f"   r {r:4.2f}: {np.median(sea[:, c]):7.2f}  ({sea[:, c].min():.1f} to {sea[:, c].max():.1f})")
    print(f"   light's noise {np.median(noise):.2f} ({min(noise):.2f} to {max(noise):.2f}); rule 3's sea {np.median(third):.2f} ({min(third):.1f} to {max(third):.1f})")

d = json.load(open(os.path.join(HERE, "out", "new.json")))
gaps, bub = [], []
for w in d["ways"]:
    for c in w["changes"]:
        g, e = np.array(c["gap"]), np.array(c["sea"])
        for side in (0, 1):
            if g[-1, side] < 0.1 * g[1, side]:
                gaps.append(np.log(e[-1, side] / e[-2, side]) / np.log(g[-1, side] / g[-2, side]))
    # the new bubble: the tie's level times two spins, on the filled side
    x = w["lone"]
    bub.append([[q["width"], -2 * q["rule2"]] for q in x])
out["gap_power"] = [float(np.min(gaps)), float(np.median(gaps)), float(np.max(gaps)), len(gaps)]
out["bubble"] = bub
print("the sea's energy goes as the gap to the power", np.round(out["gap_power"], 3))
print("a bubble's own two filled levels, width and beats:", [[round(a, 4), round(b, 1)] for a, b in bub[0]], " times width", [round(a * b, 2) for a, b in bub[0]])

alpha, me = 7.2973525643e-3, 510998.95
push = 0.325714 * 4 * np.pi * alpha
for tag, sp in (("ceiling", 3.5e-29), ("limit", 2e-32), ("planck", 1.616255e-35)):
    s = sp * 2 / np.sqrt(3) if tag != "limit" else sp
    beat = 1.973269804e-7 / s
    out[tag] = dict(beats=push, eV=push * beat, weights=push * beat / me)
    print(f"{tag}: light's noise pushes the weight by {push:.4f} beats = {push*beat:.2e} eV = {push*beat/me:.2e} electron weights")
json.dump(out, open(os.path.join(HERE, "out", "sea.json"), "w"), indent=1)
