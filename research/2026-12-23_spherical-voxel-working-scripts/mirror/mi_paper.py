"""What measurement asks of two halves on the two sides of the boundary. Lines Q576 and Q577, and what was only to be reported.

Reads out/cubic.json, out/join.json, out/speeds.json, out/deeper.json, out/cut.json, out/even.json and out/lopsided_*.json, and
../faces/paper.json (section 9DG). Weights at the voxel's scale come from ../partner/pa_paper.py (table 2 of arXiv 2510.01312).

Published: a magnet with aligned electron spins feels less than 1.2e-19 eV along its motion through the cosmic background (arXiv 0808.2673);
the carriers of a second weak force as strong as the first weigh over about 6.4 TeV (arXiv 2304.09553).
Added after, for quarks: a neutron feels less than 6.7e-34 GeV along any direction square to the Earth's axis (arXiv 1312.3225); the up and
down quarks of a nucleon carry 0.153 - 0.037 of its motion together with its spin (second moments at 2 GeV, table 4 of arXiv 1005.3113).
Standard, from memory: light's strength 1/127.95 and the weak angle 0.2312 at 91.19 GeV, and how they run; a neutrino weighs under 0.45 eV;
the strong force's strength and how fast it wears a parting down; the Earth's motion of 370 km/s, 7 degrees south.

Usage: mi_paper.py. Writes out/paper.json. Energies in GeV and lengths in metres unless said otherwise."""
import glob, json, math, os, sys

import numpy as np
from scipy.optimize import brentq

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "partner"))
import pa_paper                                             # noqa: E402

ELECTRON, MAGNET, SECOND, FIRST, NEUTRINO = 510998.95, 1.2e-19, 6400., 80.4, .45     # eV, eV, GeV, GeV, eV
PLANCK, HC, D = 1.616255e-35, pa_paper.HBARC * 1e-9, pa_paper.D
NEUTRON, CARRY, MOTION = 6.7e-34, .153 - .037, 369.8e3 / pa_paper.C * math.cos(math.radians(6.9))                  # GeV, share, over light's speed
GROUND = 5e13                                               # GeV, where section 9GF puts the vacuum's ground
MZ, LIGHT, ANGLE = 91.19, 1 / 127.95, .2312
here = lambda name: json.load(open(os.path.join(HERE, "out", name + ".json")))


def strengths(E):
    """The weak force's strength and that of the other part of light, over 4 pi, at the energy E."""
    t = math.log(E / MZ) / (2 * math.pi)
    return 1 / (ANGLE / LIGHT + 19 / 6 * t), 1 / ((1 - ANGLE) / LIGHT - 41 / 6 * t)


def grip(E):
    """g^2 C for the weak force on a left half."""
    return .75 * 4 * math.pi * strengths(E)[0]


allowed = 2 * MAGNET / ELECTRON
out = {"halves may part by": allowed}

# the magnet's rule, 1/2 parting x m c^2 sigma . v / c, against the exact levels of a wave whose halves run at 1 - s/2 and 1 + s/2
s, p = 1e-3, 1e-3
level = [np.linalg.eigvalsh([[-(1 - s / 2) * h * p, 1.], [1., (1 + s / 2) * h * p]])[1] for h in (1, -1)]
out["the magnet's rule, exact levels over it, less one"] = float((level[0] - level[1]) / (s * p) - 1)
out["what is left of a parting on the way down from the voxel to the electron"] = 1 - 4 / (3 * math.pi * 137) * math.log(HC / D / (ELECTRON * 1e-9))

# one force on one side
nets = {"cubic net": here("cubic")["96"], "half in its coat": here("join")["20"]}
a2, a1 = strengths(HC / D)
out["at the voxel's scale, 5e-28 m"] = {"energy": HC / D, "weak strength": a2, "strength of the other part": a1, "g^2 C": grip(HC / D), "weak force and the other part, left less right": .75 * 4 * math.pi * (a2 - a1)}
out["weak force on the left half only"] = {k: {"K": v["K"], "halves part by, weak force alone": grip(HC / D) * abs(v["K"]), "with the other part": .75 * 4 * math.pi * (a2 - a1) * abs(v["K"]),
                                              "over what the magnet allows": .75 * 4 * math.pi * (a2 - a1) * abs(v["K"]) / allowed, "weak force alone, over it": grip(HC / D) * abs(v["K"]) / allowed} for k, v in nets.items()}

# a second one, hidden at a level M
def most(net, d, limit=allowed):
    """Largest M d / hbar c."""
    A, B = net["with a weight"]["A"], net["with a weight"]["B"]
    return brentq(lambda y: math.log(grip(HC / d) * math.exp(2 * y) * abs(A - B * y) / limit), math.log(1e-16), math.log(1e-3))


def worn(E):
    """What the strong force leaves of a quark's parting on the way from E down to 2 GeV: the strength's ratio to the power 32/9 over b."""
    a, left, low = .301, 1., 2.
    for top, b in ((4.2, 25 / 3), (173., 23 / 3), (E, 7.)):
        new = 1 / (1 / a + b / (2 * math.pi) * math.log(top / low))
        left, a, low = left * (new / a) ** (32 / 9 / b), new, top
    return left, a


quarks = lambda d: 2 * NEUTRON / (CARRY * .93957 * MOTION) / worn(HC / d)[0]
sheet = abs(here("even")["exact film"]["rows"][3]["distance"]) / here("cut")["electron"]["sheets between half and boundary"]        # over R
row = out["a second weak force, hidden at a level"] = {}
for k, v in nets.items():
    at = lambda d, limit=allowed: math.exp(most(v, d, limit)) * HC / d
    row[k] = {"M d over hbar c at the most, 5e-28 m": math.exp(most(v, D)), "carriers may weigh at the most, GeV": {"voxels of 5e-28 m": at(D), "voxels as small as the Planck length": at(PLANCK), "sheets as thin as the Planck length": at(PLANCK / sheet * math.sqrt(3))},
              "largest voxel for 6.4 TeV, m": brentq(lambda y: math.log(at(math.exp(y)) / SECOND), math.log(PLANCK), math.log(D)), "the same with twice what the magnet allows": brentq(lambda y: math.log(at(math.exp(y), 2 * allowed) / SECOND), math.log(PLANCK), math.log(D)),
              "with a magnet ten times sharper": brentq(lambda y: math.log(at(math.exp(y), allowed / 10) / SECOND), math.log(PLANCK), math.log(D)),
              "energy of the voxel wanted if the ground of section 9GF tells left from right, over the Planck energy": GROUND / math.exp(most(v, PLANCK)) / (HC / PLANCK)}
    for q in ("largest voxel for 6.4 TeV, m", "the same with twice what the magnet allows", "with a magnet ten times sharper"):
        row[k][q] = math.exp(row[k][q])
q = out["added after: quarks, from the neutron"] = {"parting allowed at 2 GeV": 2 * NEUTRON / (CARRY * .93957 * MOTION), "left on the way down, Planck length": worn(HC / PLANCK)[0], "strong force's strength there and at 91 GeV": [worn(HC / PLANCK)[1], worn(MZ)[1]],
    "parting allowed at the voxel, Planck length": quarks(PLANCK), "sharper than the electron's by": allowed / quarks(PLANCK)}
for k, v in nets.items():
    at = lambda d: math.exp(most(v, d, quarks(d))) * HC / d
    q[k] = {"carriers may weigh at the most, GeV": {"voxels as small as the Planck length": at(PLANCK), "sheets as thin as the Planck length": at(PLANCK / sheet * math.sqrt(3))},
            "largest voxel for 6.4 TeV, m": math.exp(brentq(lambda y: math.log(at(math.exp(y)) / SECOND), math.log(PLANCK), math.log(D)))}
    q[k]["the same in Planck lengths"] = q[k]["largest voxel for 6.4 TeV, m"] / PLANCK
out["one sheet"] = {"over R": sheet, "so many in R": 1 / sheet, "voxel's spacing, m, for a sheet as thin as the Planck length": PLANCK / sheet * math.sqrt(3)}

# what depth cannot do
E = HC / D
u, d, e = pa_paper.couplings(E)
t = math.log(E / 1e9) / math.log(1e3)
y = {k: math.exp((1 - t) * math.log(a) + t * math.log(b)) for k, (a, b) in pa_paper.HEAVY.items()} | {"up": u, "down": d, "electron": e}
hide = row["cubic net"]["carriers may weigh at the most, GeV"]["voxels as small as the Planck length"]
nu = {k: m ** 2 / (hide * 1e9) for k, m in (("electron", ELECTRON), ("muon", 105.6583755e6), ("tau", 1776.93e6))}
out["partners at the voxel's scale"] = {"up over down": y["up"] / y["down"], "charm over strange": y["charm"] / y["strange"], "top over bottom": y["top"] / y["bottom"],
                                        "neutrino held like its partner, eV": nu, "the third one over 0.45 eV": nu["tau"] / NEUTRINO, "so the joint has to hold it more weakly by": math.sqrt(nu["tau"] / NEUTRINO)}
near = q["cubic net"]["carriers may weigh at the most, GeV"]["voxels as small as the Planck length"]
q["the third neutrino held like the tau, second force at that most, eV"] = 1776.93e6 ** 2 / (near * 1e9)
q["so the joint has to hold it more weakly by"] = math.sqrt(q["the third neutrino held like the tau, second force at that most, eV"] / NEUTRINO)
# one strand that is not cut: what its two halves have in common without any coat, against the electron's weight
own = pa_paper.HBARC * 1e-9 / (D / math.sqrt(3)) * 1.5
light = here("through_11.7315")["lightest levels"][0]
out["a strand that is not cut"] = {"the two halves meet on it by, hops": light, "a voxel's own level at 5e-28 m, GeV": own, "so by about, GeV": light * own, "over the electron's weight": light * own / (ELECTRON * 1e-9)}
clock = here("clock")
out["a grain in time"] = {"K for a tick of one": dict(map(tuple, clock["tick, in the time light takes for one spacing, and K"]))[1.], "a tick may be off by": allowed / (.75 * 4 * math.pi * (a2 - a1) * clock["slope at a tick of one"])}

# how fast the weak force's own carriers may be: the left half only is gripped between the two levels
mean = math.sqrt(grip(FIRST) * grip(SECOND))
out["the weak force's carriers against the electron and light"] = {"g^2 C on the way": mean, "steps of e from 80 GeV to 6.4 TeV": math.log(SECOND / FIRST), "may be faster or slower by": allowed / (mean * math.log(SECOND / FIRST) / (3 * math.pi ** 2)),
                                                                  "with the second force at the most": allowed / (mean * math.log(hide / FIRST) / (3 * math.pi ** 2))}

# how alike the two sides have to be
speeds, deeper = here("speeds"), here("deeper")
unlike = {"stores": abs(deeper["8"]["1 per cent more store on the gap's side parts them by"]), "port step": deeper["8"]["the same for the port step"], "hops": deeper["8"]["for the hops"]}
out["the two sides have to be alike to"] = {k: allowed / (v / .01) for k, v in unlike.items()}
films = [json.load(open(f)) for f in sorted(glob.glob(os.path.join(HERE, "out", "lopsided_*.json")))]
slope = max(abs(f["parting over the bend"]) for f in films)
bend = json.load(open(os.path.join(HERE, "..", "faces", "paper.json")))["electron's weight, in hbar v over R"]
out["a steady push from one side"] = {"parting over the average bend": slope, "average bend times the radius allowed": allowed / slope, "bend section 9DG asked for": bend, "too much by": bend * slope / allowed}
last = [here("speeds")["section 9DH, both halves on one side"]["B smaller"]["over 4.7e-25"]]
out["section 9DH"] = {"7 to 44 in 100,000, over what the magnet allows": [7e-5 / allowed, 4.4e-4 / allowed], "the one worked there, over it": last[0]}
if __name__ == "__main__":
    json.dump(out, open(os.path.join(HERE, "out", "paper.json"), "w"), indent=1)
    print(json.dumps(out, indent=1))
