"""The energy ledger in joules, for voxels 3.5e-29 m apart, and what a unit, a step and a price come to.

A beat is hbar c / d, with d the mean distance of neighbors on Kelvin's foam. Near rest an end with half-turned pairs of strength p on its
14 walls runs at the speed p times the sum of cos^2 over the distance; light's speed fixes p. A voxel's unit costs U = hbar^2 / inertia; for
the inertia hbar d / c that is one beat. A row in good order gives 1.40148 J a voxel (White and Huse 1993).
"""
import numpy as np

import re_common as re

HBAR, C, D, ELECTRON = 1.054571817e-34, 2.99792458e8, 3.5e-29, 8.1871057880e-14
beat = HBAR * C / D
way = np.array([[x, y, z] for x in (-.5, .5) for y in (-.5, .5) for z in (-.5, .5)] + [s * np.eye(3)[i] for i in range(3) for s in (1, -1)])
size = np.linalg.norm(way, axis=1)
slope = float((way[:, 0] * way[:, 0] / size).sum()) / size.mean()          # sum of n_x way_x, in mean distances
pair = beat / slope
out = {"beat": beat, "slope": slope, "pair (and step) at light's speed": pair, "price of an end, 14 steps": 14 * pair,
       "price on foams without order, 14.65 to 15.64 steps": [14.65 * pair, 15.64 * pair], "won back by moving, all but": ELECTRON,
       "match needed, one part in": 14 * pair / ELECTRON, "positron with the wrong arrow, 28 steps": 28 * pair,
       "an end that does not exclude, at least 2.07 to 2.83 steps": [2.071 * pair, 2.83 * pair],
       "a voxel's unit, U": beat, "a contact has to give, for each wall of a row": beat / 1.40148403897}
for k, v in out.items():
    print("%-62s %s" % (k, np.array2string(np.array(v), precision=4)))
re.save("ledger.json", out)
