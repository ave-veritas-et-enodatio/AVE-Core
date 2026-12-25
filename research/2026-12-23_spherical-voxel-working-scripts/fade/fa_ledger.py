"""The energy ledger of sections 9KA and 9KB: what goes in, what is stored, what comes out, and how large each gap is. Added after the fixed lines, arithmetic on numbers that are stored already.
All energies are counted from the vacuum with the bias off, for four-port voxels. Writes out/ledger.json.
1. The bias's own bowl, m^2 v^2/8, from the measured ripple, if the bowl has the textbook's shape. As a slide of a push at 1,067 GeV it is deeper by 1/(1 - v^2/f^2).
2. Half a quantum in every plain wave, per voxel, on the net and for a smooth vacuum with the same room.
3. Noise's share that hangs on the bias, at 174 GeV: the square term of bi_edge.py for one electron wave, here also at the Planck length.
4. The pairs of a push that feeds itself, by likeness with the strong force: -500 MeV/fm^3 (published) carried up with the fourth power of the level.
5. What is measured of the vacuum as a whole: 0.685 of the critical density at 67.4 km/s/Mpc."""
import json, math, os, sys

HERE = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.join(HERE, "..", "bias"), os.path.join(HERE, "..", "stuff")]
import numpy as np
from bi_lib import HC, ME, MH, MT, V, ROOM, endless, plain
import st_growth as sg

SIZES = {"5e-28 m": 5e-28, "3.5e-29 m": 3.5e-29, "Planck length": 1.616255e-35}; F, FPI, JOULE = 1067., .0923, 1.602176634e-10          # GeV, GeV, J per GeV
room = ROOM["four ports"]; per_m3 = lambda x: x / HC ** 3 * JOULE                                                                        # GeV^4 to J/m^3
edge = json.load(open(os.path.join(HERE, "..", "bias", "out", "edge.json")))
I, I2 = edge["mean of 1/rate, plain waves, four ports"]["endless net"], edge["loads"]["answers I'"]["four ports, one electron wave"]

bowl = MH ** 2 * V ** 2 / 8; pairs = .5 / 1e-45 * HC ** 3 * (F / FPI) ** 4; H = 67.4e3 / 3.0856775814913673e22; rest = .685 * 3 * H ** 2 / (8 * math.pi * 6.67430e-11) * 299792458. ** 2
half = .5 * endless(lambda n: float(np.sqrt(plain("four ports", n)).mean()), (48, 72, 96), 4)[0]; smooth = 3 / 8 * (6 * math.pi ** 2 / room) ** (1 / 3)
out = {"the bowl": {"GeV^4": bowl, "J/m^3": per_m3(bowl), "deeper as a slide at 1,067 GeV, by a factor of": 1 / (1 - (V / F) ** 2)},
       "pairs of a push that feeds itself, by likeness with the strong force": {"GeV^4": pairs, "J/m^3": per_m3(pairs), "times f^4": pairs / F ** 4},
       "measured of the vacuum as a whole": {"J/m^3": rest, "digits the bowl is larger": math.log10(per_m3(bowl) / rest), "digits the pairs are larger": math.log10(per_m3(pairs) / rest)},
       "half a quantum of one plain wave per voxel, hbar c/a: net, smooth vacuum with the same room": [half, smooth],
       "an electron, GeV: stored, in for a pair, what a contact of strength one would store": [ME, 2 * ME, V / math.sqrt(2)], "a top quark, GeV": MT, "per voxel, GeV": {}}
for w, d in SIZES.items():
    E = HC / d; a, b, c, y, lam = sg.up(E); tot = (9 / 4 * b + 3 / 4 * .6 * a + 6 * lam) * I - 6 * y * I2; ratio = abs(tot) * E ** 2 / (MH ** 2 * room)
    old = edge.get("balance at " + w); assert old is None or abs(ratio / old["four ports, one electron wave"]["size over the bias's own stiffness"] - 1) < 1e-6
    share = math.copysign(ratio, tot) * MH ** 2 * V ** 2 / 4; r3 = room / E ** 3
    out["per voxel, GeV"][w] = {"the bowl": -bowl * r3, "pairs of a push that feeds itself": -pairs * r3, "half a quantum of one plain wave": half * E, "noise's share that hangs on the bias, at 174 GeV": share * r3, "that share over the bowl": abs(share) / bowl,
                                "the same share, GeV^4": share, "half quanta of one plain wave, digits over what is measured of the whole": math.log10(per_m3(half * E / r3) / rest)}
json.dump(out, open(os.path.join(HERE, "out", "ledger.json"), "w"), indent=1); print(json.dumps(out, indent=1))
