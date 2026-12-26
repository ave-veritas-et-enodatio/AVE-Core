"""Shared by the scripts of this folder, lines Q2277 to Q2286: a row of waves at a port whose steps can lean, by coils that slide or by a core that leans between fixed coils.

The row and its filled levels are those of ../selfbuilt/sb_row.py: levels +-sqrt(sin^2 k + |f T(k) - s cos q + i d sin q|^2), two spins each, s = a + b, d = a - b.
    a = c exp(x), b = c exp(-x)        c is the even step, x the slide or the lean
    f                                  what is left of the own ties T(k), which run through the walls: 1 for a core, 1 - eta x^2 for coils that slide
Energies in beats for a place, unless said otherwise."""
import os
import sys

for v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS"):
    os.environ.setdefault(v, "1")
import numpy as np                                                                                            # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "selfbuilt"))
import sb_row as sb                                                                                           # noqa: E402

C, LEAN = float(np.sqrt(sb.A * sb.B)), float(0.5 * np.log(sb.A / sb.B))       # even step and lean of the trial's steps
OWN = 3 * sb.TIE                                                              # the own tie a wave would have if its neighbors were held at nought
NEXT = 2 * sb.TIE                                                             # own tie at the nearest other resting points: a reach over it makes a second light electron
BEAT = 903.0                                                                  # joules at 3.5e-29 m
COAT, ELECTRON = 174.1e3, 0.51099895                                          # MeV
GEV = 1.973269804e-16 / 3.5e-29                                               # one beat


def slopes(grid, s, d, f=1.0, count=96):
    """Energy of the filled levels for a place of an endless row, and what they give for each unit of ln f, of s and of d (all counted as gains)"""
    S, T, w = grid
    q = 2 * np.pi * (np.arange(count) + 0.5) / count
    t = f * T[:, None]
    re, im = t - s * np.cos(q), d * np.sin(q)
    root = np.sqrt(S[:, None] + re**2 + im**2)
    mean = lambda y: float(w @ y.mean(axis=1))                                # noqa: E731
    return -2 * mean(root), 2 * mean(t * re / root), 2 * mean(-re * np.cos(q) / root), 2 * mean(im * np.sin(q) / root)


def lean(grid, c, x, f=1.0, count=96):
    """Energy, and the levels' push on the lean x"""
    E, _, gs, gd = slopes(grid, 2 * c * np.cosh(x), 2 * c * np.sinh(x), f, count)
    return E, 2 * c * (gs * np.sinh(x) + gd * np.cosh(x))


def answers(grid, c, count=96):
    """The even row's answer to an arrow, as in sb_steps.py: how much X_a - X_b grows for each unit of a - b"""
    S, T, w = grid
    q = 2 * np.pi * (np.arange(count) + 0.5) / count
    root = np.sqrt(S[:, None] + (T[:, None] - 2 * c * np.cos(q))**2)
    return 2 * float(w @ (np.sin(q)**2 / root).mean(axis=1))


def weight(x, side=15):
    """An electron on so many places a side, joined by the coat, in MeV; x one lean for all, or places as many as gaps"""
    x = np.asarray(x, float)
    if x.ndim == 0:
        return float(COAT * np.exp(-2 * (side - 1) * x) * (1 - np.exp(-4 * x)) / (1 - np.exp(-2 * (side + 1) * x)))
    p = [1.0]                                                                 # one piece, its light half from the first place on
    a, b = np.exp(x), np.exp(-x)
    for n in range(len(x)):
        p.append(-(b[n - 1] * p[n - 1] if n else 0.0) / a[n])
    p = np.array(p)
    return float(COAT * p[-1]**2 / (p**2).sum())
