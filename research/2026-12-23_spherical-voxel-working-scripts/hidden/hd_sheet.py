"""How far off would a far side have to be, and what would weightless or coat-weighed leftovers do to what we measure? Lines Q960 and Q961.

Arithmetic with measured numbers; the sources are in the notes. Writes out/sheet.json."""
import json, math, os

HERE = os.path.dirname(os.path.abspath(__file__))
HBAR, C, E, EPS0 = 1.054571817e-34, 299792458., 1.602176634e-19, 8.8541878128e-12
GEV = 1e9 * E
MZ, GF, SW2, ALPHAS = 91.1880, 1.1663788e-5, .23122, .1180       # GeV, GeV^-2, effective, at the Z
WIDTH, KINDS, KINDS_OFF, EXTRA = 2.4955, 2.9963, .0074, .107
out = {}

# ---- the far side. A border that has no motion of its own passes a wave number k down to depth s places with exp(-k s d) (Grabowska, linear order)
far = {}
for d in (3.5e-29, 1e-31):
    r = {}
    for name, energy in (("the Z at rest", MZ), ("collisions at 13.6 TeV", 13.6e3), ("light of 1.4 PeV", 1.4e6)):
        k = energy * GEV / HBAR / C
        r[name] = {s: -math.expm1(-k * s * d) for s in (13, 18)}
    share = .5 * KINDS_OFF * 2 / 3                                # three more kinds may add this much of a kind each: strength squared
    r["depth for the Z to miss them"] = {"share of the strength squared allowed": share, "meters": math.log(1 / share) / 2 * HBAR * C / MZ / GEV, "places": math.log(1 / share) / 2 * HBAR * C / MZ / GEV / d}
    r["reach of light at least, meters"] = HBAR * C / (1e-18 * E)
    r["the same in places"] = HBAR * C / (1e-18 * E) / d
    far[d] = r
far["distance of the Sun, meters"] = 1.496e11
out["far side"] = far

# ---- the Z with three more families of leftovers, weightless, turned round left for right
unit = GF * MZ ** 3 / (6 * math.sqrt(2) * math.pi)
part = lambda t, q, n: n * unit * 2 * ((t - q * SW2) ** 2 + (q * SW2) ** 2)
strong = 3 * (1 + ALPHAS / math.pi)
nu, lep, up, down = part(.5, 0, 1), part(-.5, -1, 1), part(.5, 2 / 3, strong), part(-.5, -1 / 3, strong)
more = 3 * (nu + lep + up + down)
out["Z"] = {"GeV for a neutrino, charged lepton, up kind, down kind": [nu, lep, up, down], "table, GeV": 3 * nu + 3 * lep + 2 * up + 3 * down, "measured": WIDTH, "with leftovers, GeV": WIDTH + more, "over measured": 1 + more / WIDTH, "neutrino kinds": 6, "measured kinds": KINDS, "off by, in its errors": 3 / KINDS_OFF}

# ---- pairs of weightless charged leftovers in a steady field (Schwinger; a weightless particle with two hands: (qE)^2 / 4 pi^3 hbar^2 c a volume and second)
field = 100.
charges = 3 * (1 + 3 * (4 / 9 + 1 / 9))
one = (E * field) ** 2 / (4 * math.pi ** 3 * HBAR ** 2 * C)
rate = charges * one
out["fair weather, 100 V/m"] = {"pairs a second in a cubic meter, one kind of charge one": one, "all": rate, "seconds until the field is gone, about": math.sqrt(EPS0 * field / (E * C * 2 * 3 * one))}

# ---- color with six more light quark kinds: where one loop runs out, from the strength at the Z
def locks(kinds):
    b = 11 - 2 / 3 * kinds
    return MZ * math.exp(-2 * math.pi / b / ALPHAS)


out["color"] = {"runs out at, GeV, five kinds": locks(5), "eleven kinds": locks(11), "ratio": locks(5) / locks(11), "at 1.78 GeV, five and eleven kinds": [ALPHAS / (1 + ALPHAS * (11 - 2 / 3 * n) / 2 / math.pi * math.log(1.777 / MZ)) for n in (5, 11)], "measured there": .312}

# ---- leftovers weighed by the 174 GeV: each heavy quark kind adds as much to gluons -> Higgs as the top does
out["Higgs out of gluons, over the table"] = {"six more heavy quarks": (1 + 6) ** 2, "two more": (1 + 2) ** 2}
out["early universe"] = {"three more neutrino kinds that were ever warm": 3, "allowed": EXTRA}
json.dump(out, open(os.path.join(HERE, "out", "sheet.json"), "w"), indent=1)
for k, v in out.items():
    print(k, json.dumps(v, indent=1) if k == "far side" else v)
