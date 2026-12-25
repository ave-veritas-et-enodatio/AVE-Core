"""Second ways, and what was only to be reported. Writes out/check.json.
1. The known forces' share in a grip from my own first-order running (section 9DN's code) in place of the published table; and without the part that the top quark's sea takes from the bias itself, which a bias that is no plain wave need not have.
2. A push that stands just short of a tipping point: the trim from a growth law worked in steps, against 2 pi^2/L^3.
3. Q1122: how far the push's own noise moves the store of its loads, and how closely it has to be set again.
4. Halves that go over into states of three loads: the dimension that such a state would need.
5. The push's strength and its trim at the three sizes, with the counting corrected."""
import json, math, os, sys
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq

HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(HERE, "out"); sys.path.insert(0, os.path.join(HERE, "..", "running"))
import ru_known as rk
from fa_grips import *


def known(level, top_sea=True):
    """Change of a plain grip from 1,000 GeV up to `level`, dB, for a lepton, an up kind, a down kind and the top quark."""
    x = rk.carry(list(rk.AT.values()) + [2.8e-6], rk.START, 1e3).y[:, -1]
    def f(t, z):
        a, b, c, yt, yb, yl, y = z[:7]; d = rk.slopes(t, z[:7]); T = 3 * yt ** 2 + 3 * yb ** 2 + yl ** 2 if top_sea else 0.; w = 9 / 4 * b * b; s = 8 * c * c
        own = 1.5 * (yt ** 2 - yb ** 2) if top_sea else 0.
        return np.concatenate([d, np.array([T - w - 15 / 4 * a * a, T - s - w - 17 / 12 * a * a, T - s - w - 5 / 12 * a * a, own + T - s - w - 17 / 12 * a * a]) / rk.LOOP])
    return dict(zip(("lepton", "up kind", "down kind", "top"), (20 / math.log(10) * solve_ivp(f, (math.log(1e3), math.log(level)), np.concatenate([x, np.zeros(4)]), rtol=1e-9, atol=1e-13).y[7:, -1]).tolist()))


KIND = {"electron": "lepton", "muon": "lepton", "tau": "lepton", "up": "up kind", "charm": "up kind", "down": "down kind", "strange": "down kind", "bottom": "down kind", "top": "top"}


def tipping(L):
    """dg/dt = -(x + (g - 1)^2) from g = 0 on, with x such that g runs away after L nepers. By how much of itself may the number that sits at the tipping point (one) be off, so that the end moves by a factor of e? The rates near the point are counted in units of the point's own number."""
    def far(x):
        e = lambda t, g: g[0] - 1e4
        e.terminal = True; r = solve_ivp(lambda t, g: x + (g - 1) ** 2, (0, 6 * L), [0.], rtol=1e-10, atol=1e-12, events=e); return float(r.t[-1])
    x = brentq(lambda x: far(x) - L, .3 * (math.pi / L) ** 2, 3 * (math.pi / L) ** 2, xtol=1e-14); y = brentq(lambda y: far(y) - L + 1, x, 9 * x, xtol=1e-14); return y - x


if __name__ == "__main__":
    out = {}; g = json.load(open(os.path.join(OUT, "grips.json"))); a = json.load(open(os.path.join(HERE, "..", "bias", "out", "audit.json"))); net = json.load(open(os.path.join(OUT, "net_store.json")))
    rows = {}
    for w, d in SIZES.items():
        E = HC / d; full, bare = known(E), known(E, False); far_full, far_bare = known(FAR), known(FAR, False); near, far = (g["what a small bias costs"][w][x]["in all, dB"] for x in ("near", "far")); r = {}
        for k, c in KIND.items():
            g1 = grip(k, 1e3); r[k] = {"known forces, dB, table and own": [grip(k, E) - g1, full[c]], "without the top quark's sea": bare[c], "short by, dB, most generous case: table, own, without the top quark's sea": [g1 + x + far - STRONG for x in (grip(k, E) - g1, full[c], bare[c])], "start needed, dB, plain case: table, own, without the top quark's sea": [g1 + x + near for x in (grip(k, E) - g1, full[c], bare[c])]}
        rows[w] = r
    out["who fits, with the known forces worked another way"] = rows
    out["trim at a tipping point, 1 in: in steps, 2 pi^2/L^3"] = {w: {x: [1 / tipping(L), L ** 3 / (2 * math.pi ** 2)] for x, L in (("near", math.log(HC / d / NEAR)), ("far", math.log(HC / d / FAR)))} for w, d in SIZES.items()}
    per = net["four ports, hops per g^2 C_F"]; store = {}
    for w, d in SIZES.items():
        s = {"by the published string pull": json.load(open(os.path.join(HERE, "..", "bias", "out", "pull.json")))["a push that feeds itself, " + w]["for a coat of its own at 1,067 GeV"]["strength g^2/4pi"], "usual counting": a["strength g^2/4pi at the voxel, usual counting, two kinds of load, 1,067 GeV"][w]}
        store[w] = {k: {"strength": x, "store moves by, hops": per * .75 * 4 * math.pi * x, "that is, GeV": per * .75 * 4 * math.pi * x * .75 * HC / d, "to be set again to 1 part in, for loads no heavier than 1,067 and 13,408 GeV": [per * .75 * 4 * math.pi * x * .75 * HC / d / y for y in (NEAR, FAR)]} for k, x in s.items()}
    out["the loads' store"] = store
    out["a state of three loads would need the dimension (both halves alike; from strength one, near end, to strength 4 pi on each half, far end)"] = {w: {k: [2.5 - grip(k, HC / d) / math.log10(HC / d / NEAR) / 40, 2.5 + (2 * STRONG - grip(k, HC / d)) / math.log10(HC / d / FAR) / 40] for k in WEIGHTS} for w, d in SIZES.items()}
    out["fastest fade that still lets a grip start at the voxel, dB a decade: strength one and near end, strength 4 pi and far end"] = {w: {k: [-grip(k, HC / d) / math.log10(HC / d / NEAR), (STRONG - grip(k, HC / d)) / math.log10(HC / d / FAR)] for k in WEIGHTS} for w, d in SIZES.items()}
    print(json.dumps(out, indent=1)); json.dump(out, open(os.path.join(OUT, "check.json"), "w"), indent=1)
