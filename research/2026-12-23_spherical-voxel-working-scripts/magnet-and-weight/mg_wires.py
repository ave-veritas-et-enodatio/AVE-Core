"""Added after the lines were worked: what a small difference between the two wires does to the light end.

On the four states at the balance such a difference is a second weight beside the one that the price moves, and the rest energy is the
root of the sum of the squares. This says how large it is for a difference of one, in steps, for the price of an end, for steps
across walls, for steps along seams and for the making of pairs. If one wire is easier in all four alike, and the entries that change
wires stay, the table is only multiplied from both sides, and its states at nought stay at nought. So the four have to add up to nought.
Usage: mg_wires.py <kind> <voxels> <seed>. Writes wires_<kind>_<voxels>_<seed>.json"""
import sys

import numpy as np
import scipy.sparse as sp

import mg_common as mg

WIRE = np.array([1, -1, 1, -1]) / 2                                            # of the four kinds


def look(kind, n, seed):
    foam = mg.foam(kind, n, seed)
    end = mg.End(foam)
    f = mg.balance(end)
    t, m = end.t, end.n
    kr, kc = t.R // m, t.C // m
    walk = kr == kc
    moves = np.linalg.norm(t.D, axis=1) > 0
    pair = abs(kr - kc) == 2
    parts = {"steps across walls": walk & moves, "steps along seams": walk & ~moves & (t.R != t.C), "making pairs": pair}
    side = np.array([1., 1., -1., -1.])                                         # the exchange, on the four states
    out = {"voxels": foam.n, "balance": f.price, "own top speed": float(np.linalg.norm(f.c) / 3 ** .5)}
    whole = 0
    for tag, use in parts.items():
        M = sp.csr_matrix((t.V * WIRE[kr] * use, (t.R, t.C)), shape=(t.n, t.n))
        h = mg.inside(f.P, M)
        out[tag] = float(np.trace(side[:, None] * h).real / 4)
        whole = whole + h
    M = sp.diags(end.sign * f.price * np.repeat(WIRE, m))
    out["price of an end"] = float(np.trace(side[:, None] * mg.inside(f.P, M)).real / 4)
    out["steps across walls and seams alike"] = out["steps across walls"] + out["steps along seams"]
    out["all four alike, has to be nought"] = out["steps across walls and seams alike"] + out["making pairs"] + out["price of an end"]
    return out


if __name__ == "__main__":
    a = sys.argv[1:]
    out = look(a[0], int(a[1]), int(a[2]))
    mg.save("wires_%s_%s_%s.json" % tuple(a), out)
    print(a, {k: float("%.4g" % v) for k, v in out.items()})
