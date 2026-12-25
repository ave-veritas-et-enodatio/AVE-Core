"""Arithmetic on published measurements: lines Q845 to Q849, and what was only to be reported. Reads out/walls.json.

Rates are over the expected ones. A gain is per cent of weight for each per cent of the coat's level.
Usage: gn_paper.py. Writes out/paper.json."""
import json, os

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
WALLS = json.load(open(os.path.join(HERE, "out", "walls.json")))
LEVEL, HIGGS, MW, MT, ALPHA, V = 174.1, 125.13, 80.369, 172.57, 1 / 137.035999, 246.22    # GeV
NAPPE = {k: v["nepers"] for k, v in WALLS["kinds"].items()}
RATE = {"tau": (.91, .09), "bottom": (.94, .11), "muon": (1.31, .29), "top": (.91, .19)}
WIDE = {"tau": .12, "bottom": .12, "muon": .25, "top": .12}     # the experiments' uncertainties of a gain with all links left free, the larger ends
SIGMA = 1.959964
out = {}

gain = {k: (float(np.sqrt(r)), float(s / 2 / np.sqrt(r))) for k, (r, s) in RATE.items()}
out["gains"] = {k: {"gain": g, "from the rate alone": s, "with all links free": WIDE[k], "off 1, in the wider uncertainty": (g - 1) / WIDE[k]} for k, (g, s) in gain.items()}

# Q845: a thickness that follows with a rate of its own
need = {k: float(HIGGS * np.sqrt(1 + NAPPE[k] / WIDE[k])) for k in ("tau", "muon", "bottom")}
swing = float(np.sqrt(3) / 2)
out["balance"] = {"rate at which the thickness has to follow, GeV": need, "over the ripple's": {k: v / HIGGS for k, v in need.items()},
                  "gain with the plain wall's own swing": {k: 1 + NAPPE[k] / (swing ** 2 - 1) for k in NAPPE}, "gain if the thickness cannot follow at all": {k: 1 - S for k, S in NAPPE.items()}}


def windows(slopes, wide=True, lo=-1., hi=1., n=400001):
    """The shares q for which 1 + slope x q lies near the measured gain, of either sign, for all three kinds at once, at 95 in 100."""
    q = np.linspace(lo, hi, n)
    chi = sum(((abs(1 + s * q) - gain[k][0]) / (WIDE[k] if wide else gain[k][1])) ** 2 for k, s in slopes.items())
    ok = chi < chi.min() + SIGMA ** 2
    edge = np.flatnonzero(np.diff(ok.astype(int)))
    e = [float(q[i]) for i in edge]
    away = chi[abs(q - q[chi.argmin()]) > .1 * hi]              # the next best place, a tenth of the range or more away
    return {"best": float(q[chi.argmin()]), "least": float(chi.min()), "windows": [[a, b] for a, b in zip(e[::2], e[1::2])], "least a tenth of the range or more away": float(away.min())}


three = ("tau", "muon", "bottom")
one = {w: windows({k: -NAPPE[k] for k in three}, w == "wide") for w in ("wide", "narrow")}
own = lambda q: 1 - NAPPE["electron"] * q
out["one common make"] = {w: r | {"electron's gain": sorted(own(q) for q in r["windows"][0])} for w, r in one.items()}
# with the bottom quark's weight taken at the ripple's own scale, 2.8 GeV
out["one common make"]["bottom quark at 2.8 GeV"] = windows({"tau": -NAPPE["tau"], "muon": -NAPPE["muon"], "bottom": -float(np.log(LEVEL / 2.8))})
out["the electron's own limit"] = float(np.sqrt(3.0e-4 / 5.22e-9))

# Q847: gains of 2, 3, 4 against the measured ones; and what is left for a part of the weight that is not the coat's
out["other gains"] = {k: {str(n): (n - gain[k][0]) / WIDE[k] for n in (0, 2, 3, 4)} for k in three + ("top",)}
out["part of the weight that does not hang on the coat, at 95 in 100"] = {k: [1 - gain[k][0] - SIGMA * WIDE[k], 1 - gain[k][0] + SIGMA * WIDE[k]] for k in three + ("top",)}

# Q848: heavy twins with color
SHARE, GG = json.load(open(os.path.join(HERE, "sm.json")))["share of gluon fusion"], json.load(open(os.path.join(HERE, "sm.json")))["decays to two gluons"]
seen = lambda x: (SHARE * (1 + x) ** 2 + 1 - SHARE) / (1 + GG * ((1 + x) ** 2 - 1))
x = np.linspace(-3, 3, 600001)
ok = abs(seen(x) - 1.014) < SIGMA * .055
e = [float(x[i]) for i in np.flatnonzero(np.diff(ok.astype(int)))]
out["twins"] = {"share of gluon fusion": SHARE, "decays to two gluons": GG, "rate through gluons, one and six": [4, 49], "seen as often, one": seen(1.), "seen as often, six": seen(6.), "made by the other roads, over the expected, six": 1 / (1 + GG * 48),
                "sum of the gains, windows": [[a, b] for a, b in zip(e[::2], e[1::2])]}

# Q849: two flashes of light
f = lambda t: np.arcsin(np.sqrt(t)) ** 2
tw, tt = HIGGS ** 2 / (4 * MW ** 2), HIGGS ** 2 / (4 * MT ** 2)
A1, A12 = -(2 * tw ** 2 + 3 * tw + 3 * (2 * tw - 1) * f(tw)) / tw ** 2, 2 * (tt + (tt - 1) * f(tt)) / tt ** 2
A = float(A1 + 4 / 3 * A12)
g = ALPHA * abs(A) / (2 * np.pi)
r, s = np.sqrt(1.10), .06 / 2 / np.sqrt(1.10)
left = [float((r - 1 + k * SIGMA * s) * g * 1e4) for k in (-1, 1)]
out["light"] = {"W": float(A1), "top": float(4 / 3 * A12), "sum": A, "1 per cent of coat changes 1/137 by, parts in a million": g * 1e4, "for a very slow ripple": ALPHA * (7 - 16 / 9) / (2 * np.pi) * 1e4,
                "width to two flashes of light, keV": float(ALPHA ** 2 * HIGGS ** 3 * A ** 2 / (256 * np.pi ** 3 * V ** 2) * 1e6), "left for another way, parts in a million, at 95 in 100": left, "largest power of the coat's level in 1/137": max(map(abs, left)) / 1e4}

# only to be reported: how far each dial may follow the coat
D = {}
for name in ("layer", "depths", "sides"):
    keys = [k for k, v in WALLS["kinds"]["tau"][name].items() if isinstance(v, float) and k not in ("setting", "gain if the coat makes it", "a", "a, second way", "sheets between half and boundary", "nepers by the integral") and not k.startswith("second way")]
    for k in keys:
        sl = {q: WALLS["kinds"][q][name][k] for q in three}
        big = max(map(abs, sl.values()))
        w = windows(sl, True, -3 / big, 3 / big) if big > .1 else None
        D[name + ": " + k] = {"slopes": sl | {"electron": WALLS["kinds"]["electron"][name][k]}, "window": w["windows"] if w else None, "gain of the tau if it follows one to one": 1 + sl["tau"], "off by, uncertainties": min(abs(abs(1 + sl["tau"]) - gain["tau"][0]) / WIDE["tau"], 1e9),
                              "gain of the muon": 1 + sl["muon"], "muon off by": abs(abs(1 + sl["muon"]) - gain["muon"][0]) / WIDE["muon"]}
out["dials"] = D
out["the turn's place, electron"] = {"part a quarter of a cycle off, under": 1.7e-2 * 4.1e-30 / 8.7e-29}
out["rates"] = {"ripple, times a second": HIGGS * 1e9 / 4.135667696e-15, "ripple over the electron's turning": HIGGS / 5.1099895e-4, "voxel at 5e-28 m over the ripple": 1.973269804e-16 / 5e-28 / HIGGS}
json.dump(out, open(os.path.join(HERE, "out", "paper.json"), "w"), indent=1, default=float)
print(json.dumps(out, indent=1, default=float))
