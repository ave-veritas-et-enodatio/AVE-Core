"""If one stuff on two hands is both supplies, the Higgs field's own push vanishes where the ground sets in. Which weight of the Higgs particle does that ask for? (Q753)
Usage: ga_higgs.py
Two-loop running and starting values at the top quark's weight: Buttazzo and others 2013 (arXiv:1307.3536), appendix B and section 3; of the matter only the top quark counts. V = lambda |H|^4.
The last small part, from the things that get their weight at the ground's scale, is taken from Dunsky, Hall and Harigaya 2019 (arXiv:1902.07726), equation 22."""
import json, math
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq

MT, MH, AS = 172.52, 125.20, .1180
SCALE = json.load(open("../cable/strengths.json"))["Q725"]["the lepton as a fourth strand, both hands alike: spacing, m, and GeV"][1]


def start(mt, mh, a3):
    d = (a3 - .1184) / .0007
    return [5 / 3 * (.35830 + .00011 * (mt - 173.34)) ** 2, (.64779 + .00004 * (mt - 173.34)) ** 2, (1.1666 + .00314 * d - .00046 * (mt - 173.34)) ** 2, (.93690 + .00556 * (mt - 173.34) - .00042 * d) ** 2, .12604 + .00206 * (mh - 125.15) - .00004 * (mt - 173.34)]


def slope(_, z, loops=2):
    """d/d ln mu^2 of g1^2 (= 5/3 g'^2), g2^2, g3^2, y_t^2 and lambda."""
    a, b, c, y, l = z
    k = 1 / (16 * math.pi ** 2)
    one = np.array([41 / 10 * a * a, -19 / 6 * b * b, -7 * c * c, y * (9 / 2 * y - 8 * c - 9 / 4 * b - 17 / 20 * a), l * (12 * l + 6 * y - 9 / 2 * b - 9 / 10 * a) - 3 * y * y + 9 / 16 * b * b + 27 / 400 * a * a + 9 / 40 * a * b])
    two = np.array([
        a * a * (44 / 5 * c + 27 / 10 * b + 199 / 50 * a - 17 / 10 * y),
        b * b * (12 * c + 35 / 6 * b + 9 / 10 * a - 3 / 2 * y),
        c * c * (-26 * c + 9 / 2 * b + 11 / 10 * a - 2 * y),
        y * (y * (-12 * y - 12 * l + 36 * c + 225 / 16 * b + 393 / 80 * a) + 6 * l * l - 108 * c * c - 23 / 4 * b * b + 1187 / 600 * a * a + 9 * c * b + 19 / 15 * c * a - 9 / 20 * b * a),
        l * l * (-156 * l - 72 * y + 54 * b + 54 / 5 * a) + l * y * (-3 / 2 * y + 40 * c + 45 / 4 * b + 17 / 4 * a) + l * (-73 / 16 * b * b + 1887 / 400 * a * a + 117 / 40 * a * b) + y * y * (15 * y - 16 * c - 4 / 5 * a) + y * (-9 / 8 * b * b - 171 / 200 * a * a + 63 / 20 * a * b) + 305 / 32 * b ** 3 - 3411 / 4000 * a ** 3 - 289 / 160 * b * b * a - 1677 / 800 * b * a * a])
    return k * one + (k * k * two if loops == 2 else 0)


def run(mt, mh, a3, top=17, loops=2):
    s = solve_ivp(slope, [0, 2 * math.log(10 ** top / mt)], start(mt, mh, a3), rtol=1e-10, atol=1e-13, dense_output=True, args=(loops,))
    return lambda mu: s.sol(2 * math.log(mu / mt))


def last_part(z):
    """The published last small part of lambda at the ground's scale; with the arguments of its logarithms as e/y_t, e over the Z's and e over the W's half strength."""
    gy, b, y = 3 / 5 * z[0], z[1], z[3]
    s = b + gy
    return -3 / (8 * math.pi ** 2) * y * y * math.log(math.e / math.sqrt(y)) + 3 / (128 * math.pi ** 2) * s * s * math.log(math.e / math.sqrt(s / 2)) + 3 / (64 * math.pi ** 2) * b * b * math.log(math.e / math.sqrt(b / 2))


def needed(mu, mt=MT, a3=AS, part=False, loops=2):
    """The Higgs particle's weight for which its own push vanishes at mu (or has just the last small part)."""
    f = lambda mh: (lambda z: z[4] - (last_part(z) if part else 0))(run(mt, mh, a3, loops=loops)(mu))
    return brentq(f, 100, 170, xtol=1e-6)


def vanishes(mt=MT, mh=MH, a3=AS, part=False):
    """The scale at which the push first vanishes, as a power of ten of GeV; none if it never does below 10^17."""
    s = run(mt, mh, a3)
    grid = np.linspace(4, 17, 1301)
    v = [(lambda z: z[4] - (last_part(z) if part else 0))(s(10 ** x)) for x in grid]
    for i in range(len(grid) - 1):
        if v[i] > 0 >= v[i + 1]:
            return float(brentq(lambda x: (lambda z: z[4] - (last_part(z) if part else 0))(s(10 ** x)), grid[i], grid[i + 1]))
    return None


if __name__ == "__main__":
    out = {"inputs": {"top quark, GeV": MT, "Higgs particle, GeV": MH, "strong push": AS, "the ground's scale, GeV": SCALE}}
    out["check: where the push vanishes with the 2013 values, power of ten (published: 9.8)"] = vanishes(173.34, 125.15, .1184)
    out["Higgs particle asked for, GeV"] = {"push nought at the scale": needed(SCALE), "with the published last part": needed(SCALE, part=True), "one loop only": needed(SCALE, loops=1), "top quark +0.33": needed(SCALE, MT + .33), "top quark -0.33": needed(SCALE, MT - .33), "strong push +0.0009": needed(SCALE, a3=AS + .0009), "strong push -0.0009": needed(SCALE, a3=AS - .0009), "scale three times lower": needed(SCALE / 3), "scale three times higher": needed(SCALE * 3)}
    out["where the measured push vanishes, power of ten of GeV"] = {"as measured": vanishes(), "with the published last part": vanishes(part=True), "top quark +0.33": vanishes(MT + .33), "top quark -0.33": vanishes(MT - .33), "strong push +0.0009": vanishes(a3=AS + .0009), "strong push -0.0009": vanishes(a3=AS - .0009)}
    z = run(MT, MH, AS)(SCALE)
    out["at the ground's scale"] = {"one over the strengths: rest of the charge, label, strong": [4 * math.pi / (3 / 5 * z[0]), 4 * math.pi / z[1], 4 * math.pi / z[2]], "top quark's pull": math.sqrt(z[3]), "Higgs field's own push": z[4], "last part": last_part(z)}
    both = lambda x: (lambda q: 4 * math.pi / (3 / 5 * q[0]) - 4 * math.pi / q[1] - 2 / 3 * 4 * math.pi / q[2])(run(MT, MH, AS)(10 ** x))
    x = brentq(both, 11, 16)
    out["added after: the scale at which both hands' labels push alike, two loops, GeV"] = 10 ** x
    out["added after: Higgs particle asked for at that scale, GeV"] = {"push nought": needed(10 ** x), "with the published last part": needed(10 ** x, part=True)}
    mt = brentq(lambda m: needed(SCALE, m, part=True) - MH, 165, 176)
    out["added after: the top quark that would fit the measured Higgs particle, GeV"] = {"with the last part": mt, "push nought": brentq(lambda m: needed(SCALE, m) - MH, 165, 176)}
    json.dump(out, open("higgs.json", "w"), indent=1)
    print(json.dumps(out, indent=1))
