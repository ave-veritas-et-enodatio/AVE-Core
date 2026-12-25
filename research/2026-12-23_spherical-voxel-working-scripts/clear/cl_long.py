"""Q1419 to Q1421 and Q1428, for waves far longer than any box: what the second tie leaves of the fog, of the pace, and of the weight's own pull.

A box is repeated without end and the wave turns its phase by a small amount from box to box, so ks can be as small as one likes.

leftover(net)      T_ij at each voxel: half the sum over its contacts of area times gap times n_i n_j, less its room. A steady slope passes the
                   bare hop but for this. It is symmetrical and adds up like a stress in balance, so its long waves fade as q^2 (Q1419).
second(net, r)     C_ij, 4 x 4 each: what the leftover does at second order, through all the net's other levels. A wave k goes over into a wave
                   k' with the amplitude -k'_i k_j C_ij. From box to box C scatters as one over the root of the box, and that is a fog whose
                   cloudiness is w0 (ks)^2, w0 = 6 N <sum over both kinds of electron wave of |k'_i k_j C_ij|^2>, k and k' of length one.
b                  from E^2 = k^2 [1 - b (ks)^2] at ks = 0.1, mean of the two levels that belong together; mean over all directions from
                   edge, face and body diagonals with the weights 10, 16, 9 to 35 (exact for a pattern of cubic shape to this order)
pull               with a weight m the tie gives the long waves a further speed: E^2 = m^2 + k^2 (1 + pull m s). Added after the test note.

Writes out/long.json."""
import json
import os
import sys
import time
from multiprocessing import Pool

for v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS"):
    os.environ[v] = "1"
import numpy as np                                                                                            # noqa: E402
import scipy.sparse as sp                                                                                     # noqa: E402
import scipy.sparse.linalg as spla                                                                            # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import cl_net as cl                                                                                           # noqa: E402

RS = [0.03, 0.1, 0.25, 0.5, 0.75, 0.9, 1.0, 1.1, 1.25, 1.5, 2.0, 3.0]
AXES = np.array([[1, 0, 0], [0, 1, 0], [0, 0, 1], [1, 1, 0], [1, 0, 1], [0, 1, 1], [1, -1, 0], [1, 1, 1], [1, -1, 1], [-1, 1, 1], [1, 1, -1]], float)
AXES /= np.linalg.norm(AXES, axis=1)[:, None]
KIND = np.array(["edge"] * 3 + ["face"] * 4 + ["body"] * 4)
FEW = [0, 5, 7, 8]                         # one edge, one face and two body diagonals, for every r but 1


def leftover(net):
    T = np.zeros((net["N"], 3, 3))
    t = 0.5 * np.einsum("c,ci,cj->cij", net["area"] * net["gap"], net["dir"], net["dir"])
    np.add.at(T, net["a"], t)
    np.add.at(T, net["b"], t)
    return T - net["room"][:, None, None] * np.eye(3)


def factor(net, r, k=None, tiny=0.0, m=0.0):
    N = net["N"]
    W = cl.tie(net, r, k) + (tiny + m) * sp.identity(N)
    Q = (cl.bare(net, k=k) + 1j * sp.kron(W, sp.identity(2))).tocsc()
    return Q, spla.splu(Q, permc_spec="MMD_AT_PLUS_A", diag_pivot_thresh=0.01, options=dict(SymmetricMode=True))


def second(net, r):
    """C_ij in units of s, on (half 1 up, half 1 down, half 2 up, half 2 down)"""
    N = net["N"]
    T = leftover(net) / np.sqrt(net["room"])[:, None, None] / np.sqrt(net["side"] ** 3)
    e = cl.even(net)
    # rho_j = sigma_i T_ij on half 1 and minus that on half 2; in halves +- = (1 +- i 2)/root 2 the levels' matrix has Q and its mirror off the diagonal
    R = np.einsum("ist,aij->jast", cl.SIG, T).reshape(3, 2 * N, 2)          # j, voxel and spin, spin put in
    Q, lu = factor(net, r, tiny=1e-7)
    Z = np.zeros((2 * N, 2))
    Z[0::2, 0] = Z[1::2, 1] = e

    def clean(y):
        return y - Z @ (Z.T @ y)
    # H (u, v) with H = [[P, W], [W, -P]]; H y = (f, g).  With p = u + i v, q = u - i v:  (P - iW) p = f - i g ... (P + iW) q = f + i g
    Y = np.zeros((3, 2, 2 * N, 2, 2), complex)                              # j, half put in, voxel and spin, spin put in, half that comes out
    for j in range(3):
        for h in range(2):
            f, g = (R[j], 0 * R[j]) if h == 0 else (0 * R[j], -R[j])
            q = clean(lu.solve(clean(f + 1j * g).astype(complex)))                      # (P + iW) q' = f + i g,  q' = u - i v ... checked below
            p = clean(lu.solve(clean(f - 1j * g).astype(complex), trans="H"))           # (P - iW) p' = f - i g
            u, v = (q + p) / 2, (p - q) / 2j
            Y[j, h, :, :, 0], Y[j, h, :, :, 1] = u, v
    C = np.zeros((3, 3, 4, 4), complex)
    for i in range(3):
        for j in range(3):
            for ho in range(2):
                sg = 1 if ho == 0 else -1
                for hi in range(2):
                    C[i, j, 2 * ho:2 * ho + 2, 2 * hi:2 * hi + 2] = sg * R[i].conj().T @ Y[j, hi, :, :, ho]
    return C / net["s"]


def check(net, r):
    """does the solve above undo H?"""
    N = net["N"]
    P, W = cl.bare(net), sp.kron(cl.tie(net, r), sp.identity(2))
    rng = np.random.default_rng(1)
    u, v = (rng.standard_normal((2, 2 * N)) + 1j * rng.standard_normal((2, 2 * N)))
    e = cl.even(net)
    Z = np.zeros((2 * N, 2))
    Z[0::2, 0] = Z[1::2, 1] = e
    u, v = u - Z @ (Z.T @ u), v - Z @ (Z.T @ v)
    f, g = P @ u + W @ v, W @ u - P @ v
    Q, lu = factor(net, r, tiny=1e-9)
    q, p = lu.solve(f + 1j * g), lu.solve(f - 1j * g, trans="H")
    q, p = q - Z @ (Z.T @ q), p - Z @ (Z.T @ p)
    return float(max(np.abs((q + p) / 2 - u).max(), np.abs((p - q) / 2j - v).max()))


def waves(kh):
    """the two kinds of electron wave with a level above nought: half 1 with its spin along the way, half 2 with it against"""
    th, ph = np.arccos(np.clip(kh[..., 2], -1, 1)), np.arctan2(kh[..., 1], kh[..., 0])
    up = np.stack([np.cos(th / 2) + 0j, np.exp(1j * ph) * np.sin(th / 2)], -1)
    dn = np.stack([-np.exp(-1j * ph) * np.sin(th / 2), np.cos(th / 2) + 0j], -1)
    c = np.zeros(kh.shape[:-1] + (2, 4), complex)
    c[..., 0, :2] = up
    c[..., 1, 2:] = dn
    return c


def fog(Cs, N):
    """w0 from many boxes: their C less the mean over boxes, seen by 4000 pairs of directions"""
    rng = np.random.default_rng(3)
    k, q = rng.standard_normal((2, 4000, 3))
    k /= np.linalg.norm(k, axis=1)[:, None]
    q /= np.linalg.norm(q, axis=1)[:, None]
    D = Cs - Cs.mean(0)
    amp = np.einsum("pi,pj,pxs,bijst,pyt->bpxy", q, k, waves(q).conj(), D, waves(k), optimize=True)
    per = 6 * N * (np.abs(amp) ** 2).sum(2).mean((1, 2)) * len(Cs) / (len(Cs) - 1)
    return float(per.mean()), float(per.std(ddof=1) / np.sqrt(len(Cs)))


def levels(net, r, kh, ks, m=0.0):
    k = kh * ks / net["s"]
    Q, lu = factor(net, r, k=k, m=m)
    rng = np.random.default_rng(5)
    N = net["N"]
    e = cl.even(net)
    V = np.zeros((2 * N, 4), complex)
    V[0::2, 0] = V[1::2, 1] = e
    V[:, 2:] = rng.standard_normal((2 * N, 2)) * 1e-3
    for _ in range(12):
        V = np.linalg.qr(lu.solve(lu.solve(V, trans="H")))[0]
    w = np.linalg.eigvalsh(np.conj((Q @ V)).T @ (Q @ V))
    return np.sqrt(w[:2]) * net["s"]


def job(a):
    kind, n, seed = a
    net = cl.make(n, seed, kind)
    out = dict(kind=kind, n=n, seed=seed, N=net["N"], C=[], b=[], pull=[])
    for r in RS:
        out["C"].append(second(net, r))
        row = []
        for kh in (AXES if r == 1.0 else AXES[FEW]):
            e = levels(net, r, kh, 0.1).mean() / 0.1
            row.append((1 - e ** 2) / 0.1 ** 2)
        out["b"].append(row)
        ks, ms = 0.02, 0.01
        e = (levels(net, r, AXES[0], ks, m=ms / net["s"]) ** 2).mean()
        out["pull"].append((e - ms ** 2 - ks ** 2 * (1 - row[0] * ks ** 2)) / (ks ** 2 * ms))
    return out


if __name__ == "__main__":
    t = time.time()
    for kind in ("ports", "foam"):
        print("undoes H to", check(cl.make(64, 0, kind), 1.0))
    PLAN = dict(ports={64: 24, 125: 16, 216: 8}, foam={64: 48, 125: 32, 216: 24, 343: 12})
    jobs = [(kind, n, s) for kind in PLAN for n in PLAN[kind] for s in range(PLAN[kind][n])]
    jobs.sort(key=lambda j: -j[1] * (6 if j[0] == "ports" else 1))
    with Pool(4) as p:
        got = p.map(job, jobs, chunksize=1)
    out = dict(r=RS)
    for kind in PLAN:
        for n in PLAN[kind]:
            g = [x for x in got if x["kind"] == kind and x["n"] == n]
            N = np.mean([x["N"] for x in g])
            rec = dict(nets=len(g), voxels=float(N), w0=[], w0_pm=[], b=[], b_pm=[], uneven=[], pull=[], pull_pm=[])
            for c, r in enumerate(RS):
                w, e = fog(np.array([x["C"][c] for x in g]), N)
                b = np.array([x["b"][c] for x in g])
                name = KIND if r == 1.0 else KIND[FEW]
                by = [b[:, name == q].mean() for q in ("edge", "face", "body")]
                b = np.stack([b[:, name == q].mean(1) for q in ("edge", "face", "body")], 1) @ np.array([10, 16, 9]) / 35
                pl = np.array([x["pull"][c] for x in g])
                rec["w0"].append(w), rec["w0_pm"].append(e)
                rec["b"].append(float(b.mean())), rec["b_pm"].append(float(b.std(ddof=1) / np.sqrt(len(g))))
                rec["uneven"].append([float(z) for z in by])
                rec["pull"].append(float(pl.mean())), rec["pull_pm"].append(float(pl.std(ddof=1) / np.sqrt(len(g))))
                print(f"{kind} {n:4d} r {r:5.2f}: w0 {w:.2e} +- {e:.0e}  b {rec['b'][-1]:+.4f} +- {rec['b_pm'][-1]:.4f}  by direction"
                      f" {by[0]:+.4f} {by[1]:+.4f} {by[2]:+.4f}  weight's pull {rec['pull'][-1]:.4f} +- {rec['pull_pm'][-1]:.4f}")
            out[f"{kind}{n}"] = rec
    json.dump(out, open(os.path.join(HERE, "out", "long.json"), "w"), indent=1)
    print(f"{time.time()-t:.0f} s")
