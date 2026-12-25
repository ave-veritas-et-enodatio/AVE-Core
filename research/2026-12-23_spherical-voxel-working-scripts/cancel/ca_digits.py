"""Q1140 and Q1141. What partners of a given weight leave of the noise's push on the bias, over the bias's own setting (88.5 GeV)^2, and how heavy the plain form wants them.

Growth of the strengths and weights one step deep with all known kinds and their partners (standard; the electron's and the light quarks' grips left out). t = ln(scale). Weights in GeV.
A strength g1^2 is 5/3 of the plain one. Below the partners' weight the growth law of stuff/st_growth.py.
First way: the law in steps. (a) The top quark's two partners weigh M at the scale M, with mixing or without. Followed up to the level where the rule breaks, that gives what they start with there. Followed down again with no push on the bias of its own at the start, the push that they leave at M is what comes back:
a push set by hand at the start has to cancel it to 1 part in (what comes back / setting).
(b) The gluon's partner weighs M3 at the scale M3, everything else starts at nought at the level where the rule breaks and is followed down.
Second way: the closed formulas for a short stretch, 3 y^2/(8 pi^2) (2 M^2 + A^2) ln and (1/pi^2) y^2 (a_s/pi) M3^2 ln^2 (both follow from the law by hand), with every strength held at its value at the partner's weight."""
import json, math, os, sys
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq

HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "..", "stuff"))
import st_growth as sg

PI, F, HC = math.pi, 16 * math.pi ** 2, 1.973269804e-16
LEVEL = {"100 TeV": 1e5, "3.5e-29 m": HC / 3.5e-29, "Planck length": 1.220890e19}; SET = sg.MH ** 2 / 2                 # GeV^2, the bias's setting


def law(t, z):
    """g1^2, g2^2, g3^2, y^2, then the squared weights of the left and the right partner of the top quark, the push on the bias's square, and the mixing A; the gluon's partner's weight goes as g3^2."""
    a, b, c, y, q, u, h, A, r = z; M3 = r * c; X = h + q + u + A * A
    return [2 / F * v for v in (33 / 5 * a * a, b * b, -3 * c * c, y * (6 * y - 16 / 3 * c - 3 * b - 13 / 15 * a), y * X - 16 / 3 * c * M3 ** 2, 2 * y * X - 16 / 3 * c * M3 ** 2, 3 * y * X, 6 * y * A + 16 / 3 * c * M3, 0.)]


def strengths(M, **k): return list(sg.go(sg.start(**k), k.get("mt", sg.MT), M)[:4])


def steps(z, m0, m1):
    s = solve_ivp(law, (math.log(m0), math.log(m1)), z, rtol=1e-10, atol=1e-12, method="LSODA"); assert s.success; return s.y[:, -1]


def top(M, L, mix=0.):
    """What comes back at the partners' weight M, over the setting; the rule breaks at the level L, the mixing is mix times M."""
    z = steps(strengths(M) + [M * M, M * M, 0., mix * M, 0.], M, L); z[6] = 0.; return abs(steps(z, L, M)[6]) / SET


def top_short(M, L, mix=0.): return 3 * strengths(M)[3] / (8 * PI ** 2) * (2 + mix ** 2) * M * M * math.log(L / M) / SET


def gluon(M3, L):
    """The same from the gluon's partner alone, and the weight it then gives the top quark's partners."""
    s = strengths(M3); up = steps(s + [0.] * 5, M3, L); low = steps(list(up[:4]) + [0., 0., 0., 0., M3 / s[2]], L, M3); return abs(low[6]) / SET, math.sqrt(low[4]), math.sqrt(low[5])


def gluon_short(M3, L): s = strengths(M3); return s[3] / PI ** 2 * s[2] / (4 * PI ** 2) * M3 ** 2 * math.log(L / M3) ** 2 / SET


def plain(**k):
    """Weight at which the ripple's self-push, grown up from what is measured, has come down to the rule's own number (g^2 + g'^2)/8, the most that the plain form allows."""
    f = lambda x: (lambda s: s[4] - (s[1] + .6 * s[0]) / 8)(sg.go(sg.start(**k), k.get("mt", sg.MT), math.exp(x))); return math.exp(brentq(f, math.log(500), math.log(1e9)))


if __name__ == "__main__":
    out = {"setting, GeV^2": SET, "its root": math.sqrt(SET)}; r = {}
    for w, L in LEVEL.items():
        g = gluon(2400, L); r[w] = {"nepers from 1.3 TeV": math.log(L / 1300), "top quark's partners at 1.3 TeV": top(1300, L), "closed formula": top_short(1300, L), "gluon's partner at 2.4 TeV": g[0], "gluon's, closed formula": gluon_short(2400, L), "it gives the top quark's partners, GeV": g[1:]}
        r[w]["digits that come back"] = [math.log10(min(r[w]["top quark's partners at 1.3 TeV"], g[0])), math.log10(max(r[w]["top quark's partners at 1.3 TeV"], g[0]))]
    out["what colliders leave"] = r
    cases = {"as measured": {}, "top 172.28": {"mt": 172.28}, "top 172.86": {"mt": 172.86}, "strong push 0.1171": {"a3": .1171}, "strong push 0.1189": {"a3": .1189}, "top 171.5, strong push 0.1189": {"mt": 171.5, "a3": .1189}, "top 173.4, strong push 0.1171": {"mt": 173.4, "a3": .1171}}
    out["plain form: partners' weight, GeV"] = p = {w: plain(**k) for w, k in cases.items()}; M = p["as measured"]
    out["plain form: what comes back"] = {f"partners at {m:.3g} GeV": {w: {"in steps": top(m, L), "closed formula": top_short(m, L)} for w, L in LEVEL.items() if L > 3 * m} for m in (1e4, min(p.values()), M, max(p.values()))}
    out["strongest mixing: what comes back"] = {f"partners at {m} GeV": {w: {"in steps": top(m, L, 6 ** .5), "closed formula": top_short(m, L, 6 ** .5)} for w, L in LEVEL.items()} for m in (1300, 1700, 2100)}
    # a partner that only looks alike: the push of a top quark's wave on four ports at the bias, over the setting, and the match it would take. Per voxel -c h^2 with h = y phi/sqrt 2; V = -setting phi^2/2
    N = json.load(open(os.path.join(HERE, "out", "net_bias.json"))); room = 8 / (3 * 3 ** .5); la = {}
    for w in ("3.5e-29 m", "Planck length"):
        y2 = sg.up(LEVEL[w])[3]; la[w] = {}
        for k, v in N.items():
            push = 3 * y2 * v["push of one electron-like wave on the bias, per voxel, over h^2"] / room * LEVEL[w] ** 2 / SET; la[w][k] = {"push over setting": push, "digits, hop off": math.log10(push * abs(v["comes back per share d: hop off"])), "digits, grip off": math.log10(push * v["grip off"])}
    out["a partner that only looks alike"] = la
    x = np.geomspace(300, 3e5, 60); out["for the picture"] = {"weight, GeV": x.tolist(), **{w: [top(m, L) if L > 1.5 * m else None for m in x] for w, L in LEVEL.items()}, **{w + ", strongest mixing": [top(m, L, 6 ** .5) if L > 1.5 * m else None for m in x] for w, L in LEVEL.items()}}
    json.dump(out, open(os.path.join(HERE, "out", "digits.json"), "w"), indent=1); print(json.dumps({k: v for k, v in out.items() if "picture" not in k}, indent=1))
