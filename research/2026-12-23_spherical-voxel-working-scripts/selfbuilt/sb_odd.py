"""Must every voxel have the same number of places? Line Q2262. A block of voxels in which one has a place more, or less, at the far end, where the left half sits.
A small twist across the block; the lowest levels over the twist are the speeds of the two light halves. The odd place has no partner next door, and there are two ways
to count its own tie: the walls' tie sees only differences between a place and the same place next door, so it has none ("by difference"), or it keeps the whole tie
of a place in the open, three times TIE ("whole"). Both are run.
Writes out/odd.json."""
import json
import os

for v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS"):
    os.environ.setdefault(v, "1")
from multiprocessing import Pool                                                                              # noqa: E402

import numpy as np                                                                                            # noqa: E402
import scipy.sparse as sp                                                                                     # noqa: E402
from scipy.sparse.linalg import eigsh                                                                         # noqa: E402

import sb_row as sb                                                                                           # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
SIG = [np.array([[0, 1], [1, 0]], complex), np.array([[0, -1j], [1j, 0]]), np.diag([1, -1]).astype(complex)]
ONE = np.eye(2)


def block(L, N, odd, by, twist, own):
    vox = list(np.ndindex(L, L, L))
    count = {v: N + (by if v in odd else 0) for v in vox}
    at = {}
    for v in vox:
        for n in range(count[v]):
            for h in (0, 1):                                                  # 0 left, 1 right
                at[v, n, h] = len(at)
    I, J, X = [], [], []

    def put(i, j, m):
        for p in (0, 1):
            for q in (0, 1):
                if m[p, q] != 0:
                    I.append(2 * i + p)
                    J.append(2 * j + q)
                    X.append(m[p, q])

    for v in vox:
        for n in range(count[v]):
            l, r = at[v, n, 0], at[v, n, 1]
            for ax in range(3):
                for step in (1, -1):
                    u = list(v)
                    u[ax] = (u[ax] + step) % L
                    u = tuple(u)
                    there = n < count[u]
                    if there or own == "whole":
                        put(l, r, sb.TIE / 2 * ONE)
                        put(r, l, sb.TIE / 2 * ONE)
                    if there:
                        turn = np.exp(1j * twist[ax] * step / L)              # the twist, spread evenly over the walls
                        lu, ru = at[u, n, 0], at[u, n, 1]
                        put(l, lu, step * turn / 2j * SIG[ax])
                        put(r, ru, -step * turn / 2j * SIG[ax])
                        put(l, ru, -sb.TIE / 2 * turn * ONE)
                        put(r, lu, -sb.TIE / 2 * turn * ONE)
            if n + 1 < count[v]:
                l2, r2 = at[v, n + 1, 0], at[v, n + 1, 1]
                for i, j, m in ((l, r2, sb.A), (r, l2, sb.B)):
                    put(i, j, -m * ONE)
                    put(j, i, -m * ONE)
    M = 2 * len(at)
    H = sp.csc_matrix((X, (I, J)), shape=(M, M))
    assert abs(H - H.conj().T).max() < 1e-12
    return H


def speeds(job):
    """Levels above nought over the twist, least first: the slowed half, the other half"""
    L, N, by, own, way, theta = job
    way = np.array(way) / np.linalg.norm(way)
    H = block(L, N, {(0, 0, 0)} if by else set(), by, theta * way, own)
    e = np.sort(eigsh(H, k=8, sigma=1e-4, which="LM", return_eigenvectors=False))
    return job, [float(x * L / theta) for x in e if x > 0][:4]


def main():
    out = {}
    jobs = [(L, 11, by, own, way, 0.1) for L in (3, 4, 5, 6) for by, own in ((0, "by difference"), (1, "by difference"), (1, "whole"), (-1, "by difference"), (-1, "whole"))
            for way in ((1, 0, 0), (1, 1, 1)) if L < 5 or (way == (1, 0, 0) and by >= 0)]
    with Pool(4) as p:
        for (L, N, by, own, way, theta), s in p.imap_unordered(speeds, jobs):
            lost = (1 / min(s) - 1) * L**3 if by else 0.0
            out[f"{L}^3, {by:+d} place, {own}, {way}"] = dict(speeds=s, counts_as=lost)
            print(f"{L}^3 voxels, one with {by:+d} place, own tie {own:13s} {way}: the halves run at {s[0]:.5f} and {s[1]:.5f} of c; the odd voxel weighs like {lost:.3f} more", flush=True)
    json.dump(out, open(os.path.join(HERE, "out", "odd.json"), "w"), indent=1)


if __name__ == "__main__":
    main()
