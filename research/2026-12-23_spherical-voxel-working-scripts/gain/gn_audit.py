"""The points that an independent check raised on the step about weights and the coat's ripple (section 9HE), tested again. Reads out/walls.json, out/paper.json, sm.json. Writes out/audit.json; seconds.

signs     how far a gain of -1 lies from the measured sizes; one common power of the coat's level in the share; what could turn the sign round
windows   the common share q of Q846 at 95 in 100 and at five uncertainties, all kinds together and each by itself, with two sets of measured sizes
quick     how quick a thickness has to be to stay in balance, by how sure one wants to be, and how quick a voxel is
break     a gain of 2, 3 or 4 for the muon
light     what the coat does to 1/137, at the ripple's rate and slowly
twins     two flashes of light when the gains of heavy twins add up to -2
layer     the tau's answer against what the state in the layer costs
chain     a lead, added after: the electron's own heavy waves carry charge. What they would do to two flashes of light if the coat fed the stores that hold them up, or the steps
A gain is per cent of weight for each per cent of the coat's level. A rate gives its size and not its sign."""
import json, math, os, sys
import numpy as np
from scipy.optimize import brentq

HERE = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.join(HERE, "..", "layer")]
import la_flat as lf                                         # noqa: E402
WALLS, P, SM = (json.load(open(os.path.join(HERE, *n))) for n in (("out", "walls.json"), ("out", "paper.json"), ("sm.json",)))
LEVEL, HIGGS, ALPHA = 174.1, 125.13, 1 / 137.035999; HC = 1.973269804e-16                 # GeV, GeV m
S = {k: v["nepers"] for k, v in WALLS["kinds"].items()}; THREE = ("tau", "bottom", "muon")
ROOTS = {"tau": (math.sqrt(.91), .12, .12), "bottom": (math.sqrt(.94), .12, .12), "muon": (math.sqrt(1.31), .25, .25)}   # size, down, up: the note's
ATLAS = {"tau": (.96, .08, .10), "bottom": (.95, .12, .13), "muon": (1.08, .32, .28)}     # ATLAS 2026, arXiv 2608.07332, table 5, effective, charm free
LEVELS = {"95 in 100": 1.959964, "five": 5.}


def off(size, g):
    """How far a gain of size |g| lies from the measured size, in the uncertainty on that side."""
    m, dn, up = size; a = np.abs(g); return np.where(a < m, (m - a) / dn, (a - m) / up)


def stretches(x, ok):
    e = np.flatnonzero(np.diff(np.concatenate([[0], ok.astype(int), [0]]))); return [[float(x[a]), float(x[b - 1])] for a, b in zip(e[::2], e[1::2])]


def scan(slopes, sizes, lo=-1., hi=1., n=400001):
    """Shares q for which 1 + slope q fits: all kinds in one sum of squares, and each kind held to the level by itself."""
    q = np.linspace(lo, hi, n); d = {k: off(sizes[k], 1 + s * q) for k, s in slopes.items()}; chi = sum(v ** 2 for v in d.values()); worst = np.max(list(d.values()), axis=0)
    return q, chi, worst


def signs():
    out = {"a gain of -1 is off by, uncertainties": {n: {k: float(off(s[k], -1.)) for k in THREE} for n, s in (("roots of the rates", ROOTS), ("ATLAS 2026", ATLAS))}}
    for n, sizes in (("roots of the rates", ROOTS), ("ATLAS 2026", ATLAS)):               # share as one power p of the level, alike for all three: gain 1 + p
        p, chi, worst = scan({k: 1. for k in THREE}, sizes, -4, 3); out["share as one power of the level, " + n] = {l: {"together": stretches(p, chi < chi.min() + z * z), "each by itself": stretches(p, worst < z)} for l, z in LEVELS.items()}
    # two coats (published): the b, the tau and the muon hang on the lower one; t = level of the upper over the lower; the ripple lifts the upper and lowers the lower
    a = lambda t: math.pi / 2 - math.atan(t); three = lambda t: {"up kinds": math.cos(a(t)) / math.sin(math.atan(t)), "down kinds": -math.sin(a(t)) / math.cos(math.atan(t)), "W and Z": math.sin(math.atan(t) - a(t))}
    z, dz = math.sqrt(1.02), .08 / 2 / math.sqrt(1.02); need = {l: float(brentq(lambda t: three(t)["W and Z"] - (z - s * dz), 1.01, 1e3)) for l, s in LEVELS.items()}
    out["two coats, the lower one falls"] = {"gains at a ratio of 10": three(10.), "least ratio of the levels, by the Z": need, "the lower coat's level at most, GeV": {l: LEVEL / math.sqrt(1 + t * t) for l, t in need.items()}}
    # one coat, two roads: weight = a v - b v^3. A gain of -1 asks for a v = 2 weights and b v^3 = 1. Check on a matrix: doublet and singlet partners with bare weights M, every other link y v
    def levels(y0, M, v): return np.linalg.svd(np.array([[y0 * v, 0, -v], [v, M, 0], [0, v, M]]), compute_uv=False)           # rows: left half, heavy doublet, heavy singlet; columns: right half, doublet, singlet
    m = 1.77693; fit = lambda M: levels(y(M), M, LEVEL)[-1] - m
    y = lambda M: 2 * m / LEVEL
    M = float(brentq(fit, 1300, 2500)); d = 1e-4; g = (np.log(levels(y(M), M, LEVEL * (1 + d))) - np.log(levels(y(M), M, LEVEL * (1 - d)))) / (2 * d)
    out["one coat, two roads, links of strength one"] = {"straight road, over the tau's weight": 2., "partners at, GeV": M, "gains, heavy and heavy and tau": g.tolist(), "heavy ones added up": float(g[:2].sum())}
    # a share that falls as the square of the level by itself: two bare links and a partner whose weight is the coat's
    W = 400.; mu = math.sqrt(m * W); lev = lambda v: np.linalg.svd(np.array([[0, mu], [mu, W * v / LEVEL]]), compute_uv=False); g2 = (np.log(lev(LEVEL * (1 + d))) - np.log(lev(LEVEL * (1 - d)))) / (2 * d)
    A = P["light"]["sum"]; flash = lambda s: ((A + 4 / 3 * s) / A) ** 2
    out["share that falls as the square by itself"] = {"gains of partner and tau": g2.tolist(), "two flashes of light over the expected with one such charged partner": flash(g2[0]), "off by, uncertainties": (1.10 - flash(g2[0])) / .06, "seen as often with one such quark partner": seen(1.)}
    return out


def seen(x):
    s, b = SM["share of gluon fusion"], SM["decays to two gluons"]; return (s * (1 + x) ** 2 + 1 - s) / (1 + b * ((1 + x) ** 2 - 1))


def windows():
    out = {}; light_b = math.log(LEVEL / 2.8); own = lambda w: [sorted(1 - S["electron"] * q for q in a) for a in w]
    for n, sizes in (("roots of the rates", ROOTS), ("ATLAS 2026", ATLAS)):
        for b, name in ((S["bottom"], "bottom quark at 4.18 GeV"), (light_b, "at 2.8 GeV")):
            q, chi, worst = scan({"tau": -S["tau"], "bottom": -b, "muon": -S["muon"]}, sizes); r = {"next best place": None}
            far = np.abs(q - q[chi.argmin()]) > .1; j = np.flatnonzero(far)[chi[far].argmin()]; r["next best place"] = {"q": float(q[j]), "worse by": float(chi[j] - chi.min()), "gains there": {k: float(1 - s * q[j]) for k, s in (("tau", S["tau"]), ("bottom", b), ("muon", S["muon"]))}}
            for l, z in LEVELS.items():
                t, e = stretches(q, chi < chi.min() + z * z), stretches(q, worst < z); r[l] = {"together": t, "each by itself": e, "electron, together": own(t), "electron, each by itself": own(e)}
            out[n + ", " + name] = r
    k = {n: WALLS["kinds"][n]["layer"]["thickness"] for n in THREE + ("electron",)}; q, chi, worst = scan({n: k[n] for n in THREE}, ROOTS)
    out["the layer's thickness"] = {l: {"together": stretches(q, chi < chi.min() + z * z), "electron": [sorted(1 + k["electron"] * a for a in w) for w in stretches(q, chi < chi.min() + z * z)]} for l, z in LEVELS.items()}
    return out


def quick():
    m, _, up = ROOTS["tau"]; W = lambda more: HIGGS * math.sqrt(1 + S["tau"] / more)
    return {"GeV, from exactly 1, one uncertainty": W(up), "from the measured size, one": W(m + up - 1), "95 in 100": W(m + 1.959964 * up - 1), "five": W(m + 5 * up - 1), "the plain wall's own swing": HIGGS * math.sqrt(3) / 2,
            "a voxel at 5e-28 m": HC / 5e-28, "at 3.5e-29 m": HC / 3.5e-29, "voxel at 5e-28 m over the first": HC / 5e-28 / W(up)}


def light():
    A = P["light"]; ppm = lambda s: ALPHA * s / (2 * math.pi) * 1e4                      # parts in a million of 1/137 for one per cent more coat
    f = lambda charges: 4 / 3 * charges
    return {"at the ripple's rate, W and top": ppm(-A["sum"]), "slowly, W and top": ppm(7 - f(4 / 3)), "slowly, all charged weights": ppm(7 - f(8)), "slowly, without up, down and strange": ppm(7 - f(3 + 4 / 3 * 2 + 1 / 3))}


def twins():
    A = P["light"]["sum"]; rate = lambda up, down: ((A + 4 / 3 * (4 / 3 * up + 1 / 3 * down)) / A) ** 2
    return {"down kinds only": rate(0, -2), "all alike": rate(-1, -1), "up kinds +2/3, down kinds -8/3": rate(2 / 3, -8 / 3), "up kinds +1, down kinds -3": rate(1, -3)}


def layer():
    out = {}
    for cost in (1e-4, 1e-3, WALLS["cost of the layer"], 3e-2):
        r = {}
        for k in ("tau", "muon", "electron"):
            p = brentq(lambda p: math.log(lf.share(p, cost) * LEVEL / {"tau": 1.77693, "muon": .1056584, "electron": 5.1099895e-4}[k]), .3, 12, xtol=1e-11); d = 1e-4
            r[k] = 1 + (math.log(lf.share(p * (1 + d), cost)) - math.log(lf.share(p * (1 - d), cost))) / (2 * d)
        out["%.2g" % cost] = r | {"tau off by, uncertainties": float(off(ROOTS["tau"], r["tau"])), "muon off by": float(off(ROOTS["muon"], r["muon"]))}
    return out


def chain():
    """The left half at one end of n sheets, held there by a store of 1 against steps a, and joined to the right half at the other end. Each dial follows the coat one for one."""
    def levels(n, a, b, v):
        M = np.diag([0.] + [b] * (n - 1)) - np.diag([a] * (n - 1), 1); M[n - 1, 0] = v; return np.sort(np.linalg.svd(M, compute_uv=False))
    out, d, v, A = {}, 1e-4, 1e-3, P["light"]["sum"]
    for n, a in ((8, .2), (5, .05), (12, .35)):
        r = {}
        for name, f in (("joint only", lambda x: (a, 1, v * x)), ("stores too", lambda x: (a, x, v * x)), ("steps too", lambda x: (a * x, 1, v * x))):
            g = (np.log(levels(n, *f(1 + d))) - np.log(levels(n, *f(1 - d)))) / (2 * d); r[name] = {"light one": float(g[0]), "heavy ones added up": float(g[1:].sum()), "two flashes over the expected": float(((A + 4 / 3 * g[1:].sum()) / A) ** 2)}
        out["%d sheets, steps of %g" % (n, a)] = r
    return out


def width():
    """The bottom quark's own size also makes the ripple shorter lived: 58 per cent of its decays go that way (standard)."""
    b2 = .42 * .94 / (1 - .58 * .94); w = .58 * b2 + .42; return {"bottom": math.sqrt(b2), "tau": math.sqrt(.91 * w), "muon": math.sqrt(1.31 * w)}


if __name__ == "__main__":
    out = {"signs": signs(), "windows": windows(), "quick": quick(), "break: the muon and a gain of 2, 3, 4": [float(off(ROOTS["muon"], n)) for n in (2, 3, 4)], "light": light(), "twins": twins(), "layer": layer(), "chain": chain(), "sizes with the bottom quark's width put back": width()}
    json.dump(out, open(os.path.join(HERE, "out", "audit.json"), "w"), indent=1, default=float); print(json.dumps(out, indent=1, default=float))
