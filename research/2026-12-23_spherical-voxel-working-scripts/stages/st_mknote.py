"""Fills the result note: puts in the fixed lines word for word from the test note, holds the figures of the note against the saved ones, and stops if one
does not fit.

st_mknote.py CLOCK   writes the result note in research/"""
import json
import os
import re
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
RES = os.path.dirname(os.path.dirname(HERE))
PRE = ("2026-12-25_does-the-row-of-waves-that-isolates-the-electrons-two-halves-need-voxels-in-good-order-voxels-as-they-fell-two-kinds-of-tie-lights-noise-and-"
       "the-push-of-its-filled-levels-definitions-and-tests_prereg.md")
OUT = ("2026-12-25_the-row-of-waves-that-isolates-the-electrons-two-halves-needs-no-voxels-in-good-order-and-lights-noise-does-not-spoil-it-but-its-filled-levels-"
       "push-voxels-out-of-place-8-to-15-times-harder-than-light-holds-them_result.md")
D = {q[:-5]: json.load(open(os.path.join(HERE, "out", q))) for q in os.listdir(os.path.join(HERE, "out")) if q.endswith(".json")}
noise, flight, pace, direct, short = (D[q] for q in ("noise", "flight", "pace", "direct", "short"))
hole, order, rare, ports, sets = (D["start_" + q] for q in ("hole", "order", "rare", "ports", "sets"))
level, spring, ends, close, jolt = (D["sea_" + q] for q in ("level", "spring", "ends", "close", "jolt"))

N = {(x["kind"], x["n"], x["how"]): x for x in noise["sets"]}
S = {(x["kind"], x["how"], round(x["r"], 1)): x for x in sets["sets"]}
P = {(x["kind"], x["n"], x["how"]): x for x in pace["sets"]}
F = {(x["kind"], x["how"]): x for x in pace["fog"]}
R = {x["how"]: x for x in rare}
W = {x["how"]: x for x in ports}
B, L, H = "foam", "left half", "light"
gain = lambda k: N[k][L]["even 28"]["mean"] - N[k][L]["even 14"]["mean"]
place = lambda k: -np.median(level[k]["place"])
push = lambda k: -np.mean(spring[k]["place"])
A7, G7 = push("54 bubbles, area 0.812"), push("54 bubbles, gap 0.703")
lowest = close["lowest_over_all_sizes"]
wide = lambda how: [z["width"] * z[how] for g in close["boxes"] for z in g["sizes"][:4]]
best = sorted(((x["all_kinds"], x) for x in short["rows"]), key=lambda z: -z[0])
tops = [max((x for x in short["rows"] if abs(x["r"] - r) < 1e-9), key=lambda x: x["all_kinds"]) for r in sorted({x["r"] for x in short["rows"]})[1:4]]
box = 672
loose = {k: (level[f"foam {k}"]["place"], ends[k]["ring"] / 14) for k in ("area", "gap")}
sink = {k: v[1] - np.median(v[0]) for k, v in loose.items()}

# words that stand in the note, the figure in them, the saved figure it has to fit
CHECK = [
    ("by 60 dB at rest", 60, noise["still"]["even 14"]), ("give 63 to 66 dB on bubbles", 63.4, N[(B, 125, "area")][H]["even 14"]["mean"]), ("63 to 66 dB", 65.7, N[(B, 125, "area")][L]["even 14"]["mean"]),
    ("28 places 125 to 139 dB", 125, N[(B, 125, "area")][L]["even 28"]["mean"]), ("to 139 dB, where", 138.9, N[(B, 125, "area")][H]["even 28"]["mean"]), ("reaches 1.9 to 2.4 beats", 1.85, S[(B, "gap", 0.7)]["start"]),
    ("Among 768,000 bubbles and 264,000", 768000, R["area"]["bubbles"]), ("264,000 four-port voxels there is none", 264537, W["area"]["voxels"]), ("push with 4,200 to 7,900", 4200, box * A7), ("4,200 to 7,900. Light", 7860, box * G7), ("hold with 508", 508, short["hold"]),
    ("8 TO 15".lower() + " times harder", 8.3, box * A7 / short["hold"]), ("8 to 15 times harder than", 15.4, box * G7 / short["hold"]), ("has 9 to 11 one-way steps", 9.1, tops[2]["places"]), ("9 to 11 places would do", 10.6, tops[0]["places"]),
    ("4.5 to 5.1 beats *under*", 4.45, place("foam gap")), ("to 5.1 beats *under*", 5.09, place("foam area")), ("some 3,000 to 3,400 beats", 2990, box * place("foam gap")), ("to 3,400 beats a bubble", 3420, box * place("foam area")),
    ("some 100 to 120 beats", 104, -24 * np.median(level["foam gap"]["direct"])), ("to 120 beats to be set", 120, -24 * np.median(level["foam area"]["direct"])), ("sink by 0.4 to 0.6 beat a place", 0.371, sink["area"]), ("0.4 to 0.6 beat a place", 0.617, sink["gap"]),
    ("250 to 410 a bubble", 249, box * sink["area"]), ("to 410 a bubble", 415, box * sink["gap"]),
    ("fall as 5.8 to 7.7 beats", 5.8, -max(wide("gap_tie") + wide("area"))), ("to 7.7 beats over its width", 7.74, -min(wide("gap_tie") + wide("area"))),
    ("On 52 nets", 52, flight["nets"]), ("to 4 parts in $10^{14}$", 3.9e-14, flight["largest_at_rest"]), ("at 2.39 beats on 10,368", 2.39, S[(B, "area", 0.8)]["start"]), ("at 2.41 on 10,059", 2.41, S[("ports", "area", 0.8)]["start"]),
    ("least level is 0.89 and 0.58", 0.891, S[(B, "area", 0.8)]["at_reach"][0]), ("0.89 and 0.58", 0.583, S[("ports", "area", 0.8)]["at_reach"][0]), ("the start is 2.75 on four ports", 2.753, order["four 0.812"]["start"]), ("and 1.57 on six", 1.573, order["six 0.812"]["start"]),
    ("start at 1.85 on bubbles", 1.85, S[(B, "gap", 0.7)]["start"]), ("and at 1.97 on four ports", 1.97, S[("ports", "gap", 0.7)]["start"]), ("from 3.5 to 2.7 times $r$", 3.46, S[("ports", "area", 0.6)]["over_r"]), ("to 2.7 times $r$", 2.66, S[("ports", "area", 1.2)]["over_r"]),
    ("from 2.8 to 1.4 times", 2.80, S[("ports", "gap", 0.7)]["over_r"]), ("to 1.4 times with", 1.38, S[("ports", "gap", 1.2)]["over_r"]),
    ("still row's 60.0 dB", 60.04, noise["still"]["even 14"]), ("means are 63.4 and 65.7 dB on bubbles", 63.4, N[(B, 125, "area")][H]["even 14"]["mean"]), ("60.6 and 63.8 on four ports", 60.6, N[("ports", 27, "area")][H]["even 14"]["mean"]), ("and 63.8 on four ports", 63.8, N[("ports", 27, "area")][L]["even 14"]["mean"]),
    ("loses 14 dB on bubbles", 14.2, noise["still"]["twisted 14"] - N[(B, 125, "area")][L]["twisted 14"]["mean"]), ("and only 4 on four ports", 3.84, noise["still"]["twisted 14"] - N[("ports", 27, "area")][L]["twisted 14"]["mean"]),
    ("59 dB more on bubbles", 59.3, gain((B, 125, "area"))), ("and 73 on four ports", 72.9, gain(("ports", 27, "area"))), ("no draw under 117 dB", 117.6, min(N[k][L]["even 28"]["least"] for k in N if k[2] == "area")), ("area over gap 71 on four ports", 71.2, gain(("ports", 27, "gap"))),
    ("but 40 on bubbles", 39.6, gain((B, 125, "gap"))), ("already stand at 78", 78.1, N[(B, 125, "gap")][L]["even 14"]["mean"]), ("and 28 at 118", 117.7, N[(B, 125, "gap")][L]["even 28"]["mean"]),
    ("better by 0.02 to 0.07 dB", 0.0189, min(x["least"][2] for x in flight["sets"].values())), ("to 0.07 dB", 0.0695, max(x["most"][2] for x in flight["sets"].values())),
    ("$b$ is 0.253 to 0.264 on bubbles", 0.2528, P[(B, 125, "area")]["b"]), ("to 0.264 on bubbles", 0.2638, P[(B, 64, "gap")]["b"]), ("and 0.227 on four ports", 0.2267, P[("ports", 27, "area")]["b"]), ("$0.347\\pm0.005$", 0.3471, P[("ports", 27, "gap")]["b"]),
    ("agree to 0.012", 0.0122, max(np.ptp(x["by"]) for x in pace["sets"])), ("under 1.9 to $2.3\\times10^{-32}$ m", 1.85e-32, min(x["side"][0] for x in pace["sets"])), ("$2.3\\times10^{-32}$ m", 2.30e-32, max(x["side"][0] for x in pace["sets"])),
    ("least level is 0.75 beat on bubbles", 0.754, min(lowest["foam area"], lowest["foam gap"])), ("and 0.47 on four ports", 0.475, min(lowest["ports area"], lowest["ports gap"])),
    ("On four ports it is 9.0", 9.015, place("ports area")), ("and 48.6 for the middle net", 48.58, place("ports gap")), ("at 75 and 139", 138.7, -min(level["ports gap"]["place"])), ("at 75 and", 74.5, sorted(-np.array(level["ports gap"]["place"]))[-2]),
    ("6.2 for each place with the tie by area", 6.25, A7), ("and 11.7 with area over gap", 11.69, G7), ("still 3.8 to 4.7", 3.83, push("54 bubbles, area 0.100")), ("to 4.7 for each place", 4.71, push("128 bubbles, gap 0.100")), ("it is 7.1 and 15.8", 7.11, push("54 bubbles, area 1.000")), ("and 15.8", 15.78, push("54 bubbles, gap 1.000")),
    ("bear 3.4 places", 3.39, short["hold"] / 24 / A7), ("and 1.8 with the other", 1.81, short["hold"] / 24 / G7), ("falls as 5.9 to 6.2 beats", 5.9, -max(wide("area"))), ("to 6.2 beats over the width", 6.2, -min(wide("area"))),
    ("pull is 1.11 on bubbles", 1.1116, direct["pace foam216 area"]["pull"][1]), ("and 1.02 on four ports", 1.0224, direct["pace ports64 area"]["pull"][1]), ("35 times thicker", 35.35, direct["fog foam216 area"]["w0"][1] / direct["fog foam216 gap"]["w0"][1]),
    ("5 to 6 times on four ports", 4.69, direct["fog ports125 area"]["w0"][1] / direct["fog ports125 gap"]["w0"][1] * 1.0), ("to 6 times on four ports", 6.07, direct["fog ports64 area"]["w0"][1] / direct["fog ports64 gap"]["w0"][1]),
    ("so that it has ten times the usual room", 10.3, [x for x in hole if x["R"] == 2.4][0]["room"]), ("goes down to 1.8 beats", 1.82, [x for x in hole if x["R"] == 2.4 and x["how"] == "area"][0]["least"]), ("goes to 0.71, under", 0.71, [x for x in hole if x["R"] == 2.4 and x["how"] == "gap"][0]["least"]),
    ("bubble of some 8 times", 7.7, [x for x in hole if x["R"] == 2.1][0]["room"]), ("comes at 2.2 beats at the least", 2.21, noise["rare"][0]["start"]), ("and at 1.7 with area over gap", 1.73, noise["rare"][1]["start"]), ("moves by 0.15 at the most", 0.15, max(x["own"][1] for x in noise["rare"])),
    ("adds 0.03 beat to the even wave", 0.033, N[(B, 125, "area")][H]["miss"]), ("left half together 0.09", 0.094, N[(B, 125, "area")][L]["miss"]),
    ("$4.8\\times10^{-5}$ and", 4.76e-5, F[(B, "area")]["w0"]), ("and $1.2\\times10^{-5}$", 1.18e-5, F[(B, "gap")]["w0"]), ("0.019 and 0.009 on four ports", 0.0186, F[("ports", "area")]["w0"]), ("and 0.009 on four ports", 0.00904, F[("ports", "gap")]["w0"]),
    ("gives 8 to 9 dB with the noise of the left half", 7.7, min(x["dB_a_place"][L] for x in tops)), ("8 to 9 dB", 9.1, max(x["dB_a_place"][L] for x in tops)), ("and 12 to 13 with light's", 11.6, min(x["dB_a_place"][H] for x in tops)), ("12 to 13 with", 13.4, max(x["dB_a_place"][H] for x in tops)),
    ("push with 1,100 to 1,400", 1116, -best[0][0]), ("to 1,400, and light", 1352, -tops[2]["all_kinds"]), ("all but 0.1 beat of the sea", 0.105, np.mean([x["row"] - x["ring"] for x in ends.values()])), ("all but 0.2 of the push", 0.23, max(abs(x["spring_row"] - x["spring_ring"]) for x in ends.values())),
    ("| 1.11, 1.02 | 1.01, 1.17 |", 1.0101, direct["pace foam216 gap"]["pull"][1]), ("1.01, 1.17 |", 1.1711, direct["pace ports64 gap"]["pull"][1]), ("0.0006 to 0.005 beat", 0.00058, jolt["ports area"]["least"]), ("to 0.005 beat", 0.00499, jolt["ports area"]["most"]),
    ("to 199 dB at 2.3 PeV", 199.05, flight["motor"]["at_2300TeV"][1]), ("tops out at 163 dB near 71 TeV", 162.8, flight["motor"]["best"][0]), ("near 71 TeV", 70.8, flight["motor"]["best"][1] / 1e12), ("back at 139 dB", 138.6, flight["motor"]["at_2300TeV"][0]),
    ("under 2.0 beats with the tie by area", 2.0, R["area"]["top"]), ("nor under 1.6 with area over gap", 1.6, R["gap"]["top"]), ("under 1.6 with either tie", 1.6, W["area"]["under"][-1][0]),
]
NONE = [("no odd wave among the rare nets", R["area"]["found"] + R["gap"]["found"] + W["area"]["under"][-1][1] + W["gap"]["under"][-1][1]),
        ("levels under half a beat", sum(sum(direct[f"slow {k} {h}"]["under_half"]) for k in ("foam216", "ports64") for h in ("area", "gap")))]


def main(clock):
    pre = open(os.path.join(RES, PRE), encoding="utf-8").read()
    note = open(os.path.join(HERE, "st_note_template.txt"), encoding="utf-8").read().replace("@CLOCK@", clock)
    note = note.replace("@RAREGAP@", "1.6").replace("@BIG@", f"{max(x['biggest'] for x in rare):.1f}")
    for q in range(1430, 1442):
        said = re.search(rf'^- \(Q{q}\): (".*")', pre, re.M).group(1)
        said = re.sub(r'^"|"$', "", said)
        assert note.count(f"@Q{q}@") == 1, q
        note = note.replace(f"@Q{q}@", said)
    assert "@" not in note.replace("`main` @ `73e324b5ab`", ""), "something is left to fill in"
    bad = [q for q in NONE if q[1]]
    for words, figure, kept in CHECK:
        if words not in note:
            bad.append(words); print("not in the note:", words)
        if abs(figure / kept - 1) > 0.02:
            bad.append(words); print("does not fit:", words, figure, kept)
    assert not bad, bad
    assert len(OUT) < 255, len(OUT)
    with open(os.path.join(RES, OUT), "w", encoding="utf-8") as f:
        f.write(note)
    print(len(CHECK), "figures fit;", len(note.split()), "words;", OUT)


if __name__ == "__main__":
    main(sys.argv[1])
