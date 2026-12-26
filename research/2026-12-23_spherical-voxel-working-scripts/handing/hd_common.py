"""Shared numbers and small tools of the folder handing/, which works the test note of 2026-12-26 on one rule for handing
voxels along (Q1777 to Q1799),
research/2026-12-26_one-rule-for-handing-voxels-along-kirchhoffs-two-laws-for-voxels-and-beats-..._prereg.md

  hd_letters.py  by letters: a mass under way, beats round a loop, drain and whirl in Einstein's equation, the even push
  hd_star.py     a star at rest, and a free ball of voxels
  hd_shell.py    a thin shell that falls in, a second one, and what a shell drives far out
  hd_ball.py     a ball of dust that falls in, one now at a time
  hd_dial.py     how much a voxel may give: from free fall to none, and what clocks say
  hd_books.py    voxels in and out, energy in, stored and out, with and without growth, count against beat
  hd_second.py   the main numbers a second way
  hd_lines.py    the twenty-three lines against the numbers
  hd_picture.py  the two pictures
  hd_check.py    what an independent check found, worked again (added 2026-12-26, 02:30Z)

The rule. Voxels: what comes into a place goes out of it (none made, lost or stored). Beats: added up round a closed loop
the differences come to nought. In standard words: maximal slicing, voxels at right angles to the slices.
A "now" is one such slice. In round shapes, lengths in units of m = GM/c^2 and times in m/c:
    C   strength of the drain: voxels run in at C/r^2 by their own clocks, r the radius of a sphere by its area
    W   how much r grows for each ruler's meter outward along the now, W^2 = 1 - 2/r + C^2/r^4
    N   pace: a voxel's own time for one unit of far time

Constants come from ../yield/yi_common.py, which loads the books' own file of constants.
"""
import json
import math
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "yield"))
import yi_common as Y                                                 # noqa: E402

OUT = HERE / "out"
OUT.mkdir(exist_ok=True)
c, G, hbar, alpha, SUN, PC, YEAR = Y.c, Y.G, Y.hbar, Y.alpha, Y.SUN, Y.PC, Y.YEAR
SPACING = 3.5e-29                                                     # m, an example only: the spacing is open
FULL = 3 * math.sqrt(3) / 4                                           # the full drain, in units of m^2 c
FOLD = 3 * math.sqrt(6) / 4                                           # the published fold of the pace, in m/c
SUNS = {"ten suns": 10.0, "our galaxy's hole": 4.30e6, "M87*": 6.5e9, "the heaviest known": 6.6e10}

EARTH = dict(GM=3.986004418e14, R=6.371e6, R_equator=6.378137e6, J=5.861e33, density=5514.0)   # standard; J as in section 9WC
SPEED = 369.82e3                                                      # m/s, the Sun against the background light, section 9ED
HUBBLE = 67.4e3 / (1e6 * PC)                                          # 1/s, standard
CLOCKS = (14e-9, 11e-9)                                               # (c^2/alpha) d alpha / d Phi, https://arxiv.org/abs/2010.06620v1
WEIGHS = 8.2e3                                                        # J/m^3, energy and pressure of the medium, section 9ED
PRICE = 0.014                                                         # largest price on swelling, https://ar5iv.labs.arxiv.org/html/0907.5201
UNREST = 10.0                                                         # beats, a voxel's own unrest, section 9WB


def length(suns):
    """m = GM/c^2 in meters."""
    return G * suns * SUN / c**2


def save(name, data):
    (OUT / name).write_text(json.dumps(data, indent=1, default=float) + "\n")


def load(name):
    return json.loads((OUT / name).read_text())
