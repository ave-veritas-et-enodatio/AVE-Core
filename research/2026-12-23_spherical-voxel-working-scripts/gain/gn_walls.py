"""How the weight answers if the coat is also what holds the two halves apart, in the lane's three pictures. Line Q844, and the list of dials.

layer    ../layer/la_flat.py: a wave dies out in a flat layer whose thickness the medium sets. One layer for all kinds, a loss p of its own for each.
depths   ../tie/ti_depth.py: the halves sit at two depths, because the stores of the two strands differ. A difference of its own for each kind.
sides    ../mirror/mi_sheets.py: one half on each side of the boundary. A slope of the store of its own for each kind.
For each kind of particle the setting is found that gives its weight, 174.1 GeV being the coat's level. Then every dial is moved by a small part.
The joint alone gives 1. What the dial adds is d ln(share) / d ln(dial), the share being the weight over the coat's level.

Usage: gn_walls.py. Writes out/walls.json."""
import json, os, sys

import numpy as np
from scipy.optimize import brentq

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(HERE, "..", k) for k in ("layer", "mirror", "tie")]
import la_flat as lf                                         # noqa: E402
import mi_sheets as mi                                       # noqa: E402
import ti_depth as td                                        # noqa: E402

LEVEL = 174.1
KIND = {"electron": 5.1099895e-4, "muon": .1056584, "tau": 1.77693, "bottom": 4.183}      # GeV, at rest; the bottom quark by its own scale, as in ../layer/la_paper.py
COST = json.load(open(os.path.join(HERE, "..", "layer", "out", "form.json")))["4"]["electron's cost"]
D = 1e-4


def slope(f, d=D):
    """d ln f / d ln(dial) where f takes the factor on the dial."""
    return float((np.log(f(1 + d)) - np.log(f(1 - d))) / (np.log(1 + d) - np.log(1 - d)))


def layer(share):
    p = float(brentq(lambda p: np.log(lf.share(p, COST) / share), .4, 8, xtol=1e-12))
    out = {"setting": p, "wave's loss": slope(lambda x: lf.share(p * x, COST)), "what the state between costs": slope(lambda x: lf.share(p, COST * x)), "thickness": None}
    thick = lambda x: lf.share(p, COST, lambda y, cost: lf.rest(y / x, cost))              # the same profile stretched
    out["thickness"] = slope(thick)
    L, _ = lf.loss(COST)
    # second way: nepers from the integral of the loss, the front factor from two neighboring losses
    front = lambda p: np.log(lf.share(p, COST)) + p * L
    out["second way, wave's loss"] = -p * L + float((front(p * 1.05) - front(p * .95)) / np.log(1.05 / .95))
    return out


def depths(share):
    M = td.stores(4.45)
    r = float(brentq(lambda r: np.log(td.weight(M, r) / share), .70, .9995, xtol=1e-11))
    f = lambda A, r: td.weight(A, r)
    out = {"setting": 1 - r, "difference of the stores": slope(lambda x: f(M, 1 - (1 - r) * x)), "both stores alike": slope(lambda x: f(M * x, r))}

    def with_steps(c, w):
        old = td.C, td.W
        td.C, td.W = old[0] * c, old[1] * w
        try:
            return td.weight(M, r)
        finally:
            td.C, td.W = old
    out["port step"], out["step that crosses"] = slope(lambda x: with_steps(x, 1)), slope(lambda x: with_steps(1, x))
    a = td.STEP * 4.8 ** 2                                    # the bell curve of ti_check.py, by hand
    bell = lambda r: float(np.sqrt(2 * np.sqrt(1 / r) / (1 + 1 / r)) * np.exp(-((1 - r) / 4.8 / td.STEP) ** 2 * a / (1 + r) / 2))
    out["second way, difference of the stores"] = slope(lambda x: bell(1 - (1 - r) * x))
    return out


def sides(share):
    """The number of sheets is kept while the slope of the store is moved, so that nothing jumps."""
    make = lambda step, n: 1 / (1 / 4 - step * (np.arange(n, 0, -1) - .5))
    n = lambda step: int(np.floor((1 / 4 - 1 / mi.DEEP) / step + .5))
    got = lambda M, c=mi.C, w=mi.W: float(mi.deep_half(M, c, w)[0][-1] ** 2)
    step = float(brentq(lambda s: np.log(got(make(s, n(s))) / share), mi.thick(25), mi.thick(.8), xtol=1e-13))
    M = make(step, n(step))
    out = {"setting": step, "sheets between half and boundary": (1 / 4 - 1 / (4 + 8 * mi.C)) / step, "slope of the store": slope(lambda x: got(make(step * x, len(M)))), "all stores alike": slope(lambda x: got(M * x)),
           "port step": slope(lambda x: got(M, mi.C * x)), "step that crosses": slope(lambda x: got(M, mi.C, mi.W * x))}

    def nepers(step):                                        # second way: the loss from sheet to sheet, added up from the boundary to the half, both sides
        far = (1 / 4 - 1 / 4.8) / step
        g, w = np.polynomial.legendre.leggauss(200)
        y = far * (g + 1) / 2
        return float(2 * far / 2 * (w @ (np.log(3) - np.arcsinh((1 / (1 / 4 - step * y) - 4) / .6))))
    out["nepers by the integral"] = nepers(step)
    out["second way, slope of the store"] = -float((nepers(step * 1.001) - nepers(step * .999)) / np.log(1.001 / .999)) + .5      # the front factor goes as the root of the slope
    return out


if __name__ == "__main__":
    out = {"cost of the layer": COST, "level": LEVEL, "kinds": {}}
    main = {"layer": "wave's loss", "depths": "difference of the stores", "sides": "slope of the store"}
    for k, m in KIND.items():
        S = float(np.log(LEVEL / m))
        row = {"nepers": S}
        for name, f in (("layer", layer), ("depths", depths), ("sides", sides)):
            d = f(m / LEVEL)
            d["gain if the coat makes it"] = 1 + d[main[name]]
            d["a"] = d[main[name]] / S
            d["a, second way"] = d["second way, " + main[name]] / S
            row[name] = d
            print(k, "%.3f" % S, name, {q: (round(v, 4) if isinstance(v, float) else v) for q, v in d.items()}, flush=True)
        out["kinds"][k] = row
    os.makedirs(os.path.join(HERE, "out"), exist_ok=True)
    json.dump(out, open(os.path.join(HERE, "out", "walls.json"), "w"), indent=1)
