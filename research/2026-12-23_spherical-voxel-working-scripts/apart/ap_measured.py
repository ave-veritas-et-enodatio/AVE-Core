"""Q756 to Q758. What has been measured up close: electrons, muons and taus at LEP2 (which halves push on which), quarks there (how often hadrons are made), and neutrinos on electrons.
Usage: ap_measured.py     The table and the count are in ap_count.py."""
import json, math
import numpy as np
from ap_count import MW, MZ, TABLE, hadrons, lean, pushes, ratio, unlike

r = {"by the count": {E: {"unlike over like": unlike(pushes("lepton", E)), "lean": lean(unlike(pushes("lepton", E))), "hadrons over muon pairs": hadrons(E), "with whole thirds on points": hadrons(E, True)} for E in TABLE}}


def mean(rows):
    """Weighted mean of (value, error), its error and the scatter."""
    v, e = np.array(rows).T; w = 1 / e ** 2; m = (w * v).sum() / w.sum(); return float(m), float(w.sum() ** -.5), float((((v - m) / e) ** 2).sum())


# ---- Q756 ----
leans = [(E, t[k][0], math.hypot(t[k][1], t[k][2])) for E, t in TABLE.items() for k in (2, 4)]
m, e, _ = mean([(A, d) for _, A, d in leans]); w = np.array([1 / d ** 2 for *_, d in leans]); expected = float((w * [lean(unlike(pushes("lepton", E))) for E, *_ in leans]).sum() / w.sum())
less, err, chi = mean([(A - lean(unlike(pushes("lepton", E))), d) for E, A, d in leans])
r["Q756"] = {"asymmetries": len(leans), "mean lean, measured": [m, e], "by the count, same weights": expected, "measured less count, in errors": less / err, "scatter about the count, for 13 to spare": chi,
             "unlike over like, from the measured mean and one error each way": [ratio(m), ratio(m + e), ratio(m - e)], "by the count at the mean lean": ratio(expected), "whole charges on points: lean 0, out by errors": m / e,
             "if all systematic errors go one way, error of the mean": math.hypot(float((w * [t[k][1] ** 2 for t in TABLE.values() for k in (2, 4)]).sum()) ** .5 * 0 + float((w ** 2 * [t[k][1] ** 2 for t in TABLE.values() for k in (2, 4)]).sum() ** .5 / w.sum()), float((w * [t[k][2] for t in TABLE.values() for k in (2, 4)]).sum() / w.sum()))}
span = [unlike(pushes("lepton", E)) for E in TABLE]
r["Q756"]["by the count, least and most"] = [min(span), max(span)]
r["Q756 holds"] = bool(.36 <= min(span) and max(span) <= .40 and abs(less / err) <= 2)

# ---- Q757 ----
rows = []
for E, (h, mu, _, tau, _) in TABLE.items():
    lep, dlep, _ = mean([(mu[0], math.hypot(*mu[1:3])), (tau[0], math.hypot(*tau[1:3]))]); q = h[0] / lep; rows.append((E, q, q * math.hypot(math.hypot(*h[1:3]) / h[0], dlep / lep)))
m, e, _ = mean([(q, d) for _, q, d in rows]); w = np.array([1 / d ** 2 for *_, d in rows]); ex = float((w * [hadrons(E) for E, *_ in rows]).sum() / w.sum()); less, err, chi = mean([(q / hadrons(E), d / hadrons(E)) for E, q, d in rows])
theory = {E: t[0][3] / t[1][3] for E, t in TABLE.items()}; span = [hadrons(E) for E in TABLE]; bare = [hadrons(E, True) for E in TABLE]
r["Q757"] = {"measured at each energy": {E: [q, d] for E, q, d in rows}, "mean, measured": [m, e], "by the count, same weights": ex, "measured over count": [less, err], "scatter, for 6 to spare": chi, "by the count, least and most": [min(span), max(span)],
             "whole thirds on points": [min(bare), max(bare)], "the standard theory's own rates, hadrons over muons": theory, "out from whole thirds on points, errors": (m - np.mean(bare)) / e}
r["Q757 holds"] = bool(6.5 <= min(span) and max(span) <= 7.1 and abs(less - 1) <= .03)

# ---- Q758 ----
GF, ALPHA, ALPHA_Z = 1.1663788e-5, 1 / 137.035999, 1 / 127.951
point = 1 - MW ** 2 / MZ ** 2
look = {}
for name, (gv, dv, ga, da) in {"all experiments": (-.045, .016, -.507, .015), "the largest one (CHARM II)": (-.035, .017, -.503, .017)}.items():
    gr, d = (gv - ga) / 2, math.hypot(dv, da) / 2
    look[name] = {"push on the right half, g_R": [gr, d], "on the neutrino's point, units: from the weights": [.5 * gr / point, .5 * d / point],
                  "from the muon's life, light's strength far out": [2 * math.sqrt(2) * GF * MW ** 2 * gr / (4 * math.pi * ALPHA), 2 * math.sqrt(2) * GF * MW ** 2 * d / (4 * math.pi * ALPHA)],
                  "and light's strength up close": [2 * math.sqrt(2) * GF * MW ** 2 * gr / (4 * math.pi * ALPHA_Z), 2 * math.sqrt(2) * GF * MW ** 2 * d / (4 * math.pi * ALPHA_Z)],
                  "out from an empty neutrino, errors": gr / d}
r["Q758"] = look; q, d = look["all experiments"]["on the neutrino's point, units: from the weights"]
r["Q758 holds"] = bool(abs(q - .52) < .015 and abs(d - .03) < .01 and abs(q - .5) < d)
json.dump(r, open("measured.json", "w"), indent=1); print(json.dumps(r, indent=1))
