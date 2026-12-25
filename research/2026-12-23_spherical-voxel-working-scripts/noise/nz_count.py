"""Q862: how sharp is the charge of one electron, counted in a soft ball by a meter of a given quickness, when pairs come and go? Writes out/count.json.

Units: the electron's own length and own time are 1. The ball weighs with exp(-x^2/2R^2), the meter averages with a bell curve of width T.
First way: the vacuum's known answer to a charge, one loop, spectral density A(s) = (1/6 pi)(1 + 2/s) sqrt(1 - 4/s) for one kind of pair.
Second way: every pair that the ball can make by itself, electron p and positron q - p, weight 1 - (p.p' + 1)/(E E')."""
import json, math, os
import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq
from scipy.special import erfc

HERE = os.path.dirname(os.path.abspath(__file__)); TAU = 1.054571817e-34 / (9.1093837139e-31 * 299792458 ** 2); LAM = 299792458 * TAU
X, WX = np.polynomial.legendre.leggauss(200)


def first(R, T):
    """Mean square of the count: over all q and rates, S = q^2 A(rate^2 - q^2)."""
    top = 6.5 / R; q = (X + 1) * top / 2; wq = WX * top / 2; tot = 0.
    for a, b in zip(q, wq):
        # rate = sqrt(q^2 + s), s = 4 / (1 - v^2)
        lo = math.sqrt(a * a + 4); cut = math.sqrt(lo * lo + 40 / T ** 2); y = (X + 1) / 2; om = lo + (cut - lo) * y ** 2; wo = WX / 2 * (cut - lo) * 2 * y; s = om ** 2 - a * a
        tot += b * a ** 4 * math.exp(-a * a * R * R) * float(wo @ (np.exp(-om ** 2 * T * T) * (1 + 2 / s) * np.sqrt(np.clip(1 - 4 / s, 0, None)))) / (6 * math.pi)
    return (2 * math.pi * R * R) ** 3 * tot / (2 * math.pi ** 2) / (2 * math.pi)


def second(R, T, n=140):
    """All pairs one by one."""
    x, w = np.polynomial.legendre.leggauss(n); top = 6.5 / R; q = (x + 1) * top / 2; wq = w * top / 2; big = max(8 / T, 6 / R) ; u = (x + 1) / 2; p = big * u ** 3; wp = w / 2 * big * 3 * u ** 2; c, wc = np.polynomial.legendre.leggauss(60)
    P, C = np.meshgrid(p, c, indexing="ij"); E = np.sqrt(1 + P ** 2); tot = 0.
    for a, b in zip(q, wq):
        E2 = np.sqrt(1 + P ** 2 + a * a + 2 * a * P * C); f = 1 - (P ** 2 + a * P * C + 1) / (E * E2); tot += b * a * a * math.exp(-a * a * R * R) * float(((wp * p ** 2) @ (f * np.exp(-(E + E2) ** 2 * T * T))) @ wc)
    return (2 * math.pi * R * R) ** 3 * tot * (4 * math.pi) * (2 * math.pi) / (2 * math.pi) ** 6


if __name__ == "__main__":
    out = {"own time, s": TAU, "own length, m": LAM, "rows": []}
    for R in (1., .1, 10.):
        for t in (1e-24, 1e-23, 5e-23, 1e-22, 3e-22, 1e-21, 3e-21):
            T = t / TAU; a = first(R, T); b = second(R, T) if t >= 1e-23 else None
            out["rows"].append({"ball, own lengths": R, "meter, s": t, "jitter of the count": math.sqrt(a), "second way": None if b is None else math.sqrt(b), "by head": math.sqrt(R / 16 / T * erfc(2 * T))}); print(out["rows"][-1], flush=True)
    f = lambda level, R: TAU * math.exp(brentq(lambda l: first(R, math.exp(l)) - level ** 2, math.log(1e-4), math.log(4), xtol=1e-6))
    out["quickness at which the count jitters by"] = {str(R): {str(x): f(x, R) for x in (1., .1, .01, 1e-3)} for R in (1., 10., .1) if R != .1}; print(out["quickness at which the count jitters by"])
    d = 5e-28 / LAM; out["a ball of one voxel, 5e-28 m, after 5.33 hop times"] = [math.sqrt(first(d, 5.326 * d)), math.sqrt(1 / 15 / math.pi) / 5.326 ** 3]; print("one voxel", out["a ball of one voxel, 5e-28 m, after 5.33 hop times"])
    json.dump(out, open(os.path.join(HERE, "out", "count.json"), "w"), indent=1)
