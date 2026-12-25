"""Added after the lines were worked, a second look at section 8 of the note: can the pattern creep past a moving black hole?

M87*'s hole asks the pattern to give altogether, at the small loads of pull.json, while the hole goes its own width. Hydrogen
(up_pull.py), light against light at the LHC, and light in a laboratory magnet ask it to hold. Creep is taken as: a load of w pascals
stretches the pattern at the rate A w^n, whatever the power n. n = 1 is honey, n = 3 about the ice of a glacier, n = 0 a rate that
does not ask for the load. Then a last question: does a pattern of equal voxels fit the space round the Sun? Closed formulas and one
small elastic problem. Writes creep.json. A second.
"""
import json

import numpy as np
from scipy.optimize import brentq

import up_common as up

EPS0, MU0, C, G, EV = 8.8541878128e-12, 1.25663706212e-6, 2.99792458e8, 6.6743e-11, 1.602176634e-19
HBAR = 1.054571817e-34
HC = HBAR * C                                    # J m
SUN, AU, SUN_R = 1.98841e30, 1.495978707e11, 6.957e8
V = 3.70e5                                       # m/s, the way we go through a medium at rest, as in up_pull.py

pull = json.load(open(up.HERE / "pull.json"))
slope = {k: abs(v) for k, v in pull["store_along_changes_by_a_times_the_stretch"].items()}
loads, slow = pull["loads_near_M87s_hole_Pa"], pull["passes_in_s"]
out = {}

# ---- light against light at the LHC: Born and Infeld's scale is over 100 GeV (arXiv 1703.08450), from pairs of 6 GeV and more
GEV = 1e9 * EV
scale = (100 * GEV) ** 4 / HC ** 3               # its limiting field squared, times eps0, in Pa
flash = 3 * GEV                                  # each of the two flashes at least
hold = {k: a ** 2 * scale for k, a in slope.items()}
quick = HBAR / flash
w_flash = flash ** 4 / HC ** 3                   # one quantum in the cube of its own length over 2 pi
older = (EPS0 * (2 * 5.37e20) ** 2 * HC ** 3) ** .25 / GEV
out["LHC"] = dict(limit_Pa=scale, least_hold_Pa=hold, for_s=quick, load_Pa=w_flash, hydrogens_limit_as_a_scale_GeV=older,
                  natural_hold_reaches_it_below_a_spacing_of_m=2 * (HC / min(hold.values())) ** .25)

# ---- honey: load = drag x stretch / time
least = {k: h * quick for k, h in hold.items()}
out["honey"] = dict(least_drag_Pa_s=least, most_drag_Pa_s=pull["most_drag_Pa_s"],
                    short_by={c: min(least.values()) / m for c, m in pull["most_drag_Pa_s"].items()})

# ---- any power n. The hole needs a stretch of order one while it goes its own width
rate = 1 / slow
A = lambda n, count: rate / loads[count] ** n
asked = {k: w_flash / (a * scale) for k, a in slope.items()}      # the stretch that a hold of just that size would allow the flash
def most_power(count):
    f = lambda n: np.log(A(n, count) * w_flash ** n * quick) - np.log(max(asked.values()))
    return brentq(f, -5, 5)
power = {c: most_power(c) for c in loads}
out["any_power"] = dict(rate_near_the_hole_per_s=rate, stretch_the_LHC_allows=asked, greatest_power_the_LHC_allows=power)

# ---- light in a magnet (arXiv 2005.12913): 2.5 T, a bore of 2 cm, two polarizations alike to (12 +- 17) in 10^23.
# Taken to pull as an electric field does. In a stretch along a side the store along less across changes by 1.5 a times the stretch.
def magnet(B, across, seen):
    w, t = B ** 2 / (2 * MU0), across / V
    allowed = {k: 2 * seen / (1.5 * a) for k, a in slope.items()}
    r = dict(load_Pa=w, for_s=t, stretch_allowed=allowed, rate_allowed_per_s={k: e / t for k, e in allowed.items()})
    r["times_too_much"] = {c: {f"power {n:.2f}": A(n, c) * w ** n * t / max(allowed.values()) for n in (0., power[c], 1., 3.)} for c in loads}
    best = max(allowed.values())
    r["least_power_that_passes"] = {c: (float(np.log(best / (rate * t)) / np.log(w / loads[c])) if w < loads[c] else None) for c in loads}
    return r
out["magnet_2.5T"] = magnet(2.5, .02, (12 + 2 * 17) * 1e-23)
out["pulsed_magnet_6.5T, one centimeter put in"] = magnet(6.5, .01, 8e-21 * 6.5 ** 2)      # arXiv 1302.5389, noise floor at three sigma

# ---- holding by weight instead: a stuff so heavy that a quick load cannot shift it has to be pushed aside by the hole
heavy = min(hold.values()) / C ** 2
rs = pull["its_edge_m"]
out["by_weight"] = dict(least_weight_kg_m3=heavy, weight_in_the_holes_own_room_over_the_holes=heavy * 4 / 3 * np.pi * rs ** 3 / (6.5e9 * SUN))

# ---- equal voxels by our rulers round the Sun. Our rulers say that space there is not flat: a length is 1 + GM/rc^2 of what a flat
# plan gives it. A pattern whose voxels all want one size by our rulers cannot have it everywhere. Least elastic energy, moves
# straight outward or inward only.
def misfit(nu, far=4000, m=6000):
    r = np.concatenate([np.linspace(0, 1, 600)[1:], np.geomspace(1, far, m)[1:]])       # in solar radii
    phi = lambda x: np.where(x < 1, 1.5 - .5 * x ** 2, 1 / np.maximum(x, 1e-9))         # GM/(R c^2) = 1; a ball of even density
    lam, mu = 2 * nu / (1 - 2 * nu), 1.
    n = len(r)
    mid, h = (r[1:] + r[:-1]) / 2, np.diff(r)
    K, F = np.zeros((3, n)), np.zeros(n)                                                # three bands
    # each piece: e_rr = du/dr + phi, e_tt = u/r + phi; energy lam/2 tr^2 + mu (e_rr^2 + 2 e_tt^2), times r^2
    B = np.array([[-1 / h, 1 / h], [.5 / mid, .5 / mid]])                              # strain by the two ends
    D = np.array([[lam + 2 * mu, 2 * lam], [2 * lam, 4 * lam + 4 * mu]])
    wgt = mid ** 2 * h
    ke = np.einsum("aip,ab,bjp,p->ijp", B, D, B, wgt)
    fe = -np.einsum("aip,ab,bp,p->ip", B, D, np.array([phi(mid), phi(mid)]), wgt)
    K[1, :-1] += ke[0, 0]; K[1, 1:] += ke[1, 1]; K[0, 1:] += ke[0, 1]; K[2, :-1] += ke[1, 0]
    F[:-1] += fe[0]; F[1:] += fe[1]
    from scipy.linalg import solve_banded
    u = solve_banded((1, 1), K, F)
    err, ett = np.diff(u) / h + phi(mid), (u[1:] + u[:-1]) / 2 / mid + phi(mid)
    at = AU / SUN_R
    return float(np.interp(at, mid, (err - ett) * mid))                                 # in GM/rc^2 at that place
level = G * SUN / (AU * C ** 2)
share = {str(nu): misfit(nu) for nu in (0., 2 / 7, .4, .499)}
exact = {str(nu): (1 + nu) / (2 * (1 - nu)) for nu in (0., 2 / 7, .4, .499)}
out["round_the_Sun"] = dict(level_at_the_earth=level, along_less_across_over_the_level=share, by_formula=exact,
                            stretch_at_the_earth={k: v * level for k, v in share.items()}, the_books_stretch_7GM_over_rc2=7 * level,
                            light_is_alike_to=1e-18)
up.save("creep.json", out)

if __name__ == "__main__":
    for key, v in out.items():
        print(key, json.dumps(v, indent=1))
