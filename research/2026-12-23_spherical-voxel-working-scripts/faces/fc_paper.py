"""What measurement asks of a boundary whose weight sits a little off its middle. Line Q554, and the figures that were only to be reported.

Reads bend_together.json, hold_together.json, lag_together.json and net_together.json in the current folder and writes paper.json there.
Constants and light's own small loss as in ../still/st_paper.py. Published: light of 3.735 PeV from Cygnus X-3.

Usage: fc_paper.py"""
import json, math

import numpy as np

HBAR, C, EV = 1.054571817e-34, 299792458., 1.602176634e-19
ELECTRON, LIGHT = .51099895e6, 3.735e15                                    # eV
SPACING, SURFACE, NUMBERS = 5e-28, 7.6756, (10, 20, 30, 40)
SMALL = np.array([.0116, .0125, .0132, .0141])                             # light's own loss from a trembling boundary, times S

R = SPACING / math.sqrt(3); hc = HBAR * C / EV
weight = ELECTRON * R / hc * 2 / 3                                         # the electron's, in its speed on the boundary (3/2 c) over R
allowed = 2 * (ELECTRON / LIGHT) ** 2
bend, hold, lag, net = (json.load(open(n + "_together.json")) for n in ("bend", "hold", "lag", "net"))
delta = hold["28_edge"]["faces then off by"]
c = np.array([bend["level_four_28_2_180_0"][str(n)]["C over lambda"] for n in NUMBERS])


def far(small, large, x="0.666"):
    """Carried on to a covering of endlessly many points."""
    a, b = (np.array(lag[n]["slowed, X/v"][x]) for n in (small, large)); p, q = (lag[n]["points"] for n in (small, large))
    return b + (b - a) * p / (q - p)


behind = far("20_83_160_none", "28_83_160_none") - SMALL; fast = far("20_83_160_voxels", "28_83_160_voxels") - SMALL
out = {"R, m": R, "electron's weight, in hbar v over R": weight, "light may be faster than the electron by": allowed, "delta over R": delta, "C over lambda": c.tolist(),
       "electron behind light, times S": behind.tolist(), "the same with voxels held fast": fast.tolist(), "neither held over held fast": (behind / fast).tolist(), "rows": {}}
for name, shift in (("lambda = delta", delta), ("lambda = 2 delta", 2 * delta)):
    S = c * shift / weight; lost = behind / S / allowed
    out["rows"][name] = {"lambda over R": shift, "C": (c * shift).tolist(), "stillness": S.tolist(), "boundary for each voxel, kg": (SURFACE * S * HBAR / (C * R)).tolist(),
                         "behind light, over what light allows": lost.tolist(), "no setting needed below a spacing of, m": (SPACING / lost).tolist()}
wall = net["spread afresh"]["C if the wall flows"]                            # points and springs, 20 pieces a voxel, 2 to 1, crossed springs a quarter
out["the wall of points and springs, if it flows"] = {"C": wall, "stillness": wall / weight, "boundary for each voxel, kg": SURFACE * wall / weight * HBAR / (C * R), "behind light by ripples alone, over what light allows": float(behind[1]) / (wall / weight) / allowed}
need = .0175 / c[1]                                                         # a tenth of what voxels held fast leave
out["for a tenth of what voxels held fast leave, the weight off the middle by"] = need
out["what the faces' thickness leaves of an even bend"] = {g: json.load(open("leans_%s.json" % g))["thickness"]["0.1"] for g in ("20", "28")}
out["what a wall stiff in its own plane leaves"] = {g: json.load(open("leans_%s.json" % g))["stiff in its plane"]["1.0"] for g in ("20", "28")}

# one side full of something that flows: a ripple of wave number q moves rho / q of it, times 1 + M / (4 q) (by hand; drops and bubbles)
top = np.sqrt(4 * math.pi * np.array(NUMBERS) / SURFACE); full = top ** 3.5 / 224 / math.pi
out["one side full of something that flows"] = {"C, for S = root(kappa rho R) R^2 / hbar": full.tolist(), "stillness": (full / weight).tolist(),
    "squares of the lowest notes of a drop and a bubble": [2 * 1 * 4, 1 * 3 * 4], "what may differ from a half in the share, if the amount sets it": 3e-16}
# light's own half quanta, if light rides a distance z to one side: rates go as 1 + z M, two kinds of waves, each with a rate of c' q
zero = lambda n: math.sqrt(4 * math.pi * n / SURFACE)
out["light's own half quanta for each voxel, one kind of wave, in hbar c' over R"] = {str(n): SURFACE / 12 / math.pi * zero(n) ** 3 for n in NUMBERS}
json.dump(out, open("paper.json", "w"), indent=1); print(json.dumps(out, indent=1))
