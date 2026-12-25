"""The strengths at a voxel, how finely the pull hangs on them, what five alike places would give, and what the strong push's own waves do as charges and as magnets.
Test notes: research/2026-12-25_can-a-quarks-odd-side-..._prereg.md, lines Q1515 and Q1524, and research/2026-12-25_which-three-phase-tools-fit-..._prereg.md, line Q1527. Published running to second order. Writes numbers.json."""
import json
import os

import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq

HERE = os.path.dirname(os.path.abspath(__file__))
HBARC = 0.1973269804                    # GeV fm
VOXEL = 3.5e-14                         # fm, the largest spacing (section 9FC)
TOP, Z, BOTTOM, CHARM = 172.6, 91.1876, 4.18, 1.27          # GeV
STRONG = 0.118                          # at the Z, measured
LIGHT, SPLIT = 127.95, 0.23122          # one over light's strength at the Z, and the weak angle's sine squared, measured
VOXEL_GEV = HBARC / VOXEL


def strong(start, a, end):
    """The strong push's strength at another scale, second order, with the quarks counted that are light enough."""
    marks = [CHARM, BOTTOM, TOP]
    count = lambda q: 3 + sum(q > m for m in marks)
    cuts = sorted({start, end, *[m for m in marks if min(start, end) < m < max(start, end)]}, reverse=start > end)
    for lo, hi in zip(cuts[:-1], cuts[1:]):
        n = count(np.sqrt(lo * hi))
        b0, b1 = 11 - 2 * n / 3, 51 - 19 * n / 3
        s = solve_ivp(lambda t, y: [-(b0 / (2 * np.pi)) * y[0] ** 2 - b1 / (4 * np.pi ** 2) * y[0] ** 3], (np.log(lo), np.log(hi)), [a], rtol=1e-11, atol=1e-14)
        a = s.y[0, -1]
    return float(a)


def scale_where(a_voxel, a=0.5):
    """Where the strength has grown to a, coming down from the voxel."""
    return brentq(lambda x: strong(VOXEL_GEV, a_voxel, np.exp(x)) - a, np.log(0.7), np.log(1e3), xtol=1e-10)


def three(start, y, end):
    """The three pushes together, second order, no weak coat's part (Yukawa) kept. y is one over each strength: the count's, the weak one, the strong one."""
    b = np.array([41 / 10, -19 / 6, -7])
    bb = np.array([[199 / 50, 27 / 10, 44 / 5], [9 / 10, 35 / 6, 12], [11 / 10, 9 / 2, -26]])
    f = lambda t, y: -(b / (2 * np.pi)) - bb @ (1 / y) / (8 * np.pi ** 2)
    return solve_ivp(f, (np.log(start), np.log(end)), y, rtol=1e-11, atol=1e-13).y[:, -1]


def levels_sum(spin):
    """A charged wave in a magnetic field has rungs (2n + 1 - 2 spin) times the field. The part of the sum over exp(-t times rung) that grows with the field squared, times two."""
    t = np.array([0.02, 0.04, 0.06, 0.08])
    n = np.arange(4000)
    total = np.array([np.exp(-x * (2 * n + 1 - 2 * spin)).sum() for x in t]) * 2 * t      # 1 + c1 t + c2 t^2 + ...
    c = np.linalg.solve(np.vander(np.append(t, 0), 5, increasing=True), np.append(total, 1.0))
    return float(c[2])


def main():
    out = {}
    a = strong(Z, STRONG, VOXEL_GEV)
    up = strong(Z, 0.1189, VOXEL_GEV), strong(Z, 0.1171, VOXEL_GEV)
    out["the strong push at the voxel"] = {"GeV": VOXEL_GEV, "one over the strength": 1 / a, "stiffness of a wall for the odd parts": 1 / (4 * np.pi * a), "for 0.1189 and 0.1171 at the Z": [1 / x for x in up], "doublings to half a femtometer": float(np.log2(0.5 / VOXEL))}
    fine = strong(Z, STRONG, HBARC / 1e-16)                  # a voxel of 1e-31 m, where section 9UB would have it
    out["the strong push at 1e-31 m"] = {"one over the strength": 1 / fine, "stiffness": 1 / (4 * np.pi * fine), "channels": 1 / (2 * fine), "doublings to half a femtometer": float(np.log2(0.5 / 1e-16))}
    here, more = scale_where(a), scale_where(a * 1.01)
    out["one per cent more strength at the voxel"] = {"pull grows by": float(np.exp(2 * (more - here))), "measured strength at the Z comes back": strong(VOXEL_GEV, a, Z)}
    own = HBARC / VOXEL ** 2
    out["the voxel's own pull"] = {"GeV per fm": own, "measured over own": 0.9 / own}
    # five alike places
    y = np.array([0.6 * (1 - SPLIT) * LIGHT, SPLIT * LIGHT, 1 / STRONG])
    at = three(Z, y, VOXEL_GEV)
    ends, odd = at[1], at[2]                                   # two labels with nothing mutual; the odd parts of the three phases
    sides = (at[0] - 0.6 * ends) / 0.4                          # the count's stiffness is 0.4 of the sides' common part and 0.6 of the ends'
    ratio = sides / odd
    mutual = (ratio - 1) / (ratio + 2)
    out["the three pushes at the voxel, one over the strength"] = {"count": float(at[0]), "weak": float(at[1]), "strong": float(at[2]), "light": float(5 / 3 * at[0] + at[1]), "channels, light and color": [float((5 / 3 * at[0] + at[1]) / 2), float(at[2] / 2)]}

    def down(x):
        return three(VOXEL_GEV, np.array([x, x, x]), Z)

    same = brentq(lambda x: (lambda z: 5 / 3 * z[0] + z[1] - LIGHT)(down(x)), 35, 50)
    z = down(same)
    out["five alike places, nothing mutual"] = {"one over the strength at the voxel": float(same), "color at the Z": float(1 / z[2]), "measured": STRONG, "weak angle's sine squared at the Z": float(z[1] / LIGHT), "measured ": SPLIT,
                                               "color softer than alike by": float(1 - at[2] / same)}
    # the pull that such a color would have: the strength at the voxel is that much smaller
    low = brentq(lambda x: strong(VOXEL_GEV, strong(Z, 1 / z[2], VOXEL_GEV), np.exp(x)) - 0.5, np.log(0.005), np.log(1.2))
    out["five alike places, nothing mutual"]["pull against the measured one, quark weights as they are"] = float(np.exp(2 * (low - here)))
    out["a mutual part between the three sides"] = {"sides' common part over their odd parts": float(ratio), "mutual over self": float(mutual)}
    # where the pushes meet in pairs, plain known particles
    meet = {}
    for name, (i, j) in {"count and weak": (0, 1), "count and strong": (0, 2), "weak and strong": (1, 2)}.items():
        x = brentq(lambda x: (lambda v: v[i] - v[j])(three(Z, y, np.exp(x))), np.log(1e8), np.log(1e18))
        meet[name] = {"GeV": float(np.exp(x)), "m": float(HBARC * 1e-15 / np.exp(x))}
    out["where the pushes meet, two at a time"] = meet
    # screening
    c = {s: levels_sum(s) for s in (0, 0.5, -0.5, 1, -1)}
    out["screening, from the sum over levels"] = {
        "as charges alone, two spin directions": -2 * c[0], "a wave like the strong push's own": c[1] + c[-1], "of it as magnets": c[1] + c[-1] - 2 * c[0],
        "an electron's two halves, filled levels count the other way": -(c[0.5] + c[-0.5]), "of it as charges and as magnets": [2 * c[0], -(c[0.5] + c[-0.5] - 2 * c[0])]}
    for k, v in out.items():
        print(k, "|", json.dumps(v), flush=True)
    json.dump(out, open(os.path.join(HERE, "numbers.json"), "w"), indent=1)


if __name__ == "__main__":
    main()
