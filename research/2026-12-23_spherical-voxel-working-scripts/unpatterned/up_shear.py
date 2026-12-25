"""Added after the lines were worked: does a sheet at rest hold a pull along itself, or a push?

If the box is sheared a little and the sheet follows at rest, its area changes to second order by e.C.e. Under a pull the sheet runs
away along every shear for which that is less than nought, under a push along every one for which it is more. C is worked in one
step: the area's second change with the sheet carried along bodily, less what the sheet gives back by moving across itself.
Usage: up_shear.py MESHFILE... Writes shear.json. A few seconds a sheet. First it repeats the ordered sheets of up_ordered.py.
"""
import os
os.environ.setdefault("OMP_NUM_THREADS", "1")
import sys

import numpy as np

import up_common as up

r2, r6 = np.sqrt(2), np.sqrt(6)
SHEARS = [np.diag([1, -1, 0]) / r2, np.diag([-1, -1, 2]) / r6,
          np.array([[0, 1, 0], [1, 0, 0], [0, 0, 0]]) / r2, np.array([[0, 0, 1], [0, 0, 0], [1, 0, 0]]) / r2,
          np.array([[0, 0, 0], [0, 0, 1], [0, 1, 0]]) / r2]


def box(A, e):
    w, v = np.linalg.eigh(e)
    return A @ (v * np.exp(w)) @ v.T


def second_change(s, t, A, d=2e-3):
    """The five-by-five table of the area's second change, over the area, for shears that keep the box's space."""
    fc = up.faces(s, t, A)
    N, M = up.corner_normals(s, t, A, fc), up.corner_areas(s, t, A, fc)
    g, H = up.area_slopes(s, t, A, N, fc)
    S = fc[2].sum()

    def bodily(e):
        B = box(A, e)
        fb = up.faces(s, t, B)
        # the corners' ways N are ways in space; the box's shear is laid on after them
        W = N @ np.linalg.inv(A) @ B
        gb, _ = up.area_slopes(s, t, B, W, fb)
        return fb[2].sum(), gb

    plus, minus = [bodily(d * e) for e in SHEARS], [bodily(-d * e) for e in SHEARS]
    G = np.stack([(p[1] - q[1]) / (2 * d) for p, q in zip(plus, minus)], 1)
    B = np.zeros((5, 5))
    for i in range(5):
        for j in range(i + 1):
            if i == j:
                B[i, i] = (plus[i][0] + minus[i][0] - 2 * S) / d ** 2
            else:
                a, b = SHEARS[i] + SHEARS[j], SHEARS[i] - SHEARS[j]
                x = [bodily(k * d * m)[0] for m in (a, b) for k in (1, -1)]
                B[i, j] = B[j, i] = (x[0] + x[1] - x[2] - x[3]) / (4 * d ** 2)
    # the sheet's own answer, its three bodily moves left out
    C = N * M[:, None]
    K = (H + 1e-7 * up.sp.diags(M)).tocsc()
    lu = up.factor(K)
    X, Y = lu.solve(G), lu.solve(C)
    X -= Y @ np.linalg.solve(C.T @ Y, C.T @ X)
    miss = float(abs(K @ X - G + C @ np.linalg.lstsq(C, G - K @ X, rcond=None)[0]).max() / abs(G).max())
    T = (B - G.T @ X) / S
    return (T + T.T) / 2, B / S, miss


if __name__ == "__main__":
    rows = []
    for kind, m in (("four", 30), ("six", 36), ("three", 34)):
        f = up.ordered_film(kind).moved((.0123, .0271, .0377))
        s, t = up.mesh_of(f.on_grid(m))
        s = f.onto(s)
        t = up.turn_edges(s, t, f.A)
        s, _ = up.to_rest(s, t, f.A)
        T, B, miss = second_change(s, t, f.A)
        rows.append(dict(sheet=kind, table=T, own=np.linalg.eigvalsh(T), bodily=np.linalg.eigvalsh(B), miss=miss))
        print(kind, "ports: along a side %.3f, along the diagonal %.3f" % (1.5 * np.mean(np.diag(T)[:2]), 1.5 * np.mean(np.linalg.eigvalsh(T[2:, 2:]))),
              "all five", np.round(rows[-1]["own"], 3), "miss %.0e" % miss, flush=True)
    for p in sys.argv[1:]:
        z = np.load(p)
        T, B, miss = second_change(z["s"], z["t"], np.eye(3))
        rows.append(dict(sheet=os.path.basename(p)[:-4], voxels=float(z["voxels"]), table=T, own=np.linalg.eigvalsh(T), bodily=np.linalg.eigvalsh(B), miss=miss))
        print(rows[-1]["sheet"], np.round(rows[-1]["own"], 2), "bodily", np.round(rows[-1]["bodily"], 2), "miss %.0e" % miss, flush=True)
    up.save("shear.json", rows)
