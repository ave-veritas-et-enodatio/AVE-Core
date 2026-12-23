"""A voxel with a core: the reported sizes of line R1 (b) and (c), and coefficients read off the stored tests.

Usage: core_extra.py <core_tests.json> <out json>
Arithmetic only. The published figures are entered in MEAS with where each was read.
"""
import sys, json
from math import sqrt
T = json.load(open(sys.argv[1])); out = {}
MEAS = dict(
    electron_lifetime_yr=(6.6e28, "Borexino collaboration, arXiv 1509.01223, abstract: 'tau > 6.6 10**28 yr at 90 % C.L.' for decay to a neutrino and one photon (read through a tool)"),
    gravity_range_m=(1.83e16, "Bernus et al., arXiv 1901.04307: a range for the Newtonian potential below 1.83e13 km degrades the Cassini residuals at 90 % C.L. (read through a tool)"),
    cmb_peak_GHz=(160.2, "from memory, not retrieved today"),
    cmb_conformal_time_s=(1.45e18, "from memory, not retrieved today: comoving distance to last scattering about 46 billion light years"),
)
hbar, c, me, yr, pi = 1.054571817e-34, 299792458.0, 9.1093837015e-31, 3.15576e7, 3.141592653589793
w_e = me * c**2 / hbar
out["Q_electron"] = w_e * MEAS["electron_lifetime_yr"][0] * yr
out["Q_light"] = 2 * pi * MEAS["cmb_peak_GHz"][0] * 1e9 * MEAS["cmb_conformal_time_s"][0]
d = 5e-28; L = MEAS["gravity_range_m"][0]
out["k0_over_B_bound"] = d**2 / (2 * L**2); out["range_in_grains"] = L / d
out["electron_rest_rad_per_s"] = w_e
K = 0.2
h4 = T["H4"]["nets"]; out["H4_coeff"] = {n: dict(lo=min(abs(x["s10"]) for x in v["rows"]) / (K * 0.01), hi=max(abs(x["s10"]) for x in v["rows"]) / (K * 0.01)) for n, v in h4.items()}
out["H5_coeff"] = {x["dir"]: x["D10"] / (K * 0.1) for x in T["H5"]["rows"]}
out["slow_push_ratio"] = -K / 0.3
out["weak_range_grains"] = 2.5e-18 / d; out["fade_at_weak_range"] = (d / 2.5e-18)**2
out["MEAS"] = {k: dict(value=v[0], where=v[1]) for k, v in MEAS.items()}
json.dump(out, open(sys.argv[2], "w"), indent=1)
for k, v in out.items():
    if k != "MEAS": print(k, v)
