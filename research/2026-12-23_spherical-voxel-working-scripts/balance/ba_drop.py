"""Q1136 and Q1137. A vacuum as a drop: a fixed number of voxels and nothing outside, against voxels that come and go freely.

Energy of one voxel e(d), three laws with a lowest point, so that the outcome does not hang on one of them; the room of a voxel is 1.54 d^3 on four ports. The bias's bowl lowers the energy of every cubic metre by the same amount w (the bias itself is taken as fixed).
Fixed number: E = N (e(d) - w room d^3) at its least. Free number: E/volume at its least. Worked with 160 digits, because the answers are up to 69 digits small.
The pull is P = -dE/dV at fixed number. What weighs, if only the pull weighs, is -P. Writes out/drop.json."""
import json, math, os, sys

HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "..", "bias"))
from mpmath import mp, mpf, diff, findroot, log, sqrt
from bi_lib import HC, MH, V, ROOM

mp.dps = 160; JOULE, C, HBAR, G = 1.602176634e-10, 299792458., 1.054571817e-34, 6.67430e-11; H0 = 67.4e3 / 3.0856775814913673e22
SIZES = {"3.5e-29 m": 3.5e-29, "Planck length": 1.616255e-35}; room = mpf(8) / (3 * sqrt(mpf(3))); half = mpf("1.17796"); per_m3 = lambda x: float(x) / HC ** 3 * JOULE
measured = .685 * 3 * H0 ** 2 * C ** 2 / (8 * math.pi * G); bowl = mpf(MH) ** 2 * mpf(V) ** 2 / 8                                       # J/m^3, GeV^4
LAWS = {"half a quantum against a pull that reaches further": lambda d: half * (1 / d - 2 / sqrt(d)), "half a quantum of a heavier kind against a plain pull": lambda d: half * (1 / d ** 2 - 2 / d), "stiff, as between atoms": lambda d: (1 / d ** 12 - 2 / d ** 6) / 10}
out = {"measured level, J/m^3": measured, "bowl, J/m^3": per_m3(bowl), "bowl over measured, digits": math.log10(per_m3(bowl) / measured)}

for name, a in SIZES.items():
    E = mpf(HC) / mpf(a); w = bowl / E ** 4; o = {}
    for law, e in LAWS.items():
        v = lambda d: room * d ** 3
        rest = findroot(lambda d: diff(e, d), mpf(1)); new = findroot(lambda d: diff(e, d) - w * diff(v, d), rest)                         # fixed number, before and after the bias came on
        pull = lambda d, w_: -(diff(e, d) - w_ * diff(v, d)) / diff(v, d)
        stuck = pull(rest, w)                                                                                                            # spacing not allowed to answer: the pull is the bowl's
        free = findroot(lambda d: diff(lambda x: e(x) / v(x), d), mpf({"half a quantum a": ".327", "half a quantum o": ".625", "stiff, as betwee": ".97"}[law[:16]])); height = e(free) / v(free)
        o[law] = {"spacing answers by": float((new - rest) / rest), "the same to first order, 3 room w/e''": float(3 * room * w / diff(e, 1, 2)), "pull left over, share of the bowl": float(abs(pull(new, w)) / w), "pull if the spacing could not answer, share of the bowl": float(abs(stuck) / w),
                  "heat given off for each voxel, over room times bowl": float(((e(rest)) - (e(new) - w * v(new))) / (room * w)), "stored in the spring, J/m^3": per_m3((e(new) - e(rest)) / room * E ** 4),
                  "free number: height, own units hbar c over the spacing to the fourth": float(height * free ** 4), "digits over the measured level": float(log(abs(height * free ** 4) * E ** 4, 10)) - math.log10(measured / JOULE * HC ** 3)}
    out[name] = {"laws": o, "a whole quantum's worth, 1/room in own units, digits over the measured level": float(log(E ** 4 / room, 10)) - math.log10(measured / JOULE * HC ** 3),
                 "stretched by the growth of space, hbar H0^2/(c d^2) over the measured level: plain, over the room": [HBAR * H0 ** 2 / (C * a * a) / measured, HBAR * H0 ** 2 / (C * a * a) / measured / float(room)]}
json.dump(out, open(os.path.join(HERE, "out", "drop.json"), "w"), indent=1); print(json.dumps(out, indent=1))
