"""A second way to what the electron's sea (tie 1) and a plain wave add to the cost of sliding: long waves of motion in body-centered foams of 128, 250
and 432, what they drag along over the square of their wave number, run down to nought. In a wave of sliding each place also turns, by half the curl. The
electron's spin has to turn with it (put in, as in section 9WB), or the turning costs as well. Run after wh_freeze.py. Writes out/second.json."""
import json
import os

import wh_lib as wh
import cl_net as cl
import numpy as np


def slope(sea, raw, d, h=1e-5):
    return (sea.table(wh.moved(raw, h * d)) - sea.table(wh.moved(raw, -h * d))) / (2 * h)


def spin_turned(theta):
    """each voxel's two spin places turned by the small angles theta"""
    n = len(theta)
    S = np.zeros((2 * n, 2 * n), complex)
    for a in range(n):
        S[2 * a:2 * a + 2, 2 * a:2 * a + 2] = -0.5j * np.einsum("i,ist->st", theta[a], cl.SIG)
    return np.kron(np.eye(2), S)


res = {}
for m in (4, 5, 6):
    pts, side, raw = wh.good_order(m)
    H, P = wh.Halves(raw, 1.0), wh.Plain(raw)
    for name, q, u in (("slant", (1, 0, 0), (0, 1, 0)), ("along the cube", (1, 1, 0), (1, -1, 0))):
        k = 2 * np.pi / side * np.array(q)
        u = np.array(u) / np.linalg.norm(u)
        M = np.zeros(3)
        for f, df in ((np.cos, lambda x: -np.sin(x)), (np.sin, np.cos)):
            d = np.outer(f(pts @ k), u)
            t = H.turn(slope(H, raw, d))
            s = H.hi.conj().T @ spin_turned(np.outer(df(pts @ k), np.cross(k, u)) / 2) @ H.lo
            M += [*np.diag(H.cost(t - s, t)), P.cost(wh.by_way(raw, d))[0, 0]]
        res.setdefault(name, []).append([float(k @ k), *(M / len(pts) / (k @ k)).tolist()])
first = json.load(open(os.path.join(wh.OUT, "freeze.json")))["sliding"]["250 bubbles"]
out = {}
for i, name in enumerate(("along the cube", "slant")):
    v = np.array(res[name])
    end = [float(np.polyfit(v[:, 0], v[:, c], 1)[-1]) for c in (1, 2, 3)]
    out[name] = dict(points=v.tolist(), halves_spin_turned_along=end[0], halves_spin_left=end[1], plain=end[2],
                     first_way=dict(halves=first["halves, tie 1.0"][i], plain=first["plain"][i]))
    print(f"{name}: halves {end[0]:.4f} (first way {first['halves, tie 1.0'][i]:.4f}), with the spin left as it is {end[1]:.4f}; plain {end[2]:.4f} (first way {first['plain'][i]:.4f})")
json.dump(out, open(os.path.join(wh.OUT, "second.json"), "w"), indent=1)
