"""Fills the result note on the loads of light's line under a hard drive from the saved numbers in out/, and stops if a verdict does not follow from them.
Usage: tr_mknote2.py <clock> <out>"""
import json, math, os, re, sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [HERE]
clock, target = sys.argv[1:3]
import tr_net as net                                         # noqa: E402

load = lambda name: json.load(open(os.path.join(HERE, "out", name + ".json")))
port, rings, check, known, band, swing, jitter, sharp, shape, tied, tool, count = map(load, (
    "drive_port", "drive_all", "drive_check", "power_known", "power_band", "power_swing", "power_jitter", "sharp", "noise_shape", "tied", "tool", "count"))
frozen = {x: load("noise_frozen_" + x) for x in ("0.2", "0.5_mended", "1_mended", "2_mended")}
V, R = {}, {}
ONE, FAM = "charge one", "one family of known charges"
A, B = "tied part 1", "tied part 1.39"
ROWS = ("row, " + A, "row, " + B)
pc = lambda x, n=1: "%.*f" % (n, 100 * x)


def power(x, digits=1):
    a, b = ("%.*e" % (digits, x)).split("e")
    return "$%s\\times10^{%d}$" % (a, int(b)) if digits or a != "1" else "$10^{%d}$" % int(b)


# Q1311, Q1312, Q1319: the known loads
rest, own = known["all but the electron"], known["the electron's channels"]
assert max(rest) < 1e-9 and 3.5 < own["3.5e-29 m"] < 4.5
V["Q1311"] = "**Holds** (*standard*, and could hardly have failed). All other known kinds together make %s and %s of the bend, one figure for each of its two numbers. The electron's kind brings %.1f channels at $3.5\\times10^{-29}$ m and %.1f at Planck's length." % (
    power(rest[0]), power(rest[1]), own["3.5e-29 m"], own["Planck's length"])
m = known["steady magnet"]["1e+11 T"]
assert m["channels gone, H over B"] < .1 < m["channels gone, slope"] < .2
V["Q1312"] = ("**Holds but for its figure.** Each factor of ten in the field takes %.2f of a channel, with no ceiling in sight. At $10^{11}$ T the push over the flux has lost %.3f of a channel, and the slope, which is this note's own measure of giving way, %.3f. "
              "So by the slope it is more than a tenth.") % (known["each factor ten more takes, channels"], m["channels gone, H over B"], m["channels gone, slope"])
third, off = known["share of the third-order load"], known["third order from the two-photon spectrum, over alpha^2 / m^4"]["off"]
octave = known["first-order load by each octave above the threshold, channels"]
assert min(third["pairs up to 4.09 MeV"]) > .9 and max(map(abs, off)) < .01 and max(octave[1:]) / min(octave[1:]) - 1 < .01
V["Q1319"] = "**Holds.** Every octave from the second on brings %.4f to %.4f of a channel. Of the third-order load %s and %s per cent comes from pairs below 4.1 MeV, and nine tenths already from pairs below 3. The sum gives 4 and 7 back to the last digit worked." % (
    min(octave[1:]), max(octave[1:]), *(pc(x, 0) for x in third["pairs up to 4.09 MeV"]))
assert min(third["pairs up to 3.07 MeV"]) > .9

# Q1313, Q1314: one port
for q, key, lo, hi in (("Q1313", ONE, 80, 100), ("Q1314", FAM, 110, 130)):
    at = [port[k][key]["ceiling at, degrees"] for k in port]
    way = [abs(port[k][key]["ways off the kernel, largest"]) for k in port]
    assert all(lo < x < hi for x in at) and max(way) < .10 and all(port[k][key]["gives way all the way"] for k in port) and all(port[k]["one hill, at half a turn"] for k in port)
    R[q] = (min(at), max(at), min(way), max(way))
V["Q1313"] = "**Holds.** Ceiling at %.0f to %.0f degrees, and the slope follows the kernel to %s to %s per cent of what it is at rest. A coarser set of wave numbers and another port give the same to %s of the hill, and turning one port of the block of 27 cells gives it to %s." % (
    R["Q1313"][0], R["Q1313"][1], pc(R["Q1313"][2]), pc(R["Q1313"][3]), power(max(port[k]["coarser grid and another port, largest difference over the hill"] for k in port), 0),
    power(max(abs(x["in the block"] / x["endless net"] - 1) for x in check.values()), 0))
V["Q1314"] = "**Holds.** Ceiling at %.0f to %.0f degrees, kernel met to %s to %s per cent." % (R["Q1314"][0], R["Q1314"][1], pc(R["Q1314"][2]), pc(R["Q1314"][3]))

# Q1315: all rings
at, under = [], []
for k in ROWS:
    x = rings[k]
    f, c = np.array(x["flux through a ring, degrees"]), np.array(x["cost over that of a cosine with the same slope at rest"])
    at.append(x[ONE]["ceiling at, degrees"])
    under.append(1 - float(np.interp(at[-1], f, c)))
    assert (c[f <= at[-1] + 10] < 1).all() and abs(x["slope at rest over two rings' small-signal stiffness"] - 1) < 1e-3 and x["least gap"] > .9
assert max(at) < 120 and max(under) < .15
far = [abs(rings[k][key]["ways off the kernel, largest"]) for k in ROWS for key in (ONE, FAM)]
assert max(far) < .1
V["Q1315"] = "**Holds.** The ceiling lies at %.0f and %.0f degrees a ring, and there the cost is %s and %s per cent under the cosine's. The slope at rest is the ring stiffness of section 9TA to 1 part in 10,000, though it is worked another way." % (at[0], at[1], pc(under[0], 0), pc(under[1], 0))

# Q1316
many = [port[k]["electron charges in a hop time, 15 waves a side, all known kinds"] for k in ROWS]
assert all(10 < x < 40 for x in many)
V["Q1316"] = "**Holds.** %.1f and %.1f electron charges for the two tied parts." % tuple(many)

# Q1317
weak = [1 - frozen["0.2"][k]["over the quiet line"]["stiffness"] for k in (A, B)]
rule = 1 - math.exp(-.1)
assert all(.05 < x < .15 and .5 < x / rule < 2 for x in weak)
V["Q1317"] = "**Holds.** Weaker by %s and %s per cent, each to half a point, where a single ring's rule says %s." % (pc(weak[0]), pc(weak[1]), pc(rule))

# Q1318
s = sharp[B]
quiet = s["quiet"]
ways = {(o, w): s[o][w] for o in ("own store 0.03", "own store 0.1") for w in ("average", "mended")}
one = [ways[o, "average"] for o in ("own store 0.03", "own store 0.1")]
assert all(abs(x["waves a side"] - quiet["waves a side"]) <= 3 and .04 < x["miss"] < .13 for x in one)
assert all(abs(sharp[A][o]["average"]["waves a side"] - sharp[A]["quiet"]["waves a side"]) <= 3 and .04 < sharp[A][o]["average"]["miss"] < .13 for o in ("own store 0.03", "own store 0.1"))
V["Q1318"] = "**Holds.** The best number goes from %d to %d and %d, and the miss from %s per cent to %s and %s." % (quiet["waves a side"], one[0]["waves a side"], one[1]["waves a side"], pc(quiet["miss"]), pc(one[0]["miss"]), pc(one[1]["miss"]))
moves = {k: 100 * (x["miss"] - quiet["miss"]) for k, x in ways.items()}
assert sum(abs(x) > 2 for x in moves.values()) == 1 and abs(moves["own store 0.1", "average"]) > 2
R["moves"] = moves

# Q1320
least = [band[k]["least beat that takes power, hops"] for k in (A, B)]
upto = [band[k]["store from beats up to 8 hops"] for k in (A, B)]
nine = [band[k]["beats below which a tenth, half and nine tenths of the store come"][2] for k in (A, B)]
assert least[0] < 1.7 < least[1] and max(upto) < .9 and all(abs(band[k]["store from the spectrum, as a load"] / band[k]["store from the levels"] - 1) < 1e-9 for k in (A, B))
V["Q1320"] = "**Fails in its numbers, and its kind holds.** The band starts at %.2f and %.2f hops. Up to 8 hops it brings %s and %s per cent of the store. Nine tenths is reached at %.1f and %.1f hops, and the band ends at 17.5." % (*least, pc(upto[0], 0), pc(upto[1], 0), *nine)

# Q1321
h3 = [abs(swing[k]["known charges"]["third over first"]) for k in swing]
assert all(.08 < x < .16 for x in h3)
db = [swing[k]["known charges"]["harmonics at the ceiling"]["dB"]["3"] for k in swing]
assert all(abs(20 * math.log10(a) - b) < .05 for a, b in zip(h3, db))
V["Q1321"] = "**Holds.** %s to %s per cent, which is %.1f to %.1f decibels under the first. The project's own reader of records and a sum by hand agree. Even harmonics are nought." % (pc(min(h3)), pc(max(h3)), -max(db), -min(db))

# Q1322
above = [jitter[k]["own store 0.03"]["share above 1.75 hops"] for k in (A, B)]
sure = 2 * min(above) - 1
assert sure > .5
V["Q1322"] = "**Holds.** Worked along imaginary beats, where a cut is soft, %s per cent lies above. At the least %s per cent of the jitter then belongs to tones above 1.75 hops." % (pc(min(above), 0), pc(sure, 0))

# Q1323
mend = {x: [frozen[x + "_mended"][k]["over the quiet line"] for k in (A, B)] for x in ("0.5", "1", "2")}
un = [frozen["1_mended"][k]["uncertainty"]["stiffness"] for k in (A, B)]
drop = [1 - y["stiffness"] for y in mend["1"]]
assert drop[0] < .15 < drop[1]
V["Q1323"] = "**Holds for the tied part 1 and fails for 1.39.** The stiffness falls by %s and %s per cent, each to %s points." % (pc(drop[0], 0), pc(drop[1], 0), pc(max(un)))

# at the ceiling, in everyday units, for 15 waves a side
d = quiet["spacing, m"]
E, C, FLUX = 1.602176634e-19, 299792458., 6.582119569e-16
turn = math.radians(port[ROWS[1]][FAM]["ceiling at, degrees"])
field = math.radians(rings[ROWS[1]][FAM]["ceiling at, degrees"]) * FLUX / (net.E[0] @ (net.E[0] - net.E[1]) / np.linalg.norm(net.E[0] - net.E[1]) * 2.3094010767585034 * d * d)
amps = many[1] * E * C / d
shake = math.sqrt(sum(np.trace(np.array(x)) for x in shape[B]["real"]) / 4 / 27 / 240)
used = 90 * port[ROWS[1]][FAM]["slope at rest"] / tied["top speed"] * shake / many[1]
assert .1 < used < .2
F = dict(clock=clock, d=power(d), flux="%.2f" % (turn / 2 / math.pi), amps=power(amps), books=power(E * C / d), field=power(field), volts=power(field * C), over=power(field * C / 1.13e17, 0), many="%.0f" % many[1],
         shake="%.0f" % math.degrees(shake), used=pc(used, 0), one_lo=pc(min(R["Q1313"][2], R["Q1314"][2]), 0), one_hi=pc(max(R["Q1313"][3], R["Q1314"][3]), 0), rings_lo=pc(min(far), 0), rings_hi=pc(max(far), 0),
         along=power(known["index less one in 1.13e17 V/m, by the loads"]["light's field along"]), across=power(known["index less one in 1.13e17 V/m, by the loads"]["light's field across"]),
         straight=pc(1 - math.sqrt(1 - .95 ** 2), 0), area="%.0f" % known["area under the spectrum for 68.5 channels, nepers"], tall=" and ".join("%.0f" % x for x in known["mean height it needs, in charge squared"].values()),
         db1="%.0f" % math.degrees(swing[ROWS[1]]["known charges"]["swing at one decibel short, radians"]), ip3="%.1f" % swing[ROWS[1]]["known charges"]["third-order intercept, radians"],
         second=" to ".join(pc(x) for x in sorted((min(abs(swing[k][ONE]["cosines over the first"][1]) for k in swing), max(abs(swing[k][ONE]["cosines over the first"][1]) for k in swing)))),
         fourth="%.2f" % known["sum of fourth powers of the charges, e mu tau u d s c b"], seen="%.1f" % (known["sum of fourth powers of the charges, e mu tau u d s c b"] * known["measured over expected, light bending light in lead on lead"]["as a sum of fourth powers"]),
         seen_un="%.1f" % (known["sum of fourth powers of the charges, e mu tau u d s c b"] * known["measured over expected, light bending light in lead on lead"]["uncertainty"] / 2 / known["measured over expected, light bending light in lead on lead"]["as a sum of fourth powers"]),
         strong_a=pc(1 - mend["1"][1]["stiffness"], 0), strong_b=pc(mend["1"][1]["store"] - 1, 0), strong_c=pc(mend["1"][1]["root of the two"] - 1, 0), least=pc(min(y["miss"] for k in (A, B) for y in [sharp[k]["quiet"]] + [sharp[k][o][w] for w in ("average", "mended") for o in ("own store 0.03", "own store 0.1")])))
assert float(F["least"]) > 5
table = ["| waves a side | tied part | quiet | store 3 %, steps weaker | store 10 %, steps weaker | store 3 %, steps mended | store 10 %, steps mended |", "|---|---|---|---|---|---|---|"]
for k, words in ((B, "1.39"), (A, "1")):
    x = sharp[k]
    table.append("| best number, miss | %s | " % words + " | ".join("%d, %s %%" % (y["waves a side"], pc(y["miss"])) for y in [x["quiet"]] + [x[o][w] for w in ("average", "mended") for o in ("own store 0.03", "own store 0.1")]) + " |")
F["table"] = "\n".join(table)
F["low"], F["high"] = (pc(f(x["miss"] for x in [quiet, *ways.values()])) for f in (min, max))
F["biggest"] = "%.1f" % max(abs(x) for x in moves.values())
F["others"] = "%.1f" % sorted(abs(x) for x in moves.values())[-2]

pre = "".join(open(os.path.join(HERE, "..", "..", f)).read() for f in os.listdir(os.path.join(HERE, "..", "..")) if f.startswith("2026-12-25_how-do-the-loads-of-lights-line") and f.endswith("_prereg.md"))
lines = re.findall(r'^- (Q13\d\d): ("[^"]*")', pre, re.M)
assert [q for q, _ in lines] == ["Q%d" % n for n in range(1311, 1324)] and set(V) == {q for q, _ in lines}
F["lines"] = "\n".join("- Frozen (%s): %s %s" % (q, words, V[q]) for q, words in lines)
text = open(os.path.join(HERE, "tr_note2_template.txt")).read()
for k, v in F.items():
    text = text.replace("{{%s}}" % k, v)
left = re.findall(r"\{\{.*?\}\}", text)
assert not left, left
open(target, "w").write(text)
print({k: v for k, v in F.items() if k not in ("lines", "table")})
print(F["table"])
