"""Foams as voxels, walls, seams and corners, and the resting field round an end of a partner line.

Used by the other te_ scripts. Voxels are the points, a wall joins two of them, a seam three, a corner four.
Lengths are in mean distances d of neighbors, crossings in hops (the mean crossing of a foam is 1), phases in radians.
"""
import itertools
import json
import os
import sys
from pathlib import Path

import numpy as np
import scipy.sparse as sp
import scipy.sparse.csgraph as graph
import scipy.sparse.linalg as spla

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(Path(os.environ.get("AVE_SCRIPTS", HERE.parent)) / "flowing_net"))
import fn_common as fn          # noqa: E402  (cuts a periodic cube into blocks between points)

PAIRS = list(itertools.combinations(range(4), 2))       # the six walls at a corner
TRIPLES = list(itertools.combinations(range(4), 3))     # its four seams
TURN = 2 * np.pi


def plain(x):
    return x.tolist() if isinstance(x, (np.ndarray, np.generic)) else float(x)


def save(name, data):
    out = Path(os.environ.get("TE_OUT", HERE / "out"))
    out.mkdir(parents=True, exist_ok=True)
    (out / name).write_text(json.dumps(data, indent=1, default=plain) + "\n")


# ---------------------------------------------------------------- points

def lattice(base, m):
    """m^3 cubic cells of a crystal, in a cube of side (number of points)^(1/3)."""
    cells = np.array(list(itertools.product(range(m), repeat=3)))
    p = (cells[:, None] + np.array(base)[None]).reshape(-1, 3) / m
    side = len(p) ** (1 / 3)
    return np.mod(p + 0.0123, 1) * side, side


def kelvin(m):
    return lattice([(0, 0, 0), (.5, .5, .5)], m)


def weaire_phelan(m):
    return lattice([(0, 0, 0), (.5, .5, .5), (.25, .5, 0), (.75, .5, 0), (0, .25, .5), (0, .75, .5), (.5, 0, .25), (.5, 0, .75)], m)


def middles(net, pts):
    """The middle of each voxel, from the right-angled pieces between a point, a wall, a seam and a corner."""
    x, cen = net["x"], net["cen"]
    vol, mom = np.zeros(net["n"]), np.zeros((net["n"], 3))
    for f in TRIPLES:
        far = ({0, 1, 2, 3} - set(f)).pop()
        p = x[:, list(f)]
        nrm = np.cross(p[:, 1] - p[:, 0], p[:, 2] - p[:, 0])
        nrm /= np.linalg.norm(nrm, axis=1)[:, None]
        up = ((cen - p[:, 0]) * nrm).sum(1)
        h = up * np.sign(((x[:, far] - p[:, 0]) * nrm).sum(1))
        foot = cen - up[:, None] * nrm
        for i, j in ((0, 1), (0, 2), (1, 2)):
            pi, pj, pk = p[:, i], p[:, j], p[:, 3 - i - j]
            mid, e = (pi + pj) / 2, pj - pi
            length = np.linalg.norm(e, axis=1)
            e = e / length[:, None]
            inw = pk - pi - ((pk - pi) * e).sum(1)[:, None] * e
            inw /= np.linalg.norm(inw, axis=1)[:, None]
            v = length / 2 * ((foot - mid) * inw).sum(1) * h / 6
            for a, q in ((i, pi), (j, pj)):
                who = net["t"][:, f[a]]
                np.add.at(vol, who, v)
                np.add.at(mom, who, v[:, None] * ((mid - q) + (foot - q) + (cen - q)) / 4)
    assert abs(vol.sum() / net["side"] ** 3 - 1) < 1e-9
    return pts + mom / vol[:, None]


def evened(n, seed, rounds=3):
    """n points thrown at random, each moved a few times to the middle of its voxel."""
    side = n ** (1 / 3)
    pts = np.random.default_rng(seed).random((n, 3)) * side
    for _ in range(rounds):
        pts = np.mod(middles(fn.blocks(pts, side), pts), side)
    return pts, side


# ---------------------------------------------------------------- the foam

class Foam:
    def __init__(self, pts, side):
        net = fn.blocks(pts, side)
        d = net["len"].mean()
        self.n, self.nw, self.ns, self.nc = net["n"], net["ne"], net["nf"], net["nt"]
        self.side, self.pts = side / d, pts / d
        self.voxels = net["t"]                                  # the four voxels of a corner, in rising order
        self.around = (net["x"] - net["cen"][:, None]) / d      # where they lie, seen from the corner
        self.middle = net["cen"] / d
        self.walls, self.seams = net["e_of_t"], net["f_of_t"]   # of a corner, ordered as PAIRS and TRIPLES
        self.ends, self.way = net["e_ends"], net["e_vec"] / d   # a wall's two voxels and the way across
        self.d0 = net["end"].tocsr()                            # phase of voxels -> of walls
        self.d1 = net["ring"].T.tocsr()                         # walls -> round a seam
        self.d2 = net["port"].T.tocsr()                         # seams -> out of a corner
        self.area = net["dual_area"] / d ** 2
        self.store = net["dual_area"] / net["len"] / d          # a wall's store: area over distance
        self.coil = net["dual_len"] / net["area"] * d           # a seam's hold: its length over the area of its ring
        self.length = net["dual_len"] / d
        assert self.coil.min() > 0 and self.store.min() > -1e-12

    def crossing(self, by_area):
        return self.area / self.area.mean() if by_area else np.ones(self.nw)

    def corner_net(self):
        """Seams as conductors between corners: the table that spreads a partner end's turn."""
        return (self.d2 @ sp.diags(1 / self.coil) @ self.d2.T).tocsc()


def corner_levels(foam, turn, t, pull=None, which=None):
    """Levels and states of a line's end on the four voxels of every corner.

    turn: the phase round each of the corner's seams, one row for each corner, ordered as TRIPLES
    t:    the crossing of each wall; pull: a constant force on the line's end, one row for each corner
    """
    c = np.arange(foam.nc) if which is None else which
    H = np.zeros((len(c), 4, 4), complex)
    phase = {(1, 2): turn[:, 0], (1, 3): turn[:, 1], (2, 3): turn[:, 2]}
    for k, (i, j) in enumerate(PAIRS):
        h = -t[foam.walls[c, k]] * np.exp(1j * phase.get((i, j), np.zeros(len(c))))
        H[:, j, i], H[:, i, j] = h, h.conj()
    if pull is not None:
        H[:, range(4), range(4)] = -np.einsum("cvx,cx->cv", foam.around[c], pull)
    return H, *np.linalg.eigh(H)


def shares(foam):
    """How the one whole turn of a partner's end is shared among the four seams of its corner, for every corner:
    the resting field with an even background far away. Rows ordered as TRIPLES, signs as the seams run."""
    G = np.linalg.inv(foam.corner_net().toarray() + np.full((foam.nc, foam.nc), 1 / foam.nc))
    col = foam.d2.T.tocsr()                                     # seams x corners
    out = np.empty((foam.nc, 4))
    for k in range(4):
        f = foam.seams[:, k]
        lo = np.asarray(col[f].multiply(G.T[np.arange(foam.nc)]).sum(1)).ravel()
        out[:, k] = lo / foam.coil[f]
    sign = np.stack([np.asarray(foam.d2[np.arange(foam.nc), foam.seams[:, k]]).ravel() for k in range(4)], 1)
    total = (out * sign).sum(1)
    assert np.abs(total - (1 - 1 / foam.nc)).max() < 1e-8
    return TURN * out / total[:, None], sign


# ---------------------------------------------------------------- moves

def seam_ends(foam):
    """The two corners at the ends of each seam: first the one that it leaves the way the seam counts."""
    m = foam.d2.tocoo()
    ends = np.zeros((foam.ns, 2), int)
    ends[m.col[m.data > 0], 0] = m.row[m.data > 0]
    ends[m.col[m.data < 0], 1] = m.row[m.data < 0]
    return ends


def along_seams(foam):
    """The corners as a net joined by seams, each as long as it is."""
    a, b = seam_ends(foam).T
    return sp.csr_matrix((np.tile(foam.length + 1e-6, 2), (np.r_[a, b], np.r_[b, a])), shape=(foam.nc, foam.nc))


def wall(foam, corner, v, w):
    """The wall between two of a corner's voxels, and the sign of going from v to w."""
    i, j = list(foam.voxels[corner]).index(v), list(foam.voxels[corner]).index(w)
    k = PAIRS.index((min(i, j), max(i, j)))
    e = foam.walls[corner, k]
    return e, (1 if i < j else -1)


class Field:
    """Shifts of the walls' phases when a partner's end is carried along seams, slowly and with no push on charges."""

    def __init__(self, foam):
        self.f = foam
        C = sp.diags(foam.store)
        self.right = TURN * foam.d1.T @ sp.diags(foam.coil)
        even = C @ foam.d0
        self.K = (foam.d1.T @ sp.diags(foam.coil) @ foam.d1 + even @ even.T).tocsr()
        self.near = sp.diags(1 / self.K.diagonal())
        self.even = (foam.way, C @ foam.way)                    # the even field of a box that repeats

    def shift(self, seams, signs):
        s = np.zeros(self.f.ns)
        np.add.at(s, seams, signs)
        a, bad = spla.cg(self.K, self.right @ s, rtol=1e-11, maxiter=20000, M=self.near)
        assert bad == 0
        w, cw = self.even
        a = a - w @ np.linalg.solve(w.T @ cw, cw.T @ a)
        round_seams = self.f.d1 @ a - TURN * s               # what is left is the field at rest
        assert np.abs(self.f.d1.T @ (self.f.coil * round_seams)).max() < 1e-7
        return a
