"""Energy ledger of the balances, and a few figures by arithmetic: what goes in, what is stored, what comes out. Added after the fixed lines. Writes out/ledger.json."""
import json, math, os, sys

HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "..", "bias"))
from bi_lib import HC, MH, V, ROOM

J, HBARC = 1.602176634e-10, 1.054571817e-34 * 299792458.; per_m3 = lambda x: x / HC ** 3 * J; room = ROOM["four ports"]; load = lambda n: json.load(open(os.path.join(HERE, "out", n + ".json")))
drop, wall = load("drop"), load("levels_wall"); measured = drop["measured level, J/m^3"]; bowl = MH ** 2 * V ** 2 / 8; out = {"bowl, J/m^3 and GeV for each voxel": [per_m3(bowl), {w: bowl * room * (d / HC) ** 3 for w, d in (("3.5e-29 m", 3.5e-29), ("Planck length", 1.616255e-35))}]}
for w, d in (("3.5e-29 m", 3.5e-29), ("Planck length", 1.616255e-35)):
    E = HC / d; own = HBARC / d ** 4; laws = drop[w]["laws"]; soft = 1.17796 / 2; pull = lambda s: abs(1.17796 * (-1 / (1 + s) ** 2 + (1 + s) ** -1.5) / (3 * room * (1 + s) ** 2))
    out[w] = {"to turn a cubic meter of our vacuum into the second one, out of the store's setting, J": per_m3(MH ** 2 / 2 * (E ** 2 - V ** 2) / 2), "one square meter of wall, J": wall[f"second vacuum at the level of voxels {w}"]["cube root of the tension, GeV"] ** 3 / HC ** 2 * J,
              "drop: stored in the spacing when the bias comes on, J/m^3": sorted(q["stored in the spring, J/m^3"] for q in laws.values()), "drop stretched by one hundredth: pull over the measured level, digits": math.log10(pull(.01) * own / measured),
              "steam: nepers for the bias squared, for the vacuum's level": [2 * math.log(E / (V / math.sqrt(2))), math.log(own / measured)]}
s = wall["second vacuum at the level of voxels 3.5e-29 m"]["cube root of the tension, GeV"] ** 3 / HC ** 2 * J; out["one square meter of wall at 3.5e-29 m, in suns"] = s / 299792458. ** 2 / 1.98847e30
json.dump(out, open(os.path.join(HERE, "out", "ledger.json"), "w"), indent=1); print(json.dumps(out, indent=1))
