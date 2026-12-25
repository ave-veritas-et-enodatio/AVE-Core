"""What measurement asks of the bend as a switch, and of two depths. Lines Q565 and Q566, and figures that were only to be reported.

Reads ../faces/paper.json (what the trembling leaves, section 9DG), and uneven_*.json, bent_*.json and depth_*.json in the current folder.
The nine weights at the voxel's scale come from ../partner/pa_paper.py (table 2 of arXiv 2510.01312). Published: one half of the electron
lifted against the other by less than 7e-15 GeV (dysprosium, arXiv 1409.2564).

Usage: ti_paper.py. Writes paper.json in the current folder."""
import json, math, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "partner"))
import pa_paper                                             # noqa: E402

ELECTRON, LEVEL, HALVES = 5.1099895e-4, 174.1, 7e-15        # GeV
HBAR, C = 1.054571817e-34, 299792458.
SURFACE, RIPPLES = 7.6756, (10, 20, 30, 40)
last = json.load(open(os.path.join(HERE, "..", "faces", "paper.json")))
R, allowed = last["R, m"], last["light may be faster than the electron by"]
own = pa_paper.HBARC * 1e-9 / R * 1.5                       # GeV: the wave's speed on the boundary, 3/2 c, over the radius
row = last["rows"]["lambda = delta"]
here = lambda name: json.load(open(name + ".json"))

need = ELECTRON / LEVEL
S = [c / need for c in row["C"]]
lag = [b / s for b, s in zip(last["electron behind light, times S"], S)]
out = {"voxel's own level, GeV": own, "bend needed for a share of one": need, "bend needed if the bend itself were the weight": last["electron's weight, in hbar v over R"]}
out["the switch, by ripples a voxel"] = {str(n): {"stillness": s, "against before": s / t, "boundary for each voxel, micrograms": SURFACE * s * HBAR / (C * R) * 1e9,
                                                   "electron behind light": x, "over what light of 3.7 PeV allows": x / allowed} for n, s, t, x in zip(RIPPLES, S, row["stillness"], lag)}
link = need * own
out["the bend joins each half to its hidden twin by, GeV"] = link
out["an uneven hiding lifts a half by, GeV, for twins at 1e11 and 1e12 GeV"] = [link ** 2 / x for x in (1e11, 1e12)]
out["over what dysprosium allows"] = [link ** 2 / x / HALVES for x in (1e11, 1e12)]
# the film's figures: what an uneven hiding does without a bend, and what the bend adds
flat = here("uneven_.5")["rows"][1]["over the hold and the unevenness"]
out["uneven hiding, from the films"] = {"without a bend, over the hold and the unevenness": flat}
for name in ("uneven_.495", "uneven_.49"):
    d = here(name)
    out["uneven hiding, from the films"]["the bend's part, over its square, the hold and the unevenness, " + d["film"]] = (d["rows"][1]["over the hold and the unevenness"] - flat) * .5 / (d["average bend"] ** 2 / .5)
out["uneven hiding, from the films"]["unevenness allowed for one strand against the other, twins at half the voxel's own level"] = HALVES / (flat * .5 * own)

# one bend for all
E = pa_paper.HBARC / pa_paper.D * 1e-9
u, d, e = (float(x) for x in pa_paper.couplings(E))
s = math.log(E / 1e9) / math.log(1e3)
y = {k: math.exp((1 - s) * math.log(a) + s * math.log(b)) for k, (a, b) in pa_paper.HEAVY.items()} | {"up": u, "down": d, "electron": e}
out["one bend"] = {"energy of the voxel's scale, GeV": E, "weights there over the coat's level": y, "shares, electron's set to one": {k: v / e for k, v in sorted(y.items(), key=lambda x: x[1])},
                   "strange over down": y["strange"] / y["down"], "muon over electron there": y["muon"] / e, "muon over electron at rest": 105.6583755 / .51099895, "tau over electron at rest": 1776.93 / .51099895,
                   "largest bend a share of one could give the top with": y["top"]}
# how even the coat has to be: half the difference of its two grips counts in full
out["the coat has to grip both sides alike to, half the difference over the grip"] = need
# two depths
deep = {n: here("depth_" + n)["found"]["B smaller"] for n in ("3.99119", "4.45")}
out["two depths, outermost store as named"] = {n: {"top speeds of the halves differ by": v["top speed of B's half over A's, less one"], "over what light of 3.7 PeV allows": abs(v["top speed of B's half over A's, less one"]) / allowed} for n, v in deep.items()}
json.dump(out, open("paper.json", "w"), indent=1)
print(json.dumps(out, indent=1))
