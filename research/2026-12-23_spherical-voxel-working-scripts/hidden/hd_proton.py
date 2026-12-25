"""Added after the lines were worked: does a proton last if one rotor looks after a whole patch of voxels?

A rotor of ten numbers whose first turn costs delta, tied by D to the pairs of all voxels of its patch, ties four slow waves with 2 D^2 / (10 delta) times the
room of the patch (second order in D; the rotor's own lowest state has no direction). ../node/nd_proton.py takes hbar c d^2 for one voxel's node, so a
life falls by the square of the ratio. Light halves reach the rotors by their tails, as there. That is for rotors that hold the whole last place of the
row. If they hold the leftovers' own part only, a light half at rest has no share in it, and nothing is left at this order.

hd_proton.py COUNT      draws for each pattern, the same as in ../node/.      Writes out/proton.json."""
import json, math, os, sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(HERE, "..", "node"), os.path.join(HERE, "..", "barrier")]
from nd_proton import FINER, PATTERNS, PORT, lives, summed, tails      # noqa: E402

read = lambda n: json.load(open(os.path.join(HERE, "out", n)))
own, whole, half, xi = read("pull_stiff_own.json")["found"], read("pull_stiff_whole.json")["found"], read("band.json")["smooth, 2 (the lines)"]["half the weight at KD/v"], read("pull_shape.json")["found"]["length over which the direction is forgotten, over K"]
v = own["speed, hop port lengths"]
if __name__ == "__main__":
    n, out = int(sys.argv[1]), {"tie of a patch over one voxel's, by the rotor's first turn": {}}
    for D in (.4, .6, .8):
        m = whole["found"][str(D)]["leftovers' weight, hops"]
        K = half * v / m
        for name, first in (("slow", m / xi / half), ("a pair of leftovers", m), ("twice the full weight", 2 * m)):
            out["tie of a patch over one voxel's, by the rotor's first turn"][f"D {D}, {name}"] = 2 * D * D / (10 * first) * K ** 3 / v
    ties = out["tie of a patch over one voxel's, by the rotor's first turn"]
    print(json.dumps(out, indent=1))
    for i, (name, (have, r, g)) in enumerate(PATTERNS.items()):
        rng = np.random.default_rng([949, i])
        K = tails(rng, n, have, r, g)
        x, _ = lives(rng, n, K, PORT)
        worst = np.min(np.array(list(x.values())), axis=0)
        out[name] = {"one voxel's node, middle": float(np.median(worst))}
        for tie in ("D 0.6, slow", "D 0.8, slow", "D 0.8, twice the full weight"):
            for d in (PORT, FINER):
                w = worst / ties[tie] ** 2 * (PORT / d) ** 4
                out[name][f"{tie}, voxels {d} m apart"] = {"middle": float(np.median(w)), "one in twenty below": float(np.quantile(w, .05)), "share of draws that break a limit": float((w < 1).mean())}
        need = np.quantile(worst, .05) / ties["D 0.8, slow"] ** 2
        out[name]["largest spacing at which 95 of 100 draws keep every limit, m, D 0.8, slow"] = PORT * float(need) ** .25
        print(name, json.dumps(out[name], indent=1), flush=True)
    json.dump(out, open(os.path.join(HERE, "out", "proton.json"), "w"), indent=1)
