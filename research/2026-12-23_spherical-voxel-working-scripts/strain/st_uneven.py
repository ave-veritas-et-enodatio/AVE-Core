"""Q2707 to Q2711: what the strain does on bubbles that stand still, from box to box. Usage: st_uneven.py n drawings [r] . Writes out/uneven_<n>_<r>.json.

For each drawing: the push on the weight, on the level of one half against the other, and on the step (3 x 3), per e^2, each also from the steady part alone; the same weight and
level push voxel by voxel, seen by the box's six longest waves (a second way for the scatter); and how far the strain's pattern in the step makes up for the bare one."""
import json
import os
import sys
import time
from multiprocessing import Pool

import st_box as sb
import numpy as np


def pattern(box, r, k=0.1):
    """second way, and the evening-out: the strain on the even wave, voxel by voxel"""
    N = box["N"]
    e = np.sqrt(box["room"] / box["room"].sum())
    Q = sb.even(box)
    J, E, U = sb.levels(box, r)
    d = sb.dressed(box, J, E, U, Q, 4, True)
    P = (d["steady on Q"] + d["link on Q"] + d["moving on Q"]).reshape(N, 4, 4)
    Tx, Tz = np.kron(sb.TX, np.eye(2)), np.kron(sb.TZ, np.eye(2))
    loc = {n: np.einsum("st,ist->i", T.conj(), P) / 4 for n, T in (("weight", Tx), ("level", Tz))}                    # times e gives the mean over the box
    g = 2 * np.pi / box["side"] * np.array([[1, 0, 0], [0, 1, 0], [0, 0, 1]])
    wave = np.exp(-1j * box["x"] @ g.T) * e[:, None]
    long = {n: [float(abs(z) ** 2) for z in wave.T @ v] for n, v in loc.items()}                                     # |<wave|push|even>|^2
    # the step: the strain and the bare net on a wave with a small twist; what each leaves over at a voxel
    n = box["dir"]
    T = np.zeros((N, 3, 3))
    t = 0.5 * np.einsum("c,ci,cj->cij", box["area"] * box["gap"], n, n)
    np.add.at(T, box["a"], t)
    np.add.at(T, box["b"], t)
    T = T / box["room"][:, None, None] - np.eye(3)
    D = np.zeros((N, 3, 3))
    Ts = [np.kron(sb.TZ, s) for s in sb.SIG]
    for j in range(3):
        got = []
        for sg in (1, -1):
            kk = np.zeros(3)
            kk[j] = sg * k
            JJ, EE, UU = sb.levels(box, r, kk)
            dd = sb.dressed(box, JJ, EE, UU, Q, 0, True)
            got.append((dd["steady on Q"] + dd["link on Q"] + dd["moving on Q"]).reshape(N, 4, 4))
        X = (got[0] - got[1]) / 2 / k
        for i in range(3):
            D[:, i, j] = (np.einsum("st,nst->n", Ts[i].conj(), X) / 4).real / e
    w = box["room"] / box["room"].sum()
    Dq = np.einsum("nq,nij->qij", wave * e[:, None], D)                                                              # the same second way for the step
    iso = np.trace(Dq, axis1=1, axis2=2) / 3
    dev = (Dq + Dq.transpose(0, 2, 1)) / 2 - iso[:, None, None] * np.eye(3)
    long["step_even"], long["step_uneven"] = (abs(iso) ** 2).tolist(), ((abs(dev) ** 2).sum((1, 2)) / 5).tolist()
    D0 = D - np.einsum("n,nij->ij", w, D)
    tt, td, dd2 = (np.einsum("n,nij,nij->", w, a, b) for a, b in ((T, T), (T, D0), (D0, D0)))
    return dict(long=long, bare2=float(tt), cross=float(td), strain2=float(dd2))


def job(a):
    n, seed, r, more = a
    box = sb.bubbles(n, seed)
    x = sb.push(box, r)
    out = {k: (v.tolist() if hasattr(v, "tolist") else v) for k, v in x.items()}
    if more:
        out.update(pattern(box, r))
    v = box["volt"]
    own, a_, b_ = np.diag(v), box["a"], box["b"]
    big = box["area"]
    lam = 0.5 * (own[a_] + own[b_] - 2 * v[a_, b_])
    hop = 0.5 * box["area"] / np.sqrt(box["room"][a_] * box["room"][b_])
    out.update(volt=float(own.mean()), volt_scatter=float(own.std()), side=box["side"], walls=2 * len(a_) / n, save=float(lam.mean()), save_by_area=float((big * lam).sum() / big.sum()),
               hop=float(hop.mean()), hop_by_area=float((big * hop).sum() / big.sum()), next=float((big * v[a_, b_] / 2 * (1 / own[a_] + 1 / own[b_])).sum() / big.sum()), next_diff=float((big * (0.5 * (own[a_] + own[b_]) - v[a_, b_])).sum() / big.sum()))
    return out


if __name__ == "__main__":
    t = time.time()
    n, many = int(sys.argv[1]), int(sys.argv[2])
    r = float(sys.argv[3]) if len(sys.argv) > 3 else 1.0
    more = len(sys.argv) < 5
    with Pool(4) as p:
        got = p.map(job, [(n, s, r, more) for s in range(many)], chunksize=1)
    E2 = sb.E2
    root = np.sqrt(n)
    f = lambda k: E2 * np.array([g[k] for g in got])
    rec = dict(n=n, r=r, drawings=many)
    for k in ("weight", "weight_steady", "level", "level_steady"):
        v = f(k)
        rec[k] = dict(mean=float(v.mean()), a_voxel=float(v.std(ddof=1) * root), pm=float(v.std(ddof=1) * root / np.sqrt(2 * (many - 1))))
        print(f"n {n} r {r} {k:14s} mean {rec[k]['mean']:+.6f}  scatter times root n {rec[k]['a_voxel']:.3e} +- {rec[k]['pm']:.0e} beats a voxel")
    if more:
        rec["second_way"] = {}
        for k in ("weight", "level", "step_even", "step_uneven"):
            z = E2 ** 2 * np.array([g["long"][k] for g in got])
            v = rec["second_way"][k] = [float(np.sqrt(n * z.mean())), float(np.sqrt(n) * z.std(ddof=1) / np.sqrt(z.size) / 2 / np.sqrt(z.mean()))]
            print(f"    second way, the box's longest waves: {k} {v[0]:.3e} +- {v[1]:.0e}")
        tt, td, dd = (np.array([g[k] for g in got]) for k in ("bare2", "cross", "strain2"))
        rec["evens_out"] = dict(share=float(-E2 * td.sum() / tt.sum()), pm=float(E2 * (td / tt).std(ddof=1) / np.sqrt(many)), bare=float(np.sqrt(tt.mean())), strain=float(E2 * np.sqrt(dd.mean())), like=float(td.sum() / np.sqrt(tt.sum() * dd.sum())))
        print("    evens out", rec["evens_out"])
    for k in ("step", "step_steady"):
        s = np.array([g[k] for g in got]) * E2
        iso = np.trace(s, axis1=1, axis2=2) / 3
        sym = (s + s.transpose(0, 2, 1)) / 2 - iso[:, None, None] * np.eye(3)
        odd = (s - s.transpose(0, 2, 1)) / 2
        rec[k] = dict(mean=float(iso.mean()), a_voxel=float(iso.std(ddof=1) * root), pm=float(iso.std(ddof=1) * root / np.sqrt(2 * (many - 1))), uneven_a_voxel=float(np.sqrt((sym ** 2).sum((1, 2)).mean() / 5) * root), odd_a_voxel=float(np.sqrt((odd ** 2).sum((1, 2)).mean() / 6) * root))
        print(f"n {n} r {r} {k:12s} {rec[k]}")
    rec["all"] = got
    json.dump(rec, open(os.path.join(sb.HERE, "out", f"uneven_{n}_{r:g}.json"), "w"))
    print(f"left over at most {max(g['left'] for g in got):.0e}, even wave off by {max(g['zero'] for g in got):.0e}, halves differ by {max(g['halves_differ'] for g in got):.0e}; {time.time()-t:.0f} s")
