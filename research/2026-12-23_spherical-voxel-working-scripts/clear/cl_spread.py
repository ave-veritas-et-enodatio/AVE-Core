"""Added after the fixed lines: does a tie that is spread over a voxel's neighbors take the weight's pull away (the lead of section 9YA)?

The tie of rule 2 is r s/2 times L, with L = area over gap times (here less there), which gives k^2 on long waves. Put on twice, L L, it reaches
the neighbors' neighbors and gives k^4, so the weight meets no k^2 in it. Nothing has to be set for that, on any net.
    twice(net, q)     q s^3/12 L^2: as strong as the plain tie at strength q for a wave with L = 6/s^2
    hop(net, g)       the plain hop P, spread as well: P + g s^2 (L P + P L)/2, which adds 2 g to the pace's -b
Looks at: slow states left within a tenth of a beat (all levels, small nets); b of E^2 = m^2 + k^2 [1 + p m s - b (ks)^2] by direction; the pull p that is
left, because the plain hop's leftovers go over short waves and back; the setting g at which b is nought; and the sizes.
Writes out/spread.json."""
import json
import os
import sys
import time
from multiprocessing import Pool

for v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS"):
    os.environ[v] = "1"
import numpy as np                                                                                            # noqa: E402
import scipy.linalg as sla                                                                                    # noqa: E402
import scipy.sparse as sp                                                                                     # noqa: E402
import scipy.sparse.linalg as spla                                                                            # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import cl_net as cl                                                                                           # noqa: E402
import cl_limits as lim                                                                                       # noqa: E402
from cl_long import AXES, FEW, KIND                                                                           # noqa: E402

QS, GS = [0.25, 0.5, 1.0, 2.0], [0.0, 0.1, 0.2]
TWO = sp.identity(2)


def parts(net, q, g, k=None, m=0.0):
    L = cl.slope(net, k)
    P = cl.bare(net, k=k)
    if g:
        LL = sp.kron(L, TWO)
        P = P + g * net["s"] ** 2 * (LL @ P + P @ LL) / 2
    return P, q * net["s"] ** 3 / 12 * (L @ L) + m * sp.identity(net["N"])


def levels(net, q, g, kh, ks, m=0.0):
    N = net["N"]
    P, W = parts(net, q, g, kh * ks / net["s"], m)
    Q = (P + 1j * sp.kron(W, TWO)).tocsc()
    lu = spla.splu(Q, permc_spec="MMD_AT_PLUS_A", diag_pivot_thresh=0.01, options=dict(SymmetricMode=True))
    V = np.zeros((2 * N, 4), complex)
    V[0::2, 0] = V[1::2, 1] = cl.even(net)
    V[:, 2:] = np.random.default_rng(5).standard_normal((2 * N, 2)) * 1e-3
    for _ in range(12):
        V = np.linalg.qr(lu.solve(lu.solve(V, trans="H")))[0]
    A = Q @ V
    return np.sqrt(np.linalg.eigvalsh(A.conj().T @ A)[:2]) * net["s"]


def pace(net, q, g):
    """b by direction, and the pull"""
    name, row = KIND[FEW], []
    for kh in AXES[FEW]:
        e = levels(net, q, g, kh, 0.1).mean() / 0.1
        row.append((1 - e ** 2) / 0.01)
    row = np.array(row)
    by = [float(row[name == x].mean()) for x in ("edge", "face", "body")]
    ks, ms = 0.02, 0.01
    e2 = (levels(net, q, g, AXES[0], ks, m=ms / net["s"]) ** 2).mean()
    return by, float((e2 - ms ** 2 - ks ** 2 * (1 - row[0] * ks ** 2)) / (ks ** 2 * ms))


def in_order(k, q, g, m=0.0):
    """the levels on four ports in good order (the net of diamond), k in units of 1/s"""
    d = np.sqrt(3) / 2
    D4 = np.array([[1, 1, 1], [1, -1, -1], [-1, 1, -1], [-1, -1, 1]]) / np.sqrt(3)
    f = np.exp(1j * d * (D4 @ k))
    hop = -0.5j * 1.5 / d * np.einsum("a,ai,ist->st", f, D4, cl.SIG)
    P = np.block([[np.zeros((2, 2)), hop], [hop.conj().T, np.zeros((2, 2))]])
    L = 1.5 / d ** 2 * np.kron(np.array([[4, -f.sum()], [-f.sum().conj(), 4]]), np.eye(2))
    P = P + g * (L @ P + P @ L) / 2
    W = q / 12 * L @ L + m * np.eye(4)
    e = np.linalg.eigvalsh(np.block([[P, W], [W, -P]]))
    return np.sort(e[e > 0])[:2]


def order(q=1.0):
    """b, the most and the least over directions, and the pull, in good order; and the cube that is left at the best setting g of the hop"""
    K = np.random.default_rng(2).standard_normal((300, 3))
    K = np.vstack([K / np.linalg.norm(K, axis=1)[:, None], np.eye(3), np.array([[1, 1, 1], [1, -1, -1]]) / np.sqrt(3), np.array([[1, 1, 0], [0, 1, 1]]) / np.sqrt(2)])
    rec = []
    for g in np.linspace(0, 0.12, 25):
        b = np.array([(1 - (in_order(kh * 0.05, q, g) ** 2).mean() / 0.05 ** 2) / 0.05 ** 2 for kh in K])
        ks, ms = 0.02, 0.01
        pull = float(((in_order(np.array([ks, 0, 0]), q, g, ms) ** 2).mean() - (in_order(np.array([ks, 0, 0]), q, g) ** 2).mean() - ms ** 2) / (ks ** 2 * ms))
        rec.append([float(g), float(b.min()), float(b.max()), pull, max(lim.side([b.min(), b.max()], pull), lim.side([b.min(), b.max()], -pull))])
    best = max(rec, key=lambda z: z[4])
    print(f"four ports in good order, tie put on twice: b from {rec[0][1]:+.4f} to {rec[0][2]:+.4f}, pull {rec[0][3]:+.5f}, a cube under {rec[0][4]:.2e} m;"
          f" with the hop spread, best at g = {best[0]:.3f}: b from {best[1]:+.4f} to {best[2]:+.4f}, {best[4]:.2e} m")
    return dict(plain=rec[0], best=best)


def job(a):
    kind, n, seed, dense = a
    net = cl.make(n, seed, kind)
    out = dict(kind=kind, n=n, N=net["N"])
    out["q"] = [pace(net, q, 0.0) for q in QS]
    out["g"] = [pace(net, 1.0, g) for g in GS[1:]]
    if dense:
        out["slow"] = []
        for q, g in ((1.0, 0.0), (1.0, 0.1), (0.25, 0.0)):
            P, W = parts(net, q, g)
            sv = np.sort(sla.svdvals(P.toarray() + 1j * np.kron(W.toarray(), np.eye(2)))) * net["s"]
            out["slow"].append([int(np.sum(sv < 0.1)), float(sv[2])])                    # 2 of them are the even wave
    return out


if __name__ == "__main__":
    t = time.time()
    PLAN = [("ports", 64, 12, True), ("ports", 125, 8, False), ("foam", 125, 16, True), ("foam", 216, 8, False)]
    jobs = [(kind, n, s, dense) for kind, n, many, dense in PLAN for s in range(many)]
    jobs.sort(key=lambda j: -j[1] * (6 if j[0] == "ports" else 1))
    with Pool(4) as p:
        got = p.map(job, jobs, chunksize=1)
    out = dict(q=QS, g=GS, order=order())
    wt = np.array([10, 16, 9]) / 35
    for kind, n, many, dense in PLAN:
        x = [z for z in got if z["kind"] == kind and z["n"] == n]
        rec = dict(nets=len(x), voxels=float(np.mean([z["N"] for z in x])))
        for what, dial in (("q", QS), ("g", GS[1:])):
            by = np.array([[z[what][c][0] for c in range(len(dial))] for z in x])                 # nets, dial, direction
            b, pl = by @ wt, np.array([[z[what][c][1] for c in range(len(dial))] for z in x])
            root = np.sqrt(len(x))
            rec["b_" + what], rec["b_pm_" + what] = b.mean(0).tolist(), (b.std(0, ddof=1) / root).tolist()
            rec["by_" + what] = by.mean(0).tolist()
            rec["pull_" + what], rec["pull_pm_" + what] = pl.mean(0).tolist(), (pl.std(0, ddof=1) / root).tolist()
            for c, d in enumerate(dial):
                print(f"{kind} {n:4d} {what} {d:4.2f}: b {rec['b_'+what][c]:+.4f} +- {rec['b_pm_'+what][c]:.4f}  by direction", np.round(rec["by_" + what][c], 4),
                      f" pull {rec['pull_'+what][c]:+.4f} +- {rec['pull_pm_'+what][c]:.4f}")
        if dense:
            rec["slow"] = [[max(z["slow"][c][0] for z in x) - 2, min(z["slow"][c][1] for z in x)] for c in range(3)]
            print(f"   levels within 0.1 beats beside the even wave, at most, and the lowest level in beats: twice at 1: {rec['slow'][0]};"
                  f" with the hop spread at 0.1: {rec['slow'][1]}; twice at 0.25: {rec['slow'][2]}")
        b0, b1 = rec["b_q"][QS.index(1.0)], rec["b_g"][0]
        g0 = 0.1 * b0 / (b0 - b1)                                                                 # b falls in a straight line with g
        pq, pg = rec["pull_q"][QS.index(1.0)], float(np.interp(g0, GS, [rec["pull_q"][QS.index(1.0)]] + rec["pull_g"]))
        rec["g_nought"] = g0
        rec["side"] = dict(plain=max(lim.side([b0], pq), lim.side([b0], -pq)),
                           set_1pc=[max(lim.side([z * b0], pg), lim.side([z * b0], -pg)) for z in (0.01, -0.01)],
                           set_1pc_no_pull=lim.side([0.01 * b0], 0.0),
                           set_1pc_noise=[max(lim.side([z * b0], pg + y), lim.side([z * b0], -pg - y)) for z in (0.01, -0.01) for y in (0.01, -0.01)])
        print(f"   b is nought at g = {g0:.4f} (from g = 0.2: {0.2*b0/(b0-rec['b_g'][1]):.4f}), pull there {pg:+.4f}; a cube under {rec['side']['plain']:.2e} m with nothing set,"
              f" {rec['side']['set_1pc'][0]:.2e} or {rec['side']['set_1pc'][1]:.2e} with g within 1 per cent, {rec['side']['set_1pc_no_pull']:.2e} if no pull were left;"
              f" with light's noise at a hundredth", [f"{z:.1e}" for z in rec["side"]["set_1pc_noise"]])
        out[f"{kind}{n}"] = rec
    json.dump(out, open(os.path.join(HERE, "out", "spread.json"), "w"), indent=1)
    print(f"{time.time()-t:.0f} s")
