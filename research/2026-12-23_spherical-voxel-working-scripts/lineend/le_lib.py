"""Shared parts of the step on waves trapped round a line end (Q1600 to Q1614).

Units inside the solvers: the wave's free rate, its own length and light's speed are one.
Measured numbers are named here once, with their source, so that every script takes them from one place.
"""
import json
import math
import os

import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "out")

# measured inputs (Particle Data Group and CODATA values, as used in the other folders of this branch)
ALPHA = 1 / 137.035999177          # strength of the electric push
HBARC = 1.973269804e-16            # GeV m, this is Planck's constant
ME = 0.51099895e-3                 # GeV, the electron's weight
MP_OVER_ME = 1836.152673           # the proton's weight over the electron's
V = 246.22                         # GeV; the bias's level is V / sqrt(2) = 174.1 GeV
BIAS = V / math.sqrt(2)
MH, MW, MZ, MT = 125.2, 80.37, 91.19, 172.57    # GeV
S2W = 0.2312                       # weak mixing
G2 = 2 * MW / V                    # weak strength from W's weight
GZ = 2 * MZ / V                    # the same for Z
LAM = MH ** 2 / (2 * V ** 2)       # the bowl's quartic, textbook shape
BOWL = MH ** 2 * V ** 2 / 8        # GeV^4, depth of the bowl
VOXEL = 3.5e-29                    # m, the most that four ports allow (living document, section 9JA)
OWN = HBARC / ME                   # m, the electron's own length


def save(name, data):
    """Write one stored output and echo it."""
    os.makedirs(OUT, exist_ok=True)
    with open(os.path.join(OUT, name + ".json"), "w") as handle:
        json.dump(data, handle, indent=1)
    print(json.dumps(data, indent=1))


def load(name):
    with open(os.path.join(OUT, name + ".json")) as handle:
        return json.load(handle)


# ---- one wave with half a unit of spin round a point: the angle between its two parts
#
# G and F are the two radial parts times the radius. With tan(t) = F / G the wave equation becomes one line,
#     dt/dx = kappa sin(2t) - r (E - U(r)) + r m(r) cos(2t),   x = ln r,
# and t falls steadily as the beat E goes up, so every level can be bracketed and none is missed.

def angle(r_from, r_to, t0, beat, kappa, push, mass):
    def slope(x, t):
        r = math.exp(x)
        return kappa * np.sin(2 * t) - r * (beat - push(r)) + r * mass(r) * np.cos(2 * t)
    run = solve_ivp(slope, (math.log(r_from), math.log(r_to)), [t0], method="DOP853", rtol=1e-12, atol=1e-13)
    return run.y[0, -1]


def free_outside(beat, r):
    """Angle of the wave that dies off outward where nothing pushes and the rest rate is one (kappa = -1)."""
    return -math.atan((math.sqrt(max(1 - beat * beat, 0)) + 1 / r) / (1 + beat))


def mismatch(beat, inner, push, mass, kappa=-1, r_in=1e-6, r_mid=1.0, r_out=60.0, outer=None):
    """Angle from inside minus angle from outside at r_mid. It is a whole number of half turns at a level."""
    start = outer(beat, r_out) if outer else -math.atan(math.sqrt(max(1 - beat, 0) / (1 + beat)))
    return angle(r_in, r_mid, inner(beat), beat, kappa, push, mass) - angle(r_out, r_mid, start, beat, kappa, push, mass)


def levels(low, high, count, **kw):
    """The highest `count` levels between low and high, found from the steady fall of the mismatch."""
    top, bottom = mismatch(high, **kw), mismatch(low, **kw)
    first, last = math.ceil(top / math.pi - 1e-9), math.floor(bottom / math.pi + 1e-9)
    found = []
    for n in range(first, last + 1):
        found.append(brentq(lambda e: mismatch(e, **kw) - n * math.pi, low, high, xtol=1e-15, rtol=1e-14))
        if len(found) == count:
            break
    return found
