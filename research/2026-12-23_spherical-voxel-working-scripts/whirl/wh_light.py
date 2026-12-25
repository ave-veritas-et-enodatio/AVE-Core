"""Q1735, Q1736 and Q1740: what it costs to move the voxels slowly, if light's noise is all that resists.

Part 1. Body-centered foams of 2 m^3 bubbles: all bubbles moved together, the foam turned, swollen, and slid along two directions; the drag of one
bubble; the figure for sliding turned into a spacing at which it is as large as gravity's own.
Part 2, a second way. Long waves of motion in the same foams: what they drag along over the square of their wave number, run down to nought.
Part 3. A pace that differs from voxel to voxel: a contact runs at the mean pace of its two voxels, a line at that of its three.
Part 4 (not among the fixed lines). Foams as they fell. Small walls are taken out and put back one by one with whole lines on them, since the plain
formula runs off there. Writes out/light.json."""
import json
import os
import time

import wh_lib as wh
import mv_net as mv
import numpy as np
import scipy.linalg as sla
import scipy.sparse as sp
from scipy.linalg import eigh_tridiagonal

t0 = time.time()
out = {}
STRAINS = {"along the cube": np.diag([0.5, -0.5, 0]), "slant": np.array([[0, 0.5, 0], [0.5, 0, 0], [0, 0, 0]]),
           "swelling": np.eye(3), "turning": np.array([[0, 1.0, 0], [-1, 0, 0], [0, 0, 0]])}
AT = 3.5e-29 / 1.616255e-35                                                  # the most four ports allow, in Planck lengths

# ------------------------------------------------------------------ part 1
print("sliding: rate of shear 1 (each of two axes by a half); cost of light's noise in hbar/(c s^2) for each cubic meter")
for m in (2, 3, 4, 5, 6):
    pts, side, raw = wh.good_order(m)
    n = len(pts)
    L = wh.Light(raw)
    gs = [wh.by_strain(raw, G) for G in STRAINS.values()]
    even = np.zeros((n, 3))
    even[:] = [0.48, 0.6, 0.64]
    gs.append(wh.by_way(raw, even))
    pace = dict(len=np.ones(raw["ne"]), dual_area=np.zeros(raw["ne"]), dual_len=np.ones(raw["nf"]), area=np.zeros(raw["nf"]))
    gs.append(pace)
    M = L.cost(*gs)
    one = np.zeros((n, 3))
    one[0, 0] = 1
    drag = L.cost(wh.by_way(raw, one))[0, 0]
    names = list(STRAINS) + ["drift", "pace"]
    row = dict(noise_a_bubble=float(0.5 * L.w.sum() / n), slowest_wave=float(L.w[-1]), fastest_wave=float(L.w[0]), one_bubble=float(drag),
               **{k: float(M[i, i] / n) for i, k in enumerate(names)}, cross=float(M[0, 1] / n))
    out[f"{n} bubbles"] = row
    print(f"{n:4d}: " + ", ".join(f"{k} {row[k]:.3g}" for k in names) + f"; one bubble drags {drag:.4f} beat/c^2; {time.time()-t0:.0f} s", flush=True)
last = out[f"{n} bubbles"]
out["as large as gravity's own at, Planck lengths"] = {k: float(np.sqrt(16 * np.pi * last[k])) for k in ("along the cube", "slant")}
out["share of gravity's own at 3.5e-29 m"] = {k: float(16 * np.pi * last[k] / AT ** 2) for k in ("along the cube", "slant")}
mean = (2 * last["along the cube"] + 3 * last["slant"]) / 5
out["mean over all directions"] = dict(cost=float(mean), planck_lengths=float(np.sqrt(16 * np.pi * mean)))
print(out["as large as gravity's own at, Planck lengths"], out["share of gravity's own at 3.5e-29 m"], out["mean over all directions"], flush=True)

# ------------------------------------------------------------------ part 2
ways = {"slant": ((1, 0, 0), (0, 1, 0), 1.0), "slant, second": ((1, 1, 0), (0, 0, 1), 1.0), "along the cube": ((1, 1, 0), (1, -1, 0), 1.0),
        "lengthwise": ((1, 0, 0), (1, 0, 0), 4 / 3)}                         # a lengthwise wave slides 4/3 times as much as it shears; its swelling is free
long_ = {k: [] for k in ways}
for m in (3, 4, 5, 6):
    pts, side, raw = wh.good_order(m)
    L = wh.Light(raw)
    for name, (q, u, share) in ways.items():
        k = 2 * np.pi / side * np.array(q)
        u = np.array(u) / np.linalg.norm(u)
        M = sum(L.cost(wh.by_way(raw, np.outer(f(pts @ k), u)))[0, 0] for f in (np.cos, np.sin))
        long_[name].append([float(np.linalg.norm(k)), float(M / len(pts) / (k @ k) / share)])
second = {}
for name, v in long_.items():
    v = np.array(v)[-3:]
    c = np.polyfit(v[:, 0] ** 2, v[:, 1], 2)
    second[name] = float(c[-1])
out["second way, long waves"] = dict(points=long_, run_down_to_nought=second)
print("second way:", {k: round(v, 4) for k, v in second.items()}, f"{time.time()-t0:.0f} s", flush=True)

# ------------------------------------------------------------------ part 3
rows = {}
for m in (3, 4, 5, 6):
    pts, side, raw = wh.good_order(m)
    L = wh.Light(raw)
    a, b = raw["e_ends"].T
    who = np.zeros((raw["nf"], 3), int)
    for c, f in enumerate(raw["ftrip"]):
        who[raw["f_of_t"][:, c]] = raw["t"][:, list(f)]
    for q in ((1, 0, 0), (1, 1, 0), (1, 1, 1), (2, 0, 0), (2, 1, 0), (2, 2, 0)):
        k = 2 * np.pi / side * np.array(q)
        M = 0
        for f in (np.cos, np.sin):
            N = f(pts @ k)
            M += wh.table([L.turn(G=(N[a] + N[b]) / 2, K=N[who].mean(1))], L.w)[0, 0]
        rows.setdefault(str(q), []).append([float(np.linalg.norm(k)), float(M / len(pts))])
share = {q: [r[1] / r[0] ** 2 for r in v] for q, v in rows.items()}
out["uneven pace"] = dict(points=rows, power={q: float(np.polyfit(np.log(np.array(v)[:, 0]), np.log(np.array(v)[:, 1]), 1)[0]) for q, v in rows.items()},
                          over_ks_squared=share)
b0 = max(max(v) for v in share.values())
out["uneven pace"]["most, over (ks)^2"] = b0
# a sag with a store of its own runs at a finite pace; the double pulsar allows (1/1282)^(2/5) of the store that light's pace would mean (section 9WA)
allowed = (1 / 1282) ** 0.4
for name, k in (("two stars 8.8e8 m apart", 1 / 8.8e8), ("round one star of 1.2e4 m", 1 / 1.2e4)):
    out["uneven pace"][f"of what the double pulsar allows, {name}"] = float(4 * np.pi * b0 * 1.616255e-35 ** 2 * k ** 2 / allowed)
print("uneven pace:", {k: v for k, v in out["uneven pace"].items() if k != "points"}, f"{time.time()-t0:.0f} s", flush=True)

# ------------------------------------------------------------------ part 4
E2 = 4 * np.pi / 137.036


def wall(ec, k, dec, dk, N=60):
    """one wall by itself, whole lines: ec/2 n^2 + k (1 - cos); its cost when ln ec and ln k change at the rates dec and dk"""
    n = np.arange(-N, N + 1)
    e, v = eigh_tridiagonal(0.5 * ec * n * n + k, np.full(2 * N, -k / 2))
    d = np.diag(dec * 0.5 * ec * n * n) - 0.5 * dk * k * (np.eye(2 * N + 1, k=1) + np.eye(2 * N + 1, k=-1))
    a = v[:, 1:].T @ (d @ v[:, 0])
    return 2 * float((a ** 2 / (e[1:] - e[0]) ** 3).sum())


class Rest(wh.Light):
    def __init__(self, C, K, R):
        v, s, uh = sla.svd((sp.diags(np.sqrt(K)) @ R @ sp.diags(1 / np.sqrt(C))).toarray(), full_matrices=False)
        on = s > 1e-7
        self.w, self.U, self.V = s[on], uh[on].T, v[:, on]


fell = {str(c): [] for c in (0.1, 0.15, 0.2, 0.25)}
for seed in range(20):
    pts, side = mv.throw(125, 400 + seed)
    raw = mv.settle(pts, side)
    C, K, R = mv.light_parts(raw)
    R = (R if R.shape[1] == len(C) else R.T).tocsr()
    gs = [wh.by_strain(raw, G) for G in list(STRAINS.values())[:2]]
    width = np.sqrt(raw["dual_area"] * 4 / np.sqrt(3))
    around = np.asarray(abs(R).T @ K).ravel()
    for cut in fell:
        small = width < float(cut)
        keep = np.asarray(abs(R[:, small]).sum(1)).ravel() == 0
        L = Rest(C[~small], K[keep], R[keep][:, ~small])
        M = np.diag(L.cost(*[dict(len=g["len"][~small], dual_area=g["dual_area"][~small], dual_len=g["dual_len"][keep], area=g["area"][keep])
                             for g in gs]))
        alone = [sum(wall(E2 / C[c], around[c] / E2, (g["len"] - g["dual_area"])[c],
                          (abs(R[:, [c]]).T @ (K * (g["dual_len"] - g["area"])))[0] / around[c]) for c in np.nonzero(small)[0])
                 for g in gs]
        fell[cut].append(((M + alone) / 125).tolist() + (np.array(alone) / 125).tolist())
out["as they fell"] = {c: dict(median=np.median(v, 0).tolist(), lowest=np.min(v, 0).tolist(), highest=np.max(v, 0).tolist()) for c, v in fell.items()}
print("as they fell, 20 foams of 125: cost along the cube, slant, and what of each sits on the small walls")
for c, v in out["as they fell"].items():
    print("  walls under", c, "one by one:", np.round(v["median"], 2), "from", np.round(v["lowest"][:2], 2), "to", np.round(v["highest"][:2], 2),
          "as large as gravity's at", np.round(np.sqrt(16 * np.pi * np.array(v["median"][:2])), 1), "Planck lengths")
print(f"{time.time()-t0:.0f} s")
os.makedirs(wh.OUT, exist_ok=True)
json.dump(out, open(os.path.join(wh.OUT, "light.json"), "w"), indent=1)
