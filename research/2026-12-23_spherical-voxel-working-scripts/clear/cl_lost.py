"""Q1417: how fast an electron's wave is lost in the slow states of the bare hop.

The wave is the even one with its phase turned by k from box to box, so ks can be small on a small box. G is what the net gives back of it,
E + i eta - k - 1/G what all other levels do to it (the self-energy), and minus twice its imaginary part the width in beats:
  at E = k     an electron in flight without weight;   at E = 0   the strength C0 that a slow, heavy electron meets.
For an electron of weight m and slow speed v, the slow states lie at plus and minus root(m^2 + e^2), and the golden rule gives the rate
C0 k^2 s v/2; in hydrogen it is taken place by place, where the electron has energy to spare (r < 2 a0). Writes out/lost.json."""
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

KS = [0.05, 0.1, 0.15, 0.2, 0.3, 0.4, 0.6]
ETA = 0.02
DIRS = [np.array([1.0, 0, 0]), np.array([1.0, 1, 1]) / 3 ** 0.5]


def job(a):
    kind, n, seed = a
    net = cl.make(n, seed, kind)
    N, s = net["N"], net["s"]
    e = cl.even(net)
    Z = np.zeros((2 * N, 2))
    Z[0::2, 0] = Z[1::2, 1] = e
    rows = []
    for ks in KS:
        for kh in DIRS:
            k = kh * ks / s
            P = cl.bare(net, k=k)
            h = np.einsum("i,ist->st", kh, cl.SIG)
            w, u = np.linalg.eigh(h)
            u = u[:, 1]                                        # spin along the way: the level +k
            for E, ref in ((ks, 0), (0.0, 1)):
                lu = spla.splu(((E + 1j * ETA) / s * sp.identity(2 * N) - P).tocsc(), permc_spec="MMD_AT_PLUS_A", diag_pivot_thresh=0.01,
                               options=dict(SymmetricMode=True))
                G = Z.T @ lu.solve(Z.astype(complex))
                S = (E + 1j * ETA) * np.eye(2) - ks * h - np.linalg.inv(G) * s
                rows.append((ks, ref, float(-2 * (u.conj() @ S @ u).imag), float((u.conj() @ S @ u).real)))
    return kind, n, rows


if __name__ == "__main__":
    t = time.time()
    PLAN = [("ports", 125, 16), ("ports", 216, 16), ("foam", 125, 48), ("foam", 343, 24)]
    jobs = [(k, n, s) for k, n, c in PLAN for s in range(c)]
    jobs.sort(key=lambda j: -j[1] * (6 if j[0] == "ports" else 1))
    with Pool(4) as p:
        got = p.map(job, jobs, chunksize=1)
    out = dict(eta=ETA, ks=KS)
    # hydrogen: share of the 1s wave with energy to spare, weighed by its local speed in units of alpha c
    r = np.linspace(1e-6, 2, 200001)
    share = np.trapezoid(4 * r ** 2 * np.exp(-2 * r) * np.sqrt(2 / r - 1), r)
    out["hydrogen_share"] = float(share)
    c, alpha, a0 = 299792458.0, 7.2973525643e-3, 5.29177210544e-11
    kP = 2.3e15 / 1.973269804e-7
    for kind, n, cnt in PLAN:
        R = np.array([q for g in got if g[0] == kind and g[1] == n for q in g[2]])
        rec = dict(nets=cnt)
        for ref, name in ((0, "flight"), (1, "rest")):
            C, pm = [], []
            for ks in KS:
                x = R[(R[:, 0] == ks) & (R[:, 1] == ref), 2] / ks ** 2
                C.append(float(x.mean())), pm.append(float(x.std(ddof=1) / np.sqrt(len(x))))
            p = np.polyfit(np.log(KS[:5]), np.log(np.array(C[:5]) * np.array(KS[:5]) ** 2), 1)[0]
            rec[name] = dict(C=C, pm=pm, power=float(p))
            print(f"{kind} {n} {name}: width/(k^2 s) " + " ".join(f"{x:.2f}+-{y:.2f}" for x, y in zip(C, pm)) + f"  power {p:.2f}")
        for tag, d in (("ceiling", 3.5e-29), ("planck", 1.616255e-35)):
            s = d * 2 / np.sqrt(3)                             # as on the four-port net in good order
            rec[tag] = dict(path_at_2300TeV=float(1 / (rec["flight"]["C"][0] * kP ** 2 * s)),
                            hydrogen_s=float(1 / (rec["rest"]["C"][0] * s / a0 ** 2 * alpha * c / 2 * share)))
            print(f"   {tag}: 2.3 PeV lost in {rec[tag]['path_at_2300TeV']:.2e} m, hydrogen lasts {rec[tag]['hydrogen_s']:.3g} s = {rec[tag]['hydrogen_s']/3.15576e7:.3g} years")
        out[f"{kind}{n}"] = rec
    print("share of hydrogen's wave, weighed", share)
    json.dump(out, open(os.path.join(HERE, "out", "lost.json"), "w"), indent=1)
    print(f"{time.time()-t:.0f} s")
