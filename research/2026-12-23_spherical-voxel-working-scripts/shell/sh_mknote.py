"""Fills the result note from the stored outputs. The fixed lines are quoted from the test note, so they can not drift.
Usage: python3 sh_mknote.py  (writes the note into research/)"""
import datetime
import glob
import json
import math
import os
import re

from scipy.optimize import brentq

from sh_lib import ALPHA, HERE, load

ROOT = os.path.join(HERE, "..", "..")
PRE = glob.glob(os.path.join(ROOT, "2026-12-25_does-a-line-that-ends-inside*prereg.md"))[0]
NOTE = os.path.join(ROOT, "2026-12-25_a-line-that-ends-inside-a-closed-shield-leaves-one-wave-near-nought-on-each-face-whatever-the-shape-but-the-halves-belong-to-the-wall-and-the-whole-weighs-as-much-as-a-voxels-own-level-so-they-are-not-an-electrons_result.md")

leak, port, sea, oneway, walls, depths = (load(n) for n in ("leak", "port", "sea", "oneway", "walls", "depths"))
opened = {d: load("net_open_%d" % d) for d in (2, 3, 4)}
turned = {n: load("net_round_%d" % n) for n in (-1, 0, 1, 2)}
shells = {}
for part in ("0_2", "2_4", "4_6", "6_8"):
    shells.update(load("net_shells_" + part))
with open(os.path.join(HERE, "..", "lineend", "out", "bill.json")) as f:
    held = json.load(f)["end on a voxel of 3.5e-29 m"]["field outside it if the end is held, electron weights"]


def p10(v, digits=1):
    """A number as a power of ten."""
    k = math.floor(math.log10(abs(v)))
    m = v / 10 ** k
    if round(abs(m), digits) >= 10:
        m, k = m / 10, k + 1
    return ("$%." + str(digits) + "f\\times10^{%d}$") % (m, k)


def spread(values, form="%.3f"):
    return (form + " to " + form) % (min(values), max(values))


D = dict(TIME=datetime.datetime.now(datetime.timezone.utc).strftime("%H:%MZ"), PRE="research/" + os.path.basename(PRE))

# the round shield of radius 6 and thickness 6
levels = leak["round layer, radius 6 and thickness 6"]
none, one = levels["0 lines"], levels["1 lines"]
turn = "in rounds of the inner face, of the outer face"
near = [r["rate"] for r in one if r["sort n"] == 0]
assert len(near) == 2 and all(abs(r / math.exp(-6) - 1) < 0.01 for r in near)
D.update(NEXT="%.2f" % next(r[turn][1] for r in one if r["sort n"] == 1))

# the leak, the hole
goal, own, db, slope = leak["electron over the bias's level; thickness for it in own lengths; dB; change of the rate for one per cent of thickness"]
miss = leak["leak: largest miss of exp(-thickness)"]
wall = next(r for r in depths["the wall itself joins them: spacing in m, thickness over a voxel's radius, own lengths, dB, the wall's strength in GeV"] if r[0] == 3.5e-29 and r[1] == 0.5)
R = 40.0                                                    # the shield of the second picture, in depths
hole = lambda d, x: d / (2 * R * R) * math.exp(-x / (2 * d))
one_round, narrow, four = port["voxel of radius 1.75e-29 m: one round in GeV; opening for the electron's weight, over the radius; four openings of a tenth of the radius, rate in rounds"]
D.update(GOAL=p10(goal), OWN="%.1f" % own, DB="%.0f" % db, OWNW="%.0f" % wall[2], DBW="%.0f" % wall[3], WALLGEV=p10(wall[4]), MISS="%.2f" % (100 * miss), HOLE=p10(narrow), FOUR="%.1f" % four,
         CROSS2="%.0f" % math.floor(brentq(lambda x: math.exp(-x) - hole(2, x), 2, 20)), TIMES2="%.0f" % (hole(2, own) / math.exp(-own)), ADD1="%.0f" % (100 * hole(1, own) / math.exp(-own)),
         COARSE=p10(depths["one own length of the measured bias, m; over the radius of a voxel 3.5e-29 m across"][1]), ZN="%.0f" % leak["light's own lines needed for the first wave at nought, and the rate then"][0])
D["CROSS2X"] = "%.1f" % brentq(lambda x: math.exp(-x) - hole(2, x), 2, 20)
for d in (2, 3, 4):
    D.update({"NET%d" % d: "%.4f" % opened[d]["rates"][0], "HEAD%d" % d: "%.4f" % opened[d]["face to face by head: d / (2 a b) exp(-w / 2 d)"]})

# the seas
cost = sea["cost to the sea of one face, in rounds, by number of lines"]
gev, weights = sea["one line, both faces at that radius: GeV, electron weights"]
two = sea["two lines, the same"][1]
D.update(SEA1="%.4f" % cost["1"]["zeta"], SEA2="%.4f" % cost["2"]["zeta"], SOFT1="%.4f" % cost["1"]["soft cut let go"], SOFT2="%.4f" % cost["2"]["soft cut let go"], ONEGEV=p10(gev), ONEWT=p10(weights),
         TWOWT=p10(two), SHARE=p10(sea["the two waves near nought, over the end's whole cost"]), WHOLE=p10(weights), SPREAD="%.2f" % (2 * cost["1"]["zeta"]), FIELD=p10(held))

# what could be the wall
flat = walls["twice as strong as the free side's bias: thickness, lowest eight rates"]
D.update({"BIAS%d" % t: "%.2g" % rates[0] for t, rates in flat["bias"]})
D["PLAIN"] = "%.2f of the bias outside" % min(r[0] for _, r in flat["plain"])
assert all(abs(r[0] - b[0]) < 1e-5 and max(r[:4]) < 0.2 and min(r[4:]) > 1 for (_, r), (_, b) in zip(flat["wound"], flat["bias"])) and all(max(b) < 0.2 for _, b in flat["bias"])

# the lumpy shells
count = {k: [s["%d lines" % k] for s in shells.values()] for k in (0, 1, 2)}
assert len(shells) == 8 and all(len(r["near nought"]) == k for k, rows in count.items() for r in rows)
low = [x for k in (1, 2) for r in count[k] for x in r["near nought"]]
wrong = [x for k in (1, 2) for r in count[k] for x in r["one hand: share inside the middle of the layer"]] + [1 - x for k in (1, 2) for r in count[k] for x in r["other hand: share inside the middle of the layer"]]
swap = lambda n: (turned[n]["one hand: share inside the middle of the layer"][0], turned[n]["other hand: share inside the middle of the layer"][0])
assert swap(1)[0] < 0.01 < 0.99 < swap(1)[1] and swap(-1)[1] < 0.01 < 0.99 < swap(-1)[0]
pair = [turned[2]["quarter turn, %s: size, and angle to the first in degrees" % h][1][1] for h in ("one hand", "other hand")]
assert pair == [90.0, 90.0]

table = port["one line, evenly spread: radius of the opening over the face's, rate in rounds, over half the first"]
by = port["one line that leaves by the opening: radius of the opening, lowest rate in rounds"]
light = leak["shift of each by one line, in rounds of the inner face for the inner, of the outer for the outer, times 137.036"]
through = leak["if the end turns the hands, rate of the inner wave over exp(-2 radius), at thickness 14, by radius"]
way = oneway["largest miss at 200 random places"].values()

Q = {
    1615: "**Holds.** With no line the lowest rates are %.3f rounds of the outer face and %.3f of the inner one. With one line two waves lie at %.5f of the wall's strength, which is $e^{-6}$, and the next at %.3f and 1.434 rounds, where $\\sqrt2=1.414$. *Known from print in its parts.*" % (none[0][turn][1], none[4][turn][0], near[0], next(r[turn][1] for r in one if r["sort n"] == 1)),
    1616: "**Holds,** for all eight. The waves near nought lie at %s of the wall's strength, the next ones at %s with one line and %s with two. Without a line the lowest are at %s. The largest near rate is %.4f of the next." % (spread(low, "%.4f"), spread([r["next"] for r in count[1]]), spread([r["next"] for r in count[2]]), spread([r["next"] for r in count[0]]), max(r["largest near over next"] for k in (1, 2) for r in count[k])),
    1617: "**Holds.** On the eight lumpy shields at most %.4f of a wave sits on the wrong side of the wall's middle. On a round one, turning the line round swaps the hands. *Known from print.*" % max(wrong),
    1618: "**Fails in one clause, \"whatever the radius\".** It holds to %.2f per cent for all radii and thicknesses if the line's end keeps the two hands apart. I had not said so. If the end turns one hand into the other, the inner wave has a second way, through the middle. That one goes as $e^{-2a}$ with the inner radius $a$ in depths (%.2f and %.2f times that, for radii of 3 and 6), and it spoils the rule where the radius is under half the thickness. One per cent on the thickness moves the rate by %.0f to %.0f per cent. The 12.7 holds if the measured bias is what joins the halves. If the wall does, it is %s (section 3)." % (100 * miss, through[0][1], through[1][1], -100 * slope, 100 * (math.exp(0.01 * own) - 1), D["OWNW"]),
    1619: "**Holds,** by a quarter turn on the net. With one line the wave comes back as it was, with two the pair turns %.0f degrees apart." % pair[0],
    1620: "**Holds.** The formula is good to %.0f per cent up to a tenth of the radius and to 5 at a half. If the line leaves by the opening, the lowest rate is %s rounds, and nothing lies near nought." % (math.ceil(100 * port["largest miss of the formula up to a tenth of the radius"]), spread([r for _, r in by], "%.2f")),
    1621: "**Holds.** %s and %s for each face, and %s electron weights for one line and both faces." % (D["SEA1"], D["SEA2"], D["ONEWT"]),
    1622: "**Holds.** The shifts are %.3f and %.3f times 1/137 of a round, and it takes %s lines." % (min(light), max(light), D["ZN"]),
    1623: "**Holds,** to $10^{-11}$ at 200 random places. *Known from print.*",
    1624: "**Holds.** It has to be said more strongly: neither of the two can leave the shield, not only the inner one.",
}
assert max(max(v) for v in way) < 1e-11 and all(abs(r - 1) < 0.05 for _, _, r in table)
quoted = dict(re.findall(r'^- \(Q(\d+)\): "(.*)"$', open(PRE).read(), re.M))
assert len(quoted) == 10 == len(Q)
D["LINES"] = "\n".join('- Frozen (Q%d): "%s" %s' % (n, quoted[str(n)], Q[n]) for n in sorted(Q))
text = open(os.path.join(HERE, "sh_note_template.txt")).read()
for k, v in D.items():
    text = text.replace("{{%s}}" % k, v)
missing = re.findall(r"{{\w+}}", text)
assert not missing, missing
open(NOTE, "w").write(text)
print(os.path.basename(NOTE), len(os.path.basename(NOTE)), "characters,", len(text.split()), "words")
