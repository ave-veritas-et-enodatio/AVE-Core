"""Added after the lines were worked: both pulls together at the inner end of the row, for rotors as quick as their own waves let them be, and what energy
goes in and out. Smooth patches, one family on a rotor, the leftovers' own part held with 0.8 hop, everything from the saved numbers in out/ and in
../hidden/out/. Writes out/ledger.json.

pull at rest      from ../hidden/ (its edge for a first turn of v / xi), at the first turn that the waves' own inertia allows: 9 / 2I
pull in turning   the box's by pairs, times what the row's short waves add. It does not depend on the rotor's inertia
energy of turning (1 / 2I) sum g a patch, an upper bound since a rotor with inertia of its own is slower"""
import json, math, os

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
read = lambda *p: json.load(open(os.path.join(HERE, *p)))
row, band = read("out", "row_12_12.json"), read("..", "hidden", "out", "band.json")["smooth, 2 (the lines)"]
edge, xi = read("..", "hidden", "out", "pull_edge.json")["found"], band["forgets over, K"]
HOP = 1.973269804e-16 / 3.5e-29 / row["speed"]                                      # GeV
sizes = {1.587: (16, 2), 3.175: (16, 4), 4.762: (24, 6), 6.35: (24, 8)}
half, long, factor, full = band["half the weight at KD/v"], row["own length, ports"], row["the row's pull in turning over the box's, same size in own lengths"], row["full weight, hops"]
g = {k: read("out", "turn_%d_%d_2.json" % b)["runs"] for k, b in sizes.items()}
box = {k: read("out", "box_pairs_%d_%d_2.json" % b)["over the lock's edge"] for k, b in sizes.items()}
at = lambda table, k: math.exp(np.interp(math.log(k), [math.log(x) for x in table], [math.log(y) for y in table.values()]))
turn_e = {k: row["found"]["2 at %.3f" % (b[1] / 2 ** (1 / 3))]["first turn over the full weight"] for k, b in sizes.items()}
rest = {k: edge[f"own, D 0.8, KD/v {k}, families 1"]["pull over the lock's edge"] / (xi * k) for k in sizes}       # for a first turn of one full weight
mean = lambda k, M: float(np.mean([r["g"] for r in g[k] if (r["M"] < 1e-6 if M == 0 else r["M"] > .999)]))
low = {float(k): v for k, v in band["lowest level by KD/v"].items()}
out = {}
for k in (*sizes, half):
    e1, r_rest, r_turn = at(turn_e, k), at(rest, k), at(box, k)
    voxels = at({x: row["found"]["2 at %.3f" % (b[1] / 2 ** (1 / 3))]["voxels"] for x, b in sizes.items()}, k)
    chance, step = (at({x: mean(x, M) for x in sizes}, k) * factor * e1 * full / 9 for M in (0, 1))
    out[f"{k:.3f}"] = {"leftovers' weight, share of the full one": float(np.interp(k, sorted(low), [low[x] for x in sorted(low)])), "voxels": voxels, "first turn at most, full weights": e1,
                       "pull at rest over the edge, first turn of one full weight": r_rest, "pull at rest over the edge at that pace": r_rest / e1, "pull in turning over the edge, box": r_turn, "pull in turning over the edge, row": r_turn * factor,
                       "both, row": r_rest / e1 + r_turn * factor, "energy of turning, hops a patch, by chance": chance, "in step": step, "set free by the lock, GeV a voxel": (chance - step) * HOP / voxels, "set free by the lock, GeV a patch": (chance - step) * HOP}
    print(f"{k:.3f}", {a: float("%.3g" % b) for a, b in out[f"{k:.3f}"].items()})
out["the row's pull in turning over the box's"], out["hop, GeV"] = factor, HOP


def needs(by, what, share):
    """The reach in ports at which no more than `share` is left, between the reaches worked; None if it lies beyond them."""
    R = sorted(by, key=float)
    y = [max(np.atleast_1d(by[r][what])) for r in R]
    i = max(j for j in range(len(R)) if y[j] > share)
    if i == len(R) - 1:
        return None
    a, b = (float(R[j]) for j in (i, i + 1))
    return a + (b - a) * math.log(y[i] / share) / math.log(y[i] / y[i + 1])


G0 = read("out", "turn_16_4_2.json")["short waves, a place"] / 16
# the same patch in empty space, with waves up to c full weights: sums over the levels +-(1 + k^2)^(1/2) in closed form, for a grip of one full weight
share, unit = row["found"]["2 at 4.762"]["share of a place that turns along"], 1 / 8 / math.pi ** 2
for c in (3, 10):
    e1 = 4.5 / (16 * half ** 3 * share * unit * (math.asinh(c) - c / math.hypot(1, c)))
    out[f"empty space, cut at {c} full weights, half the weight"] = r = {"first turn at most, full weights": e1, "pull at rest over the edge at that pace": band[f"empty space, cut at {c}, slow pointer, families 1"]["pull over the lock's edge"] / xi / half / e1,
                                                                        "pull in turning over the edge": out[f"{half:.3f}"]["pull in turning over the edge, box"] * unit * (c - math.atan(c)) / G0}
    print("empty space, cut at", c, {a: float("%.3g" % b) for a, b in r.items()})
out["reach in ports"] = {}
for cut, name in (("at once", "rest_reach_72"), ("fading", "rest_reach_72_1"), ("at once, box of 60", "rest_reach_60")):
    for grip, d in read("out", name + ".json")["found"]["found"].items():
        r_turn = out[f"{half:.3f}"]["pull in turning over the edge, box"] * d["g a volume and two-part wave, over (m/v)^3"] / G0
        out["reach in ports"][f"steps cut off {cut}, {grip}"] = r = {f"levels at one energy, 1 part in {n} left": needs(d["by reach"], "left of the pull at rest", 1 / n) for n in (31, 150, 1100)}
        r["waves carried along, pull in turning at the edge"], r["pull in turning over the edge without it"] = needs(d["by reach"], "left of the change in turning", 1 / r_turn), r_turn
        print(cut, grip, {a: b and round(b, 1) for a, b in r.items()})
cell = lambda R: 4 / 3 * math.pi * R ** 3 * 2 / (16 / 3 / 3 ** .5)
print({R: round(cell(R)) for R in (9, 10, 11, 12, 13, 14, 16, 18, 24, 26)})
json.dump(out, open(os.path.join(HERE, "out", "ledger.json"), "w"), indent=1)
