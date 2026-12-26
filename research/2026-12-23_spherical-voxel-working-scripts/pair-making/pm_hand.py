"""Added after the fixed lines: two checks of what is done by hand in the result note.

1. The least weight of an electron at rest over all prices, if the filling's pairs alone let it run as fast as light, is
       3 hbar c / r  x  (plain part) / (half-turned part along the way),
   r the way from one double end to the other. That holds for any foam whose pairs are alike in all directions. Here it is set beside pm_rest.py.
2. A filling whose pairs differ from seam to seam (or wall to wall) in strength and phase could make the plain parts cancel at rest. An electron runs
   alike in all directions, in both its states, only if its table of speeds is a turn of space (times one number). The sum along the diagonal of
   that table is the plain sum again, times the ratio in 1. If the half-turned parts lie along the ways the table is symmetric, so the turn is by
   nought or by half a turn, its diagonal sums to 3 or -1 and never to nought. With a share across the way a turn by a third of a round can be
   made, whose diagonal sums to nought. Then the strengths of the twelve seams of a cell have to be set one by one: here the most even ones.
Usage: pm_hand.py. Reads out/pairs.json and out/rest.json, writes out/hand.json."""
import json

import numpy as np
from scipy.optimize import minimize

import pm_common as pm
import pm_rest as pr

HBAR_C, WIDTH = 1.054571817e-34 * 2.99792458e8, 3.5e-29


def tables(kind, x):
    """One row for each seam (or wall) of a cell: its share in the plain part at rest and in the table of speeds, for one pair of strength 1."""
    net = pr.Net(kind)
    a0, a = x["plain"], np.array([complex(*c) for c in x["half-turned"]])
    way, odd = np.array(x["way"]), None
    if kind == "seam":
        odd = np.array(x["odd voxel lies"])
        odd = odd - (odd @ way) * way / (way @ way)
    table = net.filling(a0, a, way, odd, 1)
    side = 2 ** .5 * net.foam.side / 2 / 2 ** .5                                      # edge of the cube that holds two voxels
    rows = {}
    for (i, j, d, _), t in zip(net.bonds, table):
        if t is None:
            continue
        mid = (net.at[i] + d / 2) / side
        key = min(tuple(np.round((mid + s / 2) % 1, 3) % 1) for s in (0, 1))          # alike in every cell
        w = np.array([np.trace(t @ s) for s in pr.SIGMA]) / 2
        p, v = rows.setdefault(key, [0, np.zeros((3, 3), complex)])
        rows[key] = [p + np.trace(t) / 2, v + np.outer(w, d)]
    keys = sorted(rows)
    return np.array([rows[k][0] for k in keys]), np.array([rows[k][1] for k in keys])


def turn(axis, angle):
    n = axis / np.linalg.norm(axis)
    N = np.array([[0, -n[2], n[1]], [n[2], 0, -n[0]], [-n[1], n[0], 0]])
    return np.eye(3) + np.sin(angle) * N + (1 - np.cos(angle)) * N @ N


def third(P, V):
    """Strengths and phases of the seams that make the table of speeds a turn by a third of a round: the most even ones over all axes."""
    A = V.reshape(len(V), 9).T
    rank = int(np.linalg.matrix_rank(A, tol=1e-6 * np.linalg.norm(A)))
    if rank < 9:
        return rank, None
    back = np.linalg.pinv(A)
    alike = np.linalg.norm(back @ np.eye(3).ravel())
    size = lambda n: np.linalg.norm(back @ turn(n, 2 * np.pi / 3).ravel())
    best = min((minimize(size, n, method="Nelder-Mead", options={"xatol": 1e-6, "fatol": 1e-9}) for n in np.random.default_rng(2026).normal(size=(20, 3))), key=lambda r: r.fun)
    y = back @ turn(best.x, 2 * np.pi / 3).ravel()
    assert np.abs(A @ y - turn(best.x, 2 * np.pi / 3).ravel()).max() < 1e-9
    return rank, {"pairs needed, against a filling alike everywhere": float(np.sum(abs(y) ** 2) / alike ** 2), "strongest over weakest seam": float(abs(y).max() / abs(y).min()),
                  "plain sum at rest, share of all": float(abs(P @ y) / np.sum(abs(P * y)))}


def main():
    pairs, rest = (json.loads((pm.OUT / n).read_text()) for n in ("pairs.json", "rest.json"))
    out, off = {}, 0
    for name, x in pairs.items():
        r = rest[name]
        if min(r["even under light's trade"], r["even under the half turn that swaps its ends"]) < 1:
            continue
        way = np.array(x["way"])
        a = np.array([complex(*c) for c in x["half-turned"]])
        along = abs(a @ way) / np.linalg.norm(way)
        across = max(0, np.linalg.norm(a) ** 2 - along ** 2) ** .5
        hand = 3 * HBAR_C / (np.linalg.norm(way) * WIDTH) * x["plain"] / along
        script = r["least weight at light's speed, beats"] * HBAR_C / WIDTH
        off = max(off, abs(hand / script - 1))
        P, V = tables("seam" if name.startswith("seam") else "wall", x)
        same = V.sum(0)
        assert np.abs(same - same[0, 0] * np.eye(3)).max() < 1e-6 * abs(same[0, 0])                    # pairs alike everywhere: alike in all directions
        rank, y = third(P, V)
        o = out[name] = {"way": float(np.linalg.norm(way)), "plain": x["plain"], "half-turned along the way": float(along), "half-turned across it": float(across),
                         "least weight by hand, joules": float(hand), "least weight by script, joules": float(script), "seams or walls in a cell": len(P),
                         "tables of speeds that strengths can make, of 9": rank, "a turn by a third of a round": y}
        print("%-40s %7.0f J by hand, %7.0f by script; across/along %.3f; %d ways, %d of 9 tables%s" % (name, hand, script, across / along, len(P), rank,
              "; cancelled by strengths set one by one: %.0f times the pairs, strongest over weakest %.1f" % (
                  y["pairs needed, against a filling alike everywhere"], y["strongest over weakest seam"]) if y else "; can't be cancelled"), flush=True)
    print("by hand and by script differ by at most %.0e of the weight" % off)
    out["largest difference between hand and script"] = float(off)
    pm.save("hand.json", out)


if __name__ == "__main__":
    main()
