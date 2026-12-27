"""Energy at the first pair, the offset a pushed voxel makes of its own, and what a deep offset leaves of both seen from far away. Lines Q2547, Q2551, Q2552. Sums only, from the numbers of the other scripts.
usage: kn_ledger.py"""
import glob
import json
import os

import numpy as np
from scipy.interpolate import PchipInterpolator

HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(HERE, "out"); HBARC, PLANCK = 1.054571817e-34 * 299792458., 1.616255e-35
get = lambda n: json.load(open(os.path.join(OUT, n)))
WIDE = 1.1547005                                                                                               # a voxel's width over the way between neighbors, four ports
ROUND = (3 / 4 / np.pi) ** (1 / 3)                                                                             # radius of a ball of one voxel's room, in widths

if __name__ == "__main__":
    out = []
    def say(t): out.append(t); print(t)
    a, b, k = get("curve_one_1.39.json"), get("curve_one_1.json"), get("kelvin.json")["0.812/59"]; shares = 114.17 / (4 * np.pi * .0368 * 8 / 3)
    rows = [("four ports, tied 1.39", a["charges"], a["energy"] / 1.8533 * WIDE, a["one"][1] / 1.8533 * WIDE), ("four ports, tied 1", b["charges"], b["energy"] / (4 / 3) * WIDE, b["one"][1] / (4 / 3) * WIDE), ("Kelvin's foam, walls held", k[0] * shares, k[3] * shares, None)]
    for name, q, e, one in rows:
        rim, mid = e / ROUND, 1.5 * e / ROUND
        say("%-26s first pair at %.1f charges, %.1f beats: %.0f J at a width of 3.5e-29 m, %.3g J at 8.9e-31 m%s" % (name, q, e, e * HBARC / 3.5e-29, e * HBARC / 8.9e-31, "" if one is None else "; the first charge %.4f beats, %.1f J at 3.5e-29 m" % (one, one * HBARC / 3.5e-29)))
        say("%-26s its own offset: %.0f times (Planck length over width) squared on the rim, %.0f in the middle; %.1e and %.1e at 8.9e-31 m; one half at %.1f and %.1f Planck lengths" % ("", rim, mid, *(x * (PLANCK / 8.9e-31) ** 2 for x in (rim, mid)), (2 * rim) ** .5, (2 * mid) ** .5))
    say("seen from far away, energy and voltage at an offset of 0.17: %.4f of what they are there; at 0.4: %.4f; at 0.5: %.4f" % tuple(np.sqrt(1 - 2 * u) for u in (.17, .4, .5)))
    say("walls free, foam circuit, beats: law | first pair at so many charges, and there: field, wall law, light's noise, share outside the field | at 60 charges: the push summed over the charge against what is stored | left when let go")
    for f in sorted(glob.glob(OUT + "/walls_*.json")):
        r = json.load(open(f)); n = os.path.basename(f)[6:-5]; up = r[:[z["Q"] for z in r].index(max(z["Q"] for z in r)) + 1]; q = np.array([z["Q"] for z in up], float); pair = get("loads_%s.json" % n)[0]["charges"]
        if n == "spring6.25":
            pin = get("walls2_pin_spring6.25.json")[0]["rows"]; lo, hi = [z for z in pin if "level" in z][-2:]; at = lo["Q"] - lo["level"] * (hi["Q"] - lo["Q"]) / (hi["level"] - lo["level"])
            say("  %-11s in this box one voxel lets go at %.0f charges, the one that the pushed voxel's eight pictures squeeze; with that one held at its room the foam stands and the first pair comes at %.1f" % (n, [z["Q"] for z in get("letgo_spring6.25.json") if z["ok"]][-1], at)); continue
        fld, law, noi = (float(PchipInterpolator(q, [z[k] for z in up])(pair)) for k in ("field", "law", "noise")); volt = np.array([z["volt"] for z in up]); b = list(q).index(60); push = PchipInterpolator(q, volt).integrate(0, 60); have = sum(up[b][k] for k in ("field", "law", "noise"))
        say("  %-11s %5.1f: %6.2f %6.2f %6.2f %5.1f per cent, %5.0f J at 3.5e-29 m | %.2f against %.2f | %+.0e" % (n, pair, fld, law, noi, 100 * (1 - fld / (fld + law + noi)), (fld + law + noi) * HBARC / 3.5e-29, push, have, r[-1]["law"] + r[-1]["noise"]))
    say("  spring19 let go in one stride jumps to another rest; in small steps the pushed voxel comes back to a room of %.4f" % get("letgo_spring19_release.json")[-1]["room"])
    open(os.path.join(OUT, "ledger.txt"), "w").write("\n".join(out) + "\n")
