"""Fills the result note on the layer between voxel and gap from the saved numbers in out/, and stops if a verdict does not follow from them.
Usage: la_mknote.py <repository root> <clock> <test note> <its commit> <out>"""
import glob, json, math, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
root, clock, first, commit, out = sys.argv[1:6]
load = lambda name: json.load(open(os.path.join(HERE, "out", name + ".json")))
V, R = {}, {}


def sci(x, n=0):
    a, b = (("%." + str(n) + "e") % x).split("e")
    return "%s\\times10^{%d}" % (a, int(b))


inside = lambda x, a, b: bool(a <= x <= b)
signed = lambda v, n=1: ("%+." + str(n) + "f") % v
form, second, reach, paper, flat, square = load("form"), load("second"), load("reach"), load("paper"), load("flat"), load("square")
nets = {"D": load("ripple_D_3_0_32"), "G": load("ripple_G_3_0_40"), "P": load("ripple_P_3_0_32")}
touch, touch_g, weak = load("touch_32_3_0"), load("touch_G_40_3_0"), load("touch_24_2.1_0")
plain15, plain20, sides, sea, hand, three = load("where_plain_15_72_5.15536_4"), load("where_plain_20_96_5.1535_4"), load("sides"), load("sea_8"), load("hand"), load("three")
minus = lambda s: s.replace("-", "−")

# Q578: a flat layer
s = {p: form[str(p)]["slope from 1e-4 to 1e-2"] for p in (1, 2, 3, 4)}
own = {p: form[str(p)]["electron's cost"] for p in (1, 2, 3, 4)}
said = {1: 3e-7, 2: .00027, 3: .0024, 4: .007}
assert not any(abs(s[p] / p - 1) < .04 for p in s) and all(inside(own[p] / said[p], 1 / 1.5, 1.5) for p in s)
assert max(abs(form[str(p)]["whole matrix over product, less one"]) for p in s) < 1e-11 and max(x["largest difference from the closed form"] for x in second.values()) < 2e-11
begin = max(abs(form[str(p)]["slopes on the way"][0] / p - 1) for p in s)
end = [1 - form[str(p)]["slopes on the way"][-1] / p for p in (2, 3, 4)]
assert begin < .025 and max(end) - min(end) < .003 and round(100 * end[0]) == 15
V["Q578"] = ("**Fails in its first half, in size.** The slopes are %s times $p$. That is 6 to 7 per cent too low, and I had allowed 4. The second half holds: the electron's weight comes at costs of $%s$, %.5f, %.4f and %.4f.") % (
    ", ".join("%.3f" % (s[p] / p) for p in s), sci(own[1], 1), own[2], own[3], own[4])

# Q579 to Q582: the four-port net in the plain medium
low = {k: reach[k]["smallest cost"] for k in ("10", "15", "20")}
for k, x in (("10", .044), ("15", .021), ("20", .0125)):
    assert abs(low[k] / x - 1) < .25
for name in ("rest_10_0.044_40_4_5.1", "rest_15_0.0209_60_4_5.9", "rest_20_0.0124_80_4_6.5", "rest_10_0.05_40_4_7.5"):
    assert load(name)["largest of the medium's number"] < .02
assert max(abs(low[k] / x - 1) for k, x in (("10", .044 / .95), ("15", .0209 / .95), ("20", .0124 / .95))) < .005
V["Q579"] = "**Holds.** %.4f, %.4f and %.4f, each about 5 per cent above my figure. At 5 per cent below the smallest cost (0.044, 0.0209 and 0.0124) the medium slides until only the state between is left." % tuple(low.values())
need = {p: reach["edges in a radius at least, p = %d" % p] for p in (3, 4)}
assert inside(need[4], 8, 13) and inside(need[3], 13, 22)
V["Q580"] = "**Holds.** With $p=4$ the edge has to be narrower than 1/%.1f of a voxel's radius, with $p=3$ narrower than 1/%.1f." % (need[4], need[3])
even15, even20 = plain15["thickest over thinnest"], plain20["thickest over thinnest"]
assert inside(even15, 1.05, 1.35) and inside(plain15["leak over that of an even layer"], 1.1, 2.5) and min(plain15["rank of thickness with bend"], plain20["rank of thickness with bend"]) > .998
flattest, most = "flat point: bend times R^2, thickness over the mean, leak over the mean", "most bent point: the same"
assert plain15[flattest][1] < 1 < plain15[most][1] and abs(plain15[flattest][0]) < 1e-9
V["Q581"] = "**Holds.** %.2f, and %.2f times. The thickness follows the bend point by point." % (even15, plain15["leak over that of an even layer"])
cost20 = reach["20"]["p = 4"]["electron at a cost of"]
more20 = 100 * reach["20"]["p = 4"]["1 per cent more cost changes the weight by"]
assert not inside(more20, 10, 20) and more20 < 10
V["Q582"] = "**Fails in size, on the good side.** %.1f per cent. I had said 10 to 20." % more20

# Q583 and Q584: the medium with a ripple
D = nets["D"]
face = D["faces off the middle, in radii"]
assert abs(D["repeat of least energy"] / 12.56 - 1) < .01 and D["energy per volume"] < 0 and inside(face, .2, .35) and D["thickest over thinnest"] < 1.2
assert abs(D["energy per volume"] / load("ripple_D_3_0_24")["energy per volume"] - 1) < 1e-10
V["Q583"] = "**Holds.** The repeat is %.3f and the energy %s, where all voxel and all gap have 0. The halves sit %.2f of a voxel's radius off the middle, and thickest over thinnest is %.3f. But \"least\" is meant for a net that keeps its shape (section 5)." % (D["repeat of least energy"], minus("%.4f" % D["energy per volume"]), face, D["thickest over thinnest"])
g1, f1 = [100 * touch[k]["weight changes by"] for k in ("g0 up 1 per cent", "f0 up by 0.01")]
assert max(abs(g1), abs(f1)) < 20 and abs(touch["weight over the joint's level"] / touch["electron's"] - 1) < 1e-5
V["Q584"] = "**Holds.** %.1f per cent, and %.1f per cent." % (g1, f1)

# Q585 and Q586
up = sea["at 4 above the average of 2.6 and 5.4"]
one_side = -sea["voxel less gap"]
assert inside(up, .02, .2) and abs(up / load("sea_6")["at 4 above the average of 2.6 and 5.4"] - 1) < 1e-3
V["Q585"] = "**Holds.** By %.3f of a hop. But the line asks the wrong question (section 6)." % up
clocks = paper["clocks"]
assert clocks["if the weight went only as the first power"] < 1e-6 and clocks["times too much, first power"] > 1e6
V["Q586"] = "**Holds** (*arithmetic*). Less than %.2f parts in a million, even if the weight went only as the first power of the cost. With the %.1f powers found here it is %.2f. A cost that fell to nought in step with the well at a black hole's edge would be %.1f million times too much, or more." % (
    1e6 * clocks["if the weight went only as the first power"], clocks["powers of the cost in the weight, plain medium, p = 4, edge R/20"], 1e6 * clocks["so the cost follows by less than"], clocks["times too much, first power"] / 1e6)

# how touchy: every dial, by one per cent, at an edge of R/20 and in the medium with a ripple
base, edge, thinner, dearer = [load(x)["weight over the electron's"] for x in ("rest_20_0.01715_80_4_5.1", "rest_20.2_0.01715_80_3.9604_5.1", "rest_20_0.01715_80_4.04_5.1", "rest_20_0.0173215_80_4_5.1")]
again = 100 * (dearer / base - 1)
g1k, g2, sheet = 100 * touch["g0 up 1 per cent, g2 kept"]["weight changes by"], 100 * touch["g2 up 1 per cent"]["weight changes by"], 100 * touch["sheet up 1 per cent"]
dials = [abs(x) for x in (more20, again, 100 * (edge / base - 1), 100 * (thinner / base - 1), g1, g1k, g2, sheet)]
assert max(dials) < 33.3 and max(dials) == dials[2] and abs(again - more20) < .2
same = [abs(100 * touch_g[k]["weight changes by"] - x) for k, x in (("g0 up 1 per cent", g1), ("g0 up 1 per cent, g2 kept", g1k), ("g2 up 1 per cent", g2), ("f0 up by 0.01", f1))] + [abs(100 * touch_g["sheet up 1 per cent"] - sheet)]
assert max(same) < 1 and weak["f0 up by 0.01"]["weight changes by"] > .95

# the tables
rows = []
for k in ("8", "9", "10", "11", "12", "13", "15", "17", "20", "22"):
    a, b = reach[k]["p = 4"], reach[k]["p = 3"]
    show = lambda v: "%.0f" % v if v >= 9.5 else "%.1f" % v if v > 1.2 else "%.2f" % v if v > .1 else "%.3f" % v if v > .01 else "%.4f" % v
    has = "electron at a cost of" in a
    rows.append("| 1/%s | %.4f | %s | %s | %s | %s | %s |" % (k, reach[k]["smallest cost"], show(a["lightest, over the electron's weight"]), show(b["lightest, over the electron's weight"]), "%.4f" % a["electron at a cost of"] if has else "none",
                                                          "%.0f per cent" % (100 * a["1 per cent more cost changes the weight by"]) if has else "", "%.2f" % a["thickest over thinnest"] if has else ""))
ours = []
for k, name, book in (("D", "four ports", 12.56), ("G", "three ports", 10.08), ("P", "six ports", 7.88)):
    x = nets[k]
    assert abs(x["repeat of least energy"] / book - 1) < 1e-3
    ours.append("| %s | %.2f | %.3f | %s | %.2f (%.2f to %.2f) | %.2f |" % (name, book, x["repeat of least energy"], minus("%.4f" % x["energy per volume"]), x["faces off the middle, in radii"], *x["the same, least and most"], x["thickest over thinnest"]))
assert nets["G"]["energy per volume"] < nets["D"]["energy per volume"] < nets["P"]["energy per volume"] and flat["3, 0"]["energy per volume"] < nets["G"]["energy per volume"]
shapes = {"D": load("shape_3_2.5")[0], "G": load("shape_G"), "P": load("shape_P"), "plain": load("shape_plain_15")}
mid = lambda x, k: (x[k]["-0.03"] + x[k]["0.03"]) / 2
S = {q: {k: mid(x, k) for k in ("stretch along an axis", "shear along the diagonals")} for q, x in shapes.items()}
a, b = "stretch along an axis", "shear along the diagonals"
assert S["D"][a] < 0 < S["D"][b] and min(S["G"].values()) > 0 and S["P"][a] > 0 > S["P"][b] and S["plain"][a] > 0 > S["plain"][b] and shapes["plain"]["larger all round, slope"]["0.03"] < 0 > load("shape_plain_10")["larger all round, slope"]["0.03"]
many = load("shape_3_2.5") + load("shape_2.2_2.1") + load("shape_2.05_2.05")
part = [mid(x, a) / x["energy per volume"] for x in many]
assert len(many) == 5 and all(mid(x, a) < 0 < mid(x, b) and x["energy per volume"] < 0 for x in many) and all(.044 < x < .054 for x in part) and inside(-S["D"][b] / S["D"][a], 13, 16)
assert load("zone_G_3.0_0.0_2_8")["lowest of all"] > 0 > load("zone_P_3.0_0.0_1_6")["lowest of all"]
soft = {float(k): x["softest pair and the next"][0] for name in ("dial_2.2_2.6", "dial_2.7_3.1") for k, x in load(name).items()}
assert soft[2.8] > 0 > soft[2.9] and all((k < 2.85) == (x > 0) for k, x in soft.items())
row = lambda k: " | ".join(minus(signed(S[q][k], 3)) for q in ("D", "G", "P", "plain"))

# the hand, and the look ahead
assert hand["four ports, mirrored strand against the strand with its through step turned round"] < 1e-14 < .9 < hand["against the strand itself"] and hand["of these, keep its neighbors' ports too"] == 0
assert all(sides[k]["turns"] > 1 - 1e-9 for k in ("four ports", "six ports")) and sides["three ports"]["turns"] < .5 and sides["three ports"]["turns with a mirror"] > 1 - 1e-9
L, G = [three[k]["half: speed by direction, and its hand"] for k in ("three ports", "mirror image, other hand")]
assert all(x[1] == 1 and y[1] == -1 and abs(x[0] / y[0] - 1) < 1e-9 for x, y in zip(L, G)) and three["three ports"]["levels nearest the middle"][3] < 1e-6 < .1 < three["three ports"]["levels nearest the middle"][4]
v = [x[0] for x in L]
room = three["half-filled sea, 14 sheets, 216 waves"]
steps = sorted(map(float, load("steps_1.6_0.01")["rests at these thicknesses, face to face"]))
cost_energy = [x["energy for each area"] for _, x in sorted(load("steps_1.6_0.01")["rests at these thicknesses, face to face"].items(), key=lambda q: float(q[0]))]
assert len(steps) == 3 and cost_energy == sorted(cost_energy)
nepers, pulls, sizes, where = paper["nepers a kind has to lose, over the electron's"], paper["pulls over the cost's own, at u/b = 1 ħc b^3"], paper["at 5e-28 m from voxel to voxel, in m"], paper["energy per volume over u, edge R/20"]
assert abs(sizes["plain medium, sheet"] / 1.616e-35 / 2.12e5 - 1) < .01
assert all(abs(x["slope from 1e-4 to 1e-2"] / int(p) - 1) < .01 for p, x in square.items())

R.update(SOFT="%.2f" % (2.8 + .1 * soft[2.8] / (soft[2.8] - soft[2.9])), LOWT="%.0f" % min(dials), HIGHT="%.0f" % max(dials), COST20="%.1f" % (100 * cost20), NEED4="%.1f" % need[4], FACE="%.2f" % face, ONESIDE="%.1f" % one_side, THICKOFF="%.0f" % math.ceil(100 * begin), TABLE="\n".join(rows), TOUCH20="%.1f" % more20, EDGE1="%.0f" % dials[2],
         BETWEENE="%.3f" % where["between everywhere"], NETE="%.3f" % where["net with its layer"], NETS="\n".join(ours), FLATE=minus("%.4f" % flat["3, 0"]["energy per volume"]), SHEETR="%.0f" % (1 / touch["sheet in radii"]), SHEETN="%.0f" % touch["sheets from face to face"],
         G01=signed(g1), G01K=signed(g1k), G21=minus(signed(g2)), SHEET1=signed(sheet), F01=signed(f1), S1=row(a), S2=row(b), FIT3="%.2f" % sides["three ports"]["turns"], SEA4="%.2f of a" % up, TIMES="some %.0f" % (one_side / up), BETWEEN="%.2f" % pulls["between state, hops a voxel and sheet, mirror images"],
         ONE="%.1f" % (100 * pulls["one strand's sea, sides mirror images"]), MANY="%.0f" % (100 * pulls["24 strands, three families"]), SQUARE="%.1f, %.1f and %.0f" % tuple(100 * square[p]["electron's cost"] for p in ("3", "4", "5")), HOLE="%.0f" % (clocks["times too much, first power"] / 1e6),
         PTOP="%.3f" % nepers["top"], PBOT="%.2f" % nepers["bottom"], PTAU="%.2f" % nepers["tau"], PMU="%.2f" % nepers["muon"], PUP="%.2f" % nepers["up"], PNU="%.1f" % nepers["neutrino at 0.05 eV"], LIGHT="%.1f" % (100 * pulls["light between two perfect mirrors"]),
         TREM="%.1f" % math.sqrt(paper["trembling of one face, squared, in edges"]["u/b = 1 ħc b^3"]), TREMW="%.0f" % paper["weight times this from trembling, p = 4"]["u/b = 1 ħc b^3"], TREMW10="%.1f" % paper["weight times this from trembling, p = 4"]["u/b = 10 ħc b^3"], RESTS="%.1f, %.1f or %.1f" % tuple(steps),
         BISE="%.2f" % paper["bismuth selenide"]["nepers a layer"], BILAY="%.0f" % paper["bismuth selenide"]["layers for the electron's share of 150 meV"], EDGEM=sci(sizes["plain medium, edge"], 1), SHEETM=sci(sizes["plain medium, sheet"], 1), EVEN20="%.2f" % even20, EVENR="%.2f" % D["thickest over thinnest"],
         LEVELS="%.0f" % (paper["level of the voxel's own over the joint's, at 5e-28 m"] / 1e9), SECOND="%.2f" % base, SECONDT="%.1f" % again, EVENLY="%.0f" % math.ceil(1e6 * (max(v) / min(v) - 1)), ROOM="%.2f" % min(-room["highest filled"], room["lowest empty"]))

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


NAMES = {"FIRST": first, "LAST": one_note("2026-12-25_the-electrons-two-halves-can-sit-on-the-two-sides*_result.md"), "PATTERN": one_note("2026-12-25_light-does-not-survive-on-a-voxel-surface-with-no-pattern*_result.md"),
         "LINK": one_note("2026-12-23_linking-the-two-hands-a-ripple*_result.md"), "EDGE": one_note("2026-12-24_a-black-holes-edge-is-set-by-a-level*_result.md"), "COAT": one_note("2026-12-24_one-smooth-surface-does-not-carry*_result.md"),
         "LIGHT": one_note("2026-12-24_with-the-coat-in-place-one-light*_result.md"), "PUSH": one_note("2026-12-24_a-steady-one-sided-push-gives*_result.md"), "HAND": "research/2026-12-21_spherical-voxel-derivation-program_note.md",
         "HIDE": one_note("2026-12-25_the-supply-that-gives-the-electron-its-weight-does-not-hide*_result.md")}
sources = [quoted(NAMES[k], e) for k, e in (x.split("|", 1) for x in open(os.path.join(HERE, "la_result_sources.txt"), encoding="utf-8").read().strip().split("\n"))]
text = open(os.path.join(HERE, "la_note_template.txt"), encoding="utf-8").read()
R.update(CLOCK=clock, FIRST=first, COMMIT=commit, FROZEN="\n".join(lines), SOURCES="\n".join(sources))
for k, x in R.items():
    assert "<<%s>>" % k in text, k
    text = text.replace("<<%s>>" % k, x)
assert "<<" not in text and "—" not in text and "→" not in text, text[text.index("<<"):][:40] if "<<" in text else ""
open(out, "w", encoding="utf-8").write(text.rstrip("\n") + "\n")
print("written", len(text.split("\n")), "lines")
