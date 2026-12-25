"""What else could make the loss, and what measurement leaves room for. Lines Q926 to Q928 and what was only to be reported.

Takes the ladder's loads from out/ladder_load_S.json and out/ladder_plain_S.json, the line at the voxel's level from ../ohms/oh_ceiling.py, and the
known running from out/known.json. Looked up:
  gains    how the weights answer to the coat, section 9HE of the living document: tau 0.95, bottom 0.97, give or take 0.12, muon 1.14 +- 0.25;
  limits   Frigerio, Nardecchia, Serra, Vecchi, arXiv:1807.04279: where a strong stuff that has a share in the leptons' halves must lie at the least,
           from the electron's electric moment 38 TeV (strength 1) and 480 TeV (strength 4 pi) at 8.7e-29 e cm, from muon to electron and light 250 TeV
           (strength 4 pi) at 4.2e-13. Carried to today's limits, 4.1e-30 e cm (Roussy and others 2023) and 1.5e-13 (MEG II 2025), by the square root
           of the first and the fourth root of the second. Without something that keeps electron and muon apart and the hand of time out of it;
  weights  at the voxel's level, MeV, from the table for 1e12 GeV of Xing, Zhang, Zhou, arXiv:0712.1419;
  resistor the current through a tunnel junction behind a resistor R goes as the voltage to the power 1 + 2 R / R_K, so what joins the two sides goes
           as the power R / R_K, R_K = h / e^2 (Ingold and Nazarov; Sonin, arXiv:cond-mat/0103017).
Writes out/room.json."""
import json, math, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(HERE, "..", "ohms")]
from oh_ceiling import HOP, OPEN, lines                      # noqa: E402

read = lambda name: json.load(open(os.path.join(HERE, "out", name + ".json")))
known, LINE, SIDES = read("known"), 2 / (3 * math.pi), ("electric", "magnetic")
SPACING = {"5e-28 m": 5e-28, "3.5e-29 m": 3.5e-29, "5.5e-31 m": 5.5e-31, "1.6e-35 m": 1.616255e-35}       # the second added after the lines were worked
LOSS, COAT, N = known["asked for, nepers"], 174.1, 6
out = {}

# ---- the ladder: load by spread (Q926), and how far it may be spread (Q927)
loads = {t: {s: {k: read(f"ladder_{t}_{s}")["without the electron's own part"][k] - OPEN for k in SIDES} for s in range(4)} for t in ("load", "plain")}
rungs = lambda S: S * math.log(10) * (2 * sum(n / N for n in range(N)) + 1)
out["load of all heavy waves by spread, for a charge of one"] = loads
out["per neper, one to three decades, over 2/3pi"] = {t: {k: (v[3][k] - v[1][k]) / rungs(2) / LINE for k in SIDES} for t, v in loads.items()}


def carried(v, S, k):
    """The load at any spread: between the worked ones along a line, further on with QED's own growth."""
    if S >= 3:
        return v[3][k] + rungs(S - 3) * LINE
    n = int(S)
    return v[n][k] + (S - n) * (v[n + 1][k] - v[n][k])


def most(v, room):
    """The largest spread, in decades, at which the load of the side that fills first is all there is."""
    low, high = 0., 40.
    if max(v[0].values()) > room:
        return 0.
    for _ in range(60):
        mid = (low + high) / 2
        low, high = (mid, high) if max(carried(v, mid, k) for k in SIDES) < room else (low, mid)
    return low


# how long a row each kind asks for, if all take the electron's loss at each step
MASS = {"e": (.4909, 1.), "mu": (103.6, 1.), "tau": (1761.7, 1.), "u": (.58, 4 / 3), "c": (281., 4 / 3), "t": (86700., 4 / 3), "d": (1.34, 1 / 3), "s": (26., 1 / 3), "b": (1210., 1 / 3)}
asks = {k: math.log(1e3 * COAT / m) for k, (m, q) in MASS.items()}
light_share = sum(asks[k] * q for k, (m, q) in MASS.items()) / (8 * LOSS)
strong_share = sum(asks[k] for k in "uctdsb") / (6 * LOSS)
out["rows only as long as each weight asks"] = {"nepers by kind": asks, "light's line, against six for every kind": light_share, "strong force's line": strong_share}

for name, d in SPACING.items():
    y, w, g, light = lines(d)
    level, per = HOP / d, {"light": light / 8, "strong force": g / 3, "weak force": w / 3, "rest of the charge": y / 3}
    top = .9 * level / (4 / 3)                               # the first place's step in GeV, for an electron whose top speed is light's
    way = math.log10(top / COAT)
    row = {"level, GeV": level, "one over the strengths": {"light": light, "strong force": g, "weak force": w, "rest of the charge": y},
           "first step's level, GeV": top, "decades from there to 174 GeV": way}
    row["six a side for every kind: decades of spread at most"] = {k: {t: most(v, x) for t, v in loads.items()} for k, x in per.items()}
    row["the same all the way to 174 GeV, over light's line"] = {t: {k: carried(v, way, k) / per["light"] for k in SIDES} for t, v in loads.items()}
    row["rows as long as each weight asks: decades at most"] = {"light": {t: most(v, per["light"] / light_share) for t, v in loads.items()}, "strong force": {t: most(v, per["strong force"] / strong_share) for t, v in loads.items()}}
    # gains if the stretch ended at the coat's own level
    n = math.log(level / COAT)
    row["gain if the stretch ends at the coat"] = {k: {"gain": (x := 1 + math.log(COAT / m) / n), "misses by, in errors": (x - got) / err} for k, m, got, err in (("tau", 1.757, .95, .12), ("bottom", 2.74, .97, .12), ("muon", .1034, 1.14, .25))}
    # the exponent for other lower ends, and the room for unknown stuff
    ends = {}
    for low in (COAT, 2.6e4, 1.75e5, 2.2e6):
        L = math.log(level / low)
        gamma = LOSS / L
        ends[f"{low:g} GeV"] = {"nepers": L, "decades": L / math.log(10), "exponent": gamma, "dB a decade": 20 * gamma, "n g^2 on each half": 16 * math.pi ** 2 * gamma, "g for one partner": 4 * math.pi * gamma ** .5,
                                "over the top quark's grip": 4 * math.pi * gamma ** .5 / .9369, "resistor, ohms": gamma * 25812.807,
                                "partners for both halves of all 24 kinds at every level, at most": {"light": light / (16 * LINE * L), "strong force": g / (6 * LINE * L), "weak force": w / (6 * LINE * L), "rest of the charge": y / (6 * LINE * L)}}
    row["by lower end"] = ends
    # a contact of four waves fades by itself with the square of the level, for each half that has to pass one
    row["four-wave contacts"] = {k: {"decades": LOSS / x / math.log(10), "binds at, GeV": level * math.exp(-LOSS / x), "voxel's level over it": math.exp(LOSS / x)} for k, x in (("one half", 2), ("both halves", 4))}
    out[name] = row
out["limits carried to today, TeV"] = {"electric moment, strength 1": 38 * (8.7e-29 / 4.1e-30) ** .5, "electric moment, strength 4 pi": 480 * (8.7e-29 / 4.1e-30) ** .5, "muon to electron and light, strength 4 pi": 250 * (4.2e-13 / 1.5e-13) ** .25,
                                       "muon to electron and light, strength 1": 10 / .25 ** .5 * (4.2e-13 / 1.5e-13) ** .25}
out["light's 377 ohms on such a junction"] = {"exponent": 376.730 / 25812.807, "dB a decade": 20 * 376.730 / 25812.807}
print(json.dumps(out, indent=1))
json.dump(out, open(os.path.join(HERE, "out", "room.json"), "w"), indent=1)
