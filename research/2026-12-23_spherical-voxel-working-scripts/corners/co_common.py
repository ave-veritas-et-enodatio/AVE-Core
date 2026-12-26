"""A foam as a net of its corners (question 155, lines Q1868 to Q1880): what the co_ scripts share.

Places are the corners, links are the seams, rings are the walls. Every corner has four seams. Foams are those of section 9CN
(twoends/te_common.py); lengths are in mean seam lengths. The names n, nw, ends, way, area and side are those that Sea in footprints/fp_common.py
asks for, with a seam in the place of a wall.
"""
import json
import os
import sys
from pathlib import Path

import numpy as np

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
ROOT = Path(os.environ.get("AVE_SCRIPTS", HERE.parent))
sys.path[:0] = [str(ROOT / x) for x in ("footprints", "row-end", "rows", "twoends", "flowing_net", "looseends", "fieldlines")]
import te_common as te          # noqa: E402

OUT = Path(os.environ.get("CO_OUT", HERE / "out"))
KINDS = 24
FOAMS = ("kelvin", "1", "2", "3")


def save(name, data):
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / name).write_text(json.dumps(data, indent=1, default=te.plain) + "\n")


def load(name):
    return json.loads((OUT / name).read_text())


class Net:
    def __init__(self, foam):
        self.foam, self.n, self.nw, self.ns, self.nv = foam, foam.nc, foam.ns, foam.nw, foam.n      # corners, seams, walls, voxels
        self.ends = te.seam_ends(foam)
        unit = foam.length.mean()                       # one seam, in distances of neighboring voxels
        side = np.broadcast_to(np.asarray(foam.side, float), (3,))
        step = foam.middle[self.ends[:, 1]] - foam.middle[self.ends[:, 0]]
        step -= side * np.round(step / side)            # the short way through the box, unless the seam's own length says otherwise
        for e in np.flatnonzero(np.abs(np.linalg.norm(step, axis=1) - foam.length) > 1e-6):
            shifts = np.array(np.meshgrid(*[(-1, 0, 1)] * 3)).reshape(3, -1).T * side
            step[e] += shifts[np.argmin(np.abs(np.linalg.norm(step[e] + shifts, axis=1) - foam.length[e]))]
        assert np.abs(np.linalg.norm(step, axis=1) - foam.length).max() < 1e-6
        self.unit, self.way, self.side, self.area = unit, step / unit, side / unit, np.ones(self.nw)
        self.pts = foam.middle / unit
        self.ports = [[] for _ in range(self.n)]        # of a corner: (seam, other corner, +1 if the seam runs away from here)
        for e, (a, b) in enumerate(self.ends):
            self.ports[a].append((e, b, 1))
            self.ports[b].append((e, a, -1))
        assert all(len(p) == 4 for p in self.ports)
        d1 = foam.d1.tocsc()
        self.rings = [self.round(d1.indices[d1.indptr[w]:d1.indptr[w + 1]], d1.data[d1.indptr[w]:d1.indptr[w + 1]]) for w in range(self.ns)]
        self.walls_of = [[] for _ in range(self.nv)]    # of a voxel: (wall, +1 if the wall runs away from it)
        for w, (a, b) in enumerate(foam.ends):
            self.walls_of[a].append((w, 1))
            self.walls_of[b].append((w, -1))

    def round(self, seams, signs):
        """The way round a wall: [(corner, seam to the next corner)], in the wall's own sense."""
        left = {int(e): s for e, s in zip(seams, signs)}
        e, s = next(iter(left.items()))
        out, first = [], int(self.ends[e][0 if s > 0 else 1])
        at = first
        while left:
            e = next(e for e, s in left.items() if self.ends[e][0 if s > 0 else 1] == at)
            s = left.pop(e)
            out.append((at, e))
            at = int(self.ends[e][1 if s > 0 else 0])
        assert at == first
        return out


def net(which, voxels=16):
    """Kelvin's foam or a foam without order from the seed `which`, as a net of corners."""
    if which == "kelvin":
        return Net(te.Foam(*te.kelvin(max(2, round((voxels / 2) ** (1 / 3))))))
    return Net(te.Foam(*te.evened(voxels, int(which))))


if __name__ == "__main__":
    for which in FOAMS:
        x = net(which, 54)
        sizes = np.bincount([len(r) for r in x.rings])
        turn = [np.degrees(np.arccos(np.clip([a[2] * b[2] * x.way[a[0]] @ x.way[b[0]] / np.linalg.norm(x.way[a[0]]) / np.linalg.norm(x.way[b[0]])
                                              for i, a in enumerate(p) for b in p[:i]], -1, 1))) for p in x.ports]
        print(f"{which:7s} {x.nv} voxels, {x.n} corners, {x.nw} seams, {x.ns} walls; walls with 3, 4, 5, ... corners:", list(sizes[3:]),
              f"odd {sum(sizes[3::2]) / x.ns:.2f}; seam {x.unit:.3f} d, lengths {np.linalg.norm(x.way, axis=1).min():.2f} to {np.linalg.norm(x.way, axis=1).max():.2f};",
              f"angles at a corner {np.mean(turn):.1f} +- {np.std(turn):.1f} degrees")
