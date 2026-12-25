"""Q1436: how the light half of a row runs on voxels as they fell. E^2 = m^2 + k^2 [1 + pull m s - b (ks)^2].

The two lowest levels of a whole row, by the folded matrix of st_lib (half the size, its singular values are the row's levels above nought).
b       at ks = 0.1 with 22 places, where the leak is under 3e-5 beat; by direction, mean over all with the weights 10, 16, 9 to 35
pull    with a weight put straight between the two ends (as a direct tie would give it), and with the row's own leak at 8, 10, 12 and 14 places
fog     as in clear/cl_long.py: what the hop's leftover and the tie's do at second order, through all other waves of the row; two boxes differ by it.
        The cloudiness is w0 (ks)^2. Added after the fixed lines.
Beside it the same for one electron with the direct tie by area over gap (r = 1), by the scripts of section 9UB.
Writes out/pace.json."""
import json
import os
import sys
import time
from multiprocessing import Pool

import st_lib as st
import numpy as np

import cl_limits as lim
import cl_long as lo
cl = st.cl
AX, KD = lo.AXES[lo.FEW], lo.KIND[lo.FEW]
WT = np.array([10, 16, 9]) / 35
LONG = 22


def two_lowest(net, how, r, N, kh, ks, link=0.0):
    """in beats; `link` puts a tie straight between the two ends"""
    K, T = st.kernel(net, how, r, k=np.asarray(kh) * ks / net["s"])
    row = st.Row(N)
    Q = st.Fold(K, T, row) if not link else Linked(K, T, row, link)
    V = np.zeros((N * len(K), 4), complex)
    V[:, :2] = np.kron(row.left[:, None], np.kron(cl.even(net)[:, None], np.eye(2)))
    V[:, 2:] = np.random.default_rng(5).standard_normal((len(V), 2)) * 1e-3
    shape = (N, len(K), 4)
    for _ in range(12):
        V = np.linalg.qr(Q.solve(Q.solve(V.reshape(shape), True)).reshape(-1, 4))[0]
    A = Q.times(V.reshape(shape)).reshape(-1, 4)
    return np.sqrt(np.linalg.eigvalsh(A.conj().T @ A)[:2])


class Linked(st.Fold):
    """the same with i times `link` on the outermost place's own block: the first place and the last tied straight to one another"""

    def __init__(self, K, X, row, link):
        super().__init__(K, X, row)
        n = self.n
        self.link = link
        D = np.linalg.inv(self.inv[0])
        D[np.arange(n), np.arange(n)] += 1j * link
        self.inv[0] = np.linalg.inv(D)

    def times(self, x):
        full = super().times(x)
        full[0] += 1j * self.link * x[0]
        return full


def vector(net, how):
    """what a steady slope leaves over at the tie: half the sum of (area over gap, times s; or area) times gap, along the contact; at r = 1"""
    g = 0.5 * net["area"] * (net["s"] if how == "gap" else net["gap"])
    t = np.zeros((net["N"], 3))
    np.add.at(t, net["a"], g[:, None] * net["dir"])
    np.add.at(t, net["b"], -g[:, None] * net["dir"])
    return t


def off_ends(x, v, e):
    """x (places, voxels with spin, columns) less what of it lies on the wave v left over at an end"""
    return x - np.einsum("n,as,sc->nac", v, e, np.einsum("n,as,nac->sc", v, e, x))


def second(net, how, r, N=12):
    """C_ij of cl_long.second, 4 x 4 each, for the row, in units of s: the waves are the left half's two at the one end, the right half's two at the
    other. A wave k goes over into k' with the amplitude -k'_i k_j C_ij."""
    nv, row = net["N"], st.Row(N)
    norm = np.sqrt(net["room"]) * np.sqrt(net["side"] ** 3)
    hop = np.einsum("ist,aij->jast", cl.SIG, lo.leftover(net) / norm[:, None, None]).reshape(3, 2 * nv, 2)                  # what a slope leaves at the hop
    tie = np.einsum("aj,st->jast", -1j * r * vector(net, how) / norm[:, None], np.eye(2)).reshape(3, 2 * nv, 2)              # and at the tie
    at = lambda v, x: np.einsum("n,jas->jnas", v, x)
    F = np.stack([at(row.left, hop), at(row.right, tie)], 1)                                                               # j, end, place, voxel, spin
    G = np.stack([at(row.left, tie), -at(row.right, hop)], 1)
    e = np.kron(cl.even(net)[:, None], np.eye(2))
    flat = lambda x: x.transpose(2, 3, 0, 1, 4).reshape(N, 2 * nv, 12)
    f, g = off_ends(flat(F), row.left, e), off_ends(flat(G), row.right, e)
    # H (L, R) = (f, g) with R read backward: Q (L - iR) = f + ig, and the same with i turned round for L + iR
    K, T = st.kernel(net, how, r)
    q, off = st.fold(K, T, row, f + 1j * g[::-1])
    p, _ = st.fold(K, -T, st.Row(N, -row.a, -row.b), f - 1j * g[::-1])
    L, R = off_ends((q + p) / 2, row.left, e), off_ends(((p - q) / 2j)[::-1], row.right, e)
    y = np.einsum("ihnas,nac->ihsc", F.conj(), L) + np.einsum("ihnas,nac->ihsc", G.conj(), R)                                # i, end, spin, column
    return y.reshape(3, 4, 3, 4).transpose(0, 2, 1, 3), off


def job(a):
    kind, n, seed, how, r = a
    net = cl.make(n, seed, kind)
    out = dict(kind=kind, n=n, seed=seed, how=how, N=net["N"])
    out["b"] = [float((1 - (two_lowest(net, how, r, LONG, kh, 0.1).mean() / 0.1) ** 2) / 0.01) for kh in AX]
    ks = 0.05
    m0 = two_lowest(net, how, r, LONG, AX[0], 0.0, link=0.02)
    e0, em = two_lowest(net, how, r, LONG, AX[0], ks), two_lowest(net, how, r, LONG, AX[0], ks, link=0.02)
    out["pull"] = float(((em ** 2).mean() - (m0 ** 2).mean() - (e0 ** 2).mean()) / (ks ** 2 * m0.mean()))
    out["weight"] = float(m0.mean())
    out["own"] = []
    for N in (8, 10, 12, 14):
        w = st.Row(N).still
        e = two_lowest(net, how, r, N, AX[0], ks)
        out["own"].append([float(w), float(((e ** 2).mean() - w ** 2 - (e0 ** 2).mean()) / (ks ** 2 * w))])
    return out


def fogs(a):
    kind, n, seed, how, r = a
    net = cl.make(n, seed, kind)
    C, off = second(net, how, r)
    return net["N"], C, off


if __name__ == "__main__":
    t0 = time.time()
    A, G = st.R_AREA, st.R_GAP
    PLAN = [("foam", 64, 16), ("foam", 125, 8), ("ports", 27, 12)]
    jobs = [(kind, n, s, how, r) for kind, n, m in PLAN for how, r in (("area", A), ("gap", G)) for s in range(m)]
    jobs.sort(key=lambda j: -j[1] * (6 if j[0] == "ports" else 1))
    with Pool(4) as p:
        got = p.map(job, jobs, chunksize=1)
    out = dict(sets=[])
    for kind, n, m in PLAN:
        for how in ("area", "gap"):
            g = [x for x in got if (x["kind"], x["n"], x["how"]) == (kind, n, how)]
            b = np.array([x["b"] for x in g])
            by = np.stack([b[:, KD == q].mean(1) for q in ("edge", "face", "body")], 1)
            mean = by @ WT
            pull = np.array([x["pull"] for x in g])
            own = np.array([x["own"] for x in g]).mean(0)
            rec = dict(kind=kind, n=n, how=how, nets=len(g), b=float(mean.mean()), b_pm=float(mean.std(ddof=1) / np.sqrt(len(g))), by=by.mean(0).tolist(),
                       by_pm=(by.std(0, ddof=1) / np.sqrt(len(g))).tolist(), pull=float(pull.mean()), pull_most=float(np.abs(pull).max()), weight=g[0]["weight"], own=own.tolist())
            rec["side"] = [lim.side([min(rec["by"]), max(rec["by"])], q) for q in (rec["pull"], 0.0)]
            rec["b_alone"] = lim.ONE / np.sqrt(3 * rec["b"])
            out["sets"].append(rec)
            print(f"{kind:5s} {n:3d}, tie by {how:4s}: b {rec['b']:+.4f} +- {rec['b_pm']:.4f}, by direction {np.round(rec['by'],4)} +- {np.round(rec['by_pm'],4)}; pull {rec['pull']:+.5f}"
                  f" (most {rec['pull_most']:.5f}) at a weight of {rec['weight']:.4f} beat; with the row's own leak {[(f'{w:.1e}', round(q,4)) for w, q in own]}; cube under {rec['side'][0]:.2e} m", flush=True)
    out["fog"] = []
    for kind, n, m in (("foam", 64, 96), ("ports", 27, 48)):
        for how, r in (("area", A), ("gap", G)):
            with Pool(4) as p:
                g = p.map(fogs, [(kind, n, s, how, r) for s in range(m)], chunksize=1)
            N = float(np.mean([x[0] for x in g]))
            w, e = lo.fog(np.array([x[1] for x in g]), N)
            out["fog"].append(dict(kind=kind, how=how, nets=m, voxels=N, w0=w, w0_pm=e, side=lim.fog6(w), off=max(x[2] for x in g)))
            print(f"fog of a row's electron, {kind}, tie by {how}: w0 {w:.2e} +- {e:.0e}, cube under {lim.fog6(w):.1e} m; solved to {out['fog'][-1]['off']:.0e}", flush=True)
    json.dump(out, open(os.path.join(st.OUT, "pace.json"), "w"), indent=1)
    print(f"{time.time()-t0:.0f} s")
