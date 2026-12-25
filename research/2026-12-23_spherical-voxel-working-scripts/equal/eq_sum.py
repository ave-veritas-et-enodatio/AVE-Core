"""Draws the figures of the step together. Usage: eq_sum.py. Reads the saved figures here; writes sum.json here. The spread of lines on a contact is added after the lines were fixed."""
import json, math, os, itertools
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); import sys; sys.path[:0] = [HERE]
from eq_work import net, rings
J = lambda n: json.load(open(os.path.join(HERE, n + ".json"))); out = {}
s = {R: J("speed_%d" % R)["top speed over v"][0] for R in (5, 6, 7)}; x = np.array([1 / R ** 2 for R in s]); y = np.array(list(s.values())); b, a = np.polyfit(x, y, 1)
last = y[2] - x[2] * (y[2] - y[1]) / (x[2] - x[1]); out["top speeds over v"] = s; out["carried on to fine grains"] = {"line through all three": float(a), "through the last two": float(last), "through the first two": float(y[1] - x[1] * (y[1] - y[0]) / (x[1] - x[0]))}
def share(keep, side, m): 
    f = [f for f in os.listdir(HERE) if f.startswith("sea_%s_%s_%s_" % (keep, side, m)) and f.count("_") == 5]; r = json.load(open(os.path.join(HERE, sorted(f)[-1]))); return r["store share"], r["stiffness share"]
costs = [".5", ".25", ".125", ".0625", ".03125", ".015625"]; T = {m: {side: share("short", side, m) for side in ("voxels", "gaps")} for m in costs}; out["shares of the sea, store and stiffness"] = T; out["all 24 ways"] = {side: share("full", side, ".5") for side in ("voxels", "gaps")}
mean = [[(T[m]["voxels"][i] + T[m]["gaps"][i]) / 2 for m in costs] for i in (0, 1)]; out["growth for each halving, mean of the two sides"] = [np.diff(m).tolist() for m in mean]; out["textbook"] = 2 / (3 * math.pi) * math.log(2)
out["growth for each halving, each side"] = {side: [np.diff([T[m][side][i] for m in costs]).tolist() for i in (0, 1)] for side in ("voxels", "gaps")}
K = max(v[1] for v in out["all 24 ways"].values()); need = lambda u, sea: ((137.036 - sea) * u - K * (sea > 0)) / (4 * math.pi * 3)
out["stiffness needed over D"] = {"%s, u = %.3f" % (n, u): [need(u, 7.7), need(u, 0.)] for n, u in (("7 grains", y[2]), ("fine grains", float(a)), ("fine grains, two thirds", 2 / 3))}
out["one over the strength if the stiffness were D itself, own part only"] = {"%.3f" % u: 12 * math.pi / u for u in (y[2], float(a), 2 / 3)}
sp = {}
for name in ("cubic", "four-port", "three-port"):                                                # zero-point spread of the number of lines on a contact, small swings
    a0, P, C, n = net(name); Q = rings(P, C, n); N = 14; tot = 0.
    for k in itertools.product((np.arange(N) + .5) * 2 * math.pi / N, repeat=3):
        Rg = np.zeros((len(C), len(Q)), complex)
        for q, way in enumerate(Q):
            for c, h, u in way: Rg[c, q] += u * np.exp(-1j * np.dot(k, h))
        tot += np.sqrt(np.clip(np.linalg.eigvalsh(Rg @ Rg.conj().T), 0, None)).mean()
    sp[name] = {"mean square of lines on a contact over sqrt(J/U)": tot / N ** 3 / 2, "root mean square at 1/137": math.sqrt(tot / N ** 3 / 2 * 137.036 / (4 * math.pi)), "the same at 1/10": math.sqrt(tot / N ** 3 / 2 * 10 / (4 * math.pi))}
out["spread of lines on a contact"] = sp; json.dump(out, open(os.path.join(HERE, "sum.json"), "w"), indent=1); print(json.dumps(out, indent=0))
