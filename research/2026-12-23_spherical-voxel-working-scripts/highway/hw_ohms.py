"""Q1205, Q1210 and Q1211: arithmetic on the 377 ohm clue, on the swap rule, and the field an electron carries.

Speed of a line: 1/sqrt(L C). Ohms of a line: sqrt(L/C). L and C a meter.
"""
import json, os
import numpy as np
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out")
c, h, e, eps0 = 2.99792458e8, 6.62607015e-34, 1.602176634e-19, 8.8541878188e-12
mu0 = 1 / (eps0 * c * c); Z0 = mu0 * c; hb = h / (2 * np.pi); a = e * e / (4 * np.pi * eps0 * hb * c); mc2 = .51099895e6; lam = 3.8615926744e-13; HBC = 1.973269804e-16          # last: GeV m
out = {"1/alpha": 1 / a, "Z0": Z0}

# ---------- Q1210: the two lines ----------
Lk, Cq = h / (2 * e * e * c), 2 * e * e / (h * c)                                                 # one wave with its two spins at light's speed: what its own motion stores and what it costs to fill it
out["light's line"] = {"L, uH/m": mu0 * 1e6, "C, pF/m": eps0 * 1e12, "ohm": Z0}
out["electron's own line"] = {"L, uH/m": Lk * 1e6, "C, pF/m": Cq * 1e12, "ohm": float(np.sqrt(Lk / Cq)), "over light's": float(np.sqrt(Lk / Cq) / Z0), "1/(4 alpha)": 1 / (4 * a), "speed over c": float(1 / np.sqrt(Lk * Cq) / c)}
out["charge if both had one ohm value, over e"] = float(np.sqrt(1 / (4 * a))); out["light's strength then"] = .25
out["known lines in between"] = {"50 ohm cable, polythene (v = 0.659 c)": [50 / (.659 * c) * 1e6, 1 / (50 * .659 * c) * 1e12], "nanotube, own line at 8e5 m/s": [h / (2 * e * e * 8e5) * 1e6, 2 * e * e / (h * 8e5) * 1e12]}

# ---------- Q1211: the field that goes along with a moving charge ----------
def field_ratio(v, th):                                                                           # E and H of a steadily moving charge at the angle th from its way, any distance
    g2 = 1 / (1 - v * v); E = 1 / g2 / (1 - v * v * np.sin(th) ** 2) ** 1.5; H = v * np.sin(th) * E
    return E * np.sin(th) / H                                                                     # sideways part of E over H, in units of Z0
out["E sideways over H, times v/c"] = [float(field_ratio(v, t) * v) for v in (.1, .9, .999999) for t in (.3, 1., np.pi / 2)]
g = 104.5e9 / mc2; lep = 1 / (2 * g * g); out["LEP 104.5 GeV"] = {"gamma": g, "1 - v/c": lep, "ohm less Z0, of Z0": lep}
n = 1 / 2.45e-20; out["a top speed lower by 1 in n"] = {"least ohms over Z0 less one, times n": 1.0, "n measured, electron the faster": n}
# how much power a shaken charge gives light: P = Z0 (e a)^2/(6 pi c^2), and the same with the electron's own ohms
out["Larmor from ohms"] = {"Z0 e^2/(6 pi c^2)": Z0 * e * e / (6 * np.pi * c * c), "e^2/(6 pi eps0 c^3)": e * e / (6 * np.pi * eps0 * c ** 3)}
# light's line as electron lines side by side
kinds = {"electron": (1, lam), "muon": (1, 1.867594306e-15), "tau": (1, 1.110538e-16), "u": (4 / 3, HBC / .3), "d": (1 / 3, HBC / .3), "s": (1 / 3, HBC / .3), "c": (4 / 3, HBC / 1.27), "b": (1 / 3, HBC / 4.18), "t": (4 / 3, HBC / 172.7)}
for d in (5e-28, 3.5e-29, 1.616255e-35):
    s = sum(q * 2 / (3 * np.pi) * np.log(l / d) for q, l in kinds.values()); W = 7 / (2 * np.pi) * np.log(HBC / 80.377 / d)
    out["load on light's line down to %.3g m, of 137" % d] = {"electron alone": 2 / (3 * np.pi) * np.log(lam / d), "all known, W's part taken off": s - W, "in electron lines, of 34.26": (s - W) / 4}

# ---------- Q1205: the swap rule ----------
lim = 2.45e-20; from scipy.optimize import brentq
x1 = np.sqrt(lim * np.pi / a); x2 = brentq(lambda x: a / np.pi * x * x * np.log(1 / x) - lim, 1e-14, 1e-3)
out["swap rule: M d / (hbar c) at most"] = {"without the logarithm": float(x1), "with it": float(x2)}
for d in (5e-28, 3.5e-29, 1.616255e-35):
    out["unseen partners under, GeV, voxels %.3g m" % d] = [float(x2 * HBC / d), float(x1 * HBC / d)]
json.dump(out, open(os.path.join(OUT, "ohms.json"), "w"), indent=1); print(json.dumps(out, indent=1))
