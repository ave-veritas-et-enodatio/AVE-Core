"""Shared numbers and small tools of the folder edge/, which works the two test notes of the evening:
Q1747 to Q1762, research/2026-12-25_can-a-black-holes-edge-be-where-the-vacuum-loses-its-bonds-..._prereg.md
Q1763 to Q1776, research/2026-12-25_what-if-a-black-holes-edge-is-the-same-vacuum-in-another-state-..._prereg.md

  eg_skins.py    closed sums, each by a second way          eg_swaps.py   what a swap takes from light and from a shake
  eg_rest.py     rows of voxels at rest                     eg_line.py    voxels with paces of their own, light's line gone dead
  eg_row.py      the row in a vacuum that runs in           eg_figures.py the two pictures
  eg_run.py      all cases on it

Constants come from ../yield/yi_common.py, which loads the books' own file of constants. The tools for sorting waves
on a row that runs in come from ../running_in/ri_swing.py (section 9ED).

Words used in all scripts here. y is the distance in voxels from the place where the rate of whole vacuum would be
nought, in units of the edge's own rate c/2R. A voxel answers at a rate a, a bond pulls with a strength b; whole
vacuum has a = b = y. ye voxels run in for each unit of the edge's own time. mu is a wave's rate in that unit.
"""
import json
import math
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
for folder in ("yield", "running_in"):
    sys.path.insert(0, str(HERE.parent / folder))
import ri_swing as S                                                  # noqa: E402
import yi_common as Y                                                 # noqa: E402

OUT = HERE / "out"
OUT.mkdir(exist_ok=True)
c, G, hbar, kB, SUN, PC, YEAR, LP = Y.c, Y.G, Y.hbar, Y.kB, Y.SUN, Y.PC, Y.YEAR, Y.L_PLANCK
SPACING = 3.5e-29                                                    # m, the most that four ports allow (section 9EC on)
RING = 0.632                                                         # measure of the loudest merger's ring-down (section 9EC)
HEIGHT = 0.059                                                       # what may come back of a wave's height, https://arxiv.org/pdf/2610.12429
LIMIT = HEIGHT**2                                                    # and of its power
SUNS = {"BH1": 9.62, "SgrA": 4.30e6, "M87": 6.5e9}                   # section 9ED


def radius(suns):
    return 2 * G * suns * SUN / c**2


def save(name, data):
    (OUT / name).write_text(json.dumps(data, indent=1, default=float) + "\n")


def load(name):
    return json.loads((OUT / name).read_text())


def smooth(x):
    """A smooth step from 0 at x = 0 to 1 at x = 1, flat at both ends to fourth order."""
    x = np.clip(x, 0.0, 1.0)
    return x**5 * (126 - 420 * x + 540 * x**2 - 315 * x**3 + 70 * x**4)


__all__ = ["HERE", "OUT", "S", "Y", "c", "G", "hbar", "kB", "SUN", "PC", "YEAR", "LP", "SPACING", "RING", "HEIGHT", "LIMIT",
           "SUNS", "radius", "save", "load", "smooth", "math"]
