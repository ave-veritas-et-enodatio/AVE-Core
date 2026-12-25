"""Fills the result note on a boundary with three ports from the saved numbers in out/, and stops if a verdict does not follow from them.
Usage: th_mknote.py <repository root> <clock> <test note> <its commit> <out>"""
import glob, json, math, os, re, sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
root, clock, first, commit, out = sys.argv[1:6]
load = lambda name: json.load(open(os.path.join(HERE, "out", name + ".json")))
V, R = {}, {}


def sci(x, n=0):
    a, b = (("%." + str(n) + "e") % x).split("e")
    return "$%s\\times10^{%d}$" % (a, int(b))


inside = lambda x, a, b: bool(a <= x <= b)
three, four = [[load("sheets_%s_14_%d" % (net, i)) for i in range(n)] for net, n in (("three", 4), ("four", 3))]
by = lambda r: {s["depth"]: s for s in r["sheets"] if s["smooth"]}
T, F = [by(r) for r in three], [by(r) for r in four]
best, flat = T[-1], F[-1]
held = {s: [load("held_three_%s_14_%d" % (s, i)) for i in range(3)] for s in ("0.40", "0.45")}
faces, mirrors, stack, paper, forms = [load("face_40_14_%d" % i) for i in range(3)], load("mirrors"), load("stack"), load("paper"), load("forms")
middle = {net: load("higher_%s_14_1" % net)["levels at rest"] for net in ("three", "four", "six")}
off = {d: load("higher_three_14_2_" + d)["levels at rest"] for d in ("0.08", "0.2")}
off_four = load("higher_four_14_2_0.2")["levels at rest"]
again, again_four = [{s["depth"]: s for s in load(name)["sheets"]} for name in ("again_three_14_3_12", "again_four_14_2_12")]

# Q587: which turns and mirrors keep the voxels' side
keep = {k: v["keep the voxels' side: turns, mirrors"] for k, v in mirrors.items() if k != "seconds"}
assert keep == {"three": [24, 0], "four": [24, 24], "six": [24, 24]} and mirrors["three"]["trade the sides: turns, mirrors"] == [0, 24]
V["Q587"] = "**Holds.** Three ports: 24 turns and no mirror. Four and six ports: 24 turns and 24 mirrors each. With three ports all 24 mirrors trade the two sides."

# Q588: boundaries that tension and an even push hold
for rows in held.values():
    x = [abs(r["lean"]) for r in rows]
    assert x[-1] < 1e-3 and all(3 < a / b < 4.2 for a, b in zip(x[:-1], x[1:])) and rows[-1]["bend, spread"] < 1e-5
early = [r["lean"] for r in held["0.40"] + held["0.45"] if abs(r["lean"]) >= 1e-3]
assert early == [held["0.40"][0]["lean"]] and early[0] < 1.03e-3
V["Q588"] = "**Holds.** %.6f at 0.40 and %.6f at 0.45, on 12,252 points. Cutting the triangles into four brings it down to a third or a quarter each time, so it is the covering's and not the boundary's. Only the coarsest covering at 0.40 lies just above 0.001." % (
    abs(held["0.40"][2]["lean"]), abs(held["0.45"][2]["lean"]))
assert held["0.40"][2]["points"] == held["0.45"][2]["points"] == 12252

# Q589 and Q590: sheets on three ports
d = np.array([.05, .08, .1, .15, .2])
power = float(np.polyfit(np.log(d), np.log([best[x]["lean"] for x in d]), 1)[0])
assert inside(power, 1.7, 2.3) and best[.08]["lean"] < .01 and max(abs(best[x]["lean"] / T[2][x]["lean"] - 1) for x in best) < .01
assert all(abs(best[-x]["lean"] / best[x]["lean"] + 1) < 1e-6 for x in (.08, .2, .4)) and best[.4]["left over"] < 2e-5
V["Q589"] = "**Holds.** The power is %.2f. At $0.08\\,R$ the lean is %.6f, 1 part in %d,000." % (power, best[.08]["lean"], round(1e-3 / best[.08]["lean"]))
most = max(abs(s["lean"]) for x, s in best.items() if x <= .4)
assert most < .25 and all(x in best for x in (.05, .1, .2, .3, .4)) and most == abs(best[.4]["lean"]) or abs(most - best[.4]["lean"]) < 1e-9
V["Q590"] = "**Holds.** It is %.4f at most, at $0.4\\,R$. The sheets are smooth down to there and beyond." % most

# Q591: the faces of the published medium's layer
f = [[r[k]["lean"] for r in faces] for k in ("voxels' face", "gaps' face")]
assert all(abs(x) < .05 for x in f[0]) and all(abs(x / y + 1) < 1e-4 for x, y in zip(*f))
a, b, c = f[0]
rest = c + (c - b) / ((b - a) / (c - b) - 1)
assert inside(rest, c, 1e-3)
V["Q591"] = "**Holds.** %.4f on the voxels' face and exactly the opposite on the gaps' face, on 11,100 points. It still rises a little with the fineness, toward %.5f." % (c, rest)
assert faces[2]["voxels' face"]["points"] == 11100

# Q592: four ports
worst = max(abs(s["lean"]) for s in flat.values())
assert max(abs(s["lean"]) for x in F for s in x.values()) < 1e-3 and worst < 4e-5 and all(2.5 < abs(F[i][.05]["lean"] / F[i + 1][.05]["lean"]) < 4.5 for i in (0, 1))
V["Q592"] = "**Holds.** %.6f at most, on the finest covering. It falls to about a third with each cut, so it is the covering's." % worst

# Q593: shorter waves
own = {net: [q for q in rows if .1 < q["level"] < 3 * (1 if net == "three" else 10)] for net, rows in middle.items()}
assert [q["waves"] for q in own["three"]] == [8, 4, 8, 4, 4, 8] and all(abs(q["right less left"]) < 1e-4 for q in own["three"]) and all(q["waves"] > 2 for q in own["four"])
key = "level times the root of the repeat's surface"
spread = max(max(x) / min(x) - 1 for x in zip(*[[q[key] for q in own[net][:6]] for net in ("three", "four", "six")]))
assert spread < 1.05e-3
V["Q593"] = "**Fails.** There is no such level. On the matched boundary with three ports the waves below $3\\,v/R$ come in fours and eights, and each set holds as much left as right. I had leaned on a published theorem for things with a hand, and the matched boundary has none (section 4)."

# Q594: the strand without its hand
turned = stack["the same, anywhere, by store"]
assert stack["no hand: at rest"] < 1e-9 and abs(stack["hand put in: at rest, smallest level at a store of 3"] - .6) < 1e-9
even = turned["%.3f" % stack["no hand, spin turned at each contact: store in balance"]][0]
assert even > .01 and turned["5.000"][0] < turned["8.000"][0] < turned["20.000"][0] and even < turned["5.000"][0] and stack["the same, twelve sheets with open ends, smallest level anywhere"] > .8 > 1e-3 > stack["hand put in: twelve sheets with open ends, smallest level at rest"]
V["Q594"] = "**Fails in its second half, as worded.** At rest there is no gap without the hand, %s of a hop against %.1f with it. With the turn at each contact there is one everywhere, %.2f hop. It is a plain gap and does not hold the halves (section 5)." % (sci(stack["no hand: at rest"]), .6, even)

# Q595
gev, thick = paper["electron's weight with a hundredth of the hand, GeV"], paper["times as thick"]
assert gev > 100 and inside(thick, 80, 95)
V["Q595"] = "**Holds** (*arithmetic*). %.0f GeV, and %.0f times as thick." % (gev, thick)

# the table
part = lambda x, n=2: ("%." + str(n) + "f") % (1e4 * abs(x))
rows = []
for x in (.05, .08, .1, .2, .3, .4, .5, .7):
    rows.append("| %s | %.4f | %s | %s | %s |" % (x, best[x]["level at rest"], part(best[x]["lean"], 1 if best[x]["lean"] > 1e-3 else 2), part(again[x]["lean"], 1 if again[x]["lean"] > 1e-3 else 2) if x in again else "", part(flat[x]["lean"]) if x in flat else "not smooth"))
apart = [abs(again[x]["lean"] / best[x]["lean"] - 1) for x in (.08, .2, .4, -.4)]
assert max(apart) < .06 and max(abs(s["lean"]) for s in again_four.values()) < 3e-6 and all(abs(again[x]["level at rest"] / best[x]["level at rest"] - 1) < 2e-3 for x in (.08, .2, .4))
split = {x: [1e4 * q for q in T[2][x]["lean, from two levels at 0.04/R, four directions"]] for x in (.2, .4)}
square = [best[x]["lean"] / x ** 2 for x in d]
assert max(square) / min(square) < 1.05
plain = best[.45]["lean"] * (.456 / .45) ** 2
assert inside(c / plain, .3, .4) and faces[2]["voxels' face"]["bend, spread"] < .6 * best[.45]["bend, spread"]
lean = {k: [q["lean"] for q in rows if "lean" in q and q["level"] > .5] for k, rows in off.items()}
short_four = max(q["lean"] for q in off_four if "lean" in q)
assert all(len(x) == 6 for x in lean.values()) and short_four < 1e-3

# the look ahead
ahead, fading = forms["mirror forms, hand even, step across like any other"], forms["mirror forms, hand fading to nought at the boundary"]
for q in (ahead, fading):
    L, G = q["light waves"]
    assert len(q["light waves"]) == 2 and all(x[1] == 1 and y[1] == -1 and abs(x[0] / y[0] - 1) < 1e-12 for x, y in zip(*[w["speed and hand, four directions"] for w in (L, G)]))
v = [x[0] for x in ahead["light waves"][0]["speed and hand, four directions"]]
leak, swing = forms["leak and next level by sheets on each side, step across like any other"], forms["the same, hand fading"]
steps = [math.log10(leak[str(n)][0] / leak[str(n + 4)][0]) for n in range(12, 37, 4)]
assert max(steps) - min(steps) < .05 and inside(np.mean(steps), .9, 1.1) and forms["mirror forms: image of the whole against itself"] == 0
y = [swing[str(n)][0] for n in range(8, 41)]
low = [n + 8 for n in range(1, len(y) - 1) if y[n] < y[n - 1] and y[n] < y[n + 1]]
assert low == [9, 16, 22, 24, 30, 32, 39]                    # it dips at 16, 22 to 24, 30 to 32 and 39
away = forms["mirror forms, hand even, step across like any other, 10 sheets: smallest level away from rest"]
assert away["level"] > .9 * away["a light wave there would have"]
one = [forms[k]["light waves"] for k in ("same stuff on both sides", "hand fading and changing over, but all sheets point from voxel to gap")]
for q in one:
    hands = [w["speed and hand, four directions"][0][1] for w in q]
    assert hands == [1, -1, -1, 1] and all(abs(w["sheets from the boundary, minus in the voxel"]) < 1 for w in q[1:3])
still = forms["what fades: in motion, 20 sheets, hand and direction fade, along 100"]
assert all(x[1] < .16 for x in still if x[0] <= .4) and inside(still[0][1], .05, .1) and inside(still[1][1], .1, .14)

R.update(LEFT8="%.3f" % (50 + 50 * best[.08]["lean"]), RIGHT8="%.3f" % (50 - 50 * best[.08]["lean"]), LEFT4="%.1f" % (50 + 50 * best[.4]["lean"]), RIGHT4="%.1f" % (50 - 50 * best[.4]["lean"]), TABLE="\n".join(rows), SQUARE="%.4f" % np.mean(square), FACE=part(c, 1),
         DEEP="%.4f" % best[.7]["lean"], UNEVEN8="%.0f" % (1e5 * (1 - best[.08]["share of the evenly pointing spin"])), UNEVEN4="%.1f" % (1e3 * (1 - best[.4]["share of the evenly pointing spin"])), NEXT="%.0f" % (best[.08]["next level"] / best[.08]["level at rest"]),
         SHORT8A="%.2f" % min(lean["0.08"]), SHORT8B="%.2f" % max(lean["0.08"]), SHORT2A="%.2f" % min(lean["0.2"]), SHORT2B="%.2f" % max(lean["0.2"]), SHORTFOUR="%.4f" % short_four, GAPTURN="%.2f" % even, GAP5="%.1f" % turned["5.000"][0], GAP20="%.1f" % turned["20.000"][0],
         ENDS="%.2f" % stack["the same, twelve sheets with open ends, smallest level anywhere"], ENDSHAND="%.4f" % stack["hand put in: twelve sheets with open ends, smallest level at rest"], GEV="%.0f" % gev, THICKER="%.0f" % thick,
         SLOW4="%.0f" % paper["layer of section 9DJ, edge R/20, 4 nepers an edge"]["along over across"], SLOW3="%.0f" % paper["the same with 3 nepers"]["along over across"], STRONG4="%.0f" % paper["layer of section 9DJ, edge R/20, 4 nepers an edge"]["nepers in one R"],
         STRONGM="%.0f" % paper["published medium's layer on three ports"]["nepers in one R"], MOST="%.4f" % most, FACEF="%.4f" % c, WHERE="%.1f" % ahead["light waves"][1]["sheets from the boundary, minus in the voxel"], EVENLY="%.0f" % math.ceil(1e6 * (max(v) / min(v) - 1)), NEXTLEVEL="%.2f" % ahead["next level"],
         WAVES="511", LEAK16=sci(leak["16"][0], 1), LEAK40=sci(leak["40"][0], 1), FADENEXT="%.2f" % fading["next level"], SECOND="%s, %s and %s" % (part(again[.08]["lean"]), part(again[.2]["lean"], 1), part(again[.4]["lean"], 1)), WITHIN="%.0f" % math.ceil(100 * max(apart)),
         SECONDFOUR="%.2f" % (1e4 * max(abs(s["lean"]) for s in again_four.values())), SPLITA="%.1f" % min(split[.4]), SPLITB="%.1f" % max(split[.4]), LEAN4=part(best[.4]["lean"], 1), SPLIT2A="%.1f" % min(split[.2]), SPLIT2B="%.1f" % max(split[.2]), LEAN2=part(best[.2]["lean"], 1))
assert [r["points"] for r in three] == [704, 2828, 11324, 45308] and [r["points"] for r in four] == [644, 2588, 10364]

lines = []
for text in open(os.path.join(root, first), encoding="utf-8").read().split("\n"):
    m = re.match(r'^- (Q\d+): "(.*)"\s*$', text)
    if m:
        lines.append('- Frozen (%s): "%s" %s' % (m.group(1), m.group(2), V[m.group(1)]))
assert len(lines) == 9 and sum("**Holds" in x for x in lines) == 7 and sum("**Fails" in x for x in lines) == 2


def one_note(pattern):
    found = glob.glob(os.path.join(root, "research", pattern))
    assert len(found) == 1, (pattern, found)
    return os.path.relpath(found[0], root)


def quoted(path, quote):
    text = open(os.path.join(root, path), encoding="utf-8").read().split("\n")
    hits = [i + 1 for i, x in enumerate(text) if quote in x.replace("**", "")]
    assert hits, (path, quote)
    return '- `%s`:%d: "%s"' % (path, hits[0], quote)


NAMES = {"FIRST": first, "LAST": one_note("2026-12-25_a-layer-between-voxel-and-gap-in-which-the-medium-is-neither*_result.md"), "MATCH": one_note("2026-12-24_on-the-matched-surface-light-stays-free*_result.md"),
         "GEAR": "research/2026-12-21_derivation-01-small-signal-wave-equation_result.md", "CHECK": one_note("2026-12-25_what-an-independent-check-corrects*_note.md"), "HAND": "research/2026-12-21_spherical-voxel-derivation-program_note.md"}
sources = [quoted(NAMES[k], e) for k, e in (x.split("|", 1) for x in open(os.path.join(HERE, "th_result_sources.txt"), encoding="utf-8").read().strip().split("\n"))]
text = open(os.path.join(HERE, "th_note_template.txt"), encoding="utf-8").read()
R.update(CLOCK=clock, FIRST=first, COMMIT=commit, FROZEN="\n".join(lines), SOURCES="\n".join(sources))
for k, x in R.items():
    assert "<<%s>>" % k in text, k
    text = text.replace("<<%s>>" % k, x)
assert "<<" not in text and "—" not in text and "→" not in text, text[text.index("<<"):][:40] if "<<" in text else ""
open(out, "w", encoding="utf-8").write(text.rstrip("\n") + "\n")
print("written", len(text.split("\n")), "lines")
