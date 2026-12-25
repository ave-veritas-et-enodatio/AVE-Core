"""Fills the result note: puts in the fixed lines word for word from the test note, holds the figures of the note against the saved ones, and stops if one
does not fit.

cl_mknote.py CLOCK   writes the result note in research/"""
import json
import os
import re
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
RES = os.path.dirname(os.path.dirname(HERE))
PRE = "2026-12-25_does-an-electron-run-clear-through-a-vacuum-with-no-fixed-pattern-voxels-frozen-as-they-fell-and-three-rules-for-its-hop-definitions-and-tests_prereg.md"
OUT = ("2026-12-25_an-electron-runs-clear-through-voxels-that-have-no-pattern-frozen-as-they-fell-if-its-two-halves-are-also-tied-at-each-contact-but-voxels-then-"
       "have-to-be-finer-than-1e-31-m-and-a-net-in-good-order-asks-for-no-less_result.md")
D = {q[:-5]: json.load(open(os.path.join(HERE, "out", q))) for q in os.listdir(os.path.join(HERE, "out")) if q.endswith(".json") and q != "path.json"}

lim, even, slow, lost, shell, long, order = (D[q] for q in ("limits", "even", "slow", "lost", "shell", "long", "order"))
four, new, sea, count, bal, rods, birth, dip, whole, spread = (D[q] for q in ("four", "new", "sea", "count", "balance", "twoboxes", "birth", "dipole", "whole", "spread"))
P, F, O4, O6 = (lim["nets"][q] for q in ("ports", "foam", "four", "six"))
L0, CEIL, ONE = lim["planck"], lim["ceiling"], lim["one"]
MS = CEIL / (1.973269804e-7 / 510998.95)                                # the electron's weight in beats at the ceiling
EV = 1.973269804e-7 / CEIL
YEAR = 3.15576e7
i1 = long["r"].index(1.0)
ch = [c for w in new["ways"] for c in w["changes"]]
jump = [c["rule1"][-1] for c in ch]
S = {k: np.array(sea[k]["sea"]) for k in ("ports", "foam")}
row = lambda f, key, j=None: [q["rows"][[r["f"] for r in q["rows"]].index(f)][key] if j is None else q["rows"][[r["f"] for r in q["rows"]].index(f)][key][j] for q in birth]
way = lambda q, j: [r["light_foam"] + r["foam"][j] for r in q["rows"]]
rest = lambda q: shell["ports"][[z["n"] for z in shell["ports"]].index(q)]
flat = lambda n: [z["flight"]["C"] for z in (lost[n],)][0] + lost[n]["rest"]["C"]
last = lambda q, j: q["changes"][j]
lines = lambda width: [float(np.interp(width, *np.array(q["rows"]).T[1:3])) for q in whole[1:]]
after = lambda q: min(w for w, r in zip(way(q, 0), q["rows"]) if r["width"] > 0.06)

# words that stand in the note, the figure in them, the saved figure it has to fit
CHECK = [
    ("a cube of 1.6 to $8.6\\times10^{-32}$ m", 1.6e-32, min(P["at_1"])), ("1.6 to $8.6\\times10^{-32}$", 8.6e-32, P["best"]), ("1.9 to $9.4\\times10^{-32}$ m", 1.9e-32, min(F["at_1"])),
    ("to $9.4\\times10^{-32}$", 9.4e-32, F["best"]), ("some 1,000 to 6,000 Planck", 1000, min(P["at_1"]) / L0), ("6,000 Planck lengths", 6000, F["best"] / L0),
    ("400 to 2,600 times finer", 430, CEIL / F["best"]), ("2,600 times finer", 2600, CEIL / min(P["at_1"])), ("1.4 to $4.7\\times10^{-32}$", 1.4e-32, min(O4["at_1"])), ("$4.7\\times10^{-32}$ m under", 4.7e-32, O4["best"]),
    ("cube of $1.2\\times10^{-29}$ m would do", 1.15e-29, P["fog_at_1"]), ("$3.8\\times10^{-29}$ m for bubbles", 3.8e-29, F["fog_at_1"]), ("$1.15\\times10^{-29}$ m, 3.5 times", 3.5, CEIL / P["fog_at_1"]),
    ("over a thousand times as many", 1321, slow["ports343"]["rule1"] / slow["own"]), ("within 175 to 179 s", 175, lost["ports216"]["ceiling"]["hydrogen_s"]), ("to 179 s", 179, lost["ports125"]["ceiling"]["hydrogen_s"]),
    ("hydrogen lasts 12 years", 12.2, np.mean([lost[q]["planck"]["hydrogen_s"] for q in ("ports125", "ports216")]) / YEAR),
    ("36 minutes", 36, lost["foam125"]["ceiling"]["hydrogen_s"] / 60), ("147 to 149 years", 147.5, lost["foam343"]["planck"]["hydrogen_s"] / YEAR), ("149 years", 148.6, lost["foam125"]["planck"]["hydrogen_s"] / YEAR),
    ("all 60 changes", 60, len(ch)), ("by $3\\times10^{14}$ times itself", 2.85e14, sea["ceiling"]["weights"]), ("part in $3\\times10^{14}$ or in $6\\times10^{17}$", 5.77e17, sea["limit"]["weights"]),
    ("adds $1.5\\times10^{20}$ eV", 1.46e20, sea["ceiling"]["eV"]), ("$2.9\\times10^{23}$ eV for a cube", 2.95e23, sea["limit"]["eV"]), ("$1.5\\times10^{20}$ eV, $2.9\\times10^{14}$ weights", 2.85e14, sea["ceiling"]["weights"]), ("0.0299 beats", 0.0299, sea["ceiling"]["beats"]),
    ("a cube of $4.0\\times10^{-29}$ m", 4.04e-29, CEIL), ("$4.9\\times10^{21}$ eV there", 4.88e21, EV), ("$+21.7$ beats", 21.7, np.median(sea["foam"]["noise"])), ("$-5.9$ with the tie", -5.85, np.median(S["foam"][:, 3])),
    ("$-1.6$ on the plain hop", -1.64, np.median(S["foam"][:, 0])), ("I have $-5.85$ and $-1.64$", -5.85, np.median(S["foam"][:, 3])), ("and $-1.64$", -1.64, np.median(S["foam"][:, 0])),
    ("16 or 20 beats", 15.9, np.median(sea["foam"]["noise"]) + np.median(S["foam"][:, 3])), ("or 20 beats are left", 20.1, np.median(sea["foam"]["noise"]) + np.median(S["foam"][:, 0])),
    ("5.0 to 5.7 beats in front", 4.97, min(q["rows"][0]["light_foam"] * q["rows"][0]["width"] ** 0.5 for q in birth)), ("5.7 beats in front", 5.74, max(q["rows"][0]["light_foam"] * q["rows"][0]["width"] ** 0.5 for q in birth)),
    ("still 3 to 15 beats at the lowest", 2.56, min(after(q) for q in birth)), ("to 15 beats at the lowest", 14.5, max(after(q) for q in birth)),
    ("from nought to 12 to 23 beats", 12.3, min(q["top"][2] for q in whole[1:])), ("to 23 beats at a width", 22.8, max(q["top"][2] for q in whole[1:])), ("width of 0.03 to 0.06", 0.031, min(q["top"][1] for q in whole[1:])), ("0.03 to 0.06", 0.059, max(q["top"][1] for q in whole[1:])),
    ("24.4 beats at a side of 0.09", 24.41, whole[0]["top"][2]), ("a side of 0.09 for a regular corner", 0.09, whole[0]["top"][0]),
    ("$-8.2$ to $-11.0$ beats over", -8.25, max(q["rows"][0]["foam"][1] * q["rows"][0]["width"] for q in birth)), ("$-11.0$ beats over", -11.0, min(q["rows"][0]["foam"][1] * q["rows"][0]["width"] for q in birth)),
    ("ends 11 to 103 beats up", 10.7, min(way(q, 1)[-1] for q in birth)), ("to 103 beats up", 103.3, max(way(q, 1)[-1] for q in birth)),
    ("to $1.6\\times10^{-14}$ beats", 1.58e-14, max(max(x[q]["miss_plus"], x[q]["miss_minus"]) for k in even for x in even[k] for q in ("rule1", "rule2"))),
    ("has 0.065 of the mean", 0.0651, min(x["smallest_room_over_mean"] for x in even["ports"])), ("gap is 0.0007", 0.000714, min(x["smallest_gap"] for x in even["ports"])),
    ("on the even wave, 0.33 to 0.35", 0.333, min(x["alike"]["left_over"] for x in even["ports"])), ("0.33 to 0.35", 0.355, max(x["alike"]["left_over"] for x in even["ports"])),
    ("by only 0.002 to 0.005", 0.00207, min(x["alike"]["lowest_without_weight"] for x in even["ports"])), ("0.002 to 0.005", 0.00493, max(x["alike"]["lowest_without_weight"] for x in even["ports"])),
    ("0.0478 levels", 0.0478, slow["ports125"]["rule1"]), ("0.0446 with 343", 0.0446, slow["ports343"]["rule1"]), ("1,416 and", 1416, slow["ports125"]["rule1"] / slow["own"]), ("and 1,321 times", 1321, slow["ports343"]["rule1"] / slow["own"]),
    ("powers are 1.97 and 1.99", 1.97, lost["ports125"]["flight"]["power"]), ("and 1.99, and", 1.99, lost["ports216"]["flight"]["power"]), ("0.40 to $0.50\\,k^2s$", 0.40, min(lost[q]["flight"]["C"][j] for q in ("ports125", "ports216") for j in range(7))),
    ("$0.50\\,k^2s$", 0.496, max(lost[q]["flight"]["C"][j] for q in ("ports125", "ports216") for j in range(7))), ("0.035 to 0.039", 0.0351, min(lost[q]["flight"]["C"][j] for q in ("foam125", "foam343") for j in range(7))),
    ("to 0.039 |", 0.0388, max(lost[q]["flight"]["C"][j] for q in ("foam125", "foam343") for j in range(7))), ("within $4\\times10^{-16}$ m", 4e-16, lost["ports125"]["ceiling"]["path_at_2300TeV"]),
    ("lies 1.3 per cent off", 0.0128, rest(216)["widest"]), ("at 1.34 times it", 1.343, rest(216)["next"]), ("1.05 times that of two", 1.049, count["ports216"]["ratio"][2]),
    ("power $-3.43\\pm0.07$", -3.43, shell["fits"]["ports64"][0]), ("goes down from 0.49 to 0.12", 0.488, rest(64)["w"]), ("to 0.12 as the", 0.1194, rest(512)["w"]), ("but with 0.054", 0.054, count["w0_ports"][0]),
    ("$0.017\\pm0.003$", 0.0168, long["ports64"]["b"][i1]), ("$0.018\\pm0.002$", 0.0184, long["ports125"]["b"][i1]), ("$0.020\\pm0.003$", 0.0199, long["ports216"]["b"][i1]), ("changes sign at 1.04", 1.042, P["cross"]), ("1.5 parts in ten million", 1.47e-7, P["how_close"]),
    ("$-0.167$ along", -1 / 6, [q for q in order["four"]["rows"] if q["r"] == 1.0][0]["least"]), ("$-0.056$ along", -1 / 18, [q for q in order["four"]["rows"] if q["r"] == 1.0][0]["most"]),
    ("agree to 0.0024", 0.0024, max(np.ptp(long[q]["uneven"][i1]) for q in ("ports64", "ports125", "ports216"))), ("fit to $4\\times10^{-15}$", 3.64e-15, max(q["off"] for q in four["whole"])),
    ("$-3.34\\pm0.08$ on voxels", -3.344, four["fits"]["ports"][0]), ("$-3.28\\pm0.05$ on corners", -3.277, four["fits"]["foam"][0]), ("7.1 to $7.7\\times10^{-28}$", 7.11e-28, min(lim["rule3"]["fog"])), ("$7.7\\times10^{-28}$ m would", 7.73e-28, max(lim["rule3"]["fog"])),
    ("asks for $2.3\\times10^{-32}$", 2.32e-32, lim["rule3"]["side"]), ("to $1.5\\times10^{-6}$ beats and less", 1.48e-6, max(c["rule2"][-1] for c in ch)), ("by 0.023 to 0.091 beats", 0.0228, min(jump)), ("to 0.091 beats", 0.0911, max(jump)),
    ("is $-0.97$ in the middle of 116", -0.968, sea["gap_power"][1]), ("of 116 cases", 116, sea["gap_power"][3]), ("with $-68$ beats", -68.4, np.median(S["ports"][:, 3])), ("from $-44$ to $-197$", -44.4, S["ports"][:, 3].max()), ("to $-197$ by the net", -196.7, S["ports"][:, 3].min()),
    ("noise is 1.75", 1.75, np.median(sea["ports"]["noise"])), ("0.11 to 0.12 a bubble", 0.1107, slow["foam729"]["rule1"]), ("to 0.12 a bubble", 0.1213, slow["foam125"]["rule1"]), ("$-3.74\\pm0.03$", -3.738, shell["fits"]["foam64"][0]),
    ("cloudiness $1.3\\times10^{-4}$", 1.32e-4, count["w0_foam"][0]), ("$(1.32\\pm0.05)\\times10^{-4}$", 1.32e-4, count["w0_foam"][0]), ("$0.054\\pm0.002$", 0.054, count["w0_ports"][0]), ("$b$ is 0.006 to 0.007 at", 0.0060, min(long["foam" + q]["b"][i1] for q in ("64", "125", "216", "343"))),
    ("changes sign at 1.01", 1.013, F["cross"]), ("0.93 to 0.97, and not", 0.926, min(w["lone_power"][0] for w in new["ways"][:3])), ("to 0.97, and not", 0.969, max(w["lone_power"][0] for w in new["ways"][:3])),
    ("$p$ is 1.17 on four ports", 1.169, long["ports216"]["pull"][i1]), ("1.01 on bubbles", 1.0094, long["foam343"]["pull"][i1]), ("and 1 in good order", 1.0, order["four"]["pull_at_1"]),
    ("by 6 parts in $10^{17}$", 6.1e-17, long["ports216"]["pull"][i1] * MS / 2), ("allow 2.5 parts in $10^{20}$", 2.468e-20, 0.5 * (510998.95 / 2.3e15) ** 2),
    ("| 1.6 or $1.7\\times10^{-32}$ m | $8.6\\times10^{-32}$ m | 0.84 |", 1.71e-32, max(P["at_1"])), ("| 0.84 |", 0.84, P["best_r"]), ("| 0.86 |", 0.86, F["best_r"]), ("1.4 or $2.4\\times10^{-32}$", 2.42e-32, max(O4["at_1"])), ("| 0.52 |", 0.52, O4["best_r"]),
    ("1.5 or $1.6\\times10^{-32}$", 1.45e-32, min(O6["at_1"])), ("$3.2\\times10^{-32}$ m | 0.62", 3.25e-32, O6["best"]), ("| 0.62 |", 0.62, O6["best_r"]), ("| $1.5\\times10^{-31}$ m, for 1 per cent each", 1.55e-31, P["two_dials"]),
    ("under $4.1\\times10^{-32}$ m | $1.6\\times10^{-31}$ m", 1.64e-31, dip["most_rs"]), ("would be 250 times", 246, CEIL / 4 / dip["limit"]), ("about 0.26, with nothing", 0.2566, long["foam343"]["b"][i1] + 0.25), ("about $2\\times10^{-32}$ m |", 2.17e-32, ONE / np.sqrt(3 * 0.2566)),
    ("limit in print for a term like $b$, of either sign, is 0.9 of mine", 0.897, 1.973269804e-7 / 2e25 / (ONE / 3 ** 0.5)), ("70 to 180 PeV", 71.6, 2.3 * (min(P["at_1"]) / L0) ** 0.5), ("180 PeV", 176, 2.3 * (F["best"] / L0) ** 0.5),
    ("| 0.001 | 0.4 to 0.7 |", 0.39, min(lines(1e-3))), ("| 0.4 to 0.7 |", 0.66, max(lines(1e-3))), ("$-7{,}700$", -7735, max(row(1e-3, "foam", 1))), ("$-12{,}900$", -12917, min(row(1e-3, "foam", 1))),
    ("| 0.01 | 3.7 to 6.6 |", 3.7, min(lines(1e-2))), ("| 3.7 to 6.6 |", 6.58, max(lines(1e-2))), ("$-770$ to $-1{,}290$", -773, max(row(1e-2, "foam", 1))), ("$-1{,}290$", -1292, min(row(1e-2, "foam", 1))),
    ("| 0.03 | 11 to 19 |", 10.87, min(lines(3e-2))), ("| 11 to 19 |", 18.7, max(lines(3e-2))), ("$-260$ to $-430$", -258, max(row(3e-2, "foam", 1))), ("to $-430$", -430.6, min(row(3e-2, "foam", 1))),
    ("| 0.1 | 16 to 34 |", 15.6, min(row(0.1, "light_foam"))), ("16 to 34", 33.5, max(row(0.1, "light_foam"))), ("$-75$ to $-129$", -74.7, max(row(0.1, "foam", 1))), ("to $-129$", -129.2, min(row(0.1, "foam", 1))),
    ("| 20 to 113 |", 20.3, min(row(1.0, "light_foam"))), ("20 to 113", 113.2, max(row(1.0, "light_foam"))), ("$-10$ to $-15$", -9.6, max(row(1.0, "foam", 1))), ("to $-15$", -14.9, min(row(1.0, "foam", 1))), ("$-2.0$ to $-3.4$", -2.03, max(row(1.0, "foam", 0))), ("to $-3.4$", -3.44, min(row(1.0, "foam", 0))),
    ("by 0.00057 and 0.00239 beats", 0.000572, max(rods[4]["levels"])), ("and 0.00239 beats", 0.00239, max([q for q in rods if q["seed"] == 2 and q["m"] == 18 and q["tilt"] == 0][0]["levels"])), ("sum says 0.00056", 0.000565, max(rods[4]["rule"])),
    ("up to 6,372 voxels", 6372, max(q["voxels"] for q in rods)), ("waves 400 voxels long", 403, 2 * np.pi / rods[4]["ks"]), ("0.21 to 0.28 on four", 0.212, min(q["over4"] for q in bal["balance_ports"])), ("0.28 on four ports", 0.283, max(q["over4"] for q in bal["balance_ports"])),
    ("1.3 to $1.7\\times10^{-3}$", 1.35e-3, min(q["over4"] for q in bal["balance_foam"])), ("$1.7\\times10^{-3}$", 1.65e-3, max(q["over4"] for q in bal["balance_foam"])), ("$0.0150\\pm0.0015$", 0.0150, bal["shell_b_ports"]["fit"][0]), ("$0.0065\\pm0.0002$", 0.00652, bal["shell_b_foam"]["fit"][0]),
    ("ends at $2.4\\times10^{-31}$ m, on bubbles", 2.37e-31, spread["foam216"]["side"]["set_1pc"][0]), ("$2.4\\times10^{-31}$ m on bubbles, $9.0", 2.36e-31, spread["foam125"]["side"]["set_1pc"][0]), ("$9.0\\times10^{-32}$ on four ports", 8.97e-32, spread["ports125"]["side"]["set_1pc"][0]),
    ("$4.6\\times10^{-32}$ in good order", 4.63e-32, spread["order"]["best"][4]), ("| 2.0 to $2.5\\times10^{-32}$ m, with nothing", 1.96e-32, spread["ports125"]["side"]["plain"]), ("to $2.5\\times10^{-32}$ m, with nothing", 2.5e-32, spread["order"]["plain"][4]),
    ("$b$, 0.26 on bubbles", 0.261, spread["foam216"]["b_q"][2]), ("0.36 on four ports as they fell", 0.356, spread["ports125"]["b_q"][2]), ("all but a hundredth on bubbles", 0.0101, spread["foam216"]["pull_q"][2] / long["foam216"]["pull"][i1]), ("all but a tenth on four ports", 0.105, spread["ports125"]["pull_q"][2] / long["ports125"]["pull"][i1]),
    ("on 28 nets", 28, spread["ports64"]["nets"] + spread["foam125"]["nets"]), ("at a strength of 0.58", 0.577, 2 * (1 / 3) * (3 ** 0.5 / 2)), ("within 6 per cent there", 1.057, 1 + max(1 - w / p for w, p in zip(lines(0.1)[:2] + lines(0.1)[3:], [float(np.interp(0.1, *np.array(q["rows"]).T[[1, 3]])) for q in (whole[1], whole[2], whole[4])]))),
    ("$0.013\\pm0.015$", 0.0134, bal["shell_w_ports"]["fit"][0]), ("up to 4,777 voxels", 4777, max(q["N"] for q in shell["nets"] if q["kind"] == "ports")), ("up to 1,728 bubbles", 1728, max(q["N"] for q in shell["nets"] if q["kind"] == "foam")),
]


def main(clock):
    pre = open(os.path.join(RES, PRE), encoding="utf-8").read()
    note = open(os.path.join(HERE, "cl_note_template.txt"), encoding="utf-8").read().replace("@CLOCK@", clock)
    for q in range(1415, 1430):
        said = re.search(rf'^- Q{q}: "(.*)"$', pre, re.M).group(1)
        assert note.count(f"@Q{q}@") == 1, q
        note = note.replace(f"@Q{q}@", said)
    assert "@" not in note.replace("`main` @ `73e324b5ab`", ""), "something is left to fill in"
    bad = 0
    for words, figure, kept in CHECK:
        if words not in note:
            bad += 1; print("not in the note:", words)
        if abs(figure / kept - 1) > 0.035:
            bad += 1; print("does not fit:", words, figure, kept)
    assert not bad, f"{bad} do not fit"
    assert len(OUT) < 255
    with open(os.path.join(RES, OUT), "w", encoding="utf-8") as f:
        f.write(note)
    print(len(CHECK), "figures fit;", len(note.split()), "words;", OUT)


if __name__ == "__main__":
    main(sys.argv[1])
