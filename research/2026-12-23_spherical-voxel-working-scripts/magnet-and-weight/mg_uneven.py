"""Magnet, inertia, grip and offset of the light end on one foam.

Usage: mg_uneven.py <uneven | image | own | Kelvin | net | net-m | screw | screw-m> <voxels, or cells a side> <seed> [direct] [start price]
With 'direct' the magnet and the inertia are also worked at prices above the balance, from all levels. Writes foam_<kind>_<n>_<seed>.json"""
import sys

import numpy as np

import mg_common as mg

ABOVE = (1e-3, 1e-2, .1, .3, 1., 3.)


def grip(f):
    """Charge at each place and current through each wall, one half against the other."""
    end, n = f.end, f.end.n
    right, left, hand = f.halves()
    at = lambda h: (abs(h) ** 2).sum(1).reshape(4, n).sum(0)
    out = {"hand of the four states": hand, "charge of each half": [float(at(h).sum() / 2) for h in (right, left)],
           "charge at a place, largest": float(at(right).max()), "one half less the other at a place, largest": float(abs(at(right) - at(left)).max()),
           "ends less missing ends, one half and the other": [float((end.sign[:, None] * abs(h) ** 2).sum() / 2) for h in (right, left)]}
    t = end.t
    go = np.linalg.norm(t.D, axis=1) > 0
    R, C, V, D = t.R[go], t.C[go], t.V[go], t.D[go]
    fr, to = end.pl.voxel[C % n], end.pl.voxel[R % n]
    key = np.c_[fr, to, np.round(D, 5) + 0.]
    back = np.c_[to, fr, np.round(-D, 5) + 0.]
    turn = np.array([tuple(a) > tuple(b) for a, b in zip(key, back)])            # each wall is counted one way
    _, wall = np.unique(np.where(turn[:, None], back, key), axis=0, return_inverse=True)
    wall = wall.ravel()
    sign = np.where(turn, -1., 1.)

    def through(h):
        j = (-1j * V * sign)[:, None, None] * h[R].conj()[:, :, None] * h[C][:, None, :]
        J = np.zeros((wall.max() + 1, 2, 2), complex)
        np.add.at(J, wall, j)
        return J
    a, b = through(right), through(left)
    size = np.linalg.norm(a, axis=(1, 2)).max()
    out["walls"] = int(wall.max() + 1)
    out["voxels' walls"] = f.end.foam.nw
    out["current through a wall, largest"] = float(size)
    out["the two halves' currents added, largest"] = float(np.linalg.norm(a + b, axis=(1, 2)).max())
    way = np.zeros((wall.max() + 1, 3))
    way[wall] = D * sign[:, None]
    v = np.einsum("wa,wij->aij", way, a)
    out["currents times ways less the speed, largest"] = float(max(abs(v[i] - mg.inside(right, end.V[i])).max() for i in range(3)))
    return out


def direct(end, f, rows):
    """Magnet and inertia at prices above the balance, from all levels of the table."""
    out = []
    cc = f.c @ f.c.T
    for dp in rows:
        H = end.H(f.price + dp)
        near = np.hypot(dp * f.price_slope, f.offset)
        s, a, _ = mg.lowest(end.block(H), 2)
        E = float(s.mean())
        b = end.block(H).conj().T @ a / s
        P = np.linalg.qr(end.sides.plus @ a + end.sides.minus @ b)[0]
        if abs(np.diff(s)).max() > 1e-8 or np.linalg.norm(H @ P - E * P) > 1e-7:
            out.append({"above": dp, "not one twofold level": s})
            continue
        M, G, odd = mg.numbers(*mg.second(H, end.V, end.W, E, P))
        run = np.array([[np.trace(mg.inside(P, v) @ s).real / 2 for s in mg.PAULI] for v in end.V])
        out.append({"above": dp, "rest energy": E, "inertia times own speed squared over rest energy": np.sort(np.linalg.eigvals(np.linalg.inv(M) @ cc / E).real),
                    "half of g along three axes": [mg.half_g(M, G, x) for x in np.eye(3)], "sign of the magnet against the spin": float(np.sign(np.linalg.det(G) * np.linalg.det(f.c))),
                    "speed at rest, over own top speed": float(np.linalg.norm(run) / np.linalg.norm(f.c)), "unlike for the two spins": odd, "expected rest energy": float(near)})
    return out


def look(kind, n, seed, all_levels=False, start=6.3):
    foam = mg.foam(kind, n, seed)
    end = mg.End(foam)
    f = mg.balance(end, start)
    bend, magnet = f.far()
    # the two states above nought for a small weight along the price, and what is left of g = 2 there for each step of rest energy
    up = np.r_[f.U, np.eye(2)] / np.sqrt(2)
    small = 1e-5
    cc = f.c @ f.c.T
    w = np.trace(np.einsum("ia,xyab,bj->xyij", up.conj().T, bend, up), axis1=2, axis2=3).real / 2
    g = np.array([[np.trace(up.conj().T @ m @ up @ f.U.conj().T @ s @ f.U).real / 2 for s in mg.PAULI] for m in magnet])
    G = np.linalg.det(f.c) * np.linalg.inv(f.c).T / 2 / small + g
    left = [(mg.half_g(cc / small + w, G, x) - 1) / small for x in np.eye(3)]
    speeds = np.linalg.svd(f.c)[1]
    out = {"voxels": foam.n, "corners": foam.nc, "side": foam.side, "room of a voxel": foam.side ** 3 / foam.n, "balance": f.price, "least level": f.s[0],
           "rest energy for each step of price": f.price_slope, "offset, counted along the hand": f.offset, "own top speeds": speeds,
           "speeds that only a hand allows, over the own": float(np.linalg.norm(f.e) / np.linalg.norm(f.c)), "has to be nought": f.rest,
           "half of g less one, for each step of rest energy, from the far levels": left, "grip": grip(f)}
    if all_levels:
        out["above the balance"] = direct(end, f, ABOVE)
    return out


if __name__ == "__main__":
    a = sys.argv[1:]
    out = look(a[0], int(a[1]), int(a[2]), "direct" in a, float(a[-1]) if a[-1].replace(".", "").isdigit() and len(a) > 3 else 6.3)
    mg.save("foam_%s_%s_%s.json" % tuple(a[:3]), out)
    for k, v in out.items():
        print(k, "|", v if not isinstance(v, (dict, list)) or not v or not isinstance(v[0] if isinstance(v, list) else v, dict) else "")
        if isinstance(v, dict):
            for s, t in v.items():
                print("     ", s, ":", t)
        if isinstance(v, list) and v and isinstance(v[0], dict):
            for r in v:
                print("     ", r)
