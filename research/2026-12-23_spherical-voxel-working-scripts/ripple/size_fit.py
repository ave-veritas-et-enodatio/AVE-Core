"""Fit of the sea's energy: E = E0 - A m^2 + c m^4 ln(1/m) + b m^4 + c6 m^6 ln(1/m) + b6 m^6, and what it asks of the dial at the electron's rest rate."""
import json, sys, numpy as np
from scipy.optimize import brentq
J = [j for i in "1234" for j in json.load(open(f"{sys.argv[1]}/size_{i}.json"))["jobs"]]; d = sorted([(j["m"], j["energy"]) for j in J if j["direction"] == "d"]); m, E = map(np.array, zip(*d)); z = {j["side"]: j["energy"] for j in J if j["direction"] == "z"}; r = dict(points=d, still_sea_by_side=z)
def fit(lo, n): k = m >= lo; x, y = m[k], E[k]; L = np.log(1 / x); B = np.column_stack([np.ones_like(x), -x ** 2, x ** 4 * L, x ** 4, x ** 6 * L, x ** 6][:n]); s = 1 / x ** 2; c, *_ = np.linalg.lstsq(B * s[:, None], y * s, rcond=None); return c.tolist(), float(abs(B @ c - y).max())
r["fits"] = {f"from {lo}, {n} terms": fit(lo, n) for lo, n in ((0.05, 6), (0.05, 5), (0.07, 5))}; c = r["fits"]["from 0.05, 6 terms"][0]; r["c_over_2_by_8pi2"] = c[2] / (2 / (8 * np.pi ** 2)); r["unlikeness_a_minus_d_over_m4"] = {str(mm): (next(j["energy"] for j in J if j["direction"] == "a" and j["m"] == mm and j["side"] == s) - next(j["energy"] for j in J if j["direction"] == "d" and j["m"] == mm and j["side"] == s)) / mm ** 4 for mm, s in ((.4, 36), (.3, 44), (.2, 64), (.1, 110))}
hb, cl, me = 1.054571817e-34, 299792458.0, 510998.95 * 1.602176634e-19; r["dial"] = {}
for nm, dd in (("coarsest grain 5e-28 m", 5e-28), ("3.5e-29 m", 3.5e-29)):
    hop = np.sqrt(3) / 2 * hb * cl / dd; x = me / hop; L = np.log(1 / x); r["dial"][nm] = dict(rest_rate_in_hops=x, log=L, mismatch=(2 * c[2] * x * x * L + (2 * c[3] - c[2] / 2 * 0) * x * x - c[2] * x * x) / c[1])
r["contact_cost_at_threshold_per_label"] = 2 * c[1]
json.dump(r, open(f"{sys.argv[1]}/size_fit.json", "w"), indent=1); print(json.dumps(r, indent=0))
