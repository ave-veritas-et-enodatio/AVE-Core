"""Second ways, by other methods than the first.

electron MESHFILE...   the electron's levels on sheets at rest, worked with straight-sided triangles in place of waves of open space,
                       on the sheet's own triangles and on ones of half the size
direct SEED...         the two ways of laying the electron's rate out in waves, by itself and by its square, on boxes of about ten voxels
                       as they fell, where the square closes in as well
fallen GRID SEED...    the same on small sheets as they fell, with the sheet's own bend at the middle of each triangle
walk SEED...           light's settled store on small sheets as they fell, from how far random walkers get along the sheet
mesh SEED...           the same store on a mesh with half the spacing
Writes second_PART.json. Each case takes a minute or less.
"""
import os
os.environ.setdefault("OMP_NUM_THREADS", "1")
import sys

import numpy as np
import scipy.sparse as sp
import scipy.sparse.linalg as sl

import up_common as up
from up_light import KINDS, fallen


def electron_on_triangles(s, t, A, R, many=28, bend=None, u=None):
    """The mean square of the electron's rate, bend - i spin.(n x slope), for spins given at the corners and even in between."""
    e, flat, ar = up.faces(s, t, A)
    u = flat if u is None else u
    m = len(s)
    v = np.cross(u[:, None], np.cross(u[:, None], e) / (2 * ar)[:, None, None])       # n x slope of each corner's hat
    a = -1j * np.einsum("tai,ipq->tapq", v, up.SIGMA)
    K = np.einsum("t,tarp,tbrq->tapbq", ar, a.conj(), a)
    if bend is not None:
        one = np.eye(2)
        K = (K + np.einsum("t,tbpq,a->tapbq", ar / 3 * bend, a, np.ones(3)) + np.einsum("t,taqp,b->tapbq", ar / 3 * bend, a.conj(), np.ones(3))
             + np.einsum("t,ab,pq->tapbq", ar / 12 * bend ** 2, np.ones((3, 3)) + np.eye(3), one))
    K = K.reshape(len(t), 6, 6)
    dof = (2 * t[:, :, None] + np.arange(2)).reshape(len(t), 6)
    I, J = np.repeat(dof, 6, axis=1).ravel(), np.tile(dof, (1, 6)).ravel()
    K = sp.csr_matrix((K.ravel(), (I, J)), shape=(2 * m, 2 * m)).tocsc()
    W = np.einsum("t,ab->tab", ar / 12, np.ones((3, 3)) + np.eye(3))
    M = sp.csr_matrix((W.ravel(), (np.repeat(t, 3, axis=1).ravel(), np.tile(t, (1, 3)).ravel())), shape=(m, m))
    M = sp.kron(M, sp.eye(2)).tocsc()
    shift = -.02 / R ** 2
    lu = up.factor(K - shift * M)
    lev = sl.eigsh(K, k=many, M=M, sigma=shift, OPinv=sl.LinearOperator(K.shape, lu.solve, dtype=complex), return_eigenvectors=False)
    return np.sqrt(np.clip(np.sort(lev), 0, None)) * R


def halved(s, t, A):
    """Each triangle cut into four. The new corners lie on the bent line that fits the sheet's direction at both ends."""
    N = up.corner_normals(s, t, A)
    ends = np.sort(np.concatenate([t[:, [0, 1]], t[:, [1, 2]], t[:, [2, 0]]]), axis=1)
    pairs, which = np.unique(ends, axis=0, return_inverse=True)
    a, b = pairs.T
    way = up.wrap(s[b] - s[a]) @ A
    along = lambda i: way - (way * N[i]).sum(1)[:, None] * N[i]
    mid = s[a] + (way / 2 + (along(a) - along(b)) / 8) @ np.linalg.inv(A)
    x, y, z = (len(s) + which.reshape(3, -1))
    p, q, r = t.T
    return np.concatenate([s, mid % 1]), np.concatenate([np.stack(c, 1) for c in ((p, x, z), (x, q, y), (z, y, r), (x, y, z))])


def walkers(f, h, many=8000, steps=3000, seed=0):
    """Random walkers held to the sheet: their mean square way, along each pair of directions, over twice the time, is the
    settled store over the area (in units of the walkers' own speed of spreading)."""
    g = np.random.default_rng(seed)
    s, t = up.mesh_of(f.on_grid(40))
    ar = up.faces(s, t, f.A)[2]
    k = g.choice(len(t), many, p=ar / ar.sum())
    x = f.onto(s[t[k, 0]], 6)
    way = np.zeros((many, 3))
    marks, ways = [], []
    for i in range(1, steps + 1):
        _, sl_, _ = slope_only(f, x)
        n = sl_ / np.linalg.norm(sl_, axis=1)[:, None]
        d = g.normal(size=(many, 3)) * h
        d -= (d * n).sum(1)[:, None] * n
        y = x + d
        for _ in range(2):
            v, q, _ = slope_only(f, y)
            y = y - (v / (q ** 2).sum(1))[:, None] * q
        way += y - x
        x = y % 1
        if i % (steps // 6) == 0:
            marks.append(i)
            ways.append(way.T @ way / many)
    return marks, ways


def slope_only(f, s):
    e = np.exp(2j * np.pi * s @ f.n.T) * f.a
    return e.real.sum(1) - f.cut, -(e.imag @ f.q), None


if __name__ == "__main__":
    part, rows = sys.argv[1], []
    if part == "electron":
        for p in sys.argv[2:]:
            z = np.load(p)
            N = float(z["voxels"])
            R = .5 * N ** (-1 / 3)
            s, t = z["s"], z["t"]
            for cut in ("own triangles", "halved"):
                lev = electron_on_triangles(s, t, np.eye(3), R)
                rows.append(dict(sheet=os.path.basename(p), triangles=cut, voxels=N, levels=lev, first=2 / 3 * 2 * np.pi * R))
                print(rows[-1]["sheet"], cut, np.round(lev[:4], 4), np.round(lev[[4, 27]] / rows[-1]["first"], 3), flush=True)
                if cut == "own triangles":
                    s, t = halved(s, t, np.eye(3))
    if part == "direct":
        for seed in map(int, sys.argv[2:]):
            f = up.random_film(2.0, seed, .2)
            s, t = up.mesh_of(f.on_grid(30))
            s = f.onto(s)
            N = -up.handles(s, t)[0] / 2
            R = .5 * N ** (-1 / 3)
            X, n, w, bend = up.on_film(f, s, t)
            r = dict(seed=seed, voxels=N, mean_bend=float(w @ bend / w.sum() * R))
            r["itself"] = {c: up.electron_direct(X, n, w, bend, f.A, R, cap=c)[3]["levels"] for c in (3, 4, 5, 6)}
            r["square"] = {c: up.electron(X, n, w, bend, f.A, R, cap=c, many=2)[0] for c in (4, 6, 8, 9)}
            rows.append(r)
            print(seed, "voxels", N, "mean bend %.4f" % r["mean_bend"], "by itself", {c: np.round(v, 4).tolist() for c, v in r["itself"].items()},
                  "by the square", {c: np.round(v, 4).tolist() for c, v in r["square"].items()}, flush=True)
    if part == "fallen":
        m = int(sys.argv[2])
        for seed in map(int, sys.argv[3:]):
            f, s, t = fallen("small", seed, m)
            N = -up.handles(s, t)[0] / 2
            R = .5 * N ** (-1 / 3)
            t = up.turn_edges(s, t, f.A)
            X, n, w, bend = up.on_film(f, s, t)
            sign = np.sign((n * up.faces(s, t, f.A)[1]).sum(1).sum())
            lev = electron_on_triangles(s, t, f.A, R, many=16, bend=bend * sign)
            rows.append(dict(seed=seed, grid=m, voxels=N, levels=lev, mean_bend=float(w @ bend / w.sum() * R), first=2 / 3 * 2 * np.pi * R))
            print(seed, "grid", m, "lowest", np.round(lev[:4], 4), "mean bend %.4f" % rows[-1]["mean_bend"], "next", np.round(lev[[4, 15]] / rows[-1]["first"], 3), flush=True)
        part = "fallen_%d" % m
    if part == "mesh":
        for seed in map(int, sys.argv[2:]):
            f = up.random_film(3.1, seed, .12)
            r = {}
            for m in (40, 80):
                s, t = up.mesh_of(f.on_grid(m))
                s = f.onto(s)
                M3, raw, M12, _ = up.stores(s, t, f.A)
                N = -up.handles(s, t)[0] / 2
                r[m] = dict(store=M3, g=float(up.cloudiness(M12, N)[0]), voxels=N, over=float(np.trace(M3) / np.trace(raw)))
            rows.append(dict(seed=seed, coarse=r[40], fine=r[80]))
            print(seed, [(r[m]["voxels"], round(r[m]["g"], 4), round(r[m]["over"], 4)) for m in r], flush=True)
    if part == "walk":
        for seed in map(int, sys.argv[2:]):
            f, s, t = fallen("small", seed)
            N = -up.handles(s, t)[0] / 2
            R = .5 * N ** (-1 / 3)
            M3, raw, _, _ = up.stores(s, t, f.A)
            S = up.faces(s, t, f.A)[2].sum()
            h = .12 * R
            marks, ways = walkers(f, h, seed=seed)
            D = (ways[-1] - ways[1]) / (marks[-1] - marks[1]) / h ** 2
            rows.append(dict(seed=seed, walk=D, store_over_area=M3 / S, pull_over_area=raw / S))
            print(seed, "walk", np.round(np.diag(D), 4), "store/area", np.round(np.diag(M3 / S), 4), "pull/area", np.round(np.diag(raw / S), 4), flush=True)
    up.save("second_%s.json" % part, rows)
