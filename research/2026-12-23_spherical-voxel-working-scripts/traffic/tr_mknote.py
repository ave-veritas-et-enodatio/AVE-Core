"""Fills the result note on light's line made of nothing but its loads from the saved numbers in out/, and stops if a verdict does not follow from them.
Usage: tr_mknote.py <clock> <out>"""
import json, math, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [HERE]
clock, target = sys.argv[1:3]
import tr_lanes                                              # noqa: E402

load = lambda name: json.load(open(os.path.join(HERE, "out", name + ".json")))
tool, scaled, stiff, settle, held, least, mark, tied, stiff_tied, least_tied, fast, count, lanes = map(load, (
    "tool", "scaled", "stiff", "settle", "held", "least", "mark", "tied", "stiff_tied", "least_tied", "fast", "count", "lanes"))
V, R = {}, {}
FAR, PLANCK = "3.5e-29 m", "Planck's length"
REST = 137.035999


def power(x, digits=1):
    a, b = ("%.*e" % (digits, x)).split("e")
    return "$%s\\times10^{%d}$" % (a, int(b))


# Q1300: the tool
rows = [tool["endless row, " + k]["long light"] for k in ("edge", "diagonal")]
octave, waves = tool["one octave, open space"], [tool["light wave, %d" % n]["added by each octave"] for n in (52, 64)]
rough = [tool["light wave, 40"]["added by each octave"][s][3] / octave - 1 for s in (0, 1)]
assert all(-.09 < x < -.065 for x in rough)
assert all(abs(r[0] / .312 - 1) < .01 and abs(r[1] / .450 - 1) < .01 for r in rows)
assert all(abs(x / octave - 1) < .03 for w in waves for s in (0, 1) for x in w[s][1 if s else 0:]) and .03 < waves[1][1][0] / octave - 1 < .08
e, m = waves[1]
V["Q1300"] = ("**Holds for long light.** The row gives %.4f and %.4f, alike along an edge and a diagonal. The single wave adds %s for each octave on the electric side. On the magnetic side it adds %s from a wave number of 0.2 on down, "
              "for a port of length one. From 0.4 to 0.2 it is %.3f, %.0f per cent too much, because light so short still sees the net. That is with the finest of three sets of wave numbers over the zone. The coarsest one gets the longest light wrong by 7 to 9 per cent.") % (
    rows[0][0], rows[0][1], " to ".join("%.4f" % x for x in (min(e), max(e))), " to ".join("%.4f" % x for x in (min(m[1:]), max(m[1:]))), m[0], 100 * (m[0] / octave - 1))

# Q1301: a pure count
ohms = [scaled[s]["ohms, as the root of 1/(KC)"] for s in ("0.5", "1", "2")]
beats = [scaled[s]["beats of the two light waves"][0] for s in ("0.5", "1", "2")]
assert max(ohms) / min(ohms) - 1 < 1e-4 and all(abs(b / beats[1] / s - 1) < 1e-4 for b, s in zip(beats, (.5, 1, 2)))
V["Q1301"] = "**Holds** (*arithmetic*). The ohms agree to 1 part in $10^{12}$, and light's beat goes as the steps do."

# Q1302: it holds a line up
assert stiff["least against long light"] > .1 and stiff["largest of what should be nought"] < 1e-5 and min(min(x["ring against long light"]) for x in stiff["special"].values()) > .1
V["Q1302"] = ("**Holds.** At all of %d wave numbers two moves of the four cost nothing, which only turn a voxel's own angle, and the two others cost energy. The least is %.2f of what long light has, in the middle of a square face of the zone." % (
    stiff["wave numbers"], stiff["least against long light"]))

# Q1303: it settles quiet
up = settle["held up with flux"]
assert settle["starts"] == settle["different starts"] == 40 and settle["against the quiet line, 64 wave numbers, least"] > -1e-7 and settle["largest flux left in these"] < 1e-4 and len(up) == 1
over, rule = up[0]["against the quiet line, 64 wave numbers"], held["cost of that flux by the small-signal rule, for one cell"]
turns = held["whole turns through a layer of the block"]
assert held["start"] == up[0]["start"] and all(abs(t - round(t)) < 1e-6 for t in turns) and sorted(abs(round(t)) for t in turns) == [0, 0, 1, 1] and .9 < over / rule < 1
V["Q1303"] = ("**Holds.** %d of the 40 end with no flux in any of the block's %d rings, and at the quiet line's energy to a billionth of a hop. The one that is left ends higher, by %.4f hop for each cell. "
              "It kept one whole turn of flux that threads the block, which closes on itself, and has nowhere to go.") % (settle["end with no flux through any ring"], settle["rings in the block"], over)

# Q1304: how much traffic
fixed, alike = mark["waves at the mark"], mark["waves, worked alike"]
assert fixed["row"] > 80 and fixed["single"] > 80 and min(alike.values()) > 8 and mark["waves for a strength of 0.2"] > 8
V["Q1304"] = "**Fails in its number, and its conclusion holds.** It takes %.0f waves of unit charge with the row's waves and %.0f with single light waves, where I had said 80 at the most. The known kinds are worth 8." % (fixed["row"], fixed["single"])

# Q1305: known particles only
F = count["fill"]
far, planck = F[FAR], F[PLANCK]
assert max(far["share"], far["share of quarks and leptons"]) < .5 and max(planck["share"], planck["share of quarks and leptons"]) < 2 / 3
two = count["order 2"]
assert count["order 1"]["twins"]["free"]["miss"] is None and all(two["twins"][k]["miss"] is None for k in ("with the weight above 1.5 TeV", FAR, PLANCK))
V["Q1305"] = ("**Holds.** With the W they fill %.0f per cent of light's line at $3.5\\times10^{-29}$ m and %.0f at Planck's length. Without it, quarks and leptons alone, it would be %.0f and %.0f. The strong force's line gets nothing at all: what is known takes from "
              "it, so it is larger at the voxel than at 91 GeV. With twins it still cannot start from nothing.") % (100 * far["share"], 100 * planck["share"], 100 * far["share of quarks and leptons"], 100 * planck["share of quarks and leptons"])

# Q1306: the least number of pairs
KEY = "with the weight above 1.5 TeV"
ok = lambda o, n: (count[o]["%d pairs" % n][KEY]["miss"] or 9) < .10
assert not any(ok("order 2", n) for n in (1, 2)) and ok("order 2", 3) and not any(ok("order 1", n) for n in (1, 2, 3)) and ok("order 1", 4)
p3, q3, q4 = two["3 pairs"][KEY], count["order 1"]["3 pairs"], count["order 1"]["4 pairs"][KEY]
V["Q1306"] = "**Holds.** In second order three pairs come within %.1f per cent, at %s GeV. In first order three miss by %.0f per cent at least, and four come within %.1f, at %s GeV." % (
    100 * p3["miss"], power(p3["weight, GeV"]), 100 * q3["free"]["miss"], 100 * q4["miss"], power(q4["weight, GeV"]))

# Q1307 to Q1309: size and miss
N = range(3, 11)
best = {n: two["%d pairs" % n][KEY] for n in N}
assert all(1e-33 < best[n]["spacing, m"] < 2e-30 and .02 < best[n]["miss"] < .10 for n in range(3, 9))
V["Q1307"] = "**Holds.** The best spacing runs from %s m for three pairs to %s for eight, and the miss from %.1f to %.1f per cent. In first order it is %s m and %.1f per cent for any number from four on." % (
    power(best[3]["spacing, m"]), power(best[8]["spacing, m"]), 100 * best[3]["miss"], 100 * best[8]["miss"], power(q4["spacing, m"]), 100 * q4["miss"])
at = lambda n, s: 100 * two["%d pairs" % n][s]["miss"]
assert at(3, FAR) > 25 and at(3, PLANCK) < 20 and all(10 < at(n, FAR) < 25 and 20 < at(n, PLANCK) < 45 for n in range(4, 9))
V["Q1308"] = "**Fails for three pairs and holds for four to eight.** At $3.5\\times10^{-29}$ m it is %.0f per cent for three and %.0f to %.0f for the others, at Planck's length %.0f for three and %.0f to %.0f for the others." % (
    at(3, FAR), min(at(n, FAR) for n in range(4, 9)), max(at(n, FAR) for n in range(4, 9)), at(3, PLANCK), min(at(n, PLANCK) for n in range(4, 9)), max(at(n, PLANCK) for n in range(4, 9)))
spread = max(b["miss"] for b in best.values()) / min(b["miss"] for b in best.values())
assert spread < 1.5 and 1e3 < best[3]["weight, GeV"] < 1e4 and best[10]["weight, GeV"] / best[10]["level, GeV"] > 1e-5
V["Q1309"] = "**Holds.** From three to ten the misses differ by a factor of %.1f. The weights run from %s to %s GeV, the last a ten-thousandth of the voxel's level." % (spread, power(best[3]["weight, GeV"]), power(best[10]["weight, GeV"]))
assert 5e-5 < best[10]["weight, GeV"] / best[10]["level, GeV"] < 2e-4

# Q1310: masses and time
L = count["limits"]
grow = [L["if voxels stretched, " + k] for k in ("known particles, with the W", "known quarks and leptons")]
assert L["times too much"] > 1e6 and min(g["times too much"] for g in grow) > 1e4
V["Q1310"] = "**Holds** (*arithmetic*). More traffic near a mass is out by a factor of %s, stretched voxels by %s to %s." % (power(L["times too much"]), power(min(g["times too much"] for g in grow), 0), power(max(g["times too much"] for g in grow)))

# the known particles, both sizes
chan = lambda x: x / 2
ohm = lambda x: format(376.730313 * REST / x, ",.0f")
seen = F["seen directly up to 91 GeV"]
R["KNOWN"] = "\n".join("| %s | %.1f | %.1f | %s ohms | %s ohms |" % (name, chan(f["known particles, with the W"]), chan(f["one over light's strength at the voxel"]), ohm(f["known particles, with the W"]), ohm(f["one over light's strength at the voxel"]))
                       for name, f in (("$3.5\\times10^{-29}$ m", far), ("Planck's length", planck)))
own = F["one light wave of charge one, octaves"]
R.update(K1="%.1f" % chan(far["known particles, with the W"]), K2="%.1f" % chan(planck["known particles, with the W"]), H1="%.1f" % chan(far["one over light's strength at the voxel"]), H2="%.1f" % chan(planck["one over light's strength at the voxel"]),
         KO1=ohm(far["known particles, with the W"]), KO2=ohm(planck["known particles, with the W"]), HO1=ohm(far["one over light's strength at the voxel"]), HO2=ohm(planck["one over light's strength at the voxel"]),
         SEEN="%.1f" % seen["channels"], SEENP="%.0f" % (100 * seen["share"]), E1="%.1f" % chan(own[FAR]), E2="%.1f" % chan(own[PLANCK]),
         OCT1="%.0f" % far["octaves from the electron's length"], OCT2="%.0f" % planck["octaves from the electron's length"], F1="%.1f" % chan(far["quarks and leptons alone"]), F2="%.1f" % chan(planck["quarks and leptons alone"]),
         W1="%.1f" % (chan(far["quarks and leptons alone"]) - chan(far["known particles, with the W"])), W2="%.1f" % (chan(planck["quarks and leptons alone"]) - chan(planck["known particles, with the W"])),
         Y1=", ".join("%.1f" % x for x in far["one over the three strengths at the voxel"]), Y2=", ".join("%.1f" % x for x in planck["one over the three strengths at the voxel"]),
         COIN="%.1f" % planck["the coincidence, W left out"], COINW="%.0f" % planck["with the W"])
assert abs(planck["the coincidence, W left out"] / REST - 1) < 2e-3 and abs(1 / (1 / float(R["KO1"].replace(",", "")) + 1 / float(R["HO1"])) - 376.7) < .5

# pairs
R["PAIRS"] = "\n".join("| %d | %s m | %.1f per cent | %s GeV | %s GeV | %.0f per cent | %.0f per cent |" % (n, power(best[n]["spacing, m"]), 100 * best[n]["miss"], power(best[n]["weight, GeV"]), power(best[n]["level, GeV"]), at(n, FAR), at(n, PLANCK)) for n in N)
for b in best.values():
    x = b["errors"]
    assert x["weak force"] > .04 and x["rest of the charge"] < -.04 and x["strong force"] < -.04
shares = [b["weak share"] for b in best.values()]
y91 = count["measured, one over the three strengths at 91 GeV"]["2"]
light91 = 5 / 3 * y91[0] + y91[1]
R.update(SHARES="%.3f to %.3f" % (min(shares), max(shares)), SHARE="%.3f" % (y91[1] / light91), L91="%.0f to %.0f" % tuple(sorted(f([b["one over light's strength at 91 GeV"] for b in best.values()]) for f in (min, max))), LM="%.0f" % light91,
         P3S=power(best[3]["spacing, m"]), P10S=power(best[10]["spacing, m"]), PM="%.0f to %.0f" % (100 * best[10]["miss"], 100 * best[3]["miss"]))
other = [100 * count["order 2, from a strength of %s" % s]["%d pairs" % n][KEY]["miss"] for s in ("1.0", "0.3") for n in N]
R["OTHER"] = "%.1f to %.1f" % (min(other), max(other))
case = count["published case"]
R["CASE"] = "%.1f, %+.1f and %+.1f" % tuple(100 * x for x in case["errors"])
assert abs(case["worst"] - .08) < .006
S = count["the strong force's line alone, in one to four orders: nepers from the weight to the voxel"]
level = lambda n, o, a: S["%d pairs" % n]["weight, GeV"] * math.exp(S["%d pairs" % n][o][a])
R.update(S32=power(level(3, "2 orders", "1")), S33=power(level(3, "3 orders", "1")))
assert S["3 pairs"]["4 orders"]["1"] is None and max(level(n, "2 orders", "1") / level(n, "3 orders", "1") for n in range(4, 11)) < 2.5 and level(3, "2 orders", "1") / level(3, "3 orders", "1") > 10

# lanes
T, A = "tied part 1.39", "tied part 1"
free = lanes["size left free"]
cell = lambda size, h: lanes[size]["best whole number, " + h]
R["LANES"] = "\n".join("| %s | %d, %.0f per cent | %d, %.0f per cent | %d, %.1f per cent, at %s m |" % (
    name, cell(FAR, h)["lanes a side"], 100 * cell(FAR, h)["miss"], cell(PLANCK, h)["lanes a side"], 100 * cell(PLANCK, h)["miss"], free[h]["lanes a side"], 100 * free[h]["miss"], power(free[h]["spacing, m"]))
    for name, h in (("1.39, light as fast as the electron", T), ("1, as in section 9DL", A)))
full = lambda size: lanes[size]["lanes a side that fill"][T]["magnetic"]
R["FULL"] = "\n".join("| %s | %s |" % (name, " | ".join("%.1f" % full(size)[k] for k in ("light", "strong force", "weak force", "rest of the charge"))) for name, size in (("$3.5\\times10^{-29}$ m", FAR), ("Planck's length", PLANCK)))
assert free[T]["whole numbers within 10 per cent"] == [15, 16] and free[A]["whole numbers within 10 per cent"] == [16] and free[T]["lanes a side"] == 15 and free[A]["lanes a side"] == 16
near16 = free[T]["each"]["16"]
low, high = sorted((near16["spacing, m"], free[T]["spacing, m"]))
R.update(LMISS="%.0f" % (100 * free[T]["miss"]), LLOW=power(low, 0), LHIGH=power(high, 0), L16="%.1f" % (100 * near16["miss"]), L16S=power(near16["spacing, m"]), LA="%.1f" % (100 * free[A]["miss"]),
         L1="%.0f" % (100 * cell(FAR, T)["miss"]), L2="%.0f" % (100 * cell(PLANCK, T)["miss"]), LANY1="%.0f" % (100 * lanes[FAR]["least miss with any common value"]["miss"]), LANY2="%.0f" % (100 * lanes[PLANCK]["least miss with any common value"]["miss"]),
         TE="%.4f" % lanes["load of one wave"][T]["electric"], TB="%.4f" % lanes["load of one wave"][T]["magnetic"], TS="%.4f" % tied["light over electron"], AS="%.2f" % math.sqrt(rows[0][1] / rows[0][0]))
six = 8 / 3 * tr_lanes.put(6, "magnetic", T) / far["one over light's strength at the voxel"]
R["SIX"] = "%.0f" % (100 * six)
assert .35 < six < .45
assert abs(tied["light over electron"] - 1) < 5e-4 and 100 * free[T]["miss"] < 9

sizes = [two["%d pairs" % n][s]["miss"] for n in N for s in (FAR, PLANCK)] + [cell(s, h)["miss"] for s in (FAR, PLANCK) for h in (T, A)]
R["WORST"] = "%.0f" % (100 * min(sizes))
assert sum(.185 < x < .25 for x in sizes) >= len(sizes) - 3

# the four-port net
R.update(ZONE="%.2f" % stiff["least against long light"], ZONET="%.2f" % stiff_tied["least against long light"], KAPPA="%.4f" % stiff["ring stiffness, long light"], KAPPAT="%.4f" % stiff_tied["ring stiffness, long light"],
         OVER="%.4f" % over, RULE="%.4f" % rule, SOFT="%.0f" % (100 * (1 - over / rule)), FLUX="%.2f" % max(held["flux through a ring, mean for each kind of ring"]), RANDOM="%.3f to %.3f" % tuple(settle["random angles, over the quiet line, least and most"]),
         HEX="%.2f" % min(stiff["special"]["middle of the hexagon"]["ring against long light"]), NOUGHT=power(stiff["largest of what should be nought"], 0))
points = [min(stiff["along one way"][s]["ring against long light"]) for s in ("0.1", "0.2", "0.4", "0.8", "1.2", "1.6", "2")]
assert stiff_tied["least against long light"] > .7 and min(points) > .75
second = mark["jitter at the freezing point, time without steps"] / mark["the mark fixed beforehand"]
t = least_tied["a wave of the endless row"]["waves of unit charge at the mark"], least_tied["a single light wave"]["waves of unit charge at the mark"]
marks = [fixed["row"], fixed["single"], alike["row"], alike["single"], t[0], t[1], t[0] / second, t[1] / second]
R.update(M1="%.0f" % fixed["row"], M2="%.0f" % fixed["single"], M3="%.0f" % alike["row"], M4="%.0f" % alike["single"], M5="%.0f" % t[0], M6="%.0f" % (t[0] / second), MLOW="%.0f" % min(marks), MHIGH="%.0f" % max(marks),
         LIMIT="%.0f" % mark["waves for a strength of 0.2"], PNEED="%.0f to %.0f" % (lanes["pairs needed for the mark"]["worked alike"], math.ceil(lanes["pairs needed for the mark"]["as fixed"])))
need = lanes["lanes a side needed for the mark"]
R["LNEED"] = "%.0f to %.0f" % (min(v for h in need.values() for v in h.values()), max(v for h in need.values() for v in h.values()))
assert 40 <= float(R["MLOW"]) <= 45 and 90 <= float(R["MHIGH"]) <= 95 and R["LNEED"] == "3 to 6"

# beats faster than the traffic
owns = fast["own store, as a part of what the waves bring"]


def enough(h, waves=240):
    J = [math.log(x / waves) for x in fast[h]["jitter of one wave, all beats"]]
    goal = math.log(mark["the mark fixed beforehand"])
    i = next(i for i in range(len(J)) if J[i] < goal)
    a, b = math.log(owns[i - 1]), math.log(owns[i])
    return math.exp(a + (b - a) * (J[i - 1] - goal) / (J[i - 1] - J[i]))


for h in (T, A):
    a, b = fast[h]["check, slow answer at every beat"]
    assert abs(a / b - 1) < 1e-6
small = 100 * enough(T), 100 * enough(A)
assert 2 < small[0] < 3 and 4.5 < small[1] < 5.5
R.update(OWN1="%.0f" % small[0], OWN2="%.0f" % small[1])

# limits
R.update(CLOCK=power(L["clocks near a mass, change of 1/137 for the depth, at most"]), NEAR=power(L["times too much"], 0), STRETCH="%s to %s" % (power(min(g["times too much"] for g in grow), 0), power(max(g["times too much"] for g in grow), 0)),
         DRIFT="%s to %s" % (power(min(g["per year"] for g in grow)), power(max(g["per year"] for g in grow))), DRIFTL=power(L["clocks in time, per year, at most"]))

# the verdict by the rule fixed beforehand
within = [n for n in N if best[n]["miss"] < .10]
hits = [n for n in N if best[n]["miss"] < .03]
assert len(within) == 8 and not hits and free[T]["miss"] > .03 and free[A]["miss"] > .03
R["CLOCK_"] = clock

lines = {}
prereg = [f for f in os.listdir(os.path.join(HERE, "..", "..")) if f.startswith("2026-12-25_is-68-to-1-a-count") and f.endswith("_prereg.md")]
assert len(prereg) == 1
for q, words in re.findall(r'^- (Q13\d\d): "(.*)"$', open(os.path.join(HERE, "..", "..", prereg[0])).read(), re.M):
    lines[q] = words
assert sorted(lines) == ["Q%d" % i for i in range(1300, 1311)] == sorted(V)
R["LINES"] = "\n".join('- Frozen (%s): "%s" %s' % (q, lines[q], V[q]) for q in sorted(lines))
R["PREREG"] = prereg[0]

text = open(os.path.join(HERE, "tr_note_template.txt")).read()
used = set(re.findall(r"<<([A-Z0-9_]+)>>", text))
assert used <= set(R), used - set(R)
print("not used:", sorted(set(R) - used))
text = re.sub(r"<<([A-Z0-9_]+)>>", lambda m: str(R[m.group(1)]), text)
open(target, "w").write(text)
