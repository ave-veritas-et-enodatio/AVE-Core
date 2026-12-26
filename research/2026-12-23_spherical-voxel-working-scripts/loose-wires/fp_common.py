"""Prices of line ends and partner ends at rest, on the cubic net and on foams.

Used by the other fp_ scripts. Lengths are in mean distances d of neighbors, energies in hops (hbar c / 2d). A wire with the push a
has 4 pi a hbar c / 2 for each unit of line squared over the walls' store, and its rings are held with 1 / (4 pi a). So line ends q on
voxels cost 4 pi a q G q, partner ends m at corners pi / a m G' m, where G spreads lines over walls and G' partner lines over seams.
"""
import json
import os
import sys
from functools import lru_cache
from pathlib import Path

import numpy as np
from scipy.integrate import quad
from scipy.special import ive

HERE = Path(__file__).resolve().parent
ROOT = Path(os.environ.get("AVE_SCRIPTS", HERE.parent))
sys.path[:0] = [str(ROOT / "twoends"), str(ROOT / "joint")]
import te_common as te          # noqa: E402  (the foams of section 9CN: voxels, walls, seams, corners)

EWALD = 2.837297479             # a charge in a cube that repeats, with an even background
STRANDS = 1 / 40                # the strands' push at the voxels' level
FOAMS = ["Kelvin"] + list(range(10))


def save(name, data):
    out = Path(os.environ.get("FP_OUT", HERE / "out"))
    out.mkdir(parents=True, exist_ok=True)
    (out / name).write_text(json.dumps(data, indent=1, default=lambda x: x.tolist() if isinstance(x, (np.ndarray, np.generic)) else float(x)) + "\n")


@lru_cache(None)
def cubic(x, y, z):
    """The endless cubic net: how a unit spreads, seen x, y, z steps away."""
    f = lambda t: ive(x, 2 * t) * ive(y, 2 * t) * ive(z, 2 * t)
    far = 400.
    tail = 2 * (4 * np.pi) ** -1.5 * far ** -.5             # from the leading term, t^(-3/2)
    return sum(quad(f, a, b, epsabs=1e-12, limit=200)[0] for a, b in ((0, 1), (1, 10), (10, 100), (100, far))) + tail


class Net:
    """G for voxels, G' for corners, and the voxels round each corner."""

    def __init__(self, name):
        self.name = name
        if name == "cubic":
            at = np.array([(x, y, z) for x in (0, 1) for y in (0, 1) for z in (0, 1)])
            G = np.array([[cubic(*sorted(abs(a - b))) for b in at] for a in at])
            self.G, self.round = G, np.arange(8)[None]
            self.own, self.corner = np.diag(G), np.array([G[0, 0]])
            self.next = np.array([2 * (G[0, 0] + cubic(0, 0, 1))])          # two partner ends on neighboring corners
            return
        foam = te.Foam(*(te.kelvin(6) if name == "Kelvin" else te.evened(300, int(name))))
        self.foam = foam
        far = EWALD / (4 * np.pi * foam.side)
        LV = (foam.d0.T @ (foam.d0.multiply(foam.store[:, None]))).toarray()
        LC = foam.corner_net().toarray()
        self.G = np.linalg.inv(LV + 1 / foam.n) - 1 / foam.n + far
        C = np.linalg.inv(LC + 1 / foam.nc) - 1 / foam.nc + far
        self.round = foam.voxels
        self.own, self.corner = np.diag(self.G), np.diag(C)
        a, b = te.seam_ends(foam).T
        self.next = C[a, a] + C[b, b] + 2 * C[a, b]

    def laid(self, q):
        """Cost over 4 pi a of line ends laid on the voxels round each corner, one row for each corner."""
        r = self.round
        return np.einsum("ci,cij,cj->c", q, self.G[r[:, :, None], r[:, None, :]], q)


def line(a, g):
    return 4 * np.pi * a * g


def partner(a, g):
    return np.pi / a * g
