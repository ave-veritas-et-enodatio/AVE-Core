"""Finds the foams of section 9CN (twoends/te_common.py) and saves outputs. Used by the other tw_ scripts."""
import json
import os
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
SCRIPTS = Path(os.environ.get("AVE_SCRIPTS", HERE.parent))
sys.path.insert(0, str(SCRIPTS / "twoends"))
import te_common as te          # noqa: E402

FOAMS = [str(k) for k in range(1, 11)]                          # the ten foams without order of section 9CN, 200 voxels each
KINDS = {"crossings alike": False, "crossings by wall area": True}


def foam(name, size=None):
    """Kelvin's foam with size^3 cells of two voxels, or a foam without order with that many voxels."""
    return te.Foam(*(te.kelvin(size or 4) if name == "Kelvin" else te.evened(size or 200, int(name))))


def save(name, data):
    out = Path(os.environ.get("TW_OUT", HERE / "out"))
    out.mkdir(parents=True, exist_ok=True)
    plain = lambda x: x.tolist() if isinstance(x, (np.ndarray, np.generic)) else float(x)
    (out / name).write_text(json.dumps(data, indent=1, default=plain) + "\n")
