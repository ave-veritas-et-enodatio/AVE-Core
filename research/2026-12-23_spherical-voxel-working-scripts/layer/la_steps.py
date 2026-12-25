"""Can a layer in a medium with a ripple rest at several thicknesses? To be reported, not tested. Flat layers only.

The published medium, voxel on one side and gap on the other, slid downhill from between states of many widths, with plain steps and no mixing, so that
it stops at the first place where it can rest. Below g0 = 2 a small wave in the between state dies out while it ripples, by b nepers and q turns
of phase for each unit of length, b^2 = (1 - g0/2)/2 and q^2 = (1 + g0/2)/2 (f0 = 0).

steps <g0> <f0>   writes steps_<...>.json into out/."""
import json, os, sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
from la_ripple import Medium                                 # noqa: E402


def steps(g0, f0, n=768, box=96.):
    g0, f0 = float(g0), float(f0)
    M = Medium("flat", g0, f0, n)
    x = (np.arange(n) - n / 2) * box / n                     # one layer at 0 and its mirror image at half the box
    X = np.where(abs(x) < box / 4, x, np.sign(x) * box / 2 - x)
    k2 = (2 * np.pi / box) ** 2 * M.mm
    P = 1 / (2 * k2 ** 2 + 6 * k2 + 9)
    out = {}
    for wide in np.arange(0, 22, .5):
        f = .5 * (np.tanh(X - wide / 2) + np.tanh(X + wide / 2))
        v = 0 * f
        for it in range(20000):
            e, S = M.slope(f, box)
            d = -M.back(P * S)
            if (d * v).sum() < 0:
                v[:] = 0
            v = .95 * v + .7 * d
            f = f + v
            if abs(d).max() < 1e-10:
                break
        i = np.where((X[n // 2:n // 2 + n // 4 - 1] < 5 / 8) | True)[0]
        y = f[n // 2:n // 2 + n // 4]
        j = np.argmax(y >= .8 / 1.4)
        # the outermost place where the medium last goes through the face
        last = np.where(y < .8 / 1.4)[0].max()
        h = box / n
        width = 2 * h * (last + (.8 / 1.4 - y[last]) / (y[last + 1] - y[last]))
        out["%.3f" % width] = {"started from": sorted(set(out.get("%.3f" % width, {"started from": []})["started from"] + [float(wide)])), "energy for each area": float(e * box / 2), "left": float(abs(d).max())}
    b2, q2 = (1 - g0 / 2) / 2, (1 + g0 / 2) / 2
    return {"g0": g0, "f0": f0, "nepers for each unit of length": float(np.sqrt(b2)) if b2 > 0 else None, "half a turn of the ripple": float(np.pi / np.sqrt(q2)), "rests at these thicknesses, face to face": out}


if __name__ == "__main__":
    r = steps(*sys.argv[2:])
    json.dump(r, open(os.path.join(HERE, "out", "steps_%s_%s.json" % tuple(sys.argv[2:4])), "w"), indent=1)
    print(json.dumps(r))
