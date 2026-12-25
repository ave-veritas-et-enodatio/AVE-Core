"""Added after the nine lines were worked. (a) The LEP2 numbers put as a charge: how much of a unit the right half of one lepton finds on the left half of another. (b) How hard each half of an electron pushes on
itself at the largest voxel allowed. (c) How hot the vacuum must be for its coat to melt. (d) What really runs over the ties, when the first net is not held at nought.
Usage: ap_after.py     Reads measured.json; strengths at 91.19 GeV as in ../cable/ca_strengths.py."""
import json, math
import numpy as np
from ap_count import MW, MZ, S2, TABLE, lean, pushes, unlike

r = {}
# ---- (a) in a flash the momentum squared counts with the other sign: found = share + label m_W^2/(m_W^2 - s) ----
rows = []
for E, (_, mu, amu, tau, atau) in TABLE.items():
    s = E * E; whole = (s - MW ** 2) / (s - MZ ** 2) / (1 - S2)                                             # the first net's push between two whole units, over light's
    p = pushes("lepton", E); half = abs(p[2]) / whole; best = math.sqrt((abs(p[2]) ** 2 + abs(p[3]) ** 2) / 2) / whole
    for rate, A in ((mu, amu), (tau, atau)):
        a, da = A[0], math.hypot(*A[1:3]); q, dq = rate[0] / mu[3], math.hypot(*rate[1:3]) / mu[3]          # over the standard theory's rate, which holds what the beams radiate
        level = q * (1 - 4 * a / 3) / (1 - 4 * lean(unlike(p)) / 3); rows.append((E, best * math.sqrt(level), best * math.sqrt(level) / 2 * math.hypot(dq / q, 4 * da / 3 / (1 - 4 * a / 3)), best, half))
v, e = np.array([x[1] for x in rows]), np.array([x[2] for x in rows]); w = 1 / e ** 2; m, d = float((w * v).sum() / w.sum()), float(w.sum() ** -.5); ex = float((w * [x[3] for x in rows]).sum() / w.sum())
law = {E: -.5 - .5 * MW ** 2 / (MW ** 2 - E * E) for E in TABLE}
r["the right half of one finds on the left half of another, or the other way round"] = {"measured, of a unit": [m, d], "by the count": ex, "a point and a cloud, by the formula": law, "a whole unit is out by, errors": (1 - m) / d, "scatter, 13 to spare": float((w * (v - [x[3] for x in rows]) ** 2).sum() - (m - ex) ** 2 / d ** 2)}

# ---- (b) ----
t = math.log(1.973269804e-16 / 5e-28 / 91.1876); label = 1 / (127.951 * .23122 + 19 / 6 / (2 * math.pi) * t); share = 1 / (127.951 * (1 - .23122) - 41 / 6 / (2 * math.pi) * t)
left, right = share / 4 + 3 / 4 * label, share
r["push of each half on itself at 5e-28 m, over a unit's with light's strength there"] = {"one over the strengths: share, label": [1 / share, 1 / label], "left half": left * (1 / share + 1 / label), "right half": right * (1 / share + 1 / label), "left over right": left / right}

# ---- (c) ----
r["the coat melts at, kelvin"] = 159.5 / 8.617333e-14

# ---- (d) with stiffness cos^2 for the first net and sin^2 for the second, as the W and the Z weigh: by formula, and on two even nets, both held at nought on the outer faces ----
C2 = (MW / MZ) ** 2; feeds = {"left half of an electron": (-.5, -.5), "right half": (-1., 0.), "left half of a neutrino": (-.5, .5)}


def ties(i1, i2, n=51, reach=1.5, out=18):
    """Current over the ties within `out` contacts of the feed. The two nets part over `reach` contacts, the Z's reach."""
    tie = C2 * (1 - C2) / reach ** 2; shape = (2, n, n, n); inner = np.zeros(shape); inner[:, 1:-1, 1:-1, 1:-1] = 1; k = np.array([C2, 1 - C2])[:, None, None, None]
    def leave(v):
        v = inner * v; out = 6 * v
        for a in (1, 2, 3): out -= np.roll(v, 1, a) + np.roll(v, -1, a)
        gap = tie * (v[0] - v[1]); return inner * (k * out + np.stack([gap, -gap]))
    s = np.zeros(shape); s[:, n // 2, n // 2, n // 2] = i1, i2; x = np.zeros(shape); res = s.copy(); p = s.copy(); rr = (res ** 2).sum()
    while rr > 1e-20: q = leave(p); al = rr / (p * q).sum(); x += al * p; res -= al * q; new = (res ** 2).sum(); p = res + new / rr * p; rr = new
    d = np.sqrt(((np.indices((n, n, n)) - n // 2) ** 2).sum(0)); return float((tie * (x[1] - x[0]))[d <= out].sum())


r["what really runs over the ties near the end, units: by formula, and on nets"] = {k: [C2 * i2 - (1 - C2) * i1, ties(i1, i2)] for k, (i1, i2) in feeds.items()}
json.dump(r, open("after.json", "w"), indent=1); print(json.dumps(r, indent=1))
