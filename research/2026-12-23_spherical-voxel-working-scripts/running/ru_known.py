"""What the known forces do to a particle's grip on the coat between 173 GeV and a voxel's level. Lines Q922 and Q923, and what was only to be
reported on them.

Grip: a weight over 174.1 GeV, the coat held fixed. Strengths at 173.34 GeV from Buttazzo and others, arXiv:1307.3536; the bottom quark's and the
tau's grips there from Xing, Zhang and Zhou, arXiv:0712.1419, between their levels of 91 and 1,000 GeV. The standard running in first order (one
loop, MS-bar). With t the logarithm of the level and 16 pi^2 taken out:
  rest of the charge g'^3 41/6, weak force -g2^3 19/6, strong force -7 g3^3,
  a lepton's grip   y [3/2 y^2 + T - 9/4 g2^2 - 15/4 g'^2],
  the top's         y [3/2 (yt^2 - yb^2) + T - 8 g3^2 - 9/4 g2^2 - 17/12 g'^2],  the bottom's with t and b exchanged and 5/12 for 17/12,
  T = 3 yt^2 + 3 yb^2 + all charged leptons' y^2.
The second way for Q922 is the published table. Writes out/known.json."""
import json, math, os

import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq

HERE = os.path.dirname(os.path.abspath(__file__))
HOP, LOOP = 1.973269804e-16, 16 * math.pi ** 2                # GeV times meters
START, COAT = 173.34, 174.1                                  # GeV
SPACINGS = {"5e-28 m": 5e-28, "3.5e-29 m": 3.5e-29, "5.5e-31 m": 5.5e-31, "1.6e-35 m": 1.616255e-35}      # the second added after the lines were worked
AT = {"g'": .35830, "g2": .64779, "g3": 1.1666, "top": .93690, "bottom": 2.74 / COAT, "tau": 1.757 / COAT}
TABLE = {91.1876: .486570161, 1e3: .495901601, 1e9: .501014122, 1e12: .490856087, 2e16: .469652046}      # the electron's weight in MeV
WEIGHT = 510998.95e-9                                        # GeV


def slopes(t, x):
    """x = g', g2, g3, top, bottom, tau, lepton."""
    a, b, c, yt, yb, yl, y = x
    T = 3 * yt ** 2 + 3 * yb ** 2 + yl ** 2 + y ** 2
    weak, rest, strong = 9 / 4 * b ** 2, a ** 2, 8 * c ** 2
    return np.array([41 / 6 * a ** 3, -19 / 6 * b ** 3, -7 * c ** 3, yt * (1.5 * (yt ** 2 - yb ** 2) + T - strong - weak - 17 / 12 * rest),
                     yb * (1.5 * (yb ** 2 - yt ** 2) + T - strong - weak - 5 / 12 * rest), yl * (1.5 * yl ** 2 + T - weak - 15 / 4 * rest),
                     y * (1.5 * y ** 2 + T - weak - 15 / 4 * rest)]) / LOOP


def carry(x, start, end, **kw):
    return solve_ivp(slopes, (math.log(start), math.log(end)), x, rtol=1e-10, atol=1e-14, **kw)


def full(level, grip, method="RK45", top=AT["top"]):
    """The grip at 173 GeV of a lepton that has the grip `grip` at the voxel's level, with the top quark's as measured."""
    def off(y, both=False):
        x = solve_ivp(slopes, (math.log(START), math.log(level)), list(AT.values()) + [y], rtol=1e-10, atol=1e-12, method=method,
                      events=(blown := lambda t, x: max(abs(x[3]), abs(x[6])) - 50))
        return x.y[6, -1] - grip if x.t[-1] >= math.log(level) - 1e-9 else 50.
    return brentq(off, 1e-3, 3., xtol=1e-9)


def light_alone(low, high):
    """What light by itself takes on or off between two levels, 3 alpha / 2 pi for each neper, with its strength growing as each charged kind sets in."""
    kinds = [(511e-6, 1.), (.10566, 1.), (1.777, 1.), (.3, 4 / 3), (.3, 1 / 3), (.5, 1 / 3), (1.5, 4 / 3), (4.8, 1 / 3), (173., 4 / 3)]      # weight in GeV, charge squared by colors
    ts = np.linspace(math.log(low), math.log(high), 20001)
    one = np.array([137.036 - sum(2 / (3 * math.pi) * q * max(t - math.log(m), 0) for m, q in kinds) for t in ts])
    return float(np.trapezoid(3 / (2 * math.pi) / one, ts))


if __name__ == "__main__":
    y0 = WEIGHT / COAT
    base = list(AT.values()) + [2.8e-6]
    out = {"asked for, nepers": math.log(COAT / WEIGHT), "asked for, dB": 20 * math.log10(COAT / WEIGHT)}
    for name, d in SPACINGS.items():
        level = HOP / d
        r = carry(base, START, level, dense_output=True)
        ts = np.linspace(math.log(START), math.log(level), 4001)
        x = r.sol(ts)
        part = lambda f: float(np.trapezoid(f / LOOP, ts))
        parts = {"rest of the charge": -part(15 / 4 * x[0] ** 2), "weak force": -part(9 / 4 * x[1] ** 2), "top quark on the coat": part(3 * x[3] ** 2),
                 "bottom quark and tau on the coat": part(3 * x[4] ** 2 + x[5] ** 2)}
        change = math.log(x[6, -1] / x[6, 0])
        out[name] = {"level, GeV": level, "nepers from 174 GeV": math.log(level / COAT), "decades": math.log10(level / COAT),
                     "exponent asked for down to 174 GeV": math.log(COAT / WEIGHT) / math.log(level / COAT),
                     "grip at the voxel over grip at 173 GeV, nepers": change, "largest on the way, nepers": float(np.max(abs(np.log(x[6] / x[6, 0])))),
                     "made by": parts, "strengths at the voxel": dict(zip(AT, x[:6, -1])),
                     "electron against top, nepers gained by the top on the way out": float(math.log(x[6, -1] / x[6, 0]) - math.log(x[3, -1] / x[3, 0])),
                     "light alone down to 174 GeV, nepers": light_alone(COAT, level), "light alone down to the electron's own level, nepers": light_alone(WEIGHT, level),
                     "full grip at the voxel": {g: {"grip at 173 GeV": full(level, g), "GeV": COAT * full(level, g)} for g in (1., 3.)}}
        a, b = (out[name]["full grip at the voxel"][g]["grip at 173 GeV"] for g in (1., 3.))
        out[name]["three over one"] = b / a
        out[name]["full grip, another method"] = {g: full(level, g, "DOP853") for g in (1., 3.)}
    # second way: the published table, from 1,000 GeV up
    low = carry(base, START, 1e3).y[:, -1]
    mz = carry(base, START, 91.1876).y[:, -1]
    out["against the table, from 1,000 GeV"] = {f"{e:g}": {"here": float(carry(low, 1e3, e).y[6, -1] / low[6]), "published": m / TABLE[1e3]} for e, m in TABLE.items() if e > 1e3}
    out["against the table, from 91 GeV"] = {f"{e:g}": {"here": float(carry(mz, 91.1876, e).y[6, -1] / mz[6]), "published": m / TABLE[91.1876]} for e, m in TABLE.items() if e > 100}
    # the strength a push of the coat's kind needs, in first order: each half loses n g^2 / 32 pi^2 for each neper
    out["strength asked for"] = {k: {"n g^2 on each half": 16 * math.pi ** 2 * v["exponent asked for down to 174 GeV"], "g for n = 1, over the top's grip": (16 * math.pi ** 2 * v["exponent asked for down to 174 GeV"]) ** .5 / AT["top"],
                                     "against what the top quark does at 173 GeV": v["exponent asked for down to 174 GeV"] / (3 * AT["top"] ** 2 / LOOP),
                                     "against light, 3 alpha / 2 pi": v["exponent asked for down to 174 GeV"] / (3 / (2 * math.pi * 137.036))} for k, v in out.items() if k in SPACINGS}
    print(json.dumps(out, indent=1, default=float))
    json.dump(out, open(os.path.join(HERE, "out", "known.json"), "w"), indent=1, default=float)
