"""Q2743, a third look: the push on the level in a foam without end. A box of 27 bubbles as they fell is repeated M x M x M times, wave by wave, so the net grows to
some 20,000 voxels while the pattern stays the same. If the push on the level went to nought for a long net, it would be an effect of small boxes and no push at all.
Usage: lf_cell.py [cells] . Writes out/cell.json.

Each of light's waves q of the big net is worked on one cell with a phase: a voxel's amplitude is u_i exp(i q x_i), a wall's a_l exp(i q x) with x the place of its first voxel."""
import json
import os
import sys
import time
from multiprocessing import Pool

import lf_box as lb
import numpy as np

sb, E2, fn = lb.sb, lb.E2, lb.sb.fn


def cell(n, seed):
    """the net of one cell, with the way from voxel to voxel on each wall and the three walls round each seam in order"""
    pts, side = fn.throw(n, 31000 + seed)
    raw = fn.blocks(pts, side)
    box = sb.foam(pts, side)
    vec = raw["e_vec"]
    ring = raw["ring"].T.tocsr()                                                          # seams x walls
    a, b = raw["e_ends"].T
    assert (a != b).all(), "a voxel meets itself"
    order = np.zeros((ring.shape[0], 3), int)
    for f in range(ring.shape[0]):
        w, s = ring.indices[ring.indptr[f]:ring.indptr[f + 1]], ring.data[ring.indptr[f]:ring.indptr[f + 1]]
        ik = w[s < 0][0]
        x, y = w[s > 0]
        if not (a[x] == a[ik] and b[x] == a[y] and b[y] == b[ik]):
            x, y = y, x
        assert a[x] == a[ik] and b[x] == a[y] and b[y] == b[ik] and abs(vec[x] + vec[y] - vec[ik]).max() < 1e-9
        order[f] = x, y, ik
    return dict(box, vec=vec, order=order)


def push_at(c, q, N, r=1.0):
    """what one of light's wave numbers q brings: weight (steady, link, moving) and level (steady, moving), before dividing by the number of cells"""
    n, a, b, vec, L = c["N"], c["a"], c["b"], c["vec"], len(c["a"])
    ph = np.exp(1j * vec @ q)
    still = np.allclose(q, 0)
    l = np.arange(L)
    grad = np.zeros((L, n), complex)
    np.add.at(grad, (l, a), -1)
    np.add.at(grad, (l, b), ph)
    x, y, ik = c["order"].T
    F = len(x)
    f = np.arange(F)
    curl = np.zeros((F, L), complex)
    curl[f, x] += 1
    curl[f, ik] -= 1
    curl[f, y] += ph[x]
    if not still:
        assert abs(curl @ grad).max() < 1e-9
    cap = c["cap"]
    lam, v = np.linalg.eigh(grad.conj().T @ (cap[:, None] * grad))
    keep = lam > 1e-9
    V = (v[:, keep] / lam[keep]) @ v[:, keep].conj().T
    cc = curl / np.sqrt(cap)
    w2, A = np.linalg.eigh(cc.conj().T @ (c["seam"][:, None] * cc))
    on = w2 > 1e-8
    assert on.sum() == L - n - (2 if still else 0)
    rate, A = np.sqrt(w2[on]), A[:, on] / np.sqrt(cap)[:, None]
    # the electron's net at the same wave number
    hop, tie, _, _ = lb.net(c, r)
    K, T = np.zeros((n, 2, n, 2), complex), np.zeros((n, n), complex)
    np.add.at(K.transpose(0, 2, 1, 3), (a, b), hop * ph[:, None, None])
    np.add.at(K.transpose(0, 2, 1, 3), (b, a), (hop * ph[:, None, None]).conj().transpose(0, 2, 1))
    np.add.at(T, (a, b), tie * ph)
    np.add.at(T, (b, a), tie * ph.conj())
    stay = np.zeros(n)
    np.add.at(stay, a, 0.5 * r * cap / c["room"][a])
    np.add.at(stay, b, 0.5 * r * cap / c["room"][b])
    T[np.arange(n), np.arange(n)] += stay
    m = 2 * n
    T2 = np.kron(T, np.eye(2))
    turn, step = np.eye(N)[::-1], np.zeros((N, N))
    for i in range(1, N):
        step[i, N - i] = 1
    Q = np.kron(np.eye(N), K.reshape(m, m)) + 1j * (np.kron(turn, T2) - np.kron(step, np.eye(m)))
    U, s, Wh = np.linalg.svd(Q)
    if still:
        U, s, Wh = U[:, :-2], s[:-2], Wh[:-2]
    Z = U[:m] @ Wh[:, :m]
    half, cross = ((Z + Z.conj().T) / 2).reshape(n, 2, n, 2), ((Z - Z.conj().T) / 2j).reshape(n, 2, n, 2)
    e = np.sqrt(c["room"] / c["room"].sum())
    ee = e[:, None] * e[None] * V.conj()
    out = np.zeros(5)
    out[0] = 0.5 * np.einsum("ij,isjs->", ee, cross).real / 2
    out[3] = 0.5 * np.einsum("ij,isjs->", ee, half).real / 2
    if N == 1:
        out[1] = -((abs(A) ** 2 / (2 * rate)).sum(1) * tie * e[a] * e[b]).sum()
    u, w = U.reshape(N, n, 2, -1), Wh.reshape(-1, N, n, 2)
    back = ph.conj()
    for sp in (0, 1):                                                                     # both half units; one is not enough wave by wave
        ha, hb = 1j * hop[:, :, sp] * e[b][:, None], -1j * hop.conj()[:, sp, :] * (e[a] * back)[:, None]
        ta, tb = 1j * tie * e[b], -1j * tie * e[a] * back
        uh = np.einsum("lsn,ls->nl", u[0][a].conj(), ha) + np.einsum("lsn,ls->nl", u[0][b].conj(), hb)
        wh = np.einsum("nls,ls->nl", w[:, 0][:, a], ha) + np.einsum("nls,ls->nl", w[:, 0][:, b], hb)
        ut = u[N - 1][a, sp].conj().T * ta + u[N - 1][b, sp].conj().T * tb
        wt = w[:, N - 1][:, a, sp] * ta + w[:, N - 1][:, b, sp] * tb
        al = [(uh + 1j * ut) @ A / np.sqrt(2), (ut - 1j * uh) @ A / np.sqrt(2)]
        be = [(wh - 1j * wt) @ A / np.sqrt(2), (wt + 1j * wh) @ A / np.sqrt(2)]
        g = -1 / (s[:, None] + rate[None]) / (2 * rate)
        mv = [[(g * (al[p].conj() * be[t] + be[p].conj() * al[t])).sum() for t in (0, 1)] for p in (0, 1)]
        out[2] += mv[0][1].real / 2
        out[4] += (mv[0][0] - mv[1][1]).real / 4
    return out


def grown(c, M, N):
    """the pushes on a net of M x M x M cells, per e^2"""
    g = np.array(list(np.ndindex(M, M, M)))
    other = (-g) % M
    first = np.array([tuple(p) <= tuple(o) for p, o in zip(g, other)])                    # q and -q bring the same
    out = np.zeros(5)
    for p, o in zip(g[first], other[first]):
        q = 2 * np.pi / M / c["side"] * (p - M * (p > M / 2))
        out += (1 if (p == o).all() else 2) * push_at(c, q, N)
    return out / M ** 3


def job(a):
    seed, M, N = a
    return (seed, M, N, (E2 * grown(cell(27, seed), M, N)).tolist())


if __name__ == "__main__":
    t0 = time.time()
    many = int(sys.argv[1]) if len(sys.argv) > 1 else 12
    c = cell(27, 0)
    for N in (1, 3):
        x, y = E2 * grown(c, 1, N), lb.row_push(c, N)
        print(f"one cell, {N} stages, against lf_box.py: weight {x[:3].sum():.10f} {E2*y['weight']:.10f}, level {x[3:].sum():.6e} {E2*y['level']:.6e}")
    Ms = (1, 2, 3, 4, 6, 9)
    jobs = [(s, M, 1) for M in Ms[::-1] for s in range(many)] + [(s, 4, 3) for s in range(many)]
    with Pool(4) as p:
        got = p.map(job, jobs, chunksize=1)
    lev = {(s, M, N): sum(v[3:]) for s, M, N, v in got}
    wei = {(s, M, N): sum(v[:3]) for s, M, N, v in got}
    table = {}
    for M in Ms:
        v = np.array([lev[s, M, 1] for s in range(many)])
        table[M] = dict(voxels=27 * M ** 3, rms=float(np.sqrt((v ** 2).mean())), a_voxel=float(np.sqrt((v ** 2).mean() * 27)), weight=float(np.mean([wei[s, M, 1] for s in range(many)])))
        print(f"{27*M**3:6d} voxels: push on the level (root of the mean square over {many} patterns) {table[M]['rms']:.3e}, times root 27 {table[M]['a_voxel']:.3e}; on the weight {table[M]['weight']:.5f}")
    print("pattern by pattern, in 1e-7 beats, boxes growing:")
    for s in range(many):
        print("  ", s, " ".join(f"{1e7*lev[s, M, 1]:+.2f}" for M in Ms), f"; three stages, M = 4: {1e7*lev[s, 4, 3]:+.2f}")
    json.dump(dict(table=table, all=got), open(os.path.join(lb.HERE, "out", "cell.json"), "w"), indent=1)
    print(f"{time.time()-t0:.0f} s")
