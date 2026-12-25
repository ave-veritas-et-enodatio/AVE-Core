"""Arithmetic: line Q586, and what was only to be reported. Reads reach.json, touch_*.json, sea_8.json and form.json from out/.

Units: ħc for energy times length, 1/b for the edge, T = u/b for what a thin layer costs per area. The lattice numbers are those of a voxel whose
radius is 20 edges, with p = 4, where the plain medium gives the electron's weight. ħ is an input.
Writes paper.json into out/."""
import json, os

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
get = lambda f: json.load(open(os.path.join(HERE, "out", f)))
REACH, TOUCH, SEA = get("reach.json"), get("touch_24_3_0.json"), get("sea_8.json")
LEVEL = 174.1                                                # GeV
KIND = {"electron": 5.1099895e-4, "muon": .1056584, "tau": 1.77693, "up": 2.16e-3, "down": 4.70e-3, "strange": .0935, "charm": 1.273, "bottom": 4.183, "top": 172.57}    # GeV, published averages
out = {}

# clocks: ratio of proton to electron weight against the Sun's pull, 7(45)e-8 per depth of the well over c^2 (Lange and others, 2021)
top = (7 + 2 * 45) * 1e-8
slope = lambda R, p: float(np.log(1 + REACH[R]["p = %d" % p]["1 per cent more cost changes the weight by"]) / np.log(1.01))
p4 = slope("20", 4)
out["clocks"] = {"largest pull allowed, two spreads": top, "powers of the cost in the weight, plain medium, p = 4, edge R/20": p4, "so the cost follows by less than": top / p4, "if the weight went only as the first power": top,
                 "a cost that falls to nought in step with the well, at the edge of a hole": 2., "times too much, first power": 2 / top, "times too much, as found": 2 * p4 / top}

# the same layer for the other kinds: nepers each has to lose, over the electron's
C = 1.03
lose = {k: float(np.log(C * LEVEL / m)) for k, m in KIND.items()} | {"neutrino at 0.05 eV": float(np.log(C * LEVEL / 5e-11)), "neutrino at 0.45 eV": float(np.log(C * LEVEL / 4.5e-10))}
out["nepers a kind has to lose, over the electron's"] = {k: v / lose["electron"] for k, v in lose.items()} | {"electron's own": lose["electron"]}

# pulls on the two faces, over the pull of the cost, for T = 1 ħc b^3; all go as 1/T
R, p, cost, thick = 20., 4, REACH["20"]["p = 4"]["electron at a cost of"], 5.4
a = R * 4 / np.sqrt(3)
sheet = np.log(3) / p
hop = 1 / (4 / 3 * 1.195 * 2 * R)                           # a sheet's speed is 4/3 hop times the way from voxel to voxel, the halves' top speed 1.195 of that (section 9DI) and equal to light's
volume = 1.918893 * a ** 2 * sheet                          # one voxel's share of one sheet
e = {float(k): v for k, v in SEA["energy by store"].items()}
out["pulls over the cost's own, at u/b = 1 ħc b^3"] = {
    "light between two perfect mirrors": 3 * np.pi ** 2 / 720 / thick ** 4 / cost, "one strand's sea, sides mirror images": (e[4.] - e[5.4]) * hop / volume / cost, "24 strands, three families": 24 * (e[4.] - e[5.4]) * hop / volume / cost,
    "one strand's sea if it runs through with one kind of port, one-sided": (e[2.6] - e[5.4]) * hop / volume / cost, "hop, in ħc b": hop, "between state, hops a voxel and sheet, mirror images": e[4.] - e[5.4], "the same, average of 5.4 and 2.6": e[4.] - (e[5.4] + e[2.6]) / 2, "voxel less gap, one kind of port": e[5.4] - e[2.6]}
out["trembling of one face, squared, in edges"] = {"u/b = %g ħc b^3" % T: 1 / (2 * np.pi * T) for T in (1., 10.)}
out["weight times this from trembling, p = 4"] = {"u/b = %g ħc b^3" % T: float(np.exp(p ** 2 / (2 * np.pi * T))) for T in (1., 10.)}

# energies per volume in units of u, plain medium, edge R/20
rows = get("net_20_96_4.5.json")["rows"]
near = min(rows, key=lambda r: abs(r["cost"] - cost))
out["energy per volume over u, edge R/20"] = {"net with its layer": near["energy"] + near["cost"] * near["amount"], "between everywhere": cost, "all voxel or all gap": 0.}

# the film of bismuth selenide: gaps in meV for 2, 3, 4 and 5 layers of 0.95 nm (Zhang and others, 2010); the weight is half the gap
gap = np.array([252., 138., 70., 41.])
k = -np.polyfit([2, 3, 4, 5], np.log(gap), 1)[0]
out["bismuth selenide"] = {"nepers a layer": float(k), "layers for the electron's share of 150 meV": float(2 + np.log(gap[0] / 2 / 150 / (KIND["electron"] / LEVEL)) / k)}

out["level of the voxel's own over the joint's, at 5e-28 m"] = 1.973269804e-16 / 5e-28 / LEVEL

# sizes at the largest spacing the branch allows, 5e-28 m from voxel to voxel
out["at 5e-28 m from voxel to voxel, in m"] = {"plain medium, edge": 2.5e-28 / R, "plain medium, sheet": 2.5e-28 * sheet / R, "medium with a ripple, sheet": 2.5e-28 * TOUCH["sheet in radii"], "medium with a ripple, face to face": 2 * 2.5e-28 * TOUCH["faces off the middle, in radii"]}
out = json.loads(json.dumps(out, default=float))
json.dump(out, open(os.path.join(HERE, "out", "paper.json"), "w"), indent=1, ensure_ascii=False)
print(json.dumps(out, indent=1, ensure_ascii=False))
