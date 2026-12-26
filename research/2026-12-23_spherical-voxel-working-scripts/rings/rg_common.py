"""A vacuum full of rows of voxels (question 259): what the rg_ scripts share.

Foams are those of section 9CN (twoends/te_common.py), lengths in mean distances d of neighbors. One hop is hbar c / 2d, a whole unit on a
voxel costs hbar c / d = 2 hops (section 9PJ). A tied pair is the state sigma.n i sigma_y / sqrt 2 of two halves, one on each side of a wall
with the way n (rolling: half-turned against each other about n).
"""
import json
import os
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = Path(os.environ.get("AVE_SCRIPTS", HERE.parent))
sys.path[:0] = [str(ROOT / x) for x in ("row-end", "rows", "twoends", "flowing_net", "looseends", "fieldlines")]
import te_common as te          # noqa: E402

OUT = Path(os.environ.get("RG_OUT", HERE / "out"))
SIGMA = np.array([[[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]]])
EPS = np.array([[[(i - j) * (j - k) * (k - i) / 2 for k in range(3)] for j in range(3)] for i in range(3)])
UNIT = -1j * EPS                                        # a whole unit on arrows along x, y and z: (L_a)_bc = -i eps_abc
JOULE_HOP = 1.054571817e-34 * 299792458 / (2 * 3.5e-29)  # one hop at 3.5e-29 m


def save(name, data):
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / name).write_text(json.dumps(data, indent=1, default=te.plain) + "\n")


def load(name):
    return json.loads((OUT / name).read_text())


def turned(n):
    """Half a turn about the way n."""
    n = np.asarray(n, float) / np.linalg.norm(n)
    return 2 * np.outer(n, n) - np.eye(3)


def tied(n):
    """The tied pair of a wall with the way n from the first voxel to the second, as a table (half here, half there)."""
    n = np.asarray(n, float) / np.linalg.norm(n)
    return np.tensordot(n, SIGMA, 1) @ np.array([[0, 1], [-1, 0]]) / np.sqrt(2)
