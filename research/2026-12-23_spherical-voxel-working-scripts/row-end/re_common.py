"""Rows of voxels along a line through a foam, and what their contacts do.

Used by the other re_ scripts. The contact between two voxels with one unit each is that of section 9CB (rows/rw_rows.py), with n the line
from middle to middle. Foams are those of section 9CN (twoends/te_common.py), lengths in mean distances of neighbors.
"""
import json
import os
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = Path(os.environ.get("AVE_SCRIPTS", HERE.parent))
sys.path[:0] = [str(ROOT / "rows"), str(ROOT / "twoends"), str(ROOT / "flowing_net")]
import rw_rows as rw            # noqa: E402
import te_common as te          # noqa: E402

OUT = Path(os.environ.get("RE_OUT", HERE / "out"))
SIGMA, L = rw.SIGMA, rw.L


def save(name, data):
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / name).write_text(json.dumps(data, indent=1, default=te.plain) + "\n")


def foam(which, voxels=16):
    """Kelvin's foam, or a foam without order made from the seed `which`."""
    return te.Foam(*te.kelvin(3)) if which == "kelvin" else te.Foam(*te.evened(voxels, int(which)))


class Walls:
    """For every voxel its walls: the neighbor, the way there, the wall's area."""

    def __init__(self, f):
        self.of = [[] for _ in range(f.n)]
        for (i, j), way, area in zip(f.ends, f.way, f.area):
            self.of[i].append((j, way, area))
            self.of[j].append((i, -way, area))
        self.f = f

    def path(self, rng, count, closed=False):
        """A random path of so many walls, larger walls more often, never straight back. closed: also from last to first."""
        while True:
            at, out = int(rng.integers(self.f.n)), []
            while len(out) < count:
                ways = self.of[at]
                p = np.array([w[2] for w in ways])
                if out:
                    p = p * np.array([np.linalg.norm(w[1] + out[-1][0]) > 1e-6 for w in ways])
                to, way, area = ways[rng.choice(len(ways), p=p / p.sum())]
                out.append((way, area))
                at = to
            if not closed or np.linalg.norm(out[0][0] + out[-1][0]) > 1e-6:
                return out


def straight(way):
    return way / np.linalg.norm(way)


def flat_wall(way, area):
    """How firmly a wall glued evenly over its area resists sliding (times r squared), and twisting and rolling over that."""
    r2, a2 = (way @ way) / 4, area / np.pi
    return area * r2, a2 / 2 / r2, a2 / 4 / r2
