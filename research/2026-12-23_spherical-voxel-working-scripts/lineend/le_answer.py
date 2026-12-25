"""How the bias answers a plain line end that has the electron's charges (Q1603).

The bias h (counted from its level) obeys  h'' + 2h'/r - m_h^2 h = -(what lifts it).
What lifts it: the end's own steady W and Z fields squared, and light's field through pairs of heavy particles.
What pulls it down: the grip of whatever sits there. For the end that is held it is nought, for a wave squeezed to a size d it is worked below.

First way: closed first-order formula, C ln(1 / (m_h r)). Second way: the equation solved by its own point answer on a grid of radii.
"""
import math

import numpy as np

from le_lib import ALPHA, G2, GZ, HBARC, ME, MH, MW, MZ, S2W, V, VOXEL, save

GEV = 1 / HBARC                     # one metre in 1/GeV
MU = MH
LOOP = 6.5                          # size of the W and top pairs together in the ripple's grip on light, standard
HALVES = {"left half": (-0.5 + S2W, 0.5), "right half": (S2W, 0.0)}      # charge under Z, weak turns left over for W

r = np.geomspace(1e-16, 40 / MH, 24001)      # 1/GeV; the Planck length is 8e-20, four-port voxels 1.8e-13
x = np.log(r)


def lift(charge_z, turns):
    """What lifts the bias, in GeV^3, as a function of r."""
    z = GZ ** 4 * charge_z ** 2 / (64 * math.pi ** 2) * V * np.exp(-2 * MZ * r) / r ** 2
    w = G2 ** 4 * turns / (64 * math.pi ** 2) * V * np.exp(-2 * MW * r) / r ** 2
    light = LOOP * ALPHA ** 2 / (16 * math.pi ** 2 * V * np.maximum(r, 1 / MW) ** 4)
    return z + w, light


def answer(source):
    """h(r) for a source: the equation's own point answer, summed over shells."""
    inner = np.concatenate(([0], np.cumsum(0.5 * (np.sinh(MU * r[1:]) * r[1:] ** 2 * source[1:] + np.sinh(MU * r[:-1]) * r[:-1] ** 2 * source[:-1]) * np.diff(x))))
    first = source[0] * r[0] ** 2 * MU * r[0]          # what lies inside the first shell, source going as 1/r^2
    tail = np.exp(-MU * r) * r ** 2 * source
    outer = np.concatenate((np.cumsum((0.5 * (tail[1:] + tail[:-1]) * np.diff(x))[::-1])[::-1], [0]))
    return (np.exp(-MU * r) * (inner + first) + np.sinh(MU * r) * outer) / (MU * r)


out = {}
at = lambda values, metres: float(np.interp(math.log(metres * GEV), x, values))
for name, (qz, turns) in HALVES.items():
    heavy, light = lift(qz, turns)
    rise, by_light = answer(heavy) / V, answer(light) / V
    step = (GZ ** 4 * qz ** 2 + G2 ** 4 * turns) / (64 * math.pi ** 2)
    total = rise + by_light
    out[name] = {
        "rise per factor of e in distance, closed": step,
        "rise at 3.5e-29 m: solved, closed step times the logs": [at(total, VOXEL), step * math.log(1 / (MH * VOXEL * GEV))],
        "rise at the Planck length by the closed step": step * math.log(1 / (MH * 1.616255e-35 * GEV)),
        "rise at the range of W": at(total, 1 / (MW * GEV)),
        "of that by light's field through pairs": at(by_light, 1 / (MW * GEV)),
        "lowest value anywhere": float(total.min()),
    }
    # what it does to the first trapped wave of one plain end
    a0 = 1 / (ALPHA * ME)
    dens = np.exp(-2 * r / a0) / (math.pi * a0 ** 3)
    out[name]["change of the first trapped rate, over the free rate"] = float(np.trapezoid(4 * math.pi * r ** 3 * dens * total, x))

# the pull of a wave that is squeezed to a size d (a round packet of positive beats, spread 1/d in wave number)
def grip_left(size_own):
    k = np.linspace(0, 12 / size_own, 200001)
    weight = k ** 2 * np.exp(-(k * size_own) ** 2)
    return float(np.trapezoid(weight / np.sqrt(1 + k ** 2), k) / np.trapezoid(weight, k))


pull = {}
for label, metres in {"1e-18 m": 1e-18, "1e-22 m": 1e-22, "3.5e-29 m": VOXEL}.items():
    size = metres * GEV * ME
    left = grip_left(size)
    pull[label] = {"share of its grip that a wave squeezed to this size keeps": left,
                   "sink of the bias it makes there": -left * (ME / V) ** 2 / (4 * math.pi * size) * math.exp(-MH * metres * GEV)}
out["the pull of an electron's own wave, squeezed"] = pull
out["if the grip stayed on one spot (it does not): where the bias would be gone, m"] = ME / V ** 2 / (4 * math.pi) * HBARC
out["pull of a spot with the electron's whole grip at the ripple's range"] = -ME * MH / V ** 2 / (4 * math.pi) * math.exp(-1)
out["strength of the Z push on the bias against the strength at which the vacuum would break down (1/2)"] = GZ / 2 * GZ * (0.5 - S2W) / (4 * math.pi)
save("answer", out)
