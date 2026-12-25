"""Do the lines between a bottom quark and its antiquark spread or stay bundled? Read from the steps between the measured levels.
Test note: research/2026-12-25_can-a-quarks-odd-side-..._prereg.md, line Q1516. Schroedinger's equation for two heavy quarks with cost -(4/3) s / r + F r. Writes rungs.json.
In GeV and 1/GeV; 1 GeV per fm = 0.1973 GeV squared."""
import json
import os

import numpy as np
from scipy.linalg import eigh_tridiagonal
from scipy.optimize import brentq

HERE = os.path.dirname(os.path.abspath(__file__))
HBARC = 0.1973269804
LEVELS = (9.46040, 10.0234, 10.3551)      # GeV, measured (Particle Data Group)
STEP, FAR = 0.004, 32.0                   # 1/GeV


def levels(quark, strength, pull, count=3):
    """The lowest levels without turning, and how far apart the two are on the average in each."""
    r = np.arange(1, int(FAR / STEP)) * STEP
    half = quark / 2                       # the two together move like half of one
    cost = -4 / 3 * strength / r + pull * r
    e, u = eigh_tridiagonal(1 / (half * STEP ** 2) + cost, np.full(len(r) - 1, -1 / (2 * half * STEP ** 2)), select="i", select_range=(0, count - 1))
    return e, [float(np.sqrt((u[:, k] ** 2 * r ** 2).sum() / (u[:, k] ** 2).sum()) * HBARC) for k in range(count)]


def match(quark):
    """Strength and pull that give both measured steps."""
    one, two = LEVELS[1] - LEVELS[0], LEVELS[2] - LEVELS[1]

    def pull_for(strength):
        return brentq(lambda f: (lambda e: e[1] - e[0] - one)(levels(quark, strength, f, 2)[0]), 0.0005, 1.0, xtol=1e-7)

    most = 0.98 * np.sqrt(one / (0.75 * quark / 4)) * 3 / 4        # with more, the spreading part alone would give too wide a step
    s = brentq(lambda s: (lambda e: e[2] - e[1] - two)(levels(quark, s, pull_for(s))[0]), 0.05, most, xtol=1e-6)
    f = pull_for(s)
    e, apart = levels(quark, s, f)
    return {"quark weight, GeV": quark, "strength close in": float(s), "pull, GeV per fm": float(f / HBARC), "steps, MeV": [float(1000 * (e[1] - e[0])), float(1000 * (e[2] - e[1]))], "distance apart in each level, fm": apart,
            "spreading part and bundled part of the pull at each distance, GeV per fm": [[float(4 / 3 * s * HBARC / x ** 2), float(f / HBARC)] for x in apart],
            "distance at which both pull alike, fm": float(np.sqrt(4 / 3 * s * HBARC / (f / HBARC)))}


def main():
    steps = [1000 * (LEVELS[1] - LEVELS[0]), 1000 * (LEVELS[2] - LEVELS[1])]
    out = {"measured steps, MeV": steps, "ratio": steps[1] / steps[0]}
    e, _ = levels(4.9, 0.5, 0.0)
    out["spreading alone"] = {"ratio": float((e[2] - e[1]) / (e[1] - e[0])), "by head": (1 / 4 - 1 / 9) / (1 - 1 / 4)}
    e, _ = levels(4.9, 0.0, 0.18)
    out["bundled alone"] = {"ratio": float((e[2] - e[1]) / (e[1] - e[0])), "by head": (5.520559828 - 4.087949444) / (4.087949444 - 2.338107410)}
    out["both"] = [match(q) for q in (4.7, 4.9, 5.2)]
    for k, v in out.items():
        print(k, "|", json.dumps(v), flush=True)
    json.dump(out, open(os.path.join(HERE, "rungs.json"), "w"), indent=1)


if __name__ == "__main__":
    main()
