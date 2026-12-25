"""Q1738, Q1739, Q1741, Q1743 and Q1744: the noise's level against what is measured, by closed formulas and one or two sums.

Part 1. Light's even noise if it weighed; a drop; the digits a floor would need. Part 2. The noise's changes in atoms, against MICROSCOPE.
Part 3. Ticks strewn by chance. Reads the noise of a body-centered foam from out/light.json. Writes out/level.json."""
import json
import os

import numpy as np
from scipy.integrate import quad

HERE = os.path.dirname(os.path.abspath(__file__))
G, c, hbar, eV, lP, al = 6.67430e-11, 299792458.0, 1.054571817e-34, 1.602176634e-19, 1.616255e-35, 1 / 137.035999
MEASURED = 5.3e-10                                                           # J/m^3, the level of dark energy
SIZES = {"3.5e-29 m": 3.5e-29, "1.9e-32 m": 1.9e-32, "the Planck length": lP}
light = json.load(open(os.path.join(HERE, "out", "light.json")))
beats = light["432 bubbles"]["noise_a_bubble"]
out = dict(beats_a_bubble=beats)

# ------------------------------------------------------------------ part 1
p1 = {}
for name, s in SIZES.items():
    rho = beats * hbar * c / s ** 4                                          # J/m^3
    rate = np.sqrt(8 * np.pi * G * rho / (3 * c ** 2))
    p1[name] = dict(noise_J_m3=rho, rate_of_growth_per_s=rate, doubling_s=np.log(2) / rate, over_the_measured=rho / MEASURED)
# a foam of a given number of voxels: energy a voxel e(room) = a/room^(1/3) - b/room^q', at rest where the pull is nought; what is left of the noise
drop = {}
for q in (0.6, 1.0, 1.5, 2.0, 3.0):                                          # the other part goes as room^-q; q under 1/3 has no rest
    b_over_a = 1 / (3 * q)
    drop[str(q)] = 1 - b_over_a
p1["drop: energy left at rest over the noise, if the other part goes with the room to the power -q"] = drop
mh, vev = 125.20, 246.22                                                     # GeV
GEV4 = 1e9 * eV / (hbar * c / (1e9 * eV)) ** 3                               # one GeV^4 in J/m^3
bias = mh ** 2 * vev ** 2 / 8 * GEV4
quark = [f * GEV4 for f in (0.18 ** 4, 0.3 ** 4)]                            # the size of the step when quarks locked, a range
p1["step when the bias came on, J/m3"] = bias
p1["digits it asks for"] = float(np.log10(bias / MEASURED))
p1["step when quarks locked, J/m3"] = quark
p1["digits that asks for"] = [float(np.log10(q / MEASURED)) for q in quark]
p1["digits against all of the noise"] = {k: float(np.log10(v["over_the_measured"])) for k, v in p1.items() if isinstance(v, dict) and "over_the_measured" in v}
out["level"] = p1
print(json.dumps(p1, indent=1))

# ------------------------------------------------------------------ part 2
me = 0.51099895                                                              # MeV
hc = 197.3269804                                                             # MeV fm


def sea_share(R):
    """what the electron's filled sea adds to the charge energy of an even ball of radius R (fm), over that energy, first order"""
    F2 = lambda y: (3 * (np.sin(y) - y * np.cos(y)) / y ** 3) ** 2
    Pi = lambda Q2: 2 * al / np.pi * quad(lambda x: x * (1 - x) * np.log1p(x * (1 - x) * Q2 / me ** 2), 0, 1)[0]
    ys = np.concatenate([np.linspace(1e-4, 40, 8001)])
    f = np.array([F2(y) for y in ys])
    g = np.array([Pi((y / R * hc) ** 2) for y in ys])
    return np.trapezoid(f * g, ys) / np.trapezoid(f, ys)


def nucleus(Z, A, mass):
    R = 1.2 * A ** (1 / 3)
    EC = 0.6 * Z * (Z - 1) * al * hc / R
    s = sea_share(R)
    return dict(charge_energy_MeV=EC, seas_share=s, sea_MeV=EC * s, over_the_whole=EC * s / (mass * 931.494))


atoms = {"Pt": (78, 195.084), "Rh": (45, 102.906), "Ti": (22, 47.867), "Al": (13, 26.982), "V": (23, 50.942)}
got = {k: nucleus(Z, A, A) for k, (Z, A) in atoms.items()}
pt = 0.9 * got["Pt"]["over_the_whole"] + 0.1 * got["Rh"]["over_the_whole"]
ti = 0.9 * got["Ti"]["over_the_whole"] + 0.06 * got["Al"]["over_the_whole"] + 0.04 * got["V"]["over_the_whole"]
eta95 = abs(-1.5e-15) + 1.96 * np.hypot(2.3e-15, 1.5e-15)


def size_shift(Z, rms):
    """the innermost electron's shift by the size of the nucleus, eV (Shabaev's fit, 1993)"""
    a = Z * al
    f = 1.380 - 0.162 * a + 1.612 * a * a
    R = np.sqrt(5 / 3) * rms
    return a * a / 10 * (1 + a * a * f) * (2 * a * R * me / hc) ** (2 * np.sqrt(1 - a * a)) * me * 1e6


gold = 205.2 - size_shift(79, 5.4371)
plat = gold * (78 / 79) ** 4                                                  # noise's changes go close to the fourth power of Z
share = 2 * plat / (195.084 * 931.494e6)
p2 = dict(nuclei=got, difference_platinum_titanium=got["Pt"]["over_the_whole"] - got["Ti"]["over_the_whole"], difference_of_the_alloys=pt - ti,
          microscope_95=eta95, sea_weighs_alike_to=eta95 / (got["Pt"]["over_the_whole"] - got["Ti"]["over_the_whole"]), sea_weighs_alike_to_alloys=eta95 / (pt - ti),
          size_of_gold_eV=size_shift(79, 5.4371), noise_on_golds_innermost_eV=gold, noise_on_platinums_eV=plat, two_of_them_over_the_whole=share,
          lights_noise_weighs_alike_to=eta95 / share)
out["changes"] = p2
print(json.dumps(p2, indent=1, default=float))

# ------------------------------------------------------------------ part 3
H0, Om = 67.4e3 / 3.0856775814913673e22, 0.315
OL = 1 - Om - 9.2e-5
E = lambda a: np.sqrt(Om / a ** 3 + 9.2e-5 / a ** 4 + OL)
las = np.linspace(np.log(1e-8), 0, 200001)
a_ = np.exp(las)
way = np.concatenate([[0], np.cumsum(0.5 * (1 / (a_[1:] * E(a_[1:])) + 1 / (a_[:-1] * E(a_[:-1]))) * np.diff(las))])
way = way[-1] - way                                                          # comoving way of light to us, c/H0
V4 = 4 * np.pi / 3 * np.trapezoid(a_ ** 3 * way ** 3 / E(a_), las) * (c / H0) ** 4
p3 = dict(V4_m4=V4, spacing_that_gives_the_measured_level_in_planck_lengths=np.sqrt(hbar * c / (MEASURED * np.sqrt(V4))) / lP)
for name, s in SIZES.items():
    p3["measured level over the leftover at " + name] = MEASURED / (hbar * c / (s ** 2 * np.sqrt(V4)))
out["strewn ticks"] = p3
print(json.dumps(p3, indent=1))
json.dump(out, open(os.path.join(HERE, "out", "level.json"), "w"), indent=1, default=float)
