"""Q1116 to Q1121, Q1123 and Q1124: how much of a grip is left on the way from a voxel to where the bias is made, held against nine particles.

The limit used is the published one, D <= 2 + 3.119 e + 0.398 (1 - exp(-12 e)), e = d - 1 (arXiv:1109.5176); my own from fa_limit.py beside it.
Trim = (end/voxel)^(4 - D). Fade = 20 e dB a decade. Grips: published weights (arXiv:0712.1419, Table IV) over 174.1 GeV, straight lines between the published levels in the logarithm; above 2e16 GeV the last straight line goes on.
A start: the grip's strength where the particle's contact with the bias sits. dB: 20 log10. Writes out/grips.json."""
import json, math, os
import numpy as np
from scipy.optimize import brentq

HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(HERE, "out")
HC, BIAS, NEAR = 1.973269804e-16, 174.1, 1067.                                                   # GeV m, GeV, GeV
FAR = 4 * math.pi * NEAR; STRONG = 20 * math.log10(4 * math.pi)
SIZES = {"5e-28 m": 5e-28, "3.5e-29 m": 3.5e-29, "Planck length": 1.616255e-35}
LEVELS = [91.1876, 1e3, 1e9, 1e12, 2e16]
WEIGHTS = {"electron": [.486570e-3, .495902e-3, .501014e-3, .490856e-3, .469652e-3], "up": [1.27e-3, 1.10e-3, .67e-3, .58e-3, .48e-3], "down": [2.90e-3, 2.50e-3, 1.56e-3, 1.34e-3, 1.14e-3], "strange": [55e-3, 47e-3, 30e-3, 26e-3, 22e-3],
           "muon": [102.7181e-3, 104.6881e-3, 105.7674e-3, 103.6229e-3, 99.1466e-3], "charm": [.619, .532, .327, .281, .235], "tau": [1.74624, 1.77974, 1.79811, 1.76167, 1.68558], "bottom": [2.89, 2.43, 1.42, 1.21, 1.00], "top": [171.7, 150.7, 99.1, 86.7, 74.0]}
published = lambda e: 2 + 3.119 * e + .398 * (1 - math.exp(-12 * e))


def grip(name, level):
    """dB, from the table; a plain grip at that level."""
    x = np.log10(LEVELS); y = 20 * np.log10(np.array(WEIGHTS[name]) / BIAS); t = math.log10(level)
    return float(y[-1] + (y[-1] - y[-2]) / (x[-1] - x[-2]) * (t - x[-1])) if t > x[-1] else float(np.interp(t, x, y))


def least(voxel, end, trim=1e-3, curve=published, strict=False):
    """Least fade, dB a decade, for a bias that is set no closer than `trim`. strict: the share by which the number may be off before the bias moves by 2.7, (end/voxel)^x (e^x - 1) with x = 4 - D."""
    n = math.log(voxel / end)
    if trim >= 1: x = 0.
    elif strict: x = brentq(lambda x: math.exp(-n * x) * math.expm1(x) - trim, 1 / (n - 0) , 2.)
    else: x = -math.log(trim) / n
    e = brentq(lambda e: curve(e) - 4 + x, 1e-6, 1.5); return 20 * e


def digits(fade, voxel, end, curve=published):
    """Digits to which the bias has to be set at least, for a given fade."""
    return max(0., 4 - curve(fade / 20)) * math.log10(voxel / end)


def start(name, level, end, fade):
    """Strength a grip needs at `level`, dB, to be what is measured at the end; the known forces as in the table."""
    return grip(name, end) + (grip(name, level) - grip(name, end)) + fade * math.log10(level / end)


def highest(name, end, fade, strength):
    """Highest level at which a grip of that strength (dB) can start."""
    f = lambda t: start(name, 10 ** t, end, fade) - strength; t = brentq(f, math.log10(end) - 4, 25); return 10 ** t


if __name__ == "__main__":
    out = {"near and far end, GeV": [NEAR, FAR], "strongest start, dB": STRONG, "grips at 1,000 GeV, dB": {k: grip(k, 1e3) for k in WEIGHTS}}
    own = json.load(open(os.path.join(OUT, "limit_high.json"))); xs = sorted((float(k) - 1, v["order 21"]) for k, v in own.items() if isinstance(v, dict)); mine = lambda e: float(np.interp(e, *zip(*xs)))
    cost, fits = {}, {}
    for w, d in SIZES.items():
        E = HC / d; row = {"voxel's level, GeV": E}
        for name, end in (("near", NEAR), ("far", FAR)):
            dec = math.log10(E / end); a = least(E, end)
            row[name] = {"decades": dec, "least fade, dB a decade": a, "in all, dB": a * dec, "with my own curve": least(E, end, curve=mine), "nothing set at all": least(E, end, 1.), "in all, nothing set": least(E, end, 1.) * dec,
                         "1 in 1,000 with the 1 in 19 multiplied in": least(E, end, 18.8e-3), "in all, that": least(E, end, 18.8e-3) * dec, "by the letter of a factor of 2.7": least(E, end, strict=True), "d and D": [1 + a / 20, 4 - 3 / dec], "a tipping point: trim 1 in": math.log(E / end) ** 3 / (2 * math.pi ** 2)}
        cost[w] = row; tab = {}
        for k in WEIGHTS:
            plain, most = start(k, E, NEAR, row["near"]["least fade, dB a decade"]), start(k, E, FAR, row["far"]["least fade, dB a decade"])
            tab[k] = {"start needed, dB: plain case": plain, "fits, plain": plain <= 0, "start needed, dB: most generous": most, "fits, most generous": most <= STRONG, "short by, dB": most - STRONG,
                      "fade if it started at the voxel with strength one, dB a decade": -(grip(k, NEAR) + grip(k, E) - grip(k, NEAR)) / math.log10(E / NEAR)}
            f = tab[k]["fade if it started at the voxel with strength one, dB a decade"]; tab[k]["digits the bias then has to be set to"] = digits(max(f, 1e-3), E, NEAR)
        fits[w] = tab
    out["what a small bias costs"] = cost; out["who fits a start at the voxel"] = fits
    tops, known = {}, {}
    for w, d in SIZES.items():
        E = HC / d; r = cost[w]
        a, b = highest("top", NEAR, r["near"]["least fade, dB a decade"], 0.), highest("top", FAR, r["far"]["least fade, dB a decade"], STRONG)
        tops[w] = {"plain, GeV": a, "most generous, GeV": b, "times below the voxel's level": [E / a, E / b]}
        known[w] = {k: {"plain, GeV": highest(k, NEAR, 20., 0.), "most generous, GeV": highest(k, FAR, 20., STRONG), "times below the voxel's level": [E / highest(k, NEAR, 20., 0.), E / highest(k, FAR, 20., STRONG)]} for k in WEIGHTS}
    out["highest start of the top quark's grip"] = tops; out["a steady push of a known kind, 20 dB a decade: highest starts"] = known
    # Q1120: a slack push, two strands, two kinds of load. The pull of the push on its own pair takes off 6 C_F g^2/(16 pi^2) for each neper: a factor (strength at the end/strength at the voxel)^(4.5/12)
    more = json.load(open(os.path.join(HERE, "..", "bias", "out", "audit.json")))
    weak = {}
    for w, d in SIZES.items():
        E = HC / d; al = more["strength g^2/4pi at the voxel, usual counting, two kinds of load, 1,067 GeV"][w]
        own_pull = [20 * 4.5 / 12 * math.log10(x / al) for x in (1., math.pi)]
        loses = [40 * math.log10(E / FAR) - own_pull[1], 40 * math.log10(E / NEAR) - own_pull[0]]
        row = {"strength at the voxel": al, "its own pull gives back, dB": own_pull, "a grip that starts at the voxel loses, dB": loses}
        for k in WEIGHTS:                                                                             # the pull of the push on its pairs between start and end: counted in full, which is generous
            lo = brentq(lambda t: grip(k, 10 ** t) + 40 * (t - math.log10(NEAR)), 2, 20); hi = brentq(lambda t: grip(k, 10 ** t) + 40 * (t - math.log10(FAR)) - own_pull[1] - STRONG, 2, 20); row[k + ": highest start, GeV"] = [10 ** lo, 10 ** hi]
        weak[w] = row
    out["the slack push of section 9KA"] = weak
    # Q1123: loads' share of the known lines
    grown = json.load(open(os.path.join(HERE, "..", "stuff", "out", "growth.json"))); g = {w: grown[w]["strengths there: y, g1, g2, g3"] for w in SIZES if w in grown and isinstance(grown[w], dict)}
    lines = {}
    for w, d in SIZES.items():
        if w not in g: continue
        y, g1, g2, g3 = g[w]; a1, a2 = 4 * math.pi / (.6 * g1 ** 2), 4 * math.pi / g2 ** 2; n = [math.log(HC / d / x) for x in (FAR, NEAR)]
        lines[w] = {"light's line, 1/strength at the voxel": a1 + a2, "weak push's line": a2, "loads take of light's line": [2 / (3 * math.pi) * 2 * 2 * .25 * x for x in n], "loads take of the weak push's line": [1 / (3 * math.pi) * .5 * 2 * x for x in n]}
    out["loads on the known lines"] = lines
    # Q1124: lanes that hold whole lines and that a contact can mix
    lanes = {}
    for w in lines:
        E, line = HC / SIZES[w], lines[w]["light's line, 1/strength at the voxel"]; row = {}
        for N in (2, 3, 4, 5, 6, 7, 11):
            a = 2 * N / line; b0 = 11 * N / 3 / (16 * math.pi ** 2); b1 = 34 * N * N / 3 / (16 * math.pi ** 2) ** 2; g2 = 4 * math.pi * a
            one = 1 / (2 * b0 * g2); two = one + b1 / (2 * b0 * b0) * math.log(b0 * g2)
            row[N] = {"own strength": a, "latches, GeV: first order, second order": [E * math.exp(-one), E * math.exp(-two)], "below the voxel's level by": math.exp(two)}
        lanes[w] = row
    out["lanes that hold whole lines, mixed any way"] = lanes
    # where contacts between strange and down are excluded up to (published)
    out["contacts that join strange and down by no rule are excluded up to, GeV"] = {"plain": 1e7, "with a phase": 3.2e8}
    print(json.dumps(out, indent=1)); json.dump(out, open(os.path.join(OUT, "grips.json"), "w"), indent=1)
