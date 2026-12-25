"""Puts the saved figures together: the clocks' limits, one rail loaded alone, and the table of three ratios. Usage: su_sum.py. Writes sum.json here."""
import json, math, os
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); J = lambda n: json.load(open(os.path.join(HERE, n + ".json"))); one = os.path.join(HERE, "..", "onemed" if os.path.isdir(os.path.join(HERE, "..", "onemed")) else "onemedium")
O = lambda n: json.load(open(os.path.join(one, n + ".json"))); out = {}
OWN, BOUND, DIRECT = 5.5e-16, 9.7e-7, (2.4 + 2 * 3.0) * 1e-9                                       # own weight in v/R; clocks: the weight's limit, two errors added; the strength's direct limit, M. Filzinger and others, -2.4(3.0)e-9
f = J("field"); a = O("a_5"); d = a["what each strength does to the weight, v/R for each factor e"]; K = [math.sqrt((6 + e) ** 2 - 9) - 6 for e in (-.5, .5)]
per = d["Kv"] / K[0] + d["Kg"] / K[1]; al = per * f["the same as a change of K"]                    # what 1/137 alone does to the weight through the electron's own field, v/R for each unit of share
out["own field"] = {"weight, v/R": al, "over the electron's own": al / OWN, "1/137 may follow the level by": BOUND * OWN / al, "direct limit": DIRECT, "direct over that": DIRECT / (BOUND * OWN / al)}
lever = J("lever_5")["for each unit of share of change of the standing cost"]; Ey = 1.13e17; load = lambda E: 1 - math.sqrt(1 - (E / Ey) ** 2) if E / Ey > 1e-6 else .5 * (E / Ey) ** 2; H = 5.142e11
b = [x for A in (14, 18) for k, x in O("b_%d" % A)["share 0.48"].items() if k.startswith("share of change")]
out["one rail alone"] = {"store changes in hydrogen by": load(H), "Spec A, over the weight": lever * load(H) / OWN, "Spec A if only light's store is loaded": al * load(H) / OWN, "Spec A at 1e7 V/m": lever * load(1e7) / OWN, "Spec B in hydrogen": [min(b) * load(H), max(b) * load(H)]}
s = J("speed")["change, weight, speed over v"]; up, dn = J("hops_1e-4"), J("hops_-1e-4"); v0 = s[1][2]; x = 1 + s[1][0]; vE = (s[2][2] - s[0][2]) / 2e-4 / v0 * x; vt = (up["speed over the old v"] - dn["speed over the old v"]) / 2e-4 / v0; wE = (s[2][1] - s[0][1]) / 2e-4 * x; wt = (up["weight in v/R"] - dn["weight in v/R"]) / 2e-4
# x: the changes were counted from the cost at the balance, and the table asks for shares of the cost at hand
T = np.array([[-.5, .5, 0, 0], [-.5, -.5, vt, vE], [-al / 2, al / 2, wt, wE]]); out["table: rows 1/137, top speeds, weight; columns stiffness, store, hops, standing cost"] = T.tolist(); out["rows add up to"] = T.sum(1).tolist(); out["singular values"] = np.linalg.svd(T)[1].tolist()
json.dump(out, open(os.path.join(HERE, "sum.json"), "w"), indent=1); print(json.dumps(out, indent=1))
