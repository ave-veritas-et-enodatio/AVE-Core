"""Q1129 to Q1135 and Q1138. Balances with the strengths as measured, grown two steps deep by the script of section 9HF (stuff/st_growth.py).

V = m^2 |H|^2 + lambda |H|^4, H = h/sqrt 2, lambda read at the level h; the bias is h = 246.2 GeV. Two vacua are equally deep if lambda and its growth vanish together at the second one, h2.
Far from today's weights the published straight-line start is a poor guide, so the start is scaled: the top quark's grip with its weight, the ripple's self-push with its weight squared, both fixed to the published values at 173.34 and 125.15 GeV.
Modes: `ice`, `off`, `wall`, `boil`, `stop`. Without a word: all. Writes out/levels_<mode>.json."""
import json, math, os, sys

HERE = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.join(HERE, "..", "stuff"), os.path.join(HERE, "..", "bias")]
import numpy as np
from scipy.integrate import quad, solve_ivp
from scipy.optimize import brentq, fsolve, minimize_scalar
import st_growth as sg
from bi_lib import HC, MH, MT, MW, MZ, V, ROOM

LP, MPL, H0 = 1.616255e-35, 1.220890e19, 67.4e3 / 3.0856775814913673e22 * 6.582119569e-25                    # m, GeV, GeV
SIZES = {"5e-28 m": HC / 5e-28, "3.5e-29 m": HC / 3.5e-29, "Planck length": HC / LP}
put = lambda n, o: (json.dump(o, open(os.path.join(HERE, "out", "levels_" + n + ".json"), "w"), indent=1), print(json.dumps(o, indent=1)))


def start(mt=MT, mh=MH, a3=sg.AS, scaled=True):
    z = sg.start(mt, mh, a3)
    if scaled: z[3] = (sg.start(173.34, mh, a3)[3] ** .5 * mt / 173.34) ** 2; z[4] = .12604 * (mh / 125.15) ** 2
    return z


def path(mt=MT, mh=MH, a3=sg.AS, end=20., scaled=True):
    """Self-push against log10 of the level."""
    s = solve_ivp(sg.slope, (math.log(mt), end * math.log(10)), start(mt, mh, a3, scaled), rtol=1e-9, atol=1e-12, dense_output=True, method="LSODA"); assert s.success
    return lambda u: s.sol(u * math.log(10))[4]


def low(f): r = minimize_scalar(f, bounds=(9, 19.9), method="bounded", options={"xatol": 1e-7}); return r.x, r.fun


def level_ripple(**k):
    """Ripple for two vacua equally deep, and where the second one lies."""
    mh = brentq(lambda m: low(path(mh=m, **k))[1], 118, 140, xtol=1e-4); return mh, low(path(mh=mh, **k))[0]


def second_at(E, **k):
    """Top quark and ripple if the second vacuum lies at the level E."""
    def f(x):
        z = sg.go(start(x[0], x[1], **k), x[0], E); return [z[4] * 100, sg.slope(0, z)[4] * 1e4]
    x, info, ok, msg = fsolve(f, [160., 110.], full_output=True, xtol=1e-9); assert ok == 1, msg
    return [float(q) for q in x]


def ice():
    out = {}; mh, at = level_ripple(); d = lambda **k: level_ripple(**k)[0] - mh
    parts = {"top quark, 0.29 GeV": d(mt=MT + .29), "strong push, 0.0009": d(a3=sg.AS + .0009), "own straight-line start against the scaled one": level_ripple(scaled=False)[0] - mh}
    book = lambda mt, a3: 129.6 + 2.0 * (mt - 173.34) - .5 * (a3 - .1184) / .0007
    out["ripple for two vacua equally deep, GeV"] = {"own": mh, "published formula": book(MT, sg.AS), "over the measured one": [mh - MH, book(MT, sg.AS) - MH], "moves with": parts, "published formula's own rest": .3}
    err = math.sqrt(parts["top quark, 0.29 GeV"] ** 2 + parts["strong push, 0.0009"] ** 2 + .3 ** 2 + MH * 0 + .11 ** 2); out["uncertainty, GeV"] = err
    out["uncertainty with another 0.5 GeV on what the top quark's weight means"] = math.hypot(err, d(mt=MT + .5))
    out["miss in uncertainties, own and published"] = [(mh - MH) / err, (book(MT, sg.AS) - MH) / err]
    out["second vacuum, power of ten in GeV, and in Planck lengths"] = [at, HC / 10 ** at / LP]
    mt = brentq(lambda m: low(path(mt=m))[1], 168, 174, xtol=1e-4); a2 = low(path(mt=mt))[0]
    out["the other way round: top quark for the measured ripple, where the second vacuum lies then, in Planck lengths"] = [mt, a2, HC / 10 ** a2 / LP]
    out["second vacuum at the voxel's own level: top quark, ripple"] = {w: second_at(E) for w, E in SIZES.items()}
    out["the same with the published straight-line start"] = {w: second_at(E, scaled=False) for w, E in SIZES.items()}
    f = lambda u: second_at(10 ** u)[0] - (MT - 3 * .29); u = brentq(f, 13, 19.5, xtol=1e-4); out["lowest level of the second vacuum that leaves the top quark within three uncertainties, power of ten in GeV, and as a length in m"] = [u, HC / 10 ** u]
    lam1 = MH ** 2 / (2 * V ** 2); out["what the self-push at the second vacuum may be at most"] = {n: 2 * lam1 * (V / E) ** 2 for n, E in {"at 5.6e12 GeV": SIZES["3.5e-29 m"], "at 1e18 GeV": 1e18, "where it lies for two vacua equally deep": 10 ** at, "at Planck's level": MPL}.items()}
    put("ice", out)


def off():
    """The store's setting at which a second phase at the voxel's level is as deep as ours, with the strengths as measured. Two ways for the store to stop there: a wall at h = level, or a sixth power |H|^6/level^2 of strength one."""
    f = path(); g = brentq(f, 9, 13); out = {"self-push goes through nought at, GeV": 10 ** g}
    for w, E in SIZES.items():
        lam = lambda h: f(min(math.log10(h), math.log10(E))); hs = np.geomspace(1e3, 10 * E, 6000); l = np.array([lam(h) for h in hs])
        inside = hs <= E * 1.0001; hard, soft = (max(0., float(max(q))) for q in (-l[inside] * hs[inside] ** 2 / 2, -l * hs ** 2 / 2 - hs ** 4 / (4 * E * E)))
        out[w] = {"self-push at the voxel's level": float(f(math.log10(E))), "store's setting on the off side, GeV: wall, sixth power": [math.sqrt(hard), math.sqrt(soft)], "over the bias's own 88.5 GeV": [math.sqrt(hard) / (MH / math.sqrt(2)), math.sqrt(soft) / (MH / math.sqrt(2))]}
    put("off", out)


def wall():
    """Tension and thickness of the wall between our vacuum and the second one, both equally deep."""
    out = {}
    def one(mt, mh, u2, E):
        f = path(mt, mh); h2 = 10 ** u2; lo = low(f)[1]; q = lambda x: math.sqrt(max(f(u2 + math.log10(x)) - lo, 0) / 2) * x * x                                                # sqrt(2V)/h2^2 at h = x h2
        s = quad(q, 1e-6, 1, epsabs=1e-9, limit=200)[0]; t = quad(lambda x: 1 / q(x), .1, .9, epsabs=1e-3, limit=200)[0]
        return {"second vacuum, GeV": h2, "cube root of the tension, GeV": s ** (1 / 3) * h2, "powers of ten over 1 MeV": math.log10(s ** (1 / 3) * h2 * 1e3), "thickness, 10 to 90 of 100, in voxels": t / h2 * E, "highest point of the hill, share of h2^4": max(q(x) ** 2 for x in np.linspace(.05, .99, 95)) / 2}
    for w, E in SIZES.items(): mt, mh = second_at(E); out["second vacuum at the level of voxels " + w] = one(mt, mh, math.log10(E), E)
    mh, at = level_ripple(); out["second vacuum where the measured top quark puts it, voxels a Planck length"] = one(MT, mh, at, MPL)
    put("wall", out)


def boil():
    B = 64 * math.pi ** 2 * V ** 4; known = 6 * MW ** 4 + 3 * MZ ** 4; out = {"known waves alone: top quark under, ripple under, GeV": [(known / 12) ** .25, math.sqrt(4 * known / B) * V]}
    need = B * MH ** 2 / (4 * V ** 2) - known + 12 * MT ** 4; out["unknown plain waves, fourth root of the sum of g m^4, GeV"] = need ** .25; grow = {}
    for N in (1, 2, 4, 12, 30, 100, 300, 1000):
        m = (need / N) ** .25; k = 2 * m * m / V ** 2; z = sg.go(start(), MT, max(m, 100.), 1)
        def f(t, y):
            o = sg.slope(t, list(y[:5]), 1); ka, ls, l, q = y[5], y[6], y[4], sg.F; o[4] += N * ka * ka / 2 / q; a, b, yy = y[0], y[1], y[3]
            return o + [ka * (12 * l + 4 * ka + 2 * (N + 2) * ls + 6 * yy - 4.5 * b - .9 * a) / q, (2 * ka * ka + 2 * (N + 8) * ls * ls) / q]
        t, y = math.log(m), np.array(list(z[:4]) + [0., k, 0.])
        while max(y[4:]) < 4 * math.pi and t < math.log(1e20):                                                         # steps of a hundredth of the fastest growth
            g = lambda q: np.array(f(t, q)); a1 = g(y); dt = .01 / max(abs(a1[4:] / np.maximum(y[4:], .1)).max(), .05); a2 = g(y + dt * a1 / 2); a3 = g(y + dt * a2 / 2); y = y + dt * (a1 + 2 * a2 + 2 * a3 + g(y + dt * a3)) / 6; t += dt
        grow[str(N)] = {"weight of each, GeV": m, "push on the bias": k, "past 4 pi at, GeV": math.exp(t), "powers of ten under the level at 3.5e-29 m": math.log10(SIZES["3.5e-29 m"] / math.exp(t))}
    out["kinds of unknown plain wave"] = grow
    al, x = MT ** 2 / (4 * math.pi * V ** 2), np.linspace(.2, 6, 3000); from_ = lambda s: s * math.sqrt(2 / math.pi) * (1 - s * math.exp(s * s / 2) * math.sqrt(math.pi / 2) * math.erfc(s / math.sqrt(2)))
    best = max(from_(s) for s in x); out["twelve top quarks"] = {"ripple's pull, m alpha over the ripple's weight": MT * al / MH, "needed: own estimate with one bell curve for all twelve": 1.5 / (12 * best), "needed: published": [.28, .43], "short by a factor of": [.28 / (MT * al / MH), 1.5 / (12 * best) / (MT * al / MH)]}
    put("boil", out)


def stop():
    red = MPL / math.sqrt(8 * math.pi); out = {"slide braked by the growth of space, highest start, GeV: (M_Planck^3 B^4)^(1/7) with the bumps B at 174 and 246 GeV": [(red ** 3 * b ** 4) ** (1 / 7) for b in (174.1, V)], "published, GeV": 1e8}
    out["powers of ten under the voxel's level"] = {w: math.log10(E / out[list(out)[0]][1]) for w, E in SIZES.items()}
    out["driven by the growth of space, stops at (H0 level^2)^(1/3), GeV"] = {w: (H0 * E * E) ** (1 / 3) for w, E in SIZES.items()}; put("stop", out)


if __name__ == "__main__":
    for m in (sys.argv[1:] or ["ice", "off", "wall", "boil", "stop"]): {"ice": ice, "off": off, "wall": wall, "boil": boil, "stop": stop}[m]()
