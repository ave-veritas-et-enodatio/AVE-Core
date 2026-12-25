"""Q1823: what an uneven foam does to the half unit of a double end.

At every corner the two lowest levels of a line's end stand apart by a split, and the lower one points somewhere in space. How
much of that is left for a thing that is spread over many corners is read from the waves of this pattern: the power of the
pattern at long waves, against corners that know nothing of each other (1 on this scale).
Usage: te_uneven.py <foam> <voxels> <nearest corners that share the turn, or exact>. Writes out/uneven_<foam>_<voxels>.json."""
import itertools
import sys

import numpy as np
from scipy.spatial import cKDTree

import te_common as te
from te_hop import PAULI


def shares_nearby(foam, m):
    """As te.shares, but the turn is let out to nought beyond the m nearest corners. Good to the figure that is printed."""
    L = foam.corner_net().tocsr()
    ends = te.seam_ends(foam)
    out = np.empty((foam.nc, 4))
    sign = np.stack([np.asarray(foam.d2[np.arange(foam.nc), foam.seams[:, k]]).ravel() for k in range(4)], 1)
    side = foam.side
    tree = cKDTree(np.mod(foam.middle, side), boxsize=side)
    near = tree.query(np.mod(foam.middle, side), k=m)[1]
    beyond = np.stack([ends[foam.seams[:, k]].sum(1) - np.arange(foam.nc) for k in range(4)], 1)
    where = np.full(foam.nc, -1)
    diag = L.diagonal()
    cond = 1 / foam.coil[foam.seams]
    for c in range(foam.nc):
        idx = near[c]
        where[idx] = np.arange(m)
        A = np.diag(diag[idx])
        j = where[beyond[idx]]
        r, k = np.nonzero(j >= 0)
        np.add.at(A, (r, j[r, k]), -cond[idx][r, k])
        rhs = np.zeros(m)
        me = where[c]
        rhs[me] = 1
        lam = np.linalg.solve(A, rhs)
        jj = where[beyond[c]]
        out[c] = cond[c] * (lam[me] - np.where(jj >= 0, lam[jj], 0))
        where[idx] = -1
    return te.TURN * out * sign / out.sum(1)[:, None], sign


def pointing(foam, turn, t):
    """The split at each corner, in hops, as an arrow in space: the way in which the lower state leans, by the nearest true
    turn between the directions of the pair and those of space."""
    _, e, v = te.corner_levels(foam, turn, t)
    V = v[:, :, :2]
    D = np.einsum("cva,cvx,cvb->cxab", V.conj(), foam.around, V)
    K = np.einsum("cxab,jba->cxj", D, PAULI).real / 2
    u, s, w = np.linalg.svd(K)
    usual = np.sign(np.linalg.det(K))
    hand = 1. if (usual > 0).mean() > .5 else -1.               # the hand that corners of this foam have as a rule
    fix = np.ones((foam.nc, 3))
    fix[:, 2] = hand * np.linalg.det(u) * np.linalg.det(w)      # a true turn in every case
    R = hand * np.einsum("cxi,ci,cij->cxj", u, fix, w)
    gap = e[:, 1] - e[:, 0]
    return gap[:, None] * hand * R[:, :, 2], gap, float((usual == hand).mean())


def power(foam, F, weight, most=6):
    """Power of the pattern for the waves that fit the box, over what corners that know nothing of each other would give."""
    n = np.array([k for k in itertools.product(range(-most, most + 1), repeat=3) if 0 < sum(x * x for x in k) <= most ** 2 and k > (0, 0, 0)])
    wave = np.empty(len(n))
    G = F * weight[:, None]
    for i, k in enumerate(n):
        wave[i] = (np.abs(np.exp(-2j * np.pi / foam.side * (foam.middle @ k)) @ G) ** 2).sum()
    long = 2 * np.pi / foam.side * np.sqrt((n ** 2).sum(1))
    return long, wave / (G ** 2).sum()


if __name__ == "__main__":
    name, size, near = sys.argv[1], int(sys.argv[2]), sys.argv[3]
    exact = near == "exact"
    foam = te.Foam(*te.evened(size, int(name)))
    turn, sign = te.shares(foam) if exact else shares_nearby(foam, int(near))
    data = {"voxels": foam.n, "corners": foam.nc, "side": foam.side, "corners in a cube of side d": foam.nc / foam.side ** 3, "shares of the turn": "exact" if exact else "from the %s nearest corners" % near}
    if exact:
        for m in (90, 150):
            off = shares_nearby(foam, m)[0] - turn
            data["%d nearest corners against exact, share of the turn off by (typical, most)" % m] = [float(np.sqrt((off ** 2).mean()) / te.TURN), float(np.abs(off).max() / te.TURN)]
    vol = np.abs(np.linalg.det(foam.around[:, 1:] - foam.around[:, :1])) / 6
    for by_area in (False, True):
        F, gap, hand = pointing(foam, turn, foam.crossing(by_area))
        row = {"split, middle and root of the mean square, in hops": [float(np.median(gap)), float(np.sqrt((gap ** 2).mean()))], "corners with the usual hand": hand,
               "mean arrow over root of the mean square": float(np.linalg.norm(F.mean(0)) / np.sqrt((gap ** 2).mean()))}
        for label, weight in (("every corner alike", np.ones(foam.nc)), ("corners by the room they have", vol / vol.mean())):
            k, p = power(foam, F, weight)
            edges = np.r_[0, 1.01, 1.42, 1.74, 2.3, 3.2, 4.2, 5.2, 6.1] * 2 * np.pi / foam.side
            bins = [(k >= a) & (k < b) for a, b in zip(edges[:-1], edges[1:])]
            row[label] = {"wave number (1/d)": [float(k[b].mean()) for b in bins], "power over that of corners without knowledge of each other": [float(p[b].mean()) for b in bins],
                          "waves in each": [int(b.sum()) for b in bins]}
        data["crossings by wall area" if by_area else "crossings alike"] = row
    te.save("uneven_%s_%d.json" % (name, foam.n), data)
    print(name, foam.n, "corners", foam.nc, "per d^3 %.2f" % data["corners in a cube of side d"], [(k.split()[0], np.round(v, 5)) for k, v in data.items() if "against exact" in k])
    for key in ("crossings alike", "crossings by wall area"):
        r = data[key]
        print("  ", key, "split", np.round(r["split, middle and root of the mean square, in hops"], 3), "usual hand %.3f" % r["corners with the usual hand"])
        for label in ("every corner alike", "corners by the room they have"):
            print("      ", label, "k", np.round(r[label]["wave number (1/d)"], 2), "power", np.round(r[label]["power over that of corners without knowledge of each other"], 3))
