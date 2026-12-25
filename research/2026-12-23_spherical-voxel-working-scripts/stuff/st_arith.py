"""Q851, Q857, Q858 and Q859: arithmetic on published numbers. Run after st_growth.py."""
import json, math, os

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out")
V, HC = 246.21964, 1.973269804e-16
RIPPLE, WIDTH, W, Z, TOP = 125.13, 3.0e-3, 80.3625, 91.1879, 172.57
grown = json.load(open(os.path.join(OUT, "growth.json")))

out = {"coat": {"level as one wave, GeV": V, "as we count": V / math.sqrt(2), "W's push gets in, m": HC / W, "Z's": HC / Z, "ripple's length, m": HC / RIPPLE, "ripple's length in voxels of 5e-28 m": HC / RIPPLE / 5e-28,
                "kind (border 0.707): Z, W": [RIPPLE / math.sqrt(2) / Z, RIPPLE / math.sqrt(2) / W], "ripple's height over its width": RIPPLE / WIDTH, "sets in at, degrees": 159.6 / 8.617333e-14,
                "depth of the trough, J per cubic metre, if it has the textbook's form": RIPPLE ** 2 * V ** 2 / 8 * 1.602176634e-10 / HC ** 3}}
out["Q851"] = {"half the ripple, GeV": RIPPLE / 2, "labelled leptons excluded up to, GeV": 100.8, "that over this": 100.8 / (RIPPLE / 2), "twice the top quark, GeV": 2 * TOP, "over the ripple": 2 * TOP / RIPPLE,
               "second ripple by Nambu's rule, GeV": math.sqrt(4 * TOP ** 2 - RIPPLE ** 2),
               "strands with a gap of half the ripple that would give the level, if they made all of the stiffness from 5e-28 m on": 8 * math.pi ** 2 * V ** 2 / ((RIPPLE / 2) ** 2 * (2 * math.log(HC / 5e-28 / (RIPPLE / 2)) + .5))}
low, high = .087, .0923                                                                  # GeV: the strong force's own level, without quark weights and as it is
up = {"level %g GeV" % f: {"scaled ripple, TeV": [m * V / f / 1e3 for m in (.4, .449, .55)], "scaled width, TeV": [w * V / f / 1e3 for w in (.4, .55, .7)]} for f in (low, high)}
out["Q857"] = {"share of the W's weight squared": [(low / V) ** 2, (high / V) ** 2], **up, "measured ripple, GeV": RIPPLE, "measured width, GeV": WIDTH, "its own height over width": .449 / .55,
               "scaled over measured, height": .449 * V / low / RIPPLE, "scaled over measured, width": .55 * V / low / WIDTH, "W by it alone, MeV": 1e3 * W * low / V}
k = 1.035 - 2 * .031
out["Q858"] = {"answer of W and Z at two uncertainties below": k, "level of the new push at least, GeV": V / math.sqrt(1 - k * k), "level squared over that, the trim it asks for": 1 - k * k,
               "at one uncertainty below": "%.4f, no limit" % (1.035 - .031) if 1.035 - .031 >= 1 else V / math.sqrt(1 - (1.035 - .031) ** 2),
               "if the answer cannot be over 1: limit at 95 per cent of what is left, GeV": None}
from scipy.stats import norm                                                             # the measured value is over 1; a slide can only be under. Second way: cut the bell curve at 1 and take the point below which 5 per cent of it lie
cut = norm.cdf((1 - 1.035) / .031); q = 1.035 + .031 * norm.ppf(.05 * cut)
out["Q858"]["if the answer cannot be over 1: limit at 95 per cent of what is left, GeV"] = V / math.sqrt(1 - q * q)
s = {a: b for a, b in grown["scale of no self-push, power of ten"].items() if b}
gW = .60                                                                                 # weak strength near there, between 0.56 at 4e11 GeV and 0.65 at 170
out["Q859"] = {"scale of no self-push, power of ten": s, "second weak force weighs, GeV, at the lowest and the highest": [gW / 2 * 10 ** min(s.values()), gW / 2 * 10 ** s["as measured"], gW / 2 * 10 ** max(s.values())],
               "allowed by a mirror alone (section 9DI), GeV": 6.3e7, "as measured over allowed": gW / 2 * 10 ** s["as measured"] / 6.3e7, "how far the strong coat has to lean, parts": V / 10 ** s["as measured"],
               "that squared, the trim": (V / 10 ** s["as measured"]) ** 2, "length at which it would set in, m": HC / 10 ** s["as measured"]}
y2 = grown["5e-28 m"]["strengths there: y, g1, g2, g3"][0] ** 2; big = HC / 5e-28
out["trim of a coat on the voxels"] = {"level's restoring force, GeV": RIPPLE / math.sqrt(2), "over what the top quark's trembling alone adds at 5e-28 m": (RIPPLE ** 2 / 2) / (3 * y2 / (8 * math.pi ** 2) * big ** 2),
                                       "the same at the Planck length": (RIPPLE ** 2 / 2) / (3 * grown["Planck length"]["strengths there: y, g1, g2, g3"][0] ** 2 / (8 * math.pi ** 2) * 1.22089e19 ** 2)}
json.dump(out, open(os.path.join(OUT, "arith.json"), "w"), indent=1)
print(json.dumps(out, indent=1))
