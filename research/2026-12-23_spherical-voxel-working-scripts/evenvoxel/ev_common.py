"""Voxels that only take half units in twos (question 259, fifth part; lines Q2145 to Q2149): what the ev_ scripts share.

A net has places and links. Two are used: voxels and their walls, where the rings are the seams (three walls each), and corners and their seams,
where the rings are the walls. If halves cost nothing, every link carries a sign for good, and only the signs round the rings count. The sea of
one kind of end, an electron with its positron, then has a level for each pattern of signs (Sea in footprints/fp_common.py; pairs = 1, steps r).
"""
import json
import os
import sys
from pathlib import Path

import numpy as np

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE.parent / x) for x in ("footprints", "topspeed", "flywheel", "corners")]
from fp_common import KINDS, SIGMA, Sea, foam                       # noqa: E402,F401

OUT = Path(os.environ.get("EV_OUT", HERE / "out"))
CAP = dict(alike=.850, area=.849)                       # steps over pairs at which the first electron wave outruns light on Kelvin's foam (section 9PN)
BEAT = 1.054571817e-34 * 299792458 / 3.5e-29            # hbar c / d in joules, d the widest voxel


def save(name, data):
    OUT.mkdir(parents=True, exist_ok=True)
    plain = lambda x: x.tolist() if hasattr(x, "tolist") else str(x)
    (OUT / name).write_text(json.dumps(data, indent=1, default=plain) + "\n")


def load(name):
    return json.loads((OUT / name).read_text())
