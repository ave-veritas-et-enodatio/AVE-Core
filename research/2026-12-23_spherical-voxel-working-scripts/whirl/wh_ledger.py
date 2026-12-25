"""Energy in, stored and out for the step on the whirl and on the noise's weight. SI units. Run last; reads out/*.json, writes out/ledger.json."""
import json
import os

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
load = lambda n: json.load(open(os.path.join(HERE, "out", n + ".json")))
G, c, hbar, eV, lP = 6.67430e-11, 299792458.0, 1.054571817e-34, 1.602176634e-19, 1.616255e-35
R, J, OM = 6.3781e6, 5.86e33, 7.2921e-5
S = 3.5e-29
light, freeze, sway = load("light"), load("freeze"), load("sway")
beat = lambda s: hbar * c / s
out = {}

# (a) sliding round the Earth, outside the ground: (c^2/32 pi G) times (curl of the drift)^2, summed over all space from R on
slide = G * J ** 2 / (3 * c ** 2 * R ** 3)
turn = 0.5 * J * OM
share = light["share of gravity's own at 3.5e-29 m"]
out["sliding round the Earth, J"] = dict(gravitys_own_law=slide, of_the_earths_turning=slide / turn, from_lights_noise_at_our_spacing=[slide * v for v in share.values()])

# (b) one bubble's own unrest: three ways to sway, each half its rate; light alone and all known kinds
one = freeze["250 bubbles"]["light"]
rate = np.sqrt(one["spring"] / one["drag_handed_on"])
b = dict(light_alone_beats=1.5 * rate, in_eV=1.5 * rate * beat(S) / eV, in_J=1.5 * rate * beat(S))
rows = [r for r in freeze["all known kinds"]["rows"] if r["how"] == "drag_handed_on" and r["spring"] > 0]
b["all known kinds, beats"] = {f"tie {r['tie']}, {r['seas']} seas": 1.5 * r["sways_at"] for r in rows}
out["a bubble's own unrest"] = b

# (c) the noise that a new voxel brings, and that each voxel holds, light alone and all known kinds with the tie at 1
n = freeze["250 bubbles"]
allk = {s: 12 * n["light"]["level_a_bubble"] + 4 * n["plain"]["level_a_bubble"] + s * n["halves, tie 1.0"]["level_a_bubble"] for s in (22.5, 24)}
out["noise a voxel holds"] = dict(light_beats=n["light"]["level_a_bubble"], light_J=n["light"]["level_a_bubble"] * beat(S), all_known_kinds_beats=allk,
                                  price_of_a_voxel_tick="the same number, given once")
# (d) what the pull of the measured level pays for one new voxel, against that
out["work of the measured pull on one new voxel"] = dict(eV=5.3e-10 * S ** 3 / eV, share_of_its_noise=5.3e-10 * S ** 3 / (n["light"]["level_a_bubble"] * beat(S)))
# (e) a sag that rises and falls: what light's noise stores for a pair of stars, over what the double pulsar allows
out["store in a sag that changes"] = {k: v for k, v in light["uneven pace"].items() if k.startswith("of what")}
print(json.dumps(out, indent=1))
json.dump(out, open(os.path.join(HERE, "out", "ledger.json"), "w"), indent=1)
