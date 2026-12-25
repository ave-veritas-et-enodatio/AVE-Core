"""Walls that are not thin (Q1921): solid cubes at one potential each, spacing 1, walls of thickness t between them.

Two steady problems round one cube. Across: every cube at one potential in an even electric field. Along: no magnetic
field gets into a cube, so the lines run round it. Both are one equation (what flows in flows out) on an eighth of the
box, on a grid that is fine near the cube's faces and edges. The product of the two answers is the square of the index.
"""
import sys
import time
from multiprocessing import Pool
from fc_lib import save
import numpy as np
import scipy.sparse as sp
import scipy.sparse.linalg as spla


def grid(t, n):
    """Cell edges from the cube's middle (0) to the wall's middle (1/2), finest at the cube's face b/2 = (1-t)/2."""
    b = (1 - t) / 2
    x = np.linspace(0, 1, n + 1)
    inner = b * (1 - (1 - x) ** 2.5)                              # crowds toward the face from inside
    m = max(6, n // 2)
    y = np.linspace(0, 1, m + 1)
    outer = b + (t / 2) * y ** 1.7                                # and from outside
    return np.r_[inner, outer[1:]], n


def solve(t, n, cube):
    """'conductor': the cube is at one potential. 'keeps out': nothing flows into the cube. Unit fall over the half box."""
    e, nb = grid(t, n)
    h = np.diff(e)
    N = len(h)
    c = (e[1:] + e[:-1]) / 2
    solid = np.zeros((N, N, N), bool)
    solid[:nb, :nb, :nb] = True
    num = -np.ones((N, N, N), int)
    free = ~solid
    num[free] = np.arange(free.sum())
    M = free.sum()
    rows, cols, vals = [], [], []
    diag, rhs = np.zeros(M), np.zeros(M)
    A = [h[None, :, None] * h[None, None, :], h[:, None, None] * h[None, None, :], h[:, None, None] * h[None, :, None]]
    for ax in range(3):
        area = np.broadcast_to(A[ax], (N, N, N))
        lo = [slice(None)] * 3
        hi = [slice(None)] * 3
        lo[ax], hi[ax] = slice(0, N - 1), slice(1, N)
        shp = [1, 1, 1]
        shp[ax] = N - 1
        g = area[tuple(lo)] / np.diff(c).reshape(shp)
        a, b = num[tuple(lo)], num[tuple(hi)]
        both = (a >= 0) & (b >= 0)
        i, j, w = a[both], b[both], g[both]
        rows += [i, j]
        cols += [j, i]
        vals += [-w, -w]
        np.add.at(diag, i, w)
        np.add.at(diag, j, w)
        if cube == 'conductor':                                   # cube at the potential of the plane x = 0, which is 0
            face = (a < 0) & (b >= 0)
            half = np.broadcast_to((h[1:] / 2).reshape(shp), a.shape)[face]
            np.add.at(diag, b[face], area[tuple(hi)][face] / half)
    # planes across the field: x = 0 at potential 0, x = 1/2 at 1
    n0, g0 = num[0], A[0][0] / (h[0] / 2)
    k = n0 >= 0
    np.add.at(diag, n0[k], g0[k])
    n1, g1 = num[-1], A[0][0] / (h[-1] / 2)
    np.add.at(diag, n1.ravel(), g1.ravel())
    np.add.at(rhs, n1.ravel(), g1.ravel())
    K = sp.csr_matrix((np.r_[np.concatenate(vals), diag],
                       (np.r_[np.concatenate(rows), np.arange(M)], np.r_[np.concatenate(cols), np.arange(M)])), shape=(M, M))
    x = spla.splu(K.tocsc(), permc_spec='MMD_AT_PLUS_A', diag_pivot_thresh=0.0, options=dict(SymmetricMode=True)).solve(rhs)
    flow = (g1 * (1 - x[n1])).sum()                               # through the plane at the wall's middle
    return flow * 0.5 / 0.25                                      # length 1/2, face 1/2 by 1/2, fall 1


def one(job):
    t, n = job
    return t, n, solve(t, n, 'conductor'), solve(t, n, 'keeps out')


if __name__ == '__main__':
    t0 = time.time()
    ts = [0.01, 0.02, 0.05, 0.1, 0.2, 0.3, 0.5, 0.7]
    with Pool(int(sys.argv[1]) if len(sys.argv) > 1 else 4) as p:
        got = p.map(one, [(t, n) for n in (20, 14, 10) for t in ts], chunksize=1)
    rows = []
    for t in ts:
        r = {n: (e, m) for tt, n, e, m in got if tt == t}
        f = (1 - t) ** 3
        shells = 2 * (1 + 2 * f) / (2 + f)
        rows.append(dict(t=t, share_of_space=f, eps=r[20][0], mu=r[20][1], square=r[20][0] * r[20][1], coarser=r[14][0] * r[14][1],
                         coarsest=r[10][0] * r[10][1], round_shells=shells,
                         own_speed=float(np.sqrt(r[20][0] * r[20][1])), own_ohms=float(np.sqrt(r[20][0] / r[20][1]))))
        print({k: round(float(v), 4) for k, v in rows[-1].items()})
    save('thick', rows)
    print(round(time.time() - t0, 1), 's')
