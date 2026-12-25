"""Added after a remark from the thread of section 9PA: light's noise on the four walls of a bubble that has just come in, with whole lines.

cl_birth.py takes light as plain springs, and then its noise grows without end as the new bubble gets small. But a line on a wall is whole, and
on a wall with next to no area one line costs next to no end. So the walls stay empty and the noise goes to nought. Worked here with whole
lines n_1..n_4 (sum nought: no charge on the new bubble) on the four walls, everything around it at rest:
    H = sum_i (e^2/2) (gap/area)_i n_i^2 + sum_(i<j) (seam/ring)_ij / e^2 (1 - cos(phase_i - phase_j)),   e^2 = 4 pi/137.036
with each wall's area and gap and each ring's size from the same four ways in as in cl_birth.py. Beside it the same as plain springs.
Writes out/whole.json."""
import itertools
import json
import os
import sys

import numpy as np
import scipy.sparse as sp
import scipy.sparse.linalg as spla

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import cl_net as cl                                                                                           # noqa: E402
import cl_new as cn                                                                                           # noqa: E402

E2 = 4 * np.pi / 137.035999
PAIRS = list(itertools.combinations(range(4), 2))


def walls(pts, size, side):
    """the last bubble's walls: cost of a line on each (e^2/2 gap/area), grip of each ring (seam/ring area / e^2), its room; None if not four"""
    t, s, x = cn.cut(pts, size, side)
    new = len(pts) - 1
    w = size[t]
    a = x[:, 1:] - x[:, :1]
    cen = np.linalg.solve(a, 0.5 * ((a * a).sum(2) - (w[:, 1:] - w[:, :1]))[..., None])[..., 0] + x[:, 0]
    mine = [i for i in range(len(t)) if new in t[i]]
    if len(mine) != 4:
        return None
    # the new bubble is the block whose corners are the four points `cen`, seen from the new middle
    rel, nb = [], []
    for i in mine:
        j = list(t[i]).index(new)
        rel.append(cen[i] - x[i, j])
        nb.append({(t[i, q],) + tuple(s[i, q] - s[i, j]): x[i, q] - x[i, j] for q in range(4) if q != j})
    v = np.array(rel)
    names = sorted({k for d in nb for k in d})
    if len(names) != 4:
        return None
    far = np.array([next(d[k] for d in nb if k in d) for k in names])
    cost, grip = np.empty(4), []
    for i, k in enumerate(names):
        q = v[[c for c in range(4) if k in nb[c]]]                       # the wall to neighbor k has three of the four corners
        cost[i] = 0.5 * E2 * np.linalg.norm(far[i]) / (np.linalg.norm(np.cross(q[1] - q[0], q[2] - q[0])) / 2)
    for i, j in PAIRS:
        q = v[[c for c in range(4) if names[i] in nb[c] and names[j] in nb[c]]]
        grip.append(np.linalg.norm(q[1] - q[0]) / (np.linalg.norm(np.cross(far[i], far[j])) / 2) / E2)
    room = abs(np.linalg.det(v[1:] - v[0])) / 6
    return cost, np.array(grip), room


def whole(cost, grip):
    """the lowest level, exactly"""
    swing = 0.5 * np.sqrt(4 * grip.mean() / (2 * cost.mean()))
    M = max(1, min(int(5 * np.sqrt(swing)) + 3, int(np.sqrt(2000 / cost.min())) + 1))
    ax = np.arange(-M, M + 1)
    n = np.stack(np.meshgrid(ax, ax, ax, indexing="ij"), -1).reshape(-1, 3)
    n = np.column_stack([n, -n.sum(1)])
    n = n[np.abs(n[:, 3]) <= M]
    at = {tuple(q): i for i, q in enumerate(n)}
    rows, cols, vals = list(range(len(n))), list(range(len(n))), list(n ** 2 @ cost + grip.sum())
    for (i, j), g in zip(PAIRS, grip):
        up = n.copy()
        up[:, i] += 1
        up[:, j] -= 1
        for a, q in enumerate(map(tuple, up)):
            b = at.get(q)
            if b is not None:
                rows += [a, b]
                cols += [b, a]
                vals += [-g / 2, -g / 2]
    H = sp.csr_matrix((vals, (rows, cols)), shape=(len(n),) * 2)
    if len(n) < 400:
        return float(np.linalg.eigvalsh(H.toarray())[0])
    v0 = np.exp(-(n ** 2).sum(1) / (4 * swing + 0.3))
    return float(spla.eigsh(H, k=1, which="SA", v0=v0, tol=1e-9)[0][0])


def springs(cost, grip):
    """the same with cos replaced by a parabola: half of each rate"""
    K = np.zeros((4, 4))
    for (i, j), g in zip(PAIRS, grip):
        K[i, i] += g
        K[j, j] += g
        K[i, j] -= g
        K[j, i] -= g
    # n on the plane sum n = 0: H = n.A.n + theta.K.theta/2, rates sqrt(2 eig(A K)) on that plane
    B = np.linalg.svd(np.ones((1, 4)))[2][1:]
    A = B @ np.diag(cost) @ B.T
    return float(0.5 * np.sqrt(np.clip(np.linalg.eigvals(2 * A @ B @ K @ B.T).real, 0, None)).sum())


def main():
    out = []
    # a regular corner first: four bubbles one spacing apart, the new one in the middle
    far = np.array([[1, 1, 1], [1, -1, -1], [-1, 1, -1], [-1, -1, 1]]) / np.sqrt(8)
    R = np.linalg.norm(far[0])
    rows = []
    for edge in (0.01, 0.03, 0.06, 0.08, 0.09, 0.1, 0.12, 0.15, 0.2, 0.3):
        cost = np.full(4, 0.5 * E2 * R / (np.sqrt(3) / 4 * edge ** 2))
        grip = np.full(6, edge / (0.5 * np.linalg.norm(np.cross(far[0], far[1]))) / E2)
        rows.append([edge, edge * (1 / (6 * np.sqrt(2))) ** (1 / 3), whole(cost, grip), springs(cost, grip)])
    top = max(rows, key=lambda q: q[2])
    print("regular corner: edge, width (root of room), whole lines, plain springs")
    for q in rows:
        print("   " + "  ".join(f"{z:8.3f}" for z in q))
    out.append(dict(regular=rows, top=top))
    for n, seed in ((27, 1), (27, 2), (27, 3), (64, 4)):
        base = cl.fn.no_order(n, 1000 * n + seed)
        side = base["side"]
        pts0, _ = cl.fn.throw(n, 1000 * n + seed)
        x, c = base["x"], base["cen"]
        a = x[:, 1:] - x[:, :1]
        bary = np.linalg.solve(np.transpose(a, (0, 2, 1)), (c - x[:, 0])[..., None])[..., 0]
        v = int(np.argmax(np.minimum(bary.min(1), 1 - bary.sum(1))))
        rho2 = ((c[v] - x[v, 0]) ** 2).sum()
        pts = np.vstack([pts0, c[v] % side])
        s_f = (side ** 3 / n) ** (1 / 3)
        rows = []
        for f in np.geomspace(1e-3, 0.6, 60):
            got = walls(pts, np.append(np.zeros(n), -rho2 * (1 - f)), side)
            if got is None:
                break
            cost, grip, room = got
            rows.append([float(f), float(room ** (1 / 3) / s_f), whole(cost, grip) * s_f, springs(cost, grip) * s_f])
        rows = np.array(rows)
        i = int(np.argmax(rows[:, 2]))
        print(f"n {n} seed {seed}: top {rows[i,2]:.1f} beats at a width of {rows[i,1]:.3f}; at widths 0.001, 0.01, 0.03, 0.1:",
              np.round(np.interp([0.001, 0.01, 0.03, 0.1], rows[:, 1], rows[:, 2]), 1), "plain springs", np.round(np.interp([0.001, 0.01, 0.03, 0.1], rows[:, 1], rows[:, 3]), 1),
              f" four walls up to a width of {rows[-1,1]:.2f}")
        out.append(dict(n=n, seed=seed, rows=rows.tolist(), top=rows[i].tolist()))
    json.dump(out, open(os.path.join(HERE, "out", "whole.json"), "w"), indent=1)


if __name__ == "__main__":
    main()
