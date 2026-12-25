"""Added after the lines were worked: what an electric field does to the pattern that carries it, and what fog does to fast electrons.

If light's store on the sheet changes when the box is stretched, then a field that is there pulls on the stretch. With a store
m = 1 + a e for a stretch e, and a hold C against it, a field of energy w stretches the pattern by a w / C and raises its own store
by a^2 w / C. Hydrogen's lowest level says how little the store may rise. Closed formulas on the numbers of up_ordered.py, a
published limit, and the loads near moving holes from ../running_in/lines.json. Writes pull.json. A second.
"""
import json

import numpy as np

import up_common as up

EPS0, C, HC, EV = 8.8541878128e-12, 2.99792458e8, 1.973269804e-7, 1.602176634e-19     # HC in eV m
PLANCK, A0 = 1.616255e-35, 5.29177e-11
LIMIT = 2 * 5.37e20                     # V/m, the least a limiting field of Born and Infeld's kind may be, from hydrogen (arXiv 1712.05486)
OLDER = 1.7e22                          # V/m, the same from heavy atoms (Phys. Rev. A 7, 903), doubted in the paper above
V = 3.70e5                              # m/s, the way we go through a medium at rest, as in ../running_in
G_REST = .3                             # cloudiness of the sheets at rest (lines.json)

out = {}
o = json.load(open(up.HERE / "ordered.json"))
slope = {}
for name, d in (("side", np.array([0, 0, 1.0])), ("port", np.ones(3) / np.sqrt(3))):
    r = {q["by"]: np.array(q["store"]) for q in o["stretch"] if q["direction"] == name}
    along = {b: d @ M @ d for b, M in r.items()}
    even = np.mean([np.trace(r[b]) / 3 for b in (.98, 1.02)])
    slope[name] = float((along[1.02] - along[.98]) / np.log(1.02 / .98) / even)
out["store_along_changes_by_a_times_the_stretch"] = slope

w = lambda E: .5 * EPS0 * E ** 2
bohr = 5.14220675e11
out["pull_at_hydrogens_radius_Pa"] = {k: abs(a) * w(bohr) for k, a in slope.items()}
hold = {k: a ** 2 * EPS0 * LIMIT ** 2 for k, a in slope.items()}                      # Born and Infeld's store rises by w / (eps0 b^2)
out["least_hold_Pa"] = hold
out["least_hold_by_the_older_limit_Pa"] = {k: a ** 2 * EPS0 * OLDER ** 2 for k, a in slope.items()}
near = np.sqrt(EV / (4 * np.pi * EPS0 * LIMIT))                                        # where a proton's field is as strong as the limit
quick = near / V
out["how_near_the_proton_m"], out["and_for_how_long_s"] = float(near), float(quick)

run = json.load(open(up.HERE.parent / "running_in" / "lines.json"))["numbers"]
q = next(v for k, v in run.items() if isinstance(v, dict) and "k_goes_round_by_greatest_pull_Pa" in v)
loads = dict(stays_in_the_middle=17.0, loosest=run["added_after"]["loosest_yield_load_M87_Pa"])
rs = 2 * 6.6743e-11 * 6.5e9 * 1.98841e30 / C ** 2
slow = rs / V
out["loads_near_M87s_hole_Pa"], out["its_edge_m"], out["passes_in_s"] = loads, rs, slow
out["hold_over_the_loosest_load"] = {k: h / loads["loosest"] for k, h in hold.items()}
# a stuff that drags like a thick liquid instead of holding like a spring: load = drag x stretch / time
out["least_drag_Pa_s"] = {k: h * quick for k, h in hold.items()}
out["most_drag_Pa_s"] = {k: p * slow for k, p in loads.items()}

# electrons of 2.3 PeV in the Crab nebula, still being sped up: their way without a turn is at least the length on which they gain
# their energy at 0.16 of the greatest rate in 112 microgauss. The fog of an uneven top speed is k^4 v g / 4 pi, 1.5 times light's.
E, B, eta = 2.3e15, 1.12e-8, .16
k = E / HC
gain = E / (eta * C * B)
space = 4 * np.pi / (k ** 4 * gain)
out["electron"] = dict(wave_number=k, length_of_gain_m=gain, most_g_times_space_m3=space, voxel_m=(space / G_REST) ** (1 / 3), over_planck=(space / G_REST) ** (1 / 3) / PLANCK)
# the pattern's hold that comes by itself at a spacing a: hbar c over the fourth power of half the spacing
out["natural_hold_Pa"] = {str(a): HC * EV / (a / 2) ** 4 for a in (5e-28, 3.5e-29)}
s = json.load(open(up.HERE / "straight.json"))
out["next_order_second_change"] = {"%s, %s" % (r["kind"], r["direction"]): r["second"] for r in s if r["grid"] in (34, 42, 38)}
up.save("pull.json", out)

if __name__ == "__main__":
    for key, v in out.items():
        print(key, json.dumps(v))
