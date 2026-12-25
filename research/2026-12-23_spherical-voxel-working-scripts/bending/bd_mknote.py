"""Fills the result note: puts in the fixed lines word for word from the test note and the table of evenness from the saved figures, holds the other
figures of the note against the saved ones, and stops if one does not fit.

bd_mknote.py CLOCK   writes the result note in research/"""
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
RES = os.path.dirname(os.path.dirname(HERE))
PRE = ("2026-12-25_does-lights-noise-stiffen-space-against-bending-as-much-as-against-sliding-on-a-foam-that-flows-or-does-it-slow-gravitys-waves-definitions-and-"
       "tests_prereg.md")
OUT = ("2026-12-25_lights-noise-does-stiffen-space-against-bending-because-a-bent-foam-has-fewer-contacts-but-by-only-half-of-what-it-adds-to-sliding-and-only-a-"
       "setting-makes-the-two-equal-so-gravitys-waves-are-not-yet-safe_result.md")
D = {q[:-5]: json.load(open(os.path.join(HERE, "out", q))) for q in os.listdir(os.path.join(HERE, "out")) if q.endswith(".json")}
m, bend, cube, smooth, slide, foams = (D[q] for q in ("match", "bend_thrown", "ticks_cube", "smooth", "slide_thrown", "ticks_foams"))
E = {r["name"]: r for r in m["evenness"]}
T = {r["tick"]: r for r in m["ticks"]}
S = m["sizes"]
f = bend["fits"]
fell = E["thrown"]
plain, whole, count = f["noise, tick 0.0"], f["noise, whole lines"], f["blocks a voxel"]
price = [(fell["sliding"] - b) / -count["slope"] for b in (fell["bending_plain"], fell["bending"])]

# words that stand in the note, the figure in them, the saved figure it has to fit
CHECK = [
    ("one less out of fifteen", 1, fell["contacts_lost"]), ("one less out of fifteen", 15, fell["contacts"]), ("gets $1.70\\pm0.04$", 1.70, fell["bending"]), ("and sliding $3.34\\pm0.04$", 3.34, fell["sliding"]),
    ("Counted with plain springs bending gets 2.21", 2.21, fell["bending_plain"]), ("81 per cent of it sits", 0.81, fell["on_small_walls"]), ("by 6 to 9 parts in $10^{12}$", 6.06e-12, S[0]["lag"][1]),
    ("6 to 9 parts in $10^{12}$, 2,000", 8.75e-12, S[0]["lag"][0]), ("2,000 to 2,900 times what", 2020, S[0]["over"][1]), ("2,000 to 2,900 times what", 2915, S[0]["over"][0]), ("7 to 10 hours after the light", 6.94, S[0]["late_hours"][1]),
    ("7 to 10 hours after the light", 10.0, S[0]["late_hours"][0]), ("ticks of a fifth of a voxel's width", 0.214, m["tick_at_match"]), ("2.3 to 3.3 beats on every contact. The", 2.3, price[0]), ("2.3 to 3.3 beats on every contact. The", 3.32, price[1]),
    ("1 part in 6,000 at $3.5", 5960, S[0]["match"]), ("1 in $7\\times10^{8}$ at", 7.3e8, S[1]["match"]), ("1 in $3\\times10^{16}$ at", 2.8e16, S[3]["match"]),
    ("4,208 foams at six", 4208, sum(r["foams"] for r in bend["rows"] if r["space"] == "bent")), ("600 into flat space", 600, sum(r["foams"] for r in bend["rows"] if r["space"] == "flat")),
    ("| neighbors | 15.08 | $-0.98\\pm0.01$ |", 15.08, fell["contacts"]), ("$-0.98\\pm0.01$", 0.984, fell["contacts_lost"]), ("| waves of light | 6.54 |", 6.54, count["flat"]), ("$-0.492\\pm0.003$", -0.492, count["slope"]),
    ("| 21.3 beats | $-2.21\\pm0.07$ |", 21.3, plain["flat"]), ("$-2.21\\pm0.07$", 0.0696, plain["slope_error"]), ("| 16.9 beats | $-1.70\\pm0.04$ |", 16.9, whole["flat"]), ("$-1.70\\pm0.04$", 0.0405, whole["slope_error"]),
    ("6.768 blocks a voxel, less 0.522", 6.768, smooth["plain chance"]["flat"]), ("less 0.522 for each", 0.522, -smooth["plain chance"]["slope"]), ("1.54 times the sliding share", 1.54, cube["smooth"]["24"]["ratio"]),
    ("$3.29\\pm0.05$ on 80 of 216", 3.29, slide["216"]["cut 0.2"]["cost"]), ("it is 3.0, 3.3, 3.4 and 3.4", 3.035, slide["125"]["cut 0.15"]["cost"]), ("3.0, 3.3, 3.4 and 3.4", 3.408, slide["125"]["cut 0.25"]["cost"]), ("3.4 and 3.4.", 3.436, slide["125"]["cut 0.3"]["cost"]),
    ("| 0, smooth time | 3.37 | 1.70 | 0.51 |", 3.37, T[0.0]["sliding"]), ("width | 1.30 | 1.45 | 1.12 |", 1.30, T[0.25]["sliding"]), ("| 1.45 | 1.12 |", 1.45, T[0.25]["bending"]), ("| 1.12 |", 1.12, T[0.25]["ratio"]),
    ("| a half | 0.49 | 1.19 | 2.4 |", 0.491, T[0.5]["sliding"]), ("| 1.19 | 2.4 |", 1.19, T[0.5]["bending"]), ("| one | 0.186 | 0.864 | 4.6 |", 0.186, T[1.0]["sliding"]), ("| 0.864 | 4.6 |", 0.864, T[1.0]["bending"]), ("| 4.6 |", 4.64, T[1.0]["ratio"]),
    ("| two | 0.084 | 0.571 | 6.8 |", 0.0843, T[2.0]["sliding"]), ("| 0.571 | 6.8 |", 0.571, T[2.0]["bending"]), ("through one at 0.21", 0.214, m["tick_at_match"]), ("they are 0.043 and 0.067", 0.0432, cube["smooth"]["24"]["sliding"]), ("0.043 and 0.067", 0.0667, cube["smooth"]["24"]["bending"]),
    ("sliding is 24 times light's", 23.6, smooth["kinds"]["all_known_in_light"]["sliding"]), ("minus 0.4 of light's sliding share", -0.417, smooth["kinds"]["all_known_in_light"]["bending"]),
    ("| 7 to $11\\times10^{-7}$ |", 7.43e-7, S[1]["lag"][1]), ("7 to $11\\times10^{-7}$", 1.07e-6, S[1]["lag"][0]), ("| 2 to $4\\times10^{8}$ |", 2.48e8, S[1]["over"][1]), ("| 2 to $3\\times10^{-5}$ | 6 to $9\\times10^{9}$ |", 1.86e-5, S[2]["lag"][1]), ("6 to $9\\times10^{9}$", 8.93e9, S[2]["over"][0]),
    ("1 in $2\\times10^{10}$", 1.83e10, S[2]["match"]), ("slide 7.5 to 28 times harder", 7.51, fell["sliding"] / 0.4441), ("7.5 to 28 times harder", 27.9, fell["sliding"] / 0.1196), ("| 17 to 21 beats a voxel, 15,000", 16.93, whole["flat"]),
    ("15,000 to 19,000 J at", 15290, whole["flat"] * S[0]["beat"]), ("to 19,000 J at", 19240, plain["flat"] * S[0]["beat"]), ("holds 4 parts in $10^{11}$", 3.58e-11, fell["sliding"] * S[0]["share"]), ("of the bending half 2", 1.83e-11, fell["bending"] * S[0]["share"]),
    ("$-5/3$ with a sharp edge, $-2.0$ with a soft one", -2.03, smooth["smooth light"]["soft_edge"]["ratio_given_number"]), ("and by 54 per cent", 0.543, cube["smooth"]["24"]["ratio"] - 1), ("by 32 and 42 errors", 31.7, -plain["slope"] / plain["slope_error"]),
    ("by 32 and 42 errors", 42.1, -whole["slope"] / whole["slope_error"]), ("**Holds.** 0.66, and 0.51", 0.661, fell["ratio_plain"]), ("there are 0.56 of them", 0.558, D["bend_stirred_0.95"]["fits"]["small walls a voxel"]["flat"]), ("against 0.71 as they fell", 0.709, f["small walls a voxel"]["flat"]),
    ("$-0.07\\pm0.07$ (whole lines", -0.068, bend["split of the noise, tick 0.0"]["at_given_count"]), ("$-0.03\\pm0.04$)", -0.025, bend["split of the noise, whole lines"]["at_given_count"]), ("$2\\times10^{-27}$ m |", 1.89e-27, 1.616255e-35 * (50.265 * (fell["sliding"] - fell["bending"]) / 6e-15) ** 0.5),
]


def main(clock):
    pre = open(os.path.join(RES, PRE), encoding="utf-8").read()
    note = open(os.path.join(HERE, "bd_note_template.txt"), encoding="utf-8").read().replace("@CLOCK@", clock)
    for q in range(1442, 1452):
        said = re.search(rf'^- \(Q{q}\): "(.*?)"( \(|$)', pre, re.M).group(1)
        assert note.count(f"@Q{q}@") == 1, q
        note = note.replace(f"@Q{q}@", said)
    num = lambda x, e: f"${x:.2f}\\pm{e:.2f}$"
    for tag, name in (("06", "stirred_0.6"), ("08", "stirred_0.8"), ("09", "stirred_0.9"), ("95", "stirred_0.95")):
        r = E[name]
        for k, v in (("S", num(r["sliding"], r["sliding_error"])), ("B", num(r["bending"], r["bending_error"])), ("Q", num(r["ratio"], r["ratio_error"])), ("R", f"{r['ratio']:.2f}"), ("P", f"{r['ratio_plain']:.2f}")):
            note = note.replace(f"@{k}{tag}@", v)
    lo, hi = E["stirred_0.6"], E["stirred_0.95"]
    note = note.replace("@FACTOR@", f"{hi['ratio'] / lo['ratio']:.1f}")
    left = re.findall(r"@[A-Z0-9]+@", note)
    assert not left, left
    bad = []
    for words, figure, kept in CHECK:
        if words not in note:
            bad.append(words); print("not in the note:", words)
        if abs(figure / kept - 1) > 0.02:
            bad.append(words); print("does not fit:", words, figure, kept)
    assert not bad, bad
    assert len(OUT) < 255, len(OUT)
    with open(os.path.join(RES, OUT), "w", encoding="utf-8") as g:
        g.write(note)
    print(len(CHECK), "figures fit;", len(note.split()), "words;", OUT)


if __name__ == "__main__":
    main(sys.argv[1])
