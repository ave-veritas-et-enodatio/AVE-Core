"""Test 13, the same sums a second way. Shares with dr_sky.py only the reading of the files and the fit formula for the redshift
of the oldest light. Here: every supernova with its full covariance and no posts; distances by Gauss's rule; the sound's way by an
adaptive rule down to a = 0; the warm neutrinos by their own integral; leak, swing and the filling vacuum by an 8th-order stepper with its own
error control; the galaxies' ruler by the other usual formula; and a minimizer that takes no slopes. Writes out/check.json."""
import json
import math
import os
import sys
import time
from multiprocessing import Pool

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import dr_sky as d                                                   # noqa: E402
import numpy as np                                                   # noqa: E402
from scipy.integrate import quad, solve_ivp                          # noqa: E402
from scipy.interpolate import PchipInterpolator                      # noqa: E402
from scipy.optimize import brentq, minimize                          # noqa: E402

GX, GW = np.polynomial.legendre.leggauss(48)
C = 299792.458
OG = 2.47282e-5
TNU = 2.7255 * (4 / 11) ** (1 / 3) * (3.044 / 3) ** 0.25 * 8.617333262e-5     # eV


def fermi(y):
    return quad(lambda x: x * x * math.sqrt(x * x + y * y) / (math.exp(x) + 1), 0, 60, epsabs=0, epsrel=1e-10)[0]


ZERO = fermi(0.0)
ONU = OG * 7 / 8 * (4 / 11) ** (4 / 3) * 3.044 / 3
GRID = np.linspace(-14, 0.01, 400)
HEAVY = PchipInterpolator(GRID, [fermi(0.06 / TNU * math.exp(n)) / ZERO for n in GRID])


def warm(a):
    return OG * a ** -4 + ONU * a ** -4 * (2 + HEAVY(np.maximum(np.log(a), -14)))


REST = float(warm(np.array(1.0)))


def seen(sol, a):
    """what the stepper drew, for growths of any shape; before its start it stays as it was there"""
    a = np.asarray(a, float)
    return sol(np.log(np.maximum(np.ravel(a), math.exp(-7.5)))).reshape((2,) + a.shape)


def rest(h, wbc):
    return h * h - wbc - REST


def world(make, dial, h, wbc, wb):
    """returns the pace of growth squared times h^2 as a function of a, and the matter the oldest light saw"""
    ol, wc = rest(h, wbc), wbc - wb
    if make == "steady":
        return (lambda a: wbc * a ** -3 + warm(a) + ol), wbc
    if make == "two":
        w0, wa = dial
        return (lambda a: wbc * a ** -3 + warm(a) + ol * a ** (-3 * (1 + w0 + wa)) * np.exp(3 * wa * (a - 1))), wbc
    if make == "young":
        zs, r = dial
        s = 1 / (1 + zs)
        c0 = ol / (r + (1 - r) * s ** 3)
        return (lambda a: wbc * a ** -3 + warm(a) + np.where(a < s, c0, c0 * (r + (1 - r) * (s / a) ** 3))), wbc
    if make == "fed":
        g = dial[0]
        return (lambda a: wb * a ** -3 + wc * a ** (-3 - g) + warm(a) + ol + g / (3 + g) * wc * (1 - a ** (-3 - g))), wb + wc * 1091.0 ** g
    if make == "leak":
        x = dial[0]

        def step(n, y):
            a = math.exp(n)
            f = x * y[0] * h / math.sqrt(wbc * a ** -3 + float(warm(a)) + y[0] + y[1])
            return [-f, f - 3 * y[1]]

        def run(v, dense=False):
            return solve_ivp(step, (-7.5, 0), [v, 0.0], method="DOP853", rtol=1e-10, atol=1e-14, dense_output=dense)
        v = brentq(lambda v: sum(run(v).y[:, -1]) - ol, ol * 0.9, ol * (3 + 3 * x), xtol=1e-13, rtol=1e-13)
        s = run(v, True).sol
        return (lambda a: wbc * a ** -3 + warm(a) + np.sum(seen(s, a), axis=0)), wbc
    if make == "fill":
        g, x = dial

        def step(n, y):
            a = math.exp(n)
            c = wc * a ** (-3 - g)
            f = x * y[0] * h / math.sqrt(wb * a ** -3 + c + float(warm(a)) + y[0] + y[1])
            return [g * c - f, f - 3 * y[1]]

        def run(n, dense=False):
            return solve_ivp(step, (n, 0), [0.0, 0.0], method="DOP853", rtol=1e-10, atol=1e-14, dense_output=dense)
        early = -math.log(1 + 3 * ol * (1 + 2 * x) * (3 + g) / (g * wc)) / (3 + g)
        late = -math.log(1 + 0.9 * ol * (3 + g) / (g * wc)) / (3 + g)
        n = brentq(lambda n: sum(run(n).y[:, -1]) - ol, early, late, xtol=1e-12)
        s, first = run(n, True).sol, math.exp(n)

        def e2(a):
            a = np.asarray(a, float)
            u = np.sum(s(np.log(np.maximum(np.ravel(a), first))), axis=0).reshape(a.shape)
            return wb * a ** -3 + wc * np.maximum(a, first) ** -g * a ** -3 + warm(a) + np.where(a > first, u, 0.0)
        return e2, wb + wc * first ** -g
    if make == "swing":                                              # in cosmic time's own variables: phi and its speed over H0-units (H = 100 h)
        x = dial[0]

        def pace(n, y):
            a = math.exp(n)
            return math.sqrt(wbc * a ** -3 + float(warm(a)) + (y[1] ** 2 + x * h * h * y[0] ** 2) / 6)

        def step(n, y):
            p = pace(n, y)
            return [y[1] / p, -3 * y[1] - x * h * h * y[0] / p]

        def run(v, dense=False):
            return solve_ivp(step, (-7.5, 0), [v, 0.0], method="DOP853", rtol=1e-10, atol=1e-13, dense_output=dense)

        def held(y):
            return (y[1] ** 2 + x * h * h * y[0] ** 2) / 6
        guess = math.sqrt(6 * ol / x) / h
        v = brentq(lambda v: held(run(v).y[:, -1]) - ol, guess, guess * (1.5 + x), xtol=1e-12, rtol=1e-13)
        s = run(v, True).sol

        return (lambda a: wbc * a ** -3 + warm(a) + held(seen(s, a))), wbc
    raise ValueError(make)


def way(e2, z):
    """way of light to each redshift by Gauss's rule in 48 places, in two pieces beyond redshift 3"""
    z = np.atleast_1d(z)
    x = (GX[None, :] + 1) / 2 * z[:, None]
    f = 1 / np.sqrt(e2(1 / (1 + x)))
    return C / 100 * (f @ GW) * z / 2


def far_way(e2, z):
    """to the oldest light, in ln(1+z)"""
    edges = np.linspace(0, math.log(1 + z), 13)
    s = 0.0
    for lo, hi in zip(edges[:-1], edges[1:]):
        x = lo + (GX + 1) / 2 * (hi - lo)
        s += (hi - lo) / 2 * float(np.sum(GW * np.exp(x) / np.sqrt(e2(np.exp(-x)))))
    return C / 100 * s


def sound(e2, wb, z):
    def f(a):
        return 1 / (a * a * math.sqrt(float(e2(np.array(a))) * 3 * (1 + 0.75 * wb / OG * a)))
    return C / 100 * quad(f, 1e-9, 1 / (1 + z), epsabs=0, epsrel=1e-9, limit=200)[0]


def theta(e2, wb, early):
    zs = d.zstar(wb, early + REST - OG) * d.ZFIX
    return sound(e2, wb, zs) / far_way(e2, zs)


P0 = (0.6736, 0.14237, 0.02237)
TURN = 0.0104110 / theta(world("steady", (), *P0)[0], 0.02237, 0.14237)
BZ, BV, BK, BROOT = d.bao()


class Full:
    def __init__(self, name, early=True):
        self.early, self.name = early, name
        if name:
            self.z, self.zh, self.m, self.inv = d.supernovae(name)
            self.one = self.inv.sum(1)

    def chi(self, make, dial, h, wbc, wb):
        try:
            e2, early = world(make, dial, h, wbc, wb)
        except ValueError:
            return 1e6
        m = way(e2, BZ)
        k = C / 100 / np.sqrt(e2(1 / (1 + BZ)))
        rd = 147.05 * (wb / 0.02236) ** -0.13 * ((early + REST - OG) / 0.1432) ** -0.23 * (3.044 / 3.04) ** -0.1
        t = np.array([{"DV_over_rs": (z * x * x * y) ** (1 / 3), "DM_over_rs": x, "DH_over_rs": y}[q] for z, x, y, q in zip(BZ, m, k, BK)]) / rd
        c = float(np.sum((BROOT @ (t - BV)) ** 2))
        if self.early:
            v = np.array([TURN * theta(e2, wb, early), wb, early]) - d.SKY
            c += float(v @ np.linalg.solve(d.SKYCOV, v))
        if self.name:
            r = self.m - 5 * np.log10((1 + self.zh) * way(e2, self.z))
            c += float(r @ self.inv @ r - (self.one @ r) ** 2 / self.one.sum())
        return c

    def hunt(self, make, dial, p):
        scale = np.array([0.004, 0.0006, 0.0001] + {"two": [0.05, 0.2], "leak": [0.05], "swing": [0.1], "fill": [0.02, 0.1], "young": [0.03, 0.05], "fed": [0.001], "steady": []}[make])
        x0 = np.concatenate([p, dial])

        def f(y):
            x = x0 + y * scale
            if make in ("leak", "swing") and x[3] <= 0 or make == "fill" and (x[4] < 0 or x[3] <= 0):
                return 1e6
            return self.chi(make, tuple(x[3:]), *x[:3])
        s = minimize(f, np.zeros(len(x0)), method="Powell", options={"xtol": 1e-2, "ftol": 1e-7, "maxiter": 6})
        return float(s.fun), [float(v) for v in x0 + s.x * scale]


fits = {(r["set"], r["early"]): r for r in json.load(open(os.path.join(HERE, "out", "fits.json")))["fits"]}
more = json.load(open(os.path.join(HERE, "out", "shape.json")))["fits"]


def job(what):
    name, make = what
    t = time.time()
    r = fits[(name, True)]
    s = Full(name)
    f = d.Sky(name, True).best("steady")
    base = s.chi("steady", (), *f["p"])
    if make == "steady":
        a, x = s.hunt("steady", (), f["p"])
        return {"set": name, "make": make, "first": r["steady"], "same_place": base, "own_best": a, "seconds": time.time() - t}
    if make == "two":
        dial, p, gain = (r["two"]["w0"], r["two"]["wa"]), r["two"]["p"], r["two"]["gain"]
    elif make == "young":
        dial, p, gain = (r["young"]["zs"], r["young"]["ratio"]), r["young"]["p"], r["young"]["gain"]
    elif make == "fill":
        q = next(q for q in more if q["what"] == "pair" and q["set"] == name and not q["near"])
        dial, p, gain = (q["share"], q["leak"]), q["p"], q["gain"]
    else:
        dial, p, gain = (r[make]["dial"],), r[make]["p"], r[make]["gain"]
    here = s.chi(make, dial, *p)
    out = {"set": name, "make": make, "first": gain, "same_place": base - here}
    if make in ("two", "swing", "leak") and name == "Union3.1":
        a, x = s.hunt(make, dial, p)
        out["own_best"], out["own_place"] = base - a, x[3:]
    out["seconds"] = time.time() - t
    return out


if __name__ == "__main__":
    jobs = [(n, m) for m in ("swing", "leak", "fill", "two", "steady", "young", "fed") for n in ["Union3.1", None, "Pantheon+", "DES-Dovekie"] if n or m in ("two", "steady", "fed", "fill")]
    with Pool(4) as pool:
        got = pool.map(job, jobs, chunksize=1)
    worst = 0.0
    for q in got:
        print(f"{q['set'] or 'no supernovae':14s} {q['make']:7s} first way {q['first']:9.3f}  second way at the same place {q['same_place']:9.3f}"
              + (f"  its own best {q['own_best']:9.3f}" if "own_best" in q else "") + (" at " + " ".join(f"{v:.4f}" for v in q["own_place"]) if "own_place" in q else "") + f"   ({q['seconds']:.0f} s)")
        if q["make"] != "steady":
            worst = max(worst, abs(q["first"] - q.get("own_best", q["same_place"])), abs(q["first"] - q["same_place"]))
    print(f"worst difference between the two ways in any gain: {worst:.3f}")
    with open(os.path.join(HERE, "out", "check.json"), "w") as f:
        json.dump({"fits": got, "worst": worst}, f, indent=1, sort_keys=True)
