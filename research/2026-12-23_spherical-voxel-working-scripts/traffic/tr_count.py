"""Which counts of charged waves fill light's line, the weak force's and the strong force's, if none of them has anything of its own. Lines Q1305 to Q1310.

The standard rule for how strengths change with the level mu, in first order (one loop) and in second (two loops), MS-bar. With y_i one over a strength,
  dy_i / d ln mu = - (1 / 2 pi) [ b_i + sum_j B_ij / (4 pi y_j) - C_i t^2 / (16 pi^2) ],      t the top quark's grip on the coat,
for i = the rest of the charge (times 5/3), the weak force, the strong force. Known particles: b, B, C below. Each further family, or a mirror image of
one, adds 4/3 to every b_i and FAMILY to B. A line of loads only has y_i = 0 at the voxel's level for all three. Carried down from there to the weight M
of the unseen ones and on to 91.19 GeV, and set against what is measured. Free: M and the voxel's level.

Measured strengths at 173.34 GeV: Buttazzo and others, arXiv:1307.3536, g' .35830, g2 .64779, g3 1.1666, top .93690.
Light at rest and the weights: Particle Data Group 2026.

Writes out/count.json."""
import json, math, os, sys

import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq, minimize

HERE = os.path.dirname(os.path.abspath(__file__))
HOP = 1.973269804e-16                                        # hbar c, GeV times meters
START, LOW, REST = 173.34, 91.188, 137.035999
SIZES = {"3.5e-29 m": 3.5e-29, "Planck's length": 1.616255e-35}
SM = np.array([41 / 10, -19 / 6, -7.])
SM2 = np.array([[199 / 50, 27 / 10, 44 / 5], [9 / 10, 35 / 6, 12], [11 / 10, 9 / 2, -26]])
TOP = np.array([17 / 10, 3 / 2, 2.])
FAMILY = np.array([[19 / 15, 3 / 5, 44 / 15], [1 / 5, 49 / 3, 4], [11 / 30, 3 / 2, 76 / 3]])
G = np.array([math.sqrt(5 / 3) * .35830, .64779, 1.1666])
MEASURED = 4 * math.pi / G ** 2                              # one over each strength at 173.34 GeV
LEAST = 1500.                                                # GeV, what unseen quarks in whole pairs must weigh at the least
NAMES = ("rest of the charge", "weak force", "strong force")


def slope(y, families, loops, top2=0.):
    s = SM + 4 / 3 * families
    if loops > 1:
        s = s + (SM2 + families * FAMILY) @ (1 / y) / (4 * math.pi) - TOP * top2 / (16 * math.pi ** 2)
    return -s / (2 * math.pi)


def known(loops):
    """The known strengths from 173 GeV up and down, with the top quark's grip, as a function of ln mu."""
    def f(x, z):
        y, t = z[:3], z[3]
        g2 = 4 * math.pi / y
        return np.append(slope(y, 0, loops, t * t), t / (16 * math.pi ** 2) * (9 / 2 * t * t - 17 / 20 * g2[0] - 9 / 4 * g2[1] - 8 * g2[2]))
    z0 = np.append(MEASURED, .93690)
    up = solve_ivp(f, (math.log(START), math.log(1.3e19)), z0, rtol=1e-10, atol=1e-12, dense_output=True).sol
    down = solve_ivp(f, (math.log(START), math.log(LOW)), z0, rtol=1e-10, atol=1e-12, dense_output=True).sol
    return lambda x: up(x) if x >= math.log(START) else down(x)


KNOWN = {n: known(n) for n in (1, 2)}
TARGET = {n: KNOWN[n](math.log(LOW))[:3] for n in (1, 2)}


def carry(families, M, level, loops, begin):
    """One over the three strengths at 91.19 GeV if all three are `begin` at the voxel's level. `families` counts families and mirror images."""
    a, b, c = math.log(level), math.log(M), math.log(LOW)
    f = lambda x, y, k: slope(np.maximum(y, 1e-9), k, loops, 0. if k else float(KNOWN[loops](x)[3]) ** 2)
    y = np.full(3, float(begin))
    if a > b:
        y = solve_ivp(f, (a, b), y, args=(families,), rtol=1e-8, atol=1e-10, method="LSODA").y[:, -1]
    return solve_ivp(f, (b, c), y, args=(0,), rtol=1e-8, atol=1e-10, method="LSODA").y[:, -1]


def miss(y, loops):
    """Relative errors of the three strengths, not of one over them."""
    return TARGET[loops] / np.maximum(y, 1e-6) - 1


def above(families, loops, begin):
    """One over the three strengths, by how far one has come down from the voxel's level: s = ln(level / mu). Nothing there asks for the level itself."""
    f = lambda s, y: -slope(np.maximum(y, 1e-9), families, loops)
    return solve_ivp(f, (0, 45), np.full(3, float(begin)), rtol=1e-9, atol=1e-11, method="LSODA", dense_output=True).sol


def best(families, loops, begin=.01, level=None, least=LOW * 1.02):
    """The weight, and if it is left free the voxel's level, for which the largest of the three errors is smallest. First over a fine grid, with what is off
    at the weight's own level carried down unchanged, which is exact in first order; then by the full rule."""
    Y = above(families, loops, begin)
    off = lambda y: abs(np.log(TARGET[loops][:, None] / np.maximum(y, 1e-3))).max(0) + np.maximum(1e-3 - y.min(0), 0)
    ms = np.linspace(math.log(least), 43.5, 500)
    at = np.array([KNOWN[loops](m)[:3] for m in ms]).T
    table = []
    for ll in (np.linspace(26, 44, 361) if level is None else [math.log(level)]):
        use = ms < ll - 1e-3
        c = off(TARGET[loops][:, None] + Y(ll - ms[use]) - at[:, use])
        i = int(np.argmin(c))
        table.append((float(c[i]), float(ms[use][i]), float(ll)))
    c, lm, ll = min(table)

    def cost(p):
        lm, ll = p[0], (p[1] if level is None else math.log(level))
        if not math.log(least) <= lm < ll - 1e-3:
            return 50 + abs(lm) + abs(ll)
        y = carry(families, math.exp(lm), math.exp(ll), loops, begin)
        return float(abs(np.log(TARGET[loops] / np.maximum(y, 1e-3))).max() + max(1e-3 - y.min(), 0))
    if c < 1.5:
        # start inside the allowed weights
        first = [max(lm, math.log(least) + 1e-6), ll][:1 if level is not None else 2]
        spread = np.array([first] + [[v + (.05 if j == i else 0) for j, v in enumerate(first)] for i in range(len(first))])
        r = minimize(cost, first, method="Nelder-Mead", options=dict(xatol=1e-4, fatol=1e-8, maxiter=250, initial_simplex=spread))
        lm, ll = r.x[0], (r.x[1] if level is None else math.log(level))
    y = carry(families, math.exp(lm), math.exp(ll), loops, begin)
    if y.min() < 1e-2:
        return {"miss": None, "why": "the line of the %s cannot start from nothing, or is over before 91 GeV" % NAMES[int(np.argmin(y))]}
    e = miss(y, loops)
    return {"miss": float(abs(e).max()), "errors": dict(zip(NAMES, e.tolist())), "weight, GeV": math.exp(lm), "level, GeV": math.exp(ll), "spacing, m": HOP / math.exp(ll),
            "level over weight": math.exp(ll - lm), "one over light's strength at 91 GeV": lights(y), "weak share": float(y[1] / lights(y))}


def lights(y):
    return float(5 / 3 * y[0] + y[1])


def fill():
    """Q1305: what the known particles put on the lines between the voxel and rest."""
    LINE, out = 2 / (3 * math.pi), {}
    seen = REST * (.03150 + .02760)                          # leptons and the five lighter quarks up to 91.19 GeV
    out["seen directly up to 91 GeV"] = {"of 137.0": seen, "share": seen / REST, "channels": seen / 2}
    for name, d in SIZES.items():
        level = HOP / d
        y = KNOWN[2](math.log(level))[:3]
        one = KNOWN[1](math.log(level))[:3]
        far = math.log(level / LOW)
        fermions = seen + LINE * 8 * far
        twins = LINE * 8 * math.log(level / LEAST)
        out[name] = {"level, GeV": level, "octaves from the electron's length": math.log2(HOP / 510998.95e-9 / d), "one over the three strengths at the voxel": y.tolist(), "the same, first order": one.tolist(),
                     "one over light's strength at the voxel": lights(y), "known particles, with the W": REST - lights(y), "share": 1 - lights(y) / REST,
                     "quarks and leptons alone": fermions, "share of quarks and leptons": fermions / REST, "ohms of a line of known loads": [376.730313 * REST / (REST - lights(y)), 376.730313 * REST / fermions],
                     "twins at 1.5 TeV would add": twins, "the coincidence, W left out": fermions + twins, "with the W": REST - lights(y) + twins,
                     "strong force: one over its strength there, over that at 91 GeV": [float(y[2]), float(TARGET[2][2])]}
    out["kinds of quark the strong force's line needs, more than"] = 16.5
    out["one light wave of charge one, octaves"] = {n: math.log2(HOP / 510998.95e-9 / d) * LINE * math.log(2) for n, d in SIZES.items()}
    return out


def four_loops(families, weight, start=(.3, 1., 1e3)):
    """The strong force's line by itself in one to four orders (MS-bar, 6 + 2 k kinds of quark): how far the voxel's level lies above `weight` if the line
    starts from 1/a at the voxel. The two other forces left out."""
    f, z = 6 + 2 * families, 1.2020569
    b = [11 - 2 / 3 * f, 102 - 38 / 3 * f, 2857 / 2 - 5033 / 18 * f + 325 / 54 * f ** 2,
         149753 / 6 + 3564 * z - (1078361 / 162 + 6508 / 27 * z) * f + (50065 / 162 + 6472 / 81 * z) * f ** 2 + 1093 / 729 * f ** 3]
    a0 = 1 / KNOWN[2](math.log(weight))[2]
    out = {}
    for n in range(1, 5):
        rate = lambda a: -2 * a * sum(b[i] * (a / (4 * math.pi)) ** (i + 1) for i in range(n))
        row = {}
        for a1 in start:
            a = np.geomspace(a0, a1, 20001)
            r = np.array([rate(x) for x in a])
            row["%g" % a1] = float(np.trapezoid(1 / r, a)) if r.min() > 0 else None
        out["%d orders" % n] = row
    return out


def limits():
    """Q1310, from published limits: Lange and others 2021. More waves near a mass; voxels that stretch with space."""
    year, hubble = 3.15576e7, 67.4 / 3.0856776e19
    clock, slack = 14e-9, 11e-9                              # (c^2/a) da/dPhi
    drift, dslack = 1.0e-18, 1.1e-18                         # per year
    out = {"clocks near a mass, change of 1/137 for the depth, at most": clock + 2 * slack, "if the traffic grew by the depth": 1., "times too much": 1 / (clock + 2 * slack),
           "clocks in time, per year, at most": drift + 2 * dslack, "expansion per year": hubble * year}
    for name, per in (("known particles, with the W", None), ("known quarks and leptons", 16 / (3 * math.pi))):
        y = KNOWN[1](math.log(HOP / 3.5e-29))[:3]
        rate = float(5 / 3 * SM[0] + SM[1]) / (2 * math.pi) if per is None else per
        out["if voxels stretched, " + name] = {"load for each factor e": rate, "per year": rate / REST * hubble * year, "times too much": rate / REST * hubble * year / (drift + 2 * dslack)}
    return out


def one(job):
    name, k, loops, begin = job
    r = {"free": best(k, loops, begin), "with the weight above 1.5 TeV": best(k, loops, begin, least=LEAST)}
    for size, d in SIZES.items():
        r[size] = best(k, loops, begin, level=HOP / d, least=LEAST)
    return r


def short(x):
    return "none" if x["miss"] is None else "%.1f %% at %.2g GeV, level %.2g GeV, %.2g m" % (100 * x["miss"], x["weight, GeV"], x["level, GeV"], x["spacing, m"])


def main():
    from multiprocessing import Pool
    out = {"measured, one over the three strengths at 91 GeV": {n: TARGET[n].tolist() for n in TARGET}, "fill": fill(), "limits": limits()}
    # the script against a published figure: 0.3 at 2e16 GeV, three pairs at 10 TeV
    y = carry(6, 1e4, 2e16, 2, 1 / .3)
    out["published case"] = {"errors": miss(y, 2).tolist(), "worst": float(abs(miss(y, 2)).max())}
    lists = [("twins", 3)] + [("%d pairs" % n, 2 * n) for n in range(1, 11)]
    # from nothing (one over a strength .01), and as a check from strengths of 1 and of 0.3
    jobs = [(name, k, loops, begin) for loops in (1, 2) for begin in (.01, 1., 1 / .3) for name, k in lists]
    with Pool(4) as pool:
        got = pool.map(one, jobs, chunksize=1)
    for (name, k, loops, begin), r in zip(jobs, got):
        key = "order %d" % loops + ("" if begin == .01 else ", from a strength of %.1f" % (1 / begin))
        out.setdefault(key, {})[name] = r
        print(key, "|", name, "|", " | ".join(short(r[x]) for x in r))
    out["the strong force's line alone, in one to four orders: nepers from the weight to the voxel"] = {"%d pairs" % n: {"weight, GeV": m, **four_loops(2 * n, m)}
        for n, m in ((n, out["order 2"]["%d pairs" % n]["free"]["weight, GeV"]) for n in range(3, 11))}
    json.dump(out, open(os.path.join(HERE, "out", "count.json"), "w"), indent=1)
    print(json.dumps({k: out[k] for k in ("fill", "limits", "published case")}, indent=1))


if __name__ == "__main__":
    main()
