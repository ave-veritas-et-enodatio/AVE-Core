"""Q1441: can the tie by area alone serve an electron that has no row? Beside the tie by area over gap of section 9UB.

slow    all levels of the two halves on nets as they fell: how many lie under half a beat besides the even wave's own two, how far apart the next twelve
        are (they are the electron's longest waves in the box), and where the thirteenth comes
pace    E^2 = m^2 + k^2 [1 + pull m s - b (ks)^2], as in clear/cl_long.py
fog     the same C_ij as there. The tie by area adds two things: a steady slope leaves something over at each voxel (area times gap along the contacts does
        not add up to nought), and its straight part, area times gap squared, is no longer the same in every box
Writes out/direct.json."""
import json
import os
import sys
import time
from multiprocessing import Pool

import st_lib as st
import numpy as np
import scipy.sparse as sp
import scipy.sparse.linalg as spla

import cl_limits as lim
import cl_long as lo
from st_pace import vector
cl = st.cl
AX, KD = lo.AXES[lo.FEW], lo.KIND[lo.FEW]
WT = np.array([10, 16, 9]) / 35
RS = (0.5, 1.0, 1.5)


def factor(net, how, r, k=None, m=0.0):
    N = net["N"]
    Q = (st.hop(net, k) + 1j * sp.kron(st.tie(net, how, r, k) + m * sp.identity(N), sp.identity(2))).tocsc()
    return Q, spla.splu(Q, permc_spec="MMD_AT_PLUS_A", diag_pivot_thresh=0.01, options=dict(SymmetricMode=True))


def levels(net, how, r, kh, ks, m=0.0):
    N = net["N"]
    Q, lu = factor(net, how, r, kh * ks / net["s"], m / net["s"])
    V = np.zeros((2 * N, 4), complex)
    V[0::2, 0] = V[1::2, 1] = cl.even(net)
    V[:, 2:] = np.random.default_rng(5).standard_normal((2 * N, 2)) * 1e-3
    for _ in range(12):
        V = np.linalg.qr(lu.solve(lu.solve(V, trans="H")))[0]
    A = Q @ V
    return np.sqrt(np.linalg.eigvalsh(A.conj().T @ A)[:2]) * net["s"]


def second(net, how, r):
    """C_ij, 4 x 4 each, on (half 1 up, down, half 2 up, down), in units of s"""
    N = net["N"]
    norm = np.sqrt(net["room"]) * np.sqrt(net["side"] ** 3)
    hop = np.einsum("ist,aij->jast", cl.SIG, lo.leftover(net) / norm[:, None, None]).reshape(3, 2 * N, 2)
    tie = np.einsum("aj,st->jast", -1j * r * vector(net, how) / norm[:, None], np.eye(2)).reshape(3, 2 * N, 2)
    F, G = np.stack([hop, tie], 1), np.stack([tie, -hop], 1)                                                    # j, half put in, voxel and spin, spin
    e = np.zeros((2 * N, 2))
    e[0::2, 0] = e[1::2, 1] = cl.even(net)
    clean = lambda y: y - e @ (e.T @ y)
    flat = lambda x: x.transpose(2, 0, 1, 3).reshape(2 * N, 12)
    f, g = clean(flat(F)), clean(flat(G))
    _, lu = factor(net, how, r, m=1e-7)
    q, p = clean(lu.solve(f + 1j * g)), clean(lu.solve(f - 1j * g, trans="H"))
    L, R = (q + p) / 2, (p - q) / 2j
    y = np.einsum("ihas,ac->ihsc", F.conj(), L) + np.einsum("ihas,ac->ihsc", G.conj(), R)
    C = y.reshape(3, 4, 3, 4).transpose(0, 2, 1, 3)
    w = 0.5 * r * net["area"] * net["gap"] ** 2 * (net["s"] / net["gap"] if how == "gap" else 1.0)
    S = np.einsum("c,ci,cj->ij", w, net["dir"], net["dir"]) / net["side"] ** 3
    return (C - np.einsum("ij,xy->ijxy", S, np.kron([[0, 1], [1, 0]], np.eye(2)))) / net["s"], np.trace(S) / 3 / net["s"]


def job(a):
    what, kind, n, seed = a
    net = cl.make(n, seed, kind)
    out = dict(what=what, kind=kind, n=n, seed=seed, N=net["N"])
    for how in ("area", "gap"):
        if what == "slow":
            rec = []
            for r in RS:
                K, T = st.kernel(net, how, r)
                w = np.sort(np.linalg.svd(K + 1j * T, compute_uv=False))
                rec.append([int(np.sum(w[2:] < 0.5)), float(w[2:14].min() / w[2:14].mean() - 1), float(w[2:14].max() / w[2:14].mean() - 1), float(w[14] / w[2:14].mean())])
        elif what == "pace":
            rec = []
            for r in RS:
                b = [float((1 - (levels(net, how, r, kh, 0.1).mean() / 0.1) ** 2) / 0.01) for kh in AX]
                ks, m = 0.02, 0.01
                e = (levels(net, how, r, AX[0], ks, m) ** 2).mean()
                rec.append([b, float((e - m ** 2 - ks ** 2 * (1 - b[0] * ks ** 2)) / (ks ** 2 * m))])
        else:
            rec = [second(net, how, r) for r in RS]
        out[how] = rec
    return out


if __name__ == "__main__":
    t = time.time()
    PLAN = [("slow", "foam", 216, 24), ("slow", "ports", 64, 24), ("pace", "foam", 216, 12), ("pace", "ports", 64, 12),
            ("fog", "foam", 64, 96), ("fog", "foam", 216, 48), ("fog", "ports", 64, 48), ("fog", "ports", 125, 24)]
    jobs = [(w, kind, n, s) for w, kind, n, m in PLAN for s in range(m)]
    with Pool(4) as p:
        got = p.map(job, sorted(jobs, key=lambda j: -j[2] * (6 if j[1] == "ports" else 1)), chunksize=1)
    out = dict(r=RS)
    for w, kind, n, m in PLAN:
        g = [x for x in got if (x["what"], x["kind"], x["n"]) == (w, kind, n)]
        N = float(np.mean([x["N"] for x in g]))
        for how in ("area", "gap"):
            if w == "slow":
                q = np.array([x[how] for x in g])
                rec = dict(under_half=q[:, :, 0].sum(0).tolist(), least=q[:, :, 1].min(0).tolist(), most=q[:, :, 2].max(0).tolist(), next=q[:, :, 3].min(0).tolist())
                txt = f"levels under half a beat besides the even wave {rec['under_half']}; twelve longest waves {np.round(rec['least'],3)} to {np.round(rec['most'],3)} round their mean, next at {np.round(rec['next'],2)}"
            elif w == "pace":
                b = np.array([[c[0] for c in x[how]] for x in g])                                     # net, r, direction
                by = np.stack([b[:, :, KD == z].mean(2) for z in ("edge", "face", "body")], 2)
                pull = np.array([[c[1] for c in x[how]] for x in g])
                rec = dict(b=(by @ WT).mean(0).tolist(), b_pm=((by @ WT).std(0, ddof=1) / np.sqrt(len(g))).tolist(), by=by.mean(0).tolist(), pull=pull.mean(0).tolist(),
                           pull_pm=(pull.std(0, ddof=1) / np.sqrt(len(g))).tolist())
                rec["side"] = [[lim.side([z], q), lim.side([z], -q)] for z, q in zip(rec["b"], rec["pull"])]
                txt = f"b {np.round(rec['b'],4)} +- {np.round(rec['b_pm'],4)}; pull {np.round(rec['pull'],4)} +- {np.round(rec['pull_pm'],4)}; cube under {[f'{max(z):.1e}' for z in rec['side']]} m"
            else:
                f = [lo.fog(np.array([x[how][c][0] for x in g]), N) for c in range(len(RS))]
                rec = dict(w0=[z[0] for z in f], w0_pm=[z[1] for z in f], straight=[float(np.mean([x[how][c][1] for x in g])) for c in range(len(RS))],
                           straight_spread=[float(np.std([x[how][c][1] for x in g])) for c in range(len(RS))])
                txt = f"w0 {[f'{z:.2e}' for z in rec['w0']]} +- {[f'{z:.0e}' for z in rec['w0_pm']]}; the tie's straight part {np.round(rec['straight'],4)}"
            out[f"{w} {kind}{n} {how}"] = dict(rec, nets=len(g), voxels=N)
            print(f"{w:4s} {kind:5s} {n:3d}, tie by {how:4s}, r = {RS}: {txt}", flush=True)
    for kind, n in (("foam", 216), ("ports", 64), ("ports", 125)):
        k = f"fog {kind}{n} "
        print(kind, n, "fog by area over fog by area over gap:", np.round(np.array(out[k + "area"]["w0"]) / np.array(out[k + "gap"]["w0"]), 2))
    json.dump(out, open(os.path.join(st.OUT, "direct.json"), "w"), indent=1)
    print(f"{time.time()-t:.0f} s")
