"""Q1621: what the ends of N lines cost the filled sea of one face. All rates of a round face are +- sqrt(n (n + N)) rounds, 2n + N waves each.
The sea is all the lower ones, so its energy is minus their sum. With and without lines the sums differ by a finite amount."""
import numpy as np
from scipy.special import zeta

from sh_lib import ELECTRON, HBARC, VOXEL, load, save

PRINT = {1: 0.265, 2: 0.673, 3: 1.186, 4: 1.787}            # hep-th/0206054, for one two-part wave


def soft(lines, cut):
    """Difference of the sea's energy with and without the lines, every rate weighed by exp(-rate / cut)."""
    n = np.arange(1, int(45 * cut))
    r = np.sqrt(n * (n + float(lines)))
    return float((2.0 * n * n * np.exp(-n / cut)).sum() - ((2 * n + lines) * r * np.exp(-r / cut)).sum())


def let_go(lines):
    """The cut taken away: what is left falls as one over its square, and the next power is taken out too."""
    a, b, c = (soft(lines, k) for k in (100.0, 200.0, 400.0))
    first, second = (4 * b - a) / 3, (4 * c - b) / 3
    return (16 * second - first) / 15


def by_zeta(lines, many=4000):
    """A second way: 2 j sqrt(j^2 - q^2) with q = N/2, its first terms summed by the zeta function, the rest plainly."""
    q = lines / 2
    j = np.arange(1, many + 1) + q
    left = 2 * j * np.sqrt(j * j - q * q) - 2 * j * j + q * q + q ** 4 / (4 * j * j)
    tail = -(q ** 6 / 8) * (1 / (3 * (many + 0.5 + q) ** 3))
    hz = lambda s: zeta_at(s, 1 + q)
    return float(-(left.sum() + tail + 2 * hz(-2) - q * q * hz(0) - q ** 4 / 4 * zeta(2, 1 + q)))


def zeta_at(s, x):
    """Hurwitz zeta at nought and at minus two."""
    return {0: 0.5 - x, -2: -(x ** 3 - 1.5 * x ** 2 + 0.5 * x) / 3}[s]


rows = {str(N): {"soft cut let go": let_go(N), "zeta": by_zeta(N), "in print": PRINT[N]} for N in (1, 2, 3, 4)}
round_ = HBARC / (VOXEL / 2)
one = rows["1"]["zeta"]
save("sea", {"cost to the sea of one face, in rounds, by number of lines": rows,
             "one round on a voxel of radius 1.75e-29 m, GeV and electron weights": [round_, round_ / ELECTRON],
             "one line, both faces at that radius: GeV, electron weights": [2 * one * round_, 2 * one * round_ / ELECTRON],
             "two lines, the same": [2 * rows["2"]["zeta"] * round_, 2 * rows["2"]["zeta"] * round_ / ELECTRON],
             "the two waves near nought, over the end's whole cost": ELECTRON / (2 * one * round_)})
