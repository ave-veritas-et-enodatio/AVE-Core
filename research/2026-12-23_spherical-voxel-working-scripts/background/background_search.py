"""What holds the background: fixed line Q5. Can added contact angles of any size open the levels of simple cubic with half-turn rings?
Usage: background_search.py <folder holding cp_bloch.py> <path of hands_tests.py> <path of link_tests.py> <out json> <first seed> <number of starts>
A static search: 24 angles, one for each contact of the doubled cell of eight spheres; the least gap over the zone is made as large as it will go."""
import os
os.environ["OPENBLAS_NUM_THREADS"] = "1"
import sys, json, itertools, time
import numpy as np
CP, HT, LT, OUT = sys.argv[1:5]; S0, NS = int(sys.argv[5]), int(sys.argv[6])
sys.argv = [sys.argv[0], CP, HT, OUT]
exec(compile(open(LT).read().split("# ================================================================== simple cubic and diamond")[0], "link_definitions", "exec"), globals())
net2, offs, sign, nr, L2 = lay_sign(nets["simple cubic"], (1, 1, 1))
col = np.round(net2.B.sum(1)).astype(int) % 2; ev = np.nonzero(col == 0)[0]; od = np.nonzero(col == 1)[0]
use = np.nonzero(col[net2.hS] == 0)[0]                       # each contact once, seen from its even sphere: 24 of them
R = np.array([list(ev).index(s) for s in net2.hS[use]]); Q = np.array([list(od).index(b) for b in net2.hB[use]]); D = net2.hT[use]; sg = sign[use]
assert len(use) == 24
def hmat(th, K):
    a = sg[None, :] * np.exp(1j * (th[None, :] + K @ D.T)); h = np.zeros((len(K), 4, 4), complex)
    for j in range(24): h[:, R[j], Q[j]] += a[:, j]
    return h, a
def least(th, N=14, keep=12):
    """least gap over the zone (twice the least singular value): a grid, then a fall from its lowest places"""
    g = (np.arange(N) + 0.5) / N; K = np.stack(np.meshgrid(g, g, g, indexing="ij"), -1).reshape(-1, 3) @ net2.G
    s = np.linalg.svd(hmat(th, K)[0], compute_uv=False)[:, -1]; best = s.min()
    f = lambda k: float(np.linalg.svd(hmat(th, k[None, :])[0], compute_uv=False)[0, -1])
    for i in np.argsort(s)[:keep]:
        r = minimize(f, K[i], method="Nelder-Mead", options=dict(initial_simplex=K[i] + 0.1 * np.vstack([np.zeros(3), np.eye(3)]), xatol=1e-9, fatol=1e-12, maxfev=500)); best = min(best, r.fun)
    return float(2 * best)
def climb(th, rng, steps=350, n=6):
    m = np.zeros(24); v = np.zeros(24)
    for t in range(1, steps + 1):
        g = (np.arange(n)) / n; K = (np.stack(np.meshgrid(g, g, g, indexing="ij"), -1).reshape(-1, 3) + rng.random(3) / n) @ net2.G
        h, a = hmat(th, K); U, s, Vh = np.linalg.svd(h); beta = 10 + 60 * t / steps
        w = np.exp(-beta * (s[:, -1] - s[:, -1].min())); w /= w.sum()
        # d sigma = Re( conj(u_r) * i a_j * v_q ) for the contact j that joins r and q
        gr = np.einsum("k,kj->j", w, (np.conj(U[:, :, -1])[:, R] * 1j * a * np.conj(Vh[:, -1, :])[:, Q]).real)
        m = 0.9 * m + 0.1 * gr; v = 0.99 * v + 0.01 * gr ** 2
        th = th + (0.12 * (1 - 0.8 * t / steps)) * (m / (1 - 0.9 ** t)) / (np.sqrt(v / (1 - 0.99 ** t)) + 1e-9)
    return th
def rings_of(th):
    """sum of the angles round every square of the doubled cell, the half turn included, in turns"""
    ang = {}
    for j, h in enumerate(use):
        p = tuple(np.round(net2.B[net2.hS[h]]).astype(int)); q = tuple(np.round(net2.B[net2.hS[h]] + net2.hV[h]).astype(int))
        w = th[j] + (np.pi if sg[j] < 0 else 0); ang[(tuple(x % 2 for x in p), tuple(int(y - x) for x, y in zip(p, q)))] = w; ang[(tuple(x % 2 for x in q), tuple(int(x - y) for x, y in zip(p, q)))] = -w
    out_ = []
    E = np.eye(3, dtype=int)
    for a, b in ((0, 1), (1, 2), (2, 0)):
        for p in itertools.product((0, 1), repeat=3):
            p = np.array(p); t = 0; x = p.copy()
            for d in (E[a], E[b], -E[a], -E[b]): t += ang[(tuple(x % 2), tuple(int(z) for z in d))]; x = x + d
            out_.append(float((t / (2 * np.pi)) % 1.0))
    return out_
if __name__ == "__main__":
    # check: no added angles, the levels meet
    rows = []; log("no added angles: least gap", least(np.zeros(24)))
    for seed in range(S0, S0 + NS):
        rng = np.random.default_rng(seed); size = (0.3, 1.0, np.pi)[seed % 3]
        th = climb(rng.uniform(-size, size, 24), rng); g = least(th); rows.append(dict(seed=seed, start_size=size, gap=g, rings=rings_of(th), angles=[float(x) for x in th]))
        if (seed - S0) % 5 == 0: log(seed, size, "gap %.5f" % g)
    rows.sort(key=lambda r: -r["gap"]); json.dump(dict(rows=rows), open(OUT, "w")); log("best", [round(r["gap"], 4) for r in rows[:8]], "rings of the best", np.round(np.sort(rows[0]["rings"]), 3))
