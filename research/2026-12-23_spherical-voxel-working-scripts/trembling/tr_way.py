"""Q1830: does our own way through a foam in good order tell the two states of a half unit apart?

A double end hops from corner to corner along the seams of a foam that repeats, with the split of each corner and with a wave
number of its own. The hops are those of te_hop.py: the lowest pair of states at the one corner laid over that at the next, each
with its three directions read against space, and with the sign that a loose electron has (all plus).
Usage: tr_way.py <foam: Kelvin, Weaire-Phelan, left, right, left-screw, right-screw or a number> <cells, or voxels> <crossings: alike or area> <wave numbers by chance>.
Writes out/way_<foam>_<voxels>_<crossings>.json."""
import os
import sys
from pathlib import Path

import numpy as np
from scipy.linalg import eigh

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(Path(os.environ.get("AVE_SCRIPTS", HERE.parent)) / "twoends"))
import te_common as te                                          # noqa: E402  (foams, corners and their levels)
from te_hop import PAULI, pair_of                               # noqa: E402

STRENGTHS = (.2, 1., 5.)                                        # a double end's hop from corner to corner, over that of a voxel's charge
SLOW = (.05, .1, .2, .3)                                        # wave numbers, 1/d


def our_net(m, mirrored=False):
    """Voxels at the places of the net with three ways from each point, eight in a cube, which the branch began with. As a foam
    each has 17 neighbors. It has a left and a right form."""
    p = np.array([(1, 1, 1), (3, 7, 5), (7, 5, 3), (5, 3, 7)]) / 8
    p = np.vstack([p, p + .5])
    return te.lattice(np.mod(-p if mirrored else p, 1), m)


def screwed(m, mirrored=False, far=.1):
    """Kelvin's foam with every voxel moved by up to some 0.2 along a wave that turns like a screw in all three directions."""
    pts, side = te.kelvin(m)
    pts = pts - .0123 * side
    x, y, z = 4 * np.pi * pts.T / side
    s = -1 if mirrored else 1
    return np.mod(pts + far * np.stack([np.sin(z) + s * np.cos(y), np.sin(x) + s * np.cos(z), np.sin(y) + s * np.cos(x)], 1) + .0123, side), side


def pieces(foam, by_area):
    """For each corner the table of its two lowest levels, for each seam its two corners, the way across and the table of the hop,
    all with the half unit's directions being those of space."""
    t = foam.crossing(by_area)
    field = te.Field(foam)
    w, cw = field.even
    a = np.linalg.solve(field.K.toarray() + cw @ np.linalg.inv(w.T @ cw) @ cw.T, field.right.toarray())     # shift of all walls for one turn through each seam
    turn, _ = te.shares(foam)
    _, e, v = te.corner_levels(foam, turn, t)
    V = v[:, :, :2]
    K = np.einsum("cxab,jba->cxj", np.einsum("cva,cvx,cvb->cxab", V.conj(), foam.around, V), PAULI).real / 2
    u, s, r = np.linalg.svd(K)
    sign = np.sign(np.linalg.det(K))
    hand = 1. if (sign > 0).mean() > .5 else -1.
    fix = np.ones((foam.nc, 3))
    fix[:, 2] = hand * np.linalg.det(u) * np.linalg.det(r)
    spin = np.array([pair_of(R) for R in hand * np.einsum("cxi,ci,cij->cxj", u, fix, r)])
    at = np.einsum("cab,cb,cdb->cad", spin, e[:, :2] - e[:, :2].mean(), spin.conj())
    local = np.zeros((foam.nc, 6))
    for k, (i, j) in enumerate(te.PAIRS):
        local[:, k] = turn[:, {(1, 2): 0, (1, 3): 1, (2, 3): 2}[(i, j)]] if i else 0
    ends = te.seam_ends(foam)
    hops = np.empty((foam.ns, 2, 2), complex)
    for f, (p, q) in enumerate(ends):
        shared = [z for z in foam.voxels[p] if z in foam.voxels[q]]
        ip, iq = [list(foam.voxels[p]).index(z) for z in shared], [list(foam.voxels[q]).index(z) for z in shared]
        # the shifts of the three voxels' phases that take the field after the hop to that of corner q, by the three walls alike
        A, B, D = (local[q, te.PAIRS.index((iq[i], iq[j]))] - local[p, k] - a[foam.walls[p, k], f] * foam.d2[p, f] for i, j in ((0, 1), (0, 2), (1, 2)) for k in [te.PAIRS.index((ip[i], ip[j]))])
        rest = np.angle(np.exp(1j * (A + D - B)))               # nought but for the box: every other corner takes in one part in foam.nc
        assert abs(rest) < 4 * te.TURN / foam.nc
        chi = [0, A - rest / 3, B + rest / 3]
        M = spin[q] @ V[q][iq].conj().T @ (np.exp(1j * np.array(chi))[:, None] * V[p][ip]) @ spin[p].conj().T
        hops[f] = M * np.exp(-1j * np.angle(np.trace(M)))
    way = foam.middle[ends[:, 1]] - foam.middle[ends[:, 0]]
    way -= foam.side * np.round(way / foam.side)
    return {"at": at, "ends": ends, "hops": hops, "way": way, "gap": e[:, 1] - e[:, 0], "same hand": float((sign == hand).mean())}


def levels(foam, x, k, strength, lowest=False):
    """All levels at a wave number, or the lowest two with their states."""
    H = np.zeros((foam.nc, 2, foam.nc, 2), complex)
    c = np.arange(foam.nc)
    H[c, :, c, :] = x["at"]
    p, q = x["ends"].T
    M = -strength * np.exp(-1j * x["way"] @ k)[:, None, None] * x["hops"]
    np.add.at(H, (q, slice(None), p), M)
    np.add.at(H, (p, slice(None), q), M.conj().transpose(0, 2, 1))
    H = H.reshape(2 * foam.nc, -1)
    return eigh(H, subset_by_index=[0, 1], overwrite_a=True, check_finite=False) if lowest else np.linalg.eigvalsh(H)


if __name__ == "__main__":
    name, size, crossings, chance = sys.argv[1], int(sys.argv[2]), sys.argv[3], int(sys.argv[4])
    make = {"Kelvin": te.kelvin, "Weaire-Phelan": te.weaire_phelan, "left": our_net, "right": lambda m: our_net(m, True), "left-screw": screwed, "right-screw": lambda m: screwed(m, True)}
    foam = te.Foam(*(make[name](size) if name in make else te.evened(size, int(name))))
    x = pieces(foam, crossings == "area")
    data = {"foam": name, "voxels": foam.n, "corners": foam.nc, "side, mean distances": foam.side, "corners whose split is over 1e-6 hop": float((x["gap"] > 1e-6).mean()),
            "split, root of the mean square, hops": float(np.sqrt((x["gap"] ** 2).mean())), "corners with the usual hand": x["same hand"], "hop strength": {}}
    rng = np.random.default_rng(1830)
    waves = rng.normal(size=(chance, 3))
    waves *= (rng.random(chance) * 3 / np.linalg.norm(waves, axis=1))[:, None]           # wave numbers up to 3/d, any way in space
    ways = np.vstack([np.eye(3)[0], np.ones(3) / 3 ** .5, rng.normal(size=3)])
    ways[2] /= np.linalg.norm(ways[2])
    for s in STRENGTHS:
        apart = [float(np.diff(levels(foam, x, k, s).reshape(-1, 2), axis=1).max()) for k in waves]
        row = {"two levels of a pair apart by at most, hops": max(apart)}
        if name[:4] in ("left", "righ"):
            split, lean = [], []
            for way in ways:
                for k in SLOW:
                    e, v = levels(foam, x, k * way, s, True)
                    low = v[:, 0].reshape(-1, 2)
                    split.append((e[1] - e[0]) / k)
                    lean.append(np.einsum("ca,xab,cb,x->", low.conj(), PAULI, low, way).real)
            row["lowest two apart, over the wave number, hop d"] = np.reshape(split, (3, -1))
            row["the lower one points along the way by"] = np.reshape(lean, (3, -1))
            row["at rest apart by, hops"] = float(np.diff(levels(foam, x, np.zeros(3), s, True)[0])[0])
        data["hop strength"][str(s)] = row
    os.environ["TE_OUT"] = os.environ.get("TR_OUT", str(HERE / "out"))
    te.save("way_%s_%d_%s.json" % (name, foam.n, crossings), data)
    print(name, crossings, "voxels", foam.n, "corners", foam.nc, "side %.2f" % foam.side, "| uneven %.3f of the corners, split %.3f hops" % (data["corners whose split is over 1e-6 hop"], data["split, root of the mean square, hops"]), "usual hand %.3f" % x["same hand"])
    for s, row in data["hop strength"].items():
        print("   strength", s, "pairs apart by at most %.1e" % row["two levels of a pair apart by at most, hops"], *(["at rest %.1e | split over wave number" % row["at rest apart by, hops"], np.round(row["lowest two apart, over the wave number, hop d"], 4).tolist(),
              "| leans", np.round(row["the lower one points along the way by"], 3).tolist()] if name[:4] in ("left", "righ") else []))
