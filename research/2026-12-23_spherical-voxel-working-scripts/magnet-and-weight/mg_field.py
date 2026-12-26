"""The light end in an even magnetic field, with whole turns of light's phase through the box: how many lowest levels, and where.

An electron with g = 2 has as many lowest levels as there are whole turns, and they stay where they were without the field, since the
magnet gives back what circling costs. With any other g they move, by half the circling rate times (1 - g/2).
Usage: mg_field.py <kind> <voxels> <seed> <steps above the balance>. Writes field_<kind>_<voxels>_<seed>.json"""
import sys

import numpy as np
import scipy.sparse as sp

import mg_common as mg


def in_field(end, turns):
    """The table without price, with light's phase on every step for this many whole turns through the box along the third axis."""
    f, t, n = end.foam, end.t, end.n
    L = f.side
    b = mg.TURN * turns / L ** 2
    start, stop = f.pts[end.pl.voxel[t.C % n]], f.pts[end.pl.voxel[t.R % n]]
    out = np.round((start + t.D - stop) / L)                                # how many boxes away a step lands
    assert np.abs(start + t.D - stop - out * L).max() < 1e-6
    along = b * (start[:, 0] + t.D[:, 0] / 2) * t.D[:, 1]                   # light's line along the way, for the field b
    home = -b * L * out[:, 0] * (stop[:, 1] + L * out[:, 1])                # and what it takes to come back into the box
    H = sp.csr_matrix((t.V * np.exp(1j * (along + home)), (t.R, t.C)), shape=(t.n, t.n)).tocsc()
    assert abs(H - H.getH()).max() < 1e-9
    return H, b


def look(kind, n, seed, above):
    foam = mg.foam(kind, n, seed)
    end = mg.End(foam)
    f = mg.balance(end)
    price = f.price + above
    s, a, _ = mg.lowest(end.block(end.H(price)), 4)
    E = float(s[0])
    q = end.block(end.H(price))
    P = np.linalg.qr(end.sides.plus @ a[:, :2] + end.sides.minus @ (q.conj().T @ a[:, :2] / s[:2]))[0]
    M, G, _ = mg.numbers(*mg.second(end.H(price), end.V, end.W, E, P))
    z = np.array([0, 0, 1.])
    half = mg.half_g(M, G, z)
    out = {"voxels": foam.n, "side": foam.side, "rest energy": E, "next level": float(s[2]), "half of g": half, "fields": []}
    S = end.sides
    for turns in (1, 2, 3):
        H, b = in_field(end, turns)
        H = (H + price * sp.diags(end.sign)).tocsc()
        both = max(abs(p.conj().T @ H @ p).max() for p in (S.plus, S.minus))    # the exchange still turns the table into its opposite
        q = end.block(H)
        low, a, _ = mg.lowest(q, turns + 3)
        # how each level moves with the price, over how the rest energy moves: one in size for the lowest levels of a spin with its magnet,
        # next to nothing for all others (added after the lines were worked)
        x = S.plus @ a + S.minus @ (q.conj().T @ a / low)
        moves = (end.sign[:, None] * abs(x) ** 2).sum(0) / 2 / f.price_slope
        circling = float(b * np.sqrt(z @ (np.linalg.det(M) * np.linalg.inv(M)) @ z))
        law = E + circling / 2 * (1 - half)
        out["fields"].append({"whole turns": turns, "lowest levels, sizes": low[:turns], "next": low[turns:], "how each moves with the price, over the rest energy": moves, "one circling, for slow ones": circling,
                              "lowest without the magnet": E + circling / 2, "lowest with it": law, "mean of the found, with the law's sign": float(np.sign(law) * low[:turns].mean()),
                              "miss over half a circling": float((np.sign(law) * low[:turns].mean() - law) / (circling / 2)), "next with g = 2, all speeds": float(np.sqrt(E ** 2 + 2 * E * circling)),
                              "the exchange fails by": float(both)})
    return out


if __name__ == "__main__":
    a = sys.argv[1:]
    out = look(a[0], int(a[1]), int(a[2]), float(a[3]))
    mg.save("field_%s_%s_%s.json" % tuple(a[:3]), out)
    for k, v in out.items():
        if k != "fields":
            print(k, "|", v)
    for r in out["fields"]:
        print("    ", r)
