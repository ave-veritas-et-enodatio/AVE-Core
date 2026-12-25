"""Shared by the scripts on a line that ends inside a closed layer: measured inputs, and the wave along the radius."""
import json
import os

import numpy as np
from scipy.linalg import eigh_tridiagonal

HERE = os.path.dirname(os.path.abspath(__file__))
HBARC = 1.973269804e-16      # GeV m
ELECTRON = 0.51099895e-3     # GeV
ALPHA = 1 / 137.035999
BIAS = 174.10                # GeV, the level of the vacuum's bias
VOXEL = 3.5e-29              # m, spacing at the most on four ports (section 9Z)


def save(name, data):
    with open(os.path.join(HERE, "out", name + ".json"), "w") as f:
        json.dump(data, f, indent=1)
    print(json.dumps(data, indent=1))


def load(name):
    with open(os.path.join(HERE, "out", name + ".json")) as f:
        return json.load(f)


def radial_levels(a, w, mu, window, push=0.0, h=0.01, far=12.0, core=0):
    """Rates in units of the bias, lengths in own lengths. One sort of wave round a closed layer from a to a + w.
    Two parts f and g on a staggered grid: (m + V) f + (-d + mu/r) g = E f and (d + mu/r) f + (-m + V) g = E g,
    where the bias m is +1 outside the layer and -1 in it, and V = -push / r. At the middle g is pinned (core = 0) or f (core = 1).
    For mu > 0 only core = 1 is right, for mu < 0 only core = 0: the other one lets in a wave that blows up there."""
    if mu:
        core = int(mu > 0)
    n = int(round((a + w + far) / h))
    rf, rg = (np.arange(n) + 0.5) * h, (np.arange(n) + 1.0) * h
    if core:
        rf, rg = rg, rf

    def bias(r):
        inside = np.clip((r - a) / h + 0.5, 0, 1) * np.clip((a + w - r) / h + 0.5, 0, 1)
        return 1 - 2 * inside

    first, second = (rg, rf) if core else (rf, rg)
    sign = np.array([-1.0, 1.0]) if core else np.array([1.0, -1.0])
    r = np.empty(2 * n)
    r[0::2], r[1::2] = first, second
    diag = np.tile(sign, n) * bias(r) - push / r
    mid = 0.5 * (r[:-1] + r[1:])
    step = np.empty(2 * n - 1)
    step[0::2] = -1 / h                         # from r to the next half step out, same cell
    step[1::2] = 1 / h
    off = (step if not core else -step) * 1.0 + 0.5 * mu / mid
    return eigh_tridiagonal(diag, off, select="v", select_range=window)


def kept_levels(a, w, h=0.01, far=12.0, many=3):
    """The sort of wave without a barrier, if the line's end in the middle keeps the two hands apart. In u = f + g and d = f - g:
    d' + m d = E u and -u' + m u = E d, with d pinned at the middle, so that the end binds no wave itself. Returns the lowest rates."""
    n = int(round((a + w + far) / h))
    r = (np.arange(2 * n) + 0.5) * h / 2                       # contacts between u at (i + 1/2) h and d at (i + 1) h
    bias = 1 - 2 * np.clip((r - a) / h + 0.5, 0, 1) * np.clip((a + w - r) / h + 0.5, 0, 1)
    off = np.where(np.arange(2 * n) % 2 == 1, 1 / h, -1 / h) + bias / 2
    e = eigh_tridiagonal(np.zeros(2 * n), off[1:], select="v", select_range=(0, 0.5), eigvals_only=True)
    return e[:many]
