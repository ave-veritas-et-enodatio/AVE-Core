"""Q1827: what of the split's pattern stands still if every voxel trembles about a place of its own?

Each voxel of a foam is moved by chance about its place, many times over. The arrow of the split at each corner is worked out
anew for each drawing, and so are the longest waves of the pattern. What two drawings have in common stands still.
Usage: tr_place.py <Kelvin or a number> <voxels> <stray, in mean distances> <drawings> [further set]. Writes out/place_<foam>_<stray>[_<set>].json.
On Kelvin's foam the sum of the drawings is kept as well, so that several sets can be taken together."""
import itertools
import os
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(Path(os.environ.get("AVE_SCRIPTS", HERE.parent)) / "twoends"))
import te_common as te                                          # noqa: E402  (foams, corners and their levels)
from te_uneven import pointing                                  # noqa: E402
from scipy.spatial import cKDTree                               # noqa: E402

NEAR = 60                                                       # corners that share a partner end's turn
LONG = np.array([n for n in itertools.product(range(-2, 3), repeat=3) if 0 < sum(x * x for x in n) <= 4 and n > (0, 0, 0)])
WAYS = [(by_area, by_room) for by_area in (False, True) for by_room in (False, True)]
NAMES = ["crossings %s, corners %s" % ("by wall area" if a else "alike", "by the room they have" if r else "alike") for a, r in WAYS]


def shares_nearby(foam, m, at_once=64):
    """As te_uneven.shares_nearby, for many corners at once."""
    ends, diag, cond = te.seam_ends(foam), foam.corner_net().diagonal(), 1 / foam.coil[foam.seams]
    here = np.mod(foam.middle, foam.side)
    near = cKDTree(here, boxsize=foam.side).query(here, k=m)[1]
    beyond = np.stack([ends[foam.seams[:, k]].sum(1) - np.arange(foam.nc) for k in range(4)], 1)
    out, where = np.empty((foam.nc, 4)), np.full((at_once, foam.nc), -1)
    for a in range(0, foam.nc, at_once):
        c = np.arange(a, min(a + at_once, foam.nc))
        b, idx = np.arange(len(c)), near[c]
        where[b[:, None], idx] = np.arange(m)
        A = np.zeros((len(c), m, m))
        A[:, range(m), range(m)] = diag[idx]
        j = where[b[:, None, None], beyond[idx]]
        i, r, k = np.nonzero(j >= 0)
        A[i, r, j[i, r, k]] = -cond[idx[i, r], k]
        rhs, me = np.zeros((len(c), m, 1)), where[b, c]
        rhs[b, me] = 1
        lam = np.linalg.solve(A, rhs)[:, :, 0]
        jj = where[b[:, None], beyond[c]]
        out[c] = cond[c] * (lam[b, me][:, None] - np.where(jj >= 0, lam[b[:, None], jj], 0))
        where[b[:, None], idx] = -1
    sign = np.stack([np.asarray(foam.d2[np.arange(foam.nc), foam.seams[:, k]]).ravel() for k in range(4)], 1)
    return te.TURN * out * sign / out.sum(1)[:, None]


def long_waves(pts, side):
    """The split's pattern in the longest waves of the box, one table for each way of counting, and the mean square of the split."""
    foam = te.Foam(pts, side)
    turn = shares_nearby(foam, NEAR)
    room = np.abs(np.linalg.det(foam.around[:, 1:] - foam.around[:, :1])) / 6
    wave = np.exp(-2j * np.pi / foam.side * (foam.middle @ LONG.T))
    out, size = [], []
    for by_area in (False, True):
        F, gap, _ = pointing(foam, turn, foam.crossing(by_area))
        for weight in (np.ones(foam.nc), room / room.mean()):
            out.append(wave.T @ (F * weight[:, None]))
            size.append((gap ** 2).mean())
    return np.array(out), np.array(size), foam


if __name__ == "__main__":
    name, size, stray, many, further = sys.argv[1], int(sys.argv[2]), float(sys.argv[3]), int(sys.argv[4]), [int(x) for x in sys.argv[5:6]]
    pts, side = te.kelvin(round((size / 2) ** (1 / 3))) if name == "Kelvin" else te.evened(size, int(name))
    still, square, foam = long_waves(pts, side)
    d = side / foam.side
    rng = np.random.default_rng([ord(name[0]), len(pts), round(1000 * stray)] + further)
    drawn, squares = [], []
    for _ in range(many):
        w, s, _ = long_waves(np.mod(pts + rng.normal(size=pts.shape) * stray * d / 3 ** .5, side), side)
        drawn.append(w)
        squares.append(s)
    drawn = np.array(drawn)
    own = (np.abs(drawn) ** 2).sum((0, 2, 3))
    common = ((np.abs(drawn.sum(0)) ** 2).sum((1, 2)) - own) / (many * (many - 1))
    before, own = (np.abs(still) ** 2).sum((1, 2)), own / many
    data = {"foam": name, "voxels": len(pts), "corners": foam.nc, "stray, mean distances": stray, "drawings": many, "waves": len(LONG), "longest and shortest wave number (1/d)": [2 * np.pi / foam.side, 4 * np.pi / foam.side],
            "split, root of the mean square, still and trembling, hops": [[float(a ** .5), float(b ** .5)] for a, b in zip(square, np.mean(squares, 0))]}
    for i, way in enumerate(NAMES):
        row = {"power of the long waves for each corner, foam as it is": before[i] / foam.nc / len(LONG), "one drawing": own[i] / foam.nc / len(LONG), "common to two drawings": common[i] / foam.nc / len(LONG),
               "common over one drawing, power": common[i] / own[i]}
        if name == "Kelvin":
            total = drawn[:, i].sum(0)
            row["sum of the drawings, real and imaginary"], row["sum of their squares"] = [total.real, total.imag], own[i] * many
        else:
            row["stands still, power"] = common[i] / before[i]
            row["stands still, size"] = max(common[i] / before[i], 0) ** .5
        data[way] = row
    out = Path(os.environ.get("TR_OUT", HERE / "out"))
    os.environ["TE_OUT"] = str(out)
    te.save("place_%s.json" % "_".join([name, "%g" % stray] + [str(x) for x in further]), data)
    print(name, "stray", stray, "| " + " | ".join("%s: %s, common/one drawing %.4f" % (w, "still %.3f in size" % data[w]["stands still, size"] if name != "Kelvin" else "", data[w]["common over one drawing, power"]) for w in NAMES))
