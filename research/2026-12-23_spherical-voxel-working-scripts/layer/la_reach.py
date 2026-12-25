"""Reads the runs of la_net.py: the smallest cost, the lightest electron, and where the electron's weight lies. Lines Q579, Q580, and the
smooth part of Q581 and Q582. The factor in front of the leak comes from flat layers (out/form.json).

reach    writes reach.json into out/."""
import glob, json, os, sys

import numpy as np
from scipy.interpolate import CubicSpline
from scipy.optimize import brentq

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "out")
SHARE = 5.1099895e-4 / 174.1
PS = (2, 3, 4, 5, 6)


def front(p):
    d = json.load(open(os.path.join(OUT, "form.json")))["factor in front, by p and cost"][str(p)]
    x, y = np.log([float(c) for c in d]), list(d.values())
    return lambda cost: float(np.interp(np.log(cost), x, y))


def runs():
    """All amounts worked for each radius, thin to thick, the finest grid where one amount was worked twice."""
    out = {}
    for f in sorted(glob.glob(os.path.join(OUT, "net_*.json"))):
        r = json.load(open(f))
        for row in r["rows"]:
            k = row["amount, as a flat layer's thickness in edges"]
            d = out.setdefault(r["edges in R"], {})
            if k not in d or d[k][0] < r["points a side"]:
                d[k] = (r["points a side"], row)
    return {R: [d[k][1] for k in sorted(d)] for R, d in sorted(out.items()) if len(d) > 3}


def reach():
    out = {}
    curves = {}
    for R, rows in runs().items():
        x = np.array([r["amount, as a flat layer's thickness in edges"] for r in rows])
        cost = CubicSpline(x, np.log([r["cost"] for r in rows]))
        turn = [z for z in cost.derivative().roots(extrapolate=False) if cost(z, 2) > 0]
        o = {"amounts worked": len(x), "smallest cost": None}
        if turn:
            o |= {"smallest cost": float(np.exp(cost(turn[0]))), "at an amount of": float(turn[0])}
        for p in PS:
            C = front(p)
            w = CubicSpline(x, [np.log(C(r["cost"]) * r["mean of exp(-p L)"][str(p)] / SHARE) for r in rows])
            curves[R, p] = w, cost, turn
            q = {}
            if turn:
                q["lightest, over the electron's weight"] = float(np.exp(w(turn[0])))
            end = turn[0] if turn else x[-1]
            if w(x[0]) > 0 > w(end):
                at = brentq(w, x[0], end)
                L = CubicSpline(x, [r["nepers an edge's worth, mean"] for r in rows])
                thin, thick = [CubicSpline(x, [r[k] for r in rows])(at) for k in ("thinnest", "thickest")]
                q |= {"electron at a cost of": float(np.exp(cost(at))), "1 per cent more cost changes the weight by": float(np.exp(w(at, 1) / cost(at, 1) * np.log(1.01)) - 1), "thickest over thinnest": float(thick / thin),
                      "leak over that of an even layer": float(np.exp(p * L(at)) * SHARE / C(float(np.exp(cost(at))))), "amount": float(at)}
            o["p = %d" % p] = q
        out["%g" % R] = o
    # the widest edge that still reaches the electron's weight, for each p
    Rs = sorted({R for R, p in curves if curves[R, p][2]})
    for p in PS:
        y = [float(curves[R, p][0](curves[R, p][2][0])) for R in Rs]
        z = CubicSpline(np.log(Rs), y)
        out["edges in a radius at least, p = %d" % p] = float(np.exp(brentq(z, np.log(Rs[0]), np.log(Rs[-1])))) if y[0] > 0 > y[-1] else [Rs[0] if y[0] <= 0 else None, Rs[-1] if y[-1] >= 0 else None]
    return out


if __name__ == "__main__":
    r = reach()
    json.dump(r, open(os.path.join(OUT, "reach.json"), "w"), indent=1)
    for k, v in r.items():
        print(k, json.dumps({a: (round(b, 6) if isinstance(b, float) else {c: round(d, 5) for c, d in b.items()} if isinstance(b, dict) else b) for a, b in v.items()}) if isinstance(v, dict) else v)
