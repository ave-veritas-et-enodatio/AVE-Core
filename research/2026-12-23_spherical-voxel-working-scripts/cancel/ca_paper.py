"""Q1147, Q1148, Q1150 to Q1152 and the energy ledger: arithmetic and small matrices. Writes out/paper.json"""
import json, math, os
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__)); PI, HC, GEV = math.pi, 1.973269804e-16, 1.602176634e-10                      # GeV m; J
J_M3 = GEV / HC ** 3; LEVELS = {"3.5e-29 m": HC / 3.5e-29, "Planck length": 1.220890e19}; out = {}

# one set of the rule: four real parts Q_a, {Q_a, Q_b} = 2 (energy for a = b + movement . alpha_ab); alpha three real symmetric 4 x 4 matrices that anticommute, squares 1
s1, s2, s3, e2 = np.array([[0, 1], [1, 0]]), np.array([[0, -1j], [1j, 0]]), np.diag([1, -1]), np.eye(2); al = [np.kron(s1, e2), np.kron(s3, e2), np.kron(np.real(1j * s2), np.real(1j * s2))]
al = [a.astype(float) for a in al]; assert all(np.allclose(a, a.T) and np.allclose(al[i] @ al[j] + al[j] @ al[i], 2 * (i == j) * np.eye(4)) for i, a in enumerate(al) for j in range(3))
rng = np.random.default_rng(1148); share = lambda v, m: np.linalg.norm([v @ np.kron(np.eye(m), a) @ v for a in al]) / (v @ v)
v1 = [share(rng.normal(size=4), 1) for _ in range(20000)]; two = [share(rng.normal(size=8), 2) for _ in range(20000)]
quiet = min((np.concatenate([np.eye(4)[i], np.eye(4)[j]]) for i in range(4) for j in range(4)), key=lambda v: share(v, 2)); other = min((np.concatenate([a, b]) for a in np.vstack([np.eye(4), [[1, 0, 0, 1], [0, 1, 1, 0], [1, 0, 0, -1], [0, 1, -1, 0], [1, 1, 0, 0], [1, -1, 0, 0]]]) for b in np.vstack([np.eye(4), [[1, 0, 0, 1], [0, 1, 1, 0], [1, 0, 0, -1], [0, 1, -1, 0], [1, 1, 0, 0], [1, -1, 0, 0]]])), key=lambda v: share(v, 2))
out["share of movement in a part of the rule done twice"] = {"one set, 20,000 mixes at random, least and most": [min(v1), max(v1)], "two sets, at random, least and most": [min(two), max(two)], "two sets, a mix that carries none": [share(quiet, 2), share(other, 2)]}

# the Z's decay into electron pairs, if both halves of the electron sit in light's own family as the W does (weak label -1 for both)
sw, G, dG = .23153, 83.91, .12; ratio = 2 * (-1 + sw) ** 2 / ((-.5 + sw) ** 2 + sw ** 2)
out["Z into electron pairs"] = {"hands as measured": [-.5 + sw, sw], "both halves in light's family": -1 + sw, "times as often": ratio, "MeV": ratio * G, "measured, MeV": [G, dG], "off by, in uncertainties": (ratio - 1) * G / dG, "the same against 3 per cent for finer terms": (ratio - 1) / .03}

# ledger
MEAS = 5.25e-10 / J_M3; dig = lambda x: math.log10(x / MEAS)
led = {"measured level": {"J/m3": 5.25e-10, "GeV^4": MEAS, "root, GeV": MEAS ** .25}, "one GeV^4 in J/m3": J_M3, "bowl of the bias, J/m3": -125.13 ** 2 * 246.21964 ** 2 / 8 * J_M3}
led["digits over the measured level, weight to the fourth"] = {**{w: dig(L ** 4) for w, L in LEVELS.items()}, **{f"{m} TeV": dig((m * 1e3) ** 4) for m in (1.3, 10)}, "the bias's bowl": dig(-led["bowl of the bias, J/m3"] / J_M3)}
led["store of the broken rule, J/m3"] = {f"{m} TeV": (m * 1e3) ** 4 * J_M3 for m in (1.3, 10)}
# noise of one plain wave on four ports: mean half beat for each voxel, and what a weight m of the partner adds, 1/2 m^2 <1/beat>/2, in energy per room; room 8/(3 sqrt 3) a^3, beats in hbar c/a
import sys; sys.path.insert(0, os.path.join(HERE, "..", "bias")); from bi_lib import plain, ROOM
w = np.sqrt(plain("four ports", 48)); half, inv = float(w.mean() / 2), float((1 / w).mean())
led["one plain wave on four ports"] = {"mean half beat, hbar c/a": half, "mean of 1/beat, a/(hbar c)": inv}
for k, L in LEVELS.items():
    led["one plain wave on four ports"][k] = {"digits over the measured level": dig(half * L ** 4 / ROOM["four ports"]), "left if its partner is heavier by 1.3 TeV and nothing makes up for it, digits": dig(1300. ** 2 / 4 * inv * L ** 2 / ROOM["four ports"])}
out["ledger"] = led

# the electron's magnet: the usual estimate for the muon with all partners alike, 1.3e-9 (100 GeV/M)^2 times the ratio of the two biases, down by the square of the weights
r2 = (.51099895e-3 / .1056583755) ** 2; part = lambda M, tb: 1.3e-9 * (100 / M) ** 2 * tb * r2 / 1.00115965
out["electron's magnet, share of itself"] = {**{f"partners at 700 GeV, ratio of the two biases {t}": part(700, t) for t in (1, 10, 50)}, "partners at 1,060 GeV, ratio 50": part(1060, 50), "ratio at which 700 GeV gives 1e-14": 1e-14 / part(700, 1), "measured to": 1.3e-13}

# light's line that is nothing but its loads: with exact pairs the coil gets none
out["light's line of loads only, with exact pairs"] = {"capacitor for each neper and unit charge, over e^2": 1 / (4 * PI ** 2), "coil": 0., "light's top speed": 0.}
# digits: what is set by hand for the speeds, and what the pair pays of the bias's digits
D = json.load(open(os.path.join(HERE, "out", "digits.json"))) if os.path.exists(os.path.join(HERE, "out", "digits.json")) else None
edge = json.load(open(os.path.join(HERE, "..", "bias", "out", "audit.json"))) if os.path.exists(os.path.join(HERE, "..", "bias", "out", "audit.json")) else None
json.dump(out, open(os.path.join(HERE, "out", "paper.json"), "w"), indent=1); print(json.dumps(out, indent=1))
