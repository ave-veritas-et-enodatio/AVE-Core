"""Q1620: an opening in the layer. The two faces, of the same radius a (the layer thin beside it), are joined at the rim of a round hole of radius d.
On x = ln tan(half the angle from the hole's middle) a face is a rolled-up plane, and each sort of wave round the axis is two parts on a line:
(-d/dx + F) g = E p f,  (d/dx + F) f = E p g,  F = (half a unit or more, m) - (turns enclosed), p = distance from the axis = a / cosh x.
Nothing leaks through the layer itself here, so that only the opening counts. Rates in rounds of a face, 1/a."""
import numpy as np
from scipy.linalg import eigh_tridiagonal

from sh_lib import ELECTRON, HBARC, VOXEL, save


def rates(d, m, lines, by_the_opening=False, deep=9.0, n=12000, wall=0.0):
    """Lowest rates for an opening of radius d (over a), sort m, and N lines that leave evenly over the faces or all by the opening.
    With wall > 0 the opening is a pipe of that length (over a) through the layer, a stretch wall / d on x.
    At either pole one part blows up and is pinned: for m > 0 the first of the 2n points is a g and the last an f, for m < 0 the other way."""
    rim = np.arctanh(np.sqrt(1 - d * d))                        # x at the rim is -rim: 1 / cosh(rim) = d
    end = rim + deep + 0.5 * wall / d
    X, h = np.linspace(-end, end, 2 * n, retstep=True)          # inner face X < 0, rim (or the pipe's middle) at 0, outer face X > 0
    inward = lambda y: np.maximum(np.abs(y) - 0.5 * wall / d, 0) - rim
    x = inward(0.5 * (X[1:] + X[:-1]))
    F = m - (0 if by_the_opening else lines * (1 - np.tanh(x)) / 2)
    p = 1 / np.cosh(inward(X))
    sign = np.where(np.arange(2 * n - 1) % 2 == 0, 1.0, -1.0) * np.sign(m)
    off = (sign / (2 * h) + F / 2) / np.sqrt(p[1:] * p[:-1])
    return eigh_tridiagonal(np.zeros(2 * n), off, select="v", select_range=(0, 3.0), eigvals_only=True)


def lowest(d, lines, by_the_opening=False):
    return min(float(rates(d, m, lines, by_the_opening)[0]) for m in (0.5, -0.5, 1.5, -1.5))


if __name__ == "__main__":
    out = {}
    table = [[d, lowest(d, 1)] for d in (1e-3, 3e-3, 1e-2, 3e-2, 0.1, 0.2, 0.3, 0.5)]
    out["one line, evenly spread: radius of the opening over the face's, rate in rounds, over half the first"] = [[d, r, r / (d / 2)] for d, r in table]
    out["largest miss of the formula up to a tenth of the radius"] = max(abs(r / (d / 2) - 1) for d, r in table if d <= 0.1)
    out["one line that leaves by the opening: radius of the opening, lowest rate in rounds"] = [[d, lowest(d, 1, True)] for d in (1e-3, 1e-2, 0.1, 0.3, 0.6, 0.9)]
    out["two lines, evenly spread: rates of the pair, by the turn about the hole's axis"] = [[d, float(rates(d, 1.5, 2)[0]), float(rates(d, 0.5, 2)[0])] for d in (1e-2, 0.1)]
    out["no opening to speak of (1e-6), one line: rate, and next"] = [lowest(1e-6, 1), float(rates(1e-6, 0.5, 1)[1]), float(rates(1e-6, -0.5, 1)[0])]
    pipes = [[d, w, float(rates(d, 0.5, 1, wall=w)[0]), float(rates(d, 0.5, 1, wall=w)[0] / (d / 2 * np.exp(-w * (1 - d * d / 2) / (2 * d))))] for d, w in ((0.05, 0.1), (0.05, 0.3), (0.1, 0.3), (0.1, 0.6), (0.2, 0.6))]
    out["added after: a pipe through a wall: its radius, the wall's thickness, rate in rounds, over half the first times exp(-thickness over twice the radius)"] = pipes
    a = VOXEL / 2
    out["voxel of radius 1.75e-29 m: one round in GeV; opening for the electron's weight, over the radius; four openings of a tenth of the radius, rate in rounds"] = [HBARC / a, 2 * ELECTRON * a / HBARC, 4 * 0.1 / 2]
    save("port", out)
