"""Q1822: does a double end keep its half unit when it hops along a seam of Kelvin's foam?

The partner's end goes from one corner to the next while the line's end stays where it is, on the three voxels round the seam.
The lowest pair of states of the one corner is laid over that of the next. The turn is read against space itself: the line's
end leans to the side that the half unit points to, so each corner's pair carries its own three directions.
Usage: te_hop.py <crossings: alike or area> <cells for the ways round walls> <cells for the waves, small and large>. Writes out/hop_<crossings>.json."""
import sys

import numpy as np
import scipy.sparse as sp
import scipy.sparse.linalg as spla

import te_common as te

PAULI = np.array([[[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]]])


def lowest_pair(foam, corner, phase, t):
    """The two lowest states of a line's end on the voxels of a corner, with the given phase on every wall."""
    H = np.zeros((4, 4), complex)
    for k, (i, j) in enumerate(te.PAIRS):
        w = foam.walls[corner, k]                               # counts from voxel i to voxel j
        H[j, i] = -t[w] * np.exp(1j * phase[w])
        H[i, j] = H[j, i].conj()
    e, v = np.linalg.eigh(H)
    return e, v[:, :2]


def directions(around, V):
    """The way the pair leans, as a turn of the three directions of space: D_i = V+ x_i V = const + sum_j K_ij sigma_j.
    Returns the nearest true turn R with K = - (a stretch) R or + (a stretch) R, the sign, and the three stretches."""
    D = np.einsum("va,vx,vb->xab", V.conj(), around, V)
    K = np.einsum("xab,jba->xj", D, PAULI).real / 2
    u, s, w = np.linalg.svd(K)
    hand = np.sign(np.linalg.det(K))
    return hand * u @ w, hand, s


def laid_over(foam, a, b, Va, Vb):
    """The pair of corner a, left where it is, seen with the pair of corner b."""
    ia, ib = [], []
    for i, v in enumerate(foam.voxels[a]):
        if v in foam.voxels[b]:
            ia.append(i)
            ib.append(list(foam.voxels[b]).index(v))
    return Vb[ib].conj().T @ Va[ia]


def turned(M, Ra, Rb):
    """How far a hop turns the half unit, in degrees, and how much of the pair it carries over."""
    s = np.linalg.svd(M, compute_uv=False)
    u, _, w = np.linalg.svd(M)
    U = u @ w
    R = np.einsum("iab,bc,jcd,ad->ij", np.einsum("ij,jab->iab", Rb, PAULI), U, np.einsum("ij,jab->iab", Ra, PAULI), U.conj()).real / 2
    return float(np.degrees(np.arccos(np.clip((np.trace(R) - 1) / 2, -1, 1)))), [float(x) for x in s]


def round_walls(cells, by_area):
    """Carry a double end once round a four-sided and a six-sided wall."""
    foam = te.Foam(*te.kelvin(cells))
    field, t = te.Field(foam), foam.crossing(by_area)
    ends = te.seam_ends(foam)
    out = {}
    for sides in (4, 6):
        near = np.linalg.norm(foam.middle - foam.side / 2, axis=1)
        for wall in np.unique(foam.walls[np.argsort(near)[:40]]):
            at = np.nonzero((foam.walls == wall).any(1))[0]
            if len(at) == sides:
                break
        seams = [f for f in np.unique(foam.seams[at]) if np.isin(ends[f], at).all()]
        way = [int(at[0])]
        order = []
        while len(order) < sides:
            f = next(f for f in seams if way[-1] in ends[f] and f not in order)
            order.append(f)
            way.append(int(ends[f].sum() - way[-1]))
        assert way[-1] == way[0]
        off = foam.middle - foam.middle[way[0]]
        off -= foam.side * np.round(off / foam.side)
        far = int(np.argmax(np.linalg.norm(off, axis=1)))       # there sits the other end of the partner line
        _, before = te.graph.dijkstra(te.along_seams(foam), indices=way[0], return_predecessors=True)
        a, fs, ss = far, [], []
        while a != way[0]:
            b = before[a]
            f = next(f for f in foam.seams[a] if f in foam.seams[b])
            fs.append(f)
            ss.append(foam.d2[a, f])
            a = b
        phase = start = field.shift(np.array(fs), np.array(ss))
        pairs, dirs = [], []
        for i, c in enumerate(way):
            if i:
                phase = phase + field.shift(np.array([order[i - 1]]), np.array([foam.d2[way[i - 1], order[i - 1]]]))
            e, V = lowest_pair(foam, c, phase, t)
            pairs.append(V)
            dirs.append(directions(foam.around[c], V))
        # after the round the phases are the old ones but for whole turns on that wall and names of voxels
        gone = phase - start
        gone[wall] -= te.TURN * np.rint(gone[wall] / te.TURN)
        chi = spla.lsqr(foam.d0, gone, atol=1e-13, btol=1e-13, iter_lim=20000)[0]
        chi -= chi.mean()
        rest = np.abs(foam.d0 @ chi - gone).max()
        pairs[-1] = np.exp(1j * chi[foam.voxels[way[0]]])[:, None] * pairs[0]
        L = np.eye(2)
        hops = []
        for i in range(sides):
            M = laid_over(foam, way[i], way[i + 1], pairs[i], pairs[i + 1])
            hops.append(turned(M, dirs[i][0], directions(foam.around[way[i + 1]], pairs[i + 1])[0]))
            L = M @ L
        ev = np.linalg.eigvals(L)
        out["%d sides" % sides] = {"each hop turns by, degrees": [h[0] for h in hops], "carries over, both states": hops[0][1], "same hand at every corner": len({d[1] for d in dirs}) == 1,
                                   "stretch of the leaning": [float(x) for x in dirs[0][2]], "after one round, sizes": [float(abs(x)) for x in ev],
                                   "after one round, phases in degrees": [float(np.degrees(np.angle(x))) for x in ev], "names of voxels fit to": float(rest)}
    return out


def waves(cells, by_area):
    """The lowest levels of a double end on a Kelvin foam that repeats, with the hops as they are (signs plus)."""
    foam = te.Foam(*te.kelvin(cells))
    t = foam.crossing(by_area)
    field = te.Field(foam)
    w, cw = field.even
    K = field.K.toarray() + cw @ np.linalg.inv(w.T @ cw) @ cw.T
    a = np.linalg.solve(K, field.right.toarray())               # shift of all walls for one turn through each seam
    turn, _ = te.shares(foam)
    _, _, v = te.corner_levels(foam, turn, t)
    local = np.zeros((foam.nc, 6))
    for k, (i, j) in enumerate(te.PAIRS):
        local[:, k] = turn[:, {(1, 2): 0, (1, 3): 1, (2, 3): 2}[(i, j)]] if i else 0
    frames, hands = [], []
    for c in range(foam.nc):
        R, hand, _ = directions(foam.around[c], v[c][:, :2])
        frames.append(R)
        hands.append(hand)
    spin = [pair_of(R) for R in frames]                         # the basis in which the pair's directions are those of space
    size, angle, rows, cols, vals = [], [], [], [], []
    for f, (p, q) in enumerate(te.seam_ends(foam)):
        shared = [x for x in foam.voxels[p] if x in foam.voxels[q]]
        ip, iq = [list(foam.voxels[p]).index(x) for x in shared], [list(foam.voxels[q]).index(x) for x in shared]
        chi = [0.]
        for m in (1, 2):                                        # names that take the phases after the hop to those of corner q
            i, j = ip[0], ip[m]
            k = te.PAIRS.index((i, j))
            wall = foam.walls[p, k]
            chi.append(local[q, te.PAIRS.index((iq[0], iq[m]))] - local[p, k] - a[wall, f] * foam.d2[p, f])
        M = v[q][iq][:, :2].conj().T @ (np.exp(1j * np.array(chi))[:, None] * v[p][ip][:, :2])
        g, s = turned(M, frames[p], frames[q])
        angle.append(g)
        size.append(s)
        M = spin[q] @ M @ spin[p].conj().T
        M = M * np.exp(-1j * np.angle(np.trace(M)))
        for x in range(2):
            for y in range(2):
                rows += [2 * q + x, 2 * p + y]
                cols += [2 * p + y, 2 * q + x]
                vals += [-M[x, y], -np.conj(M[x, y])]
    H = sp.csr_matrix((vals, (rows, cols)), shape=(2 * foam.nc,) * 2)
    e = np.sort(spla.eigsh(H, k=16, which="SA", return_eigenvectors=False))
    return {"cells": cells, "side": foam.side, "hop turns by at most, degrees": max(angle), "carries over, least and most": [float(np.min(size)), float(np.max(size))],
            "same hand at every corner": len(set(hands)) == 1, "lowest levels, in hops of the double end": [float(x) for x in e]}


def pair_of(R):
    """The 2 x 2 table U of the turn R, from  sigma_i U = U sum_j R_ij sigma_j  for all three directions."""
    A = np.vstack([np.kron(PAULI[i], np.eye(2)) - np.kron(np.eye(2), np.einsum("j,jab->ab", R[i], PAULI).T) for i in range(3)])
    U = np.linalg.svd(A)[2][-1].conj().reshape(2, 2)
    return U / np.sqrt(np.linalg.det(U))


if __name__ == "__main__":
    name, (cells, small, large) = sys.argv[1], map(int, sys.argv[2:5])
    by_area = name == "area"
    data = {"round a wall": round_walls(cells, by_area), "waves": [waves(c, by_area) for c in (small, large)]}
    w = data["waves"]
    gap = [x["lowest levels, in hops of the double end"][2] - x["lowest levels, in hops of the double end"][0] for x in w]
    data["the next level lies higher as one over the side to the power"] = float(np.log(gap[0] / gap[1]) / np.log(w[1]["side"] / w[0]["side"]))
    te.save("hop_%s.json" % name, data)
    for k, x in data["round a wall"].items():
        print(name, k, "| hops turn by", np.round(x["each hop turns by, degrees"], 2), "carry over", np.round(x["carries over, both states"], 4), "| after a round: sizes", np.round(x["after one round, sizes"], 4), "phases", np.round(x["after one round, phases in degrees"], 2),
              "| same hand", x["same hand at every corner"], "names fit to %.4f" % x["names of voxels fit to"])
    for x in w:
        print("   waves, side %.2f" % x["side"], "hops turn by at most %.2f" % x["hop turns by at most, degrees"], "carry over", np.round(x["carries over, least and most"], 4), "lowest", np.round(x["lowest levels, in hops of the double end"][:9], 5))
    print("   the next level lies higher as one over the side to the power %.3f" % data["the next level lies higher as one over the side to the power"])
