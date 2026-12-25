"""Added after the fixed lines. How many own lengths thick must the wall be for the electron's weight?
(1) If only the vacuum's measured bias can join the two halves: weight = bias * exp(-x).
(2) If the wall itself joins them at its full strength. A wall that fits on a voxel is w thick and x own lengths deep, so its strength is x hbar c / w
    and the weight is x exp(-x) hbar c / w. The bigger root is the thick wall."""
import numpy as np

from sh_lib import BIAS, ELECTRON, HBARC, VOXEL, save


def thick(goal):
    x = 40.0
    for _ in range(200):
        x = np.log(x / goal)
    return float(x)


db = lambda x: float(20 * x / np.log(10))
first = float(np.log(BIAS / ELECTRON))
rows = []
for spacing in (VOXEL, 1.616255e-35):
    for share in (0.1, 0.3, 0.5):
        w = share * spacing / 2
        x = thick(ELECTRON * w / HBARC)
        rows.append([spacing, share, x, 20 * np.log10(HBARC * x / w / ELECTRON), x * HBARC / w])
save("depths", {"the bias alone joins the halves: own lengths, dB": [first, db(first)],
                "one own length of the measured bias, m; over the radius of a voxel 3.5e-29 m across": [HBARC / BIAS, HBARC / BIAS / (VOXEL / 2)],
                "the wall itself joins them: spacing in m, thickness over a voxel's radius, own lengths, dB, the wall's strength in GeV": rows})
