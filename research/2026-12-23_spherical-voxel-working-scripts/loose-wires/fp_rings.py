"""Said beside Q1841: how much cheaper a partner's end is if a ring holds by one minus the cosine of its turn and not by half the square.

The four (cubic net: six) seams round the end share one whole turn. The turns settle downhill from the resting field of rings that hold by
the square. If a seam's turn passes half a turn on the way, the end has slid to the next corner and this corner does not hold it.
Usage: fp_rings.py"""
import numpy as np
import scipy.optimize as so
import scipy.sparse as sp

import fp_common as fp

te = fp.te
TURN = 2 * np.pi


def cube(m):
    """The cubic net, m to a side: seams -> out of a corner, walls -> round a seam, all holds one."""
    s = sp.csr_matrix((np.ones(m), (np.arange(m), (np.arange(m) + 1) % m)), (m, m)) - sp.eye(m)
    one = sp.eye(m)
    D = [sp.kron(sp.kron(s, one), one), sp.kron(sp.kron(one, s), one), sp.kron(sp.kron(one, one), s)]
    div = sp.hstack(D).tocsr()
    curl = sp.bmat([[None, -D[2], D[1]], [D[2], None, -D[0]], [-D[1], D[0], None]]).tocsr()
    assert abs(div @ curl).max() < 1e-12
    return div, curl, np.ones(3 * m ** 3)


def foam_parts(foam):
    assert abs(foam.d2 @ foam.d1).max() < 1e-12
    return foam.d2.tocsr(), foam.d1.tocsr(), foam.coil


def ends(div, curl, hold, corners):
    """For each corner: energy with the square and with the cosine, over the hold's unit, and whether the end stays."""
    n = div.shape[0]
    L = (div @ sp.diags(1 / hold) @ div.T).toarray() + 1 / n
    G = np.linalg.inv(L) - 1 / n
    turn = curl.T.tocsr()
    out = []
    for c in corners:
        at = TURN * (div.T @ G[c]) / hold                                   # one turn out of the corner, an even background taken off
        f = lambda a: ((lambda x: (hold @ (1 - np.cos(x)), turn @ (hold * np.sin(x))))(at + curl @ a))
        r = so.minimize(f, np.zeros(curl.shape[1]), jac=True, method="L-BFGS-B", options={"maxiter": 3000, "maxfun": 5000, "ftol": 1e-13, "gtol": 1e-7})
        x = at + curl @ r.x
        out.append([float(hold @ at ** 2 / 2), float(r.fun), bool(np.abs(x).max() < np.pi), float(np.abs(x).max() / TURN * 360)])
    return out


if __name__ == "__main__":
    unit = lambda a: 1 / (2 * np.pi * a)                                    # hops
    out = {}
    for m in (8, 12):
        square, cosine, stays, most = ends(*cube(m), [0])[0]
        whole = np.pi * fp.cubic(0, 0, 0)                                   # times 1/a: the endless net
        out["cubic net, %d to a side" % m] = {"cheaper by, hops times a": (square - cosine) * unit(1), "share of the price left": 1 - (square - cosine) * unit(1) / whole, "stays": stays, "largest turn, degrees": most}
    for m in (3, 4):
        foam = te.Foam(*te.kelvin(m))
        square, cosine, stays, most = ends(*foam_parts(foam), [0])[0]
        whole = np.pi * fp.Net("Kelvin").corner.mean()
        out["Kelvin's foam, %d voxels" % foam.n] = {"cheaper by, hops times a": (square - cosine) * unit(1), "share of the price left": 1 - (square - cosine) * unit(1) / whole, "stays": stays, "largest turn, degrees": most}
    left, stay = [], []
    for seed in (0, 1):
        foam = te.Foam(*te.evened(100, seed))
        own = np.linalg.inv(foam.corner_net().toarray() + 1 / foam.nc).diagonal() - 1 / foam.nc + fp.EWALD / (4 * np.pi * foam.side)
        pick = np.arange(0, foam.nc, foam.nc // 40)
        for c, (square, cosine, s, most) in zip(pick, ends(*foam_parts(foam), pick)):
            stay.append(s)
            if s:
                left.append(1 - (square - cosine) * unit(1) / (np.pi * own[c]))
    out["two foams without order, 100 voxels"] = {"corners tried": len(stay), "hold an end": int(np.sum(stay)), "share of the price left there: middle, least, most": [float(np.median(left)), min(left), max(left)]}
    fp.save("rings.json", out)
    for k, v in out.items():
        print(k, "|", v)
