"""Q1835: which kind of foursome holds together better in a foam, the odd one or the even one?

A foursome is the opposite of an end in wire 1 with an end in wire 2, both at one corner. With the two lowest states of each it has
a table of two by two. It steps along a seam when both partner's ends are carried to the next corner and both line ends stay where
they are. The same move makes or takes back a pair. For the odd kind the two add up for what leans nowhere and cancel for what
leans; for the even kind it is the other way round. How strongly a filling holds together is the largest eigenvalue of the
table of steps over all corners.
Usage: tw_kind.py <foam> [size: cells of Kelvin's foam, or voxels]. Writes out/kind_<foam>[_<size>].json."""
import sys

import numpy as np
import scipy.sparse as sp
import scipy.sparse.linalg as spla

import tw_common as tw

te = tw.te
SIGMA = np.array([[[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]]])


def carried(foam, t):
    """For each seam its two corners, and how the two lowest states at the one, carried along it, lie over those at the other."""
    field = te.Field(foam)
    w, cw = field.even
    K = field.K.toarray() + cw @ np.linalg.inv(w.T @ cw) @ cw.T
    a = np.linalg.solve(K, field.right.toarray())               # shift of all walls for one turn through each seam
    turn, _ = te.shares(foam)
    _, e, v = te.corner_levels(foam, turn, t)
    local = np.zeros((foam.nc, 6))
    for k, (i, j) in enumerate(te.PAIRS):
        local[:, k] = turn[:, {(1, 2): 0, (1, 3): 1, (2, 3): 2}[(i, j)]] if i else 0
    ends, M, open_ = te.seam_ends(foam), np.empty((foam.ns, 2, 2), complex), 0.
    for f, (p, q) in enumerate(ends):
        ip = [i for i, x in enumerate(foam.voxels[p]) if x in foam.voxels[q]]
        iq = [list(foam.voxels[q]).index(foam.voxels[p][i]) for i in ip]
        assert len(ip) == 3

        def change(m, n):                                       # of the phase from voxel m to voxel n, once the names are those of corner q
            i, j = ip[m], ip[n]
            k = te.PAIRS.index((i, j))
            x, y = iq[m], iq[n]
            there = local[q, te.PAIRS.index((min(x, y), max(x, y)))] * (1 if x < y else -1)
            return there - local[p, k] - a[foam.walls[p, k], f] * foam.d2[p, f]
        chi = np.array([0., change(0, 1), change(0, 2)])
        rest = chi[2] - chi[1] - change(1, 2)
        open_ = max(open_, abs(np.angle(np.exp(1j * rest))))
        M[f] = v[q][iq][:, :2].conj().T @ (np.exp(1j * chi)[:, None] * v[p][ip][:, :2])
    return ends, M, e, v[:, :, :2], open_


def together(v):
    """How often the two line ends of a foursome sit on one voxel: for the odd kind, and for the even one in its best direction."""
    odd = (np.abs(v) ** 2).sum(2)
    even = np.einsum("cva,iab,cvb->civ", v, SIGMA, v.conj()).real
    return (odd ** 2).sum(1) / 2, np.linalg.eigvalsh(np.einsum("civ,cjv->cij", even, even) / 2)[:, -1]


def largest(rows, cols, vals, n):
    S = sp.csr_matrix((np.r_[vals, vals], (np.r_[rows, cols], np.r_[cols, rows])), shape=(n, n))
    e, u = spla.eigsh(S, k=1, which="LA", tol=1e-9, v0=np.ones(n) + .01 * np.arange(n) / n)
    share = np.abs(u[:, 0]) ** 2
    return float(e[0]), float(1 / (share ** 2).sum() / n)       # and over what part of all places the filling reaches


def look(name, by_area, size):
    foam = tw.foam(name, size)
    ends, M, e, v, open_ = carried(foam, foam.crossing(by_area))
    odd, even = together(v)
    p, q = ends.T
    low, cross = np.abs(M[:, 0, 0]) ** 2, np.abs(M[:, 0, 1] * M[:, 1, 0])
    whole = (np.abs(M) ** 2).sum((1, 2)) / 2
    R = np.einsum("iab,fbc,jcd,fad->fij", SIGMA, M, SIGMA, M.conj()).real / 2       # rows: directions at q, columns: at p
    out = {"corners": foam.nc, "seams": foam.ns, "names of voxels do not close by at most, radians": open_, "one turn over the corners, radians": te.TURN / foam.nc,
           "seam by seam the even kind is never ahead: even over odd at most": float((np.linalg.norm(R, 2, (1, 2)) / whole).max()), "carried over, middle": float(np.median(whole)), "split, middle": float(np.median(e[:, 1] - e[:, 0])),
           "the two line ends share a voxel, odd: least, middle, most": np.quantile(odd, (0, .5, 1)), "even, at its best: least, middle, most": np.quantile(even, (0, .5, 1)), "odd is ahead in this at a share of the corners": float((odd > even).mean())}
    i, j = np.meshgrid(range(3), range(3), indexing="ij")
    rows, cols = (3 * q[:, None, None] + i).ravel(), (3 * p[:, None, None] + j).ravel()
    odd, even = largest(q, p, whole, foam.nc), largest(rows, cols, R.ravel(), 3 * foam.nc)
    out["the split is small"] = {"odd": odd[0], "even": even[0], "odd over even": odd[0] / even[0], "reach, odd and even": [odd[1], even[1]]}
    if name == "Kelvin":                                        # its corners are regular and split nothing, so there is no lower state
        return out
    odd, even = largest(q, p, low + cross, foam.nc), largest(q, p, low - cross, foam.nc)
    out["the split is large"] = {"odd": odd[0], "even": even[0], "odd over even": odd[0] / even[0], "reach, odd and even": [odd[1], even[1]],
                                 "sum over seams, even over odd": float((low - cross).sum() / (low + cross).sum())}
    return out


if __name__ == "__main__":
    name, size = sys.argv[1], int(sys.argv[2]) if len(sys.argv) > 2 else None
    data = {kind: look(name, by_area, size) for kind, by_area in tw.KINDS.items()}
    tw.save("kind_%s.json" % "_".join(sys.argv[1:]), data)
    for kind, d in data.items():
        print(name, kind, "corners", d["corners"], "open %.1e of %.1e" % (d["names of voxels do not close by at most, radians"], d["one turn over the corners, radians"]), "seam by seam %.6f" % d["seam by seam the even kind is never ahead: even over odd at most"], "carried %.3f split %.3f" % (d["carried over, middle"], d["split, middle"]),
              *["| %s: odd %.3f even %.3f ratio %.2f reach %.2f %.2f" % (k[13:], d[k]["odd"], d[k]["even"], d[k]["odd over even"], *d[k]["reach, odd and even"]) for k in ("the split is small", "the split is large") if k in d])
