"""Q1149. If the full rule came by itself at long waves: how fast does a mismatch of two top speeds die away between the voxel's level and 1 TeV?

One step deep in each push, first order in the mismatch, weights left out. Speeds: c for the electron's kind, v for light's.
Light's part: a charged wave of speed c adds e^2/(6 pi^2 c) to light's capacitor and e^2 c/(6 pi^2) to its coil for each neper (a plain charged wave a quarter), so v moves towards c.
The electron's part: the log of its self-push with light of speed v, worked here as an average over the four directions; the partners add a loop of light's partner (speed v) and the electron's plain partner (speed c), pull sqrt 2 e.
Then all known kinds and all three pushes with their growth, without and with partners. Start: every matter wave is off by the same share against every wave of light's kind. Writes out/drift.json"""
import json, math, os, sys
import numpy as np
from scipy.integrate import quad, solve_ivp

HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "..", "stuff"))
import st_growth as sg

PI, HC = math.pi, 1.973269804e-16


def mean(f): return quad(lambda a: 2 / PI * math.sin(a) ** 2 * f(math.cos(a), math.sin(a)), 0, PI, epsabs=1e-13)[0] / (8 * PI ** 2)        # over directions; q4 = cos, |q| = sin; for each neper


def self_push(c, v):
    """d(speed of the electron)/c for each neper that is taken in, over e^2: from light, and from light's partner with the plain partner."""
    F = lambda t, q: t * t + c * c * q * q; L = lambda t, q: t * t + v * v * q * q
    a4 = mean(lambda t, q: -(v * v - 3 * c * c) * 2 * t * t / (F(t, q) * L(t, q) ** 2)); b = mean(lambda t, q: (v * v + c * c) * 2 * v * v * q * q / 3 / (F(t, q) * L(t, q) ** 2))
    p4 = mean(lambda t, q: 2 * 2 * t * t / (L(t, q) * F(t, q) ** 2)); s = mean(lambda t, q: 2 * 2 * v * c * q * q / 3 / (L(t, q) * F(t, q) ** 2))
    return b - a4, s - p4


def rates(d=1e-4):
    g, p = ((np.array(self_push(1 + d, 1.)) - np.array(self_push(1 - d, 1.))) / (2 * d)); return -g * 6 * PI ** 2, -p * 6 * PI ** 2                      # in units of e^2/(6 pi^2)


# kinds of matter waves of one family: colors, weak doublet or not, hypercharge; then the coat's four numbers
KINDS = {"left quarks": (3, 2, 1 / 6), "up right": (3, 1, 2 / 3), "down right": (3, 1, -1 / 3), "left leptons": (1, 2, -1 / 2), "electron right": (1, 1, -1.)}


def follow(mu, partners, only_charge=False):
    """Share of the mismatch between the electron (both halves alike) and light that is left at 1 TeV."""
    light, kin = rates(); n = list(KINDS); one = light + (kin if partners else 0); load = 1.5 if partners else 1.; b = np.array([33 / 5, 1, -3]) if partners else np.array([41 / 10, -19 / 6, -7])
    g0 = np.array(sg.go(sg.start(), sg.MT, 1e3)[:3]); g = lambda t: 1 / (1 / g0 - b * t / (8 * PI ** 2))                                                       # g1^2 (5/3 of the plain one), g2^2, g3^2 at t nepers over 1 TeV
    def f(t, z):
        G = g(t); G = np.array([.6 * G[0], G[1], G[2]]); cf, ca = z[:5], z[5:]; d = np.zeros(8)
        if only_charge:                                                                                                                                         # one charge only, light = the last three alike
            e2 = G[0] * G[1] / (G[0] + G[1]); Q2 = 8 * load; return np.concatenate([np.full(5, one * e2 / (6 * PI ** 2) * (cf[4] - ca[0])), np.full(3, Q2 * e2 / (6 * PI ** 2) * (ca[0] - cf[4]))])
        for i, k in enumerate(n):
            C, D, Y = KINDS[k]; cas = np.array([Y * Y, .75 if D == 2 else 0., 4 / 3 if C == 3 else 0.]); d[i] = one / (6 * PI ** 2) * (G * cas * (cf[i] - ca)).sum()
            T = np.array([C * D * Y * Y, C / 2 if D == 2 else 0., D / 2 if C == 3 else 0.]); d[5:] += 3 * load * G * T / (12 * PI ** 2) * (ca - cf[i])
        return d
    s = solve_ivp(f, (math.log(mu / 1e3), 0), [1.] * 5 + [0.] * 3, rtol=1e-9, atol=1e-12); z = s.y[:, -1]; G = g(0.); gy, g2 = .6 * G[0], G[1]; ph = (g2 * z[5] + gy * z[6]) / (g2 + gy)      # light is mostly the first kind
    return float((z[3] + z[4]) / 2 - ph)


if __name__ == "__main__":
    a, b = rates(); out = {"electron's part, in e^2/(6 pi^2) for each neper: with light, with light's partner": [a, b], "light's part for each unit of charge squared": 1., "with partners": 1.5, "check: self-push at equal speeds": self_push(1., 1.)}
    for w, L in (("3.5e-29 m", HC / 3.5e-29), ("Planck length", 1.220890e19)):
        out[w] = {"nepers down to 1 TeV": math.log(L / 1e3), **{k: follow(L, p, q) for k, p, q in (("charge alone, known kinds", False, True), ("charge alone, with partners", True, True), ("all three pushes, known kinds", False, False), ("all three pushes, with partners", True, False))}}
        left = [v for k, v in out[w].items() if "nepers" not in k]; out[w]["digits saved, from and to"] = [-math.log10(max(left)), -math.log10(min(left))]
    json.dump(out, open(os.path.join(HERE, "out", "drift.json"), "w"), indent=1); print(json.dumps(out, indent=1))
