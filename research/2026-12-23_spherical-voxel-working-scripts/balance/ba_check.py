"""Second ways for the figures of ba_phases.py, ba_levels.py and ba_drop.py. Writes out/check.json."""
import contextlib, io, json, math, os, sys

HERE = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.join(HERE, "..", "stuff"), os.path.join(HERE, "..", "grow"), os.path.join(HERE, "..", "bias"), HERE]
import numpy as np
from mpmath import mp, mpf, log, sqrt, findroot
from scipy.optimize import brentq, fsolve
from scipy.stats import qmc
import st_growth as sg, ba_levels as bl
from bi_lib import HC, MH, MT, V, ROOM

load = lambda n: json.load(open(os.path.join(HERE, "out", n + ".json"))); out = {}

# 1. What trembles, by scattered points and the four contact directions written out, in place of a grid of phases.
q = qmc.Sobol(3, seed=7).random_base2(20) * 2 * np.pi; D = np.array([[1, 1, 1], [1, -1, -1], [-1, 1, -1], [-1, -1, 1]]) / math.sqrt(3)
A = D[1:] - D[0]; k = q @ np.linalg.inv(A).T; g = np.abs(np.exp(1j * k @ D.T).sum(1)); w = np.sqrt(np.concatenate([4 - g, 4 + g]) * 1.5)
net = load("phases_net"); out["trembles, cost: scattered points over the grid's"] = [float((.5 / w).mean() / net["amount that trembles at the switch-on point, one wave"]), float(.5 * w.mean() / net["its cost"])]

# 2. Trim at the second vacuum: double the self-push there, set both vacua level again, see how far our bias moves.
mp.dps = 90; f1 = mpf(V) / sqrt(2); L = mpf(HC) / mpf("3.5e-29"); l1 = mpf(MH) ** 2 / (2 * mpf(V) ** 2); up0 = l1 * mpf(load("phases_digits")["3.5e-29 m"]["balances"]["second vacuum at 5.64e+12 GeV"]["trim"])
def our_bias(up):
    lam = lambda f: up + (l1 - up) * (log(f / L) / log(f1 / L)) ** 2; dl = lambda f: 2 * (l1 - up) * log(f / L) / log(f1 / L) ** 2 / f
    m2 = lambda f: -(2 * lam(f) * f ** 2 + dl(f) * f ** 3 / 2)
    return findroot(lambda f: (m2(f) * f ** 2 + lam(f) * f ** 4 - m2(f) * L ** 2 - up * L ** 4) / f1 ** 2 / L ** 2, f1 * sqrt(up / up0))
out["self-push at the second vacuum doubled, quartered: our bias moves by a factor of"] = [float(our_bias(2 * up0) / f1), float(our_bias(up0 / 4) / f1)]

# 3. Growth by hand-made steps of fourth order, two steps deep and one step deep, against the library's.
def steps(z, t0, t1, n, deep=2):
    h = (t1 - t0) / n; y = np.array(z, float); f = lambda y: np.array(sg.slope(0, y, deep))
    for _ in range(n): a = f(y); b = f(y + h * a / 2); c = f(y + h * b / 2); y = y + h * (a + 2 * b + 2 * c + f(y + h * c)) / 6
    return y
ice = load("levels_ice"); found = ice["second vacuum at the voxel's own level: top quark, ripple"]; o = {}
for w_, E in bl.SIZES.items():                                                                                       # start at the second vacuum with no self-push and no growth of it, and come down
    def back(x, deep=2):
        a, b, c, mt = x; y = brentq(lambda y: sg.slope(0, [a, b, c, y, 0.], deep)[4], .01, .6); z = steps([a, b, c, y, 0.], math.log(E), math.log(mt), 400, deep); s = bl.start(mt, MH)
        return [z[0] - s[0], z[1] - s[1], z[2] - s[2], (z[3] - s[3])], z
    x0 = list(sg.go(bl.start(found[w_][0], found[w_][1]), found[w_][0], E)[:3]) + [found[w_][0]]; r = {}
    for deep in (2, 1):
        x = fsolve(lambda x: back(x, deep)[0], x0); z = back(x, deep)[1]; r[deep] = [float(x[3]), 125.15 * math.sqrt(z[4] / .12604)]
    o[w_] = {"two steps deep, coming down": r[2], "over the way up": [a / b for a, b in zip(r[2], found[w_])], "one step deep": r[1]}
out["second vacuum at the voxel's level, top quark and ripple"] = o
wide = [bl.second_at(1e18, a3=sg.AS + s * .0009)[0] for s in (-1, 1)]; spread = math.hypot(.29, (wide[1] - wide[0]) / 2); u = brentq(lambda u: bl.second_at(10 ** u)[0] - (MT - 3 * spread), 14, 19.5, xtol=1e-4)
out["lowest level of the second vacuum within three uncertainties of the top quark, the strong push's share counted in"] = {"uncertainty, GeV": spread, "power of ten in GeV": u, "as a length, m": HC / 10 ** u, "in Planck lengths": HC / 10 ** u / bl.LP}

# 4. Tension by the closed form for a self-push that touches nought: h2^3 sqrt(b)/18, b the growth of its growth.
wall = load("levels_wall"); o = {}
for (n, r), (mt, mh) in zip(wall.items(), list(found.values()) + [[MT, ice["ripple for two vacua equally deep, GeV"]["own"]]]):
    f = bl.path(mt, mh); u = math.log10(r["second vacuum, GeV"]); e = .3; b = (f(u + e) - 2 * f(u) + f(u - e)) / (e * math.log(10)) ** 2; o[n] = {"b": float(b), "closed form over the sum, cube roots": float((math.sqrt(b) / 18) ** (1 / 3) * r["second vacuum, GeV"] / r["cube root of the tension, GeV"])}
out["tension"] = o; s3 = wall["second vacuum at the level of voxels 3.5e-29 m"]["cube root of the tension, GeV"] ** 3
out["one square meter of that wall, J, kg"] = [s3 / HC ** 2 * 1.602176634e-10, s3 / HC ** 2 * 1.602176634e-10 / 299792458. ** 2]

# 5. The store's setting on the off side, closed forms.
off = load("levels_off"); f = bl.path(); r = {}
for w_, E in bl.SIZES.items():
    l = f(math.log10(E)); r[w_] = {"wall, level times root of half the self-push, over the sum": E * math.sqrt(-l / 2) / off[w_]["store's setting on the off side, GeV: wall, sixth power"][0]}
out["off side"] = r

# 6. A level that falls with the growth rate squared, against the surveys, with the fit of section 9UA.
import gr_survey as gs
with contextlib.redirect_stdout(io.StringIO()): gs.RDFIX = 147.09 / gs.rd_check()
three = [[.30, .68, .0224]]; base = gs.fit(("steady",), three)[0]; out["surveys: worse than a steady level by, chi squared"] = {"growth rate to the first power, as in section 9UA": gs.fit(("clamp", 1.), three)[0] - base, "growth rate squared": gs.fit(("clamp", 2.), three + [[.6, .5, .0224]])[0] - base, "steady itself, 16 numbers and 3 dials": base}
json.dump(out, open(os.path.join(HERE, "out", "check.json"), "w"), indent=1); print(json.dumps(out, indent=1))
