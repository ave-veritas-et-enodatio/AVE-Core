"""A flat layer between voxel and gap in the plain medium, and how much of a strand's wave gets through it. Line Q578.

The medium: energy per volume u [ (grad f)^2 / b^2 + (f^2 + cost) (1 - f^2)^2 ], f = +1 voxel, -1 gap, 0 the state between. At rest and flat it has the
closed form `rest`. The strand is that of section 9DI (../mirror/mi_sheets.py): cut at the middle, its twins taken out, one sheet for every
ln 3 / p of an edge 1/b, and a store of 4 + 1.4 f hops. In the middle of a thick layer the wave loses ln 3 from sheet to sheet, so p nepers an edge.

form            Q578: slope of ln weight over ln cost, the electron's cost for each p, the largest matrix against the product of the two amounts.
second          a second way: the same medium brought to rest on a line of points, without the closed form.
square          added after: the same with a store that goes by the square of the medium's number, 4 + 1.4 f^2, so that voxel and gap have one store.
Usage: la_flat.py <task>. Writes <task>.json into out/."""
import json, os, sys

import numpy as np
import scipy.linalg as la
from scipy.optimize import brentq

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(HERE, "..", "mirror")]
import mi_sheets as mi                                       # noqa: E402

SHARE, SWING, LOSS = mi.SHARE, 1.4, np.log(3)
FACE = .8 / SWING                                            # the medium's number where the store is in balance


def rest(x, cost):
    """The medium's number at x edges from the middle."""
    T = np.tanh(np.sqrt(1 + cost) * x)
    return np.sqrt(cost) * T / np.sqrt(1 + cost - T ** 2)


def stores(p, cost, f=rest):
    """Stores on the voxel's side, from deep inside to the sheet next to the middle, far enough in for the half to have died out."""
    step = LOSS / p                                          # one sheet, in edges
    far = brentq(lambda x: rest(x, cost) - FACE, 1e-9, 60)
    n = int(np.ceil((far + 12 + 12 / p) / step))
    x = (np.arange(n, 0, -1) - .5) * step
    return 4 + SWING * f(x, cost), x


def share(p, cost, f=rest):
    """The electron's weight over the joint's level."""
    a, _ = mi.deep_half(stores(p, cost, f)[0])
    return float(a[-1] ** 2)


def loss(cost, f=rest):
    """The integral over the whole layer, in edges, of the loss from sheet to sheet over ln 3: the nepers lost are p times that."""
    far = brentq(lambda x: f(np.array([x]), cost)[0] - FACE, 1e-9, 60)
    g, w = np.polynomial.legendre.leggauss(400)
    x = far * (g + 1) / 2
    return float(2 * far / 2 * (w @ (1 - np.arcsinh(SWING * f(x, cost) / .6) / LOSS))), 2 * float(far)


def form():
    out = {}
    for p in (1, 2, 3, 4, 5, 6):
        c = np.geomspace(1e-4, 1e-2, 9)
        w = np.log([share(p, x) for x in c])
        own = float(brentq(lambda y: np.log(share(p, np.exp(y)) / SHARE), np.log(1e-9), np.log(.2), xtol=1e-12))
        M, x = stores(p, np.exp(own))
        a, _ = mi.deep_half(M)
        L, thick = loss(np.exp(own))
        out[str(p)] = {"slope from 1e-4 to 1e-2": float((w[-1] - w[0]) / np.log(100)), "slopes on the way": np.diff(w).__truediv__(np.diff(np.log(c))).tolist(), "electron's cost": float(np.exp(own)), "by head": float(.1518 * (SHARE * np.sqrt(p) / 1.302) ** (1 / p)),
                       "1 per cent more cost changes the weight by": share(p, np.exp(own) * 1.01) / share(p, np.exp(own)) - 1, "face to face, in edges": thick, "sheets from face to face": thick * p / LOSS, "nepers lost on the way": p * L,
                       "factor in front": float(np.exp(np.log(share(p, np.exp(own))) + p * L)), "whole matrix over product, less one": mi.weight(M, M) / share(p, np.exp(own)) - 1}
    # the factor in front, over a range of costs, for use on the net
    out["factor in front, by p and cost"] = {str(p): {"%g" % c: float(np.exp(np.log(share(p, c)) + p * loss(c)[0])) for c in (1e-4, 3e-4, 1e-3, 3e-3, 1e-2, 3e-2)} for p in (1, 2, 3, 4, 5, 6)}
    return out


def second():
    """Newton steps on 6,001 points from the middle outward, where the medium's number is nought, from a layer that is too thin. No closed form used."""
    out = {}
    for cost in (.0024, .009, .03):
        n, half = 6001, 24.
        x = np.linspace(0, half, n)
        h = x[1] - x[0]
        f = np.tanh(1.5 * x)
        for it in range(200):
            U1 = 2 * f * (1 - f ** 2) ** 2 - 4 * f * (f ** 2 + cost) * (1 - f ** 2)
            U2 = 2 * (1 - f ** 2) ** 2 - 8 * f ** 2 * (1 - f ** 2) - 4 * (3 * f ** 2 + cost) * (1 - f ** 2) + 8 * f ** 2 * (f ** 2 + cost)
            F = np.r_[-f[2], -f[1], f, 2 * f[-1] - f[-2], 2 * f[-1] - f[-3]]      # odd about the middle
            r = 2 * (F[4:] - 16 * F[3:-1] + 30 * F[2:-2] - 16 * F[1:-3] + F[:-4]) / (12 * h * h) + U1
            r[0], r[-2:] = f[0], f[-2:] - 1
            B = np.zeros((5, n))
            B[2] = 60 / (12 * h * h) + U2
            B[1, 1:], B[3, :-1] = -32 / (12 * h * h), -32 / (12 * h * h)
            B[0, 2:], B[4, :-2] = 2 / (12 * h * h), 2 / (12 * h * h)
            B[2, 1] -= 2 / (12 * h * h)                      # the point one step beyond the middle
            for i in (0, n - 2, n - 1):
                B[2, i] = 1
                for d in (1, 2):
                    if i + d < n:
                        B[2 - d, i + d] = 0
                    if i - d >= 0:
                        B[2 + d, i - d] = 0
            d = la.solve_banded((2, 2), B, -r)
            f = f + d * min(1, .3 / abs(d).max())
            if abs(d).max() < 1e-12:
                break
        g = np.gradient(f, h, edge_order=2)
        e = g ** 2 + (f ** 2 + cost) * (1 - f ** 2) ** 2
        half_far = float(np.interp(FACE, f, x))
        out["%g" % cost] = {"steps": it + 1, "largest difference from the closed form": float(abs(f - rest(x, cost)).max()), "face to face, in edges, here and from the closed form": [2 * half_far, loss(cost)[1]],
                            "energy for each area, over u/b": float((e[1:] + e[:-1]).sum() * h), "by head": 1 + cost * float(np.log(4 / cost))}
    return out


def square():
    """The faces then lie where the medium's number is .756 and not .571, and the wave dies out faster on the way."""
    f = lambda x, cost: rest(x, cost) ** 2
    out = {}
    for p in (3, 4, 5):
        def go(cost):
            step = LOSS / p
            far = brentq(lambda x: f(x, cost) - FACE, 1e-9, 60)
            x = (np.arange(int(np.ceil((far + 12 + 12 / p) / step)), 0, -1) - .5) * step
            a, _ = mi.deep_half(4 + SWING * f(x, cost))
            return float(a[-1] ** 2), 2 * far
        own = float(np.exp(brentq(lambda y: np.log(go(np.exp(y))[0] / SHARE), np.log(1e-6), np.log(.2), xtol=1e-12)))
        out[str(p)] = {"electron's cost": own, "1 per cent more cost changes the weight by": go(1.01 * own)[0] / go(own)[0] - 1, "face to face, in edges": go(own)[1], "slope from 1e-4 to 1e-2": float(np.log(go(1e-2)[0] / go(1e-4)[0]) / np.log(100))}
    return out


if __name__ == "__main__":
    r = globals()[sys.argv[1]]()
    os.makedirs(os.path.join(HERE, "out"), exist_ok=True)
    json.dump(r, open(os.path.join(HERE, "out", sys.argv[1] + ".json"), "w"), indent=1)
    print(json.dumps(r, indent=1)[:7000])
