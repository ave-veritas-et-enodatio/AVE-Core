"""Fills the result note from the stored outputs. The fixed lines are quoted from the test note, so they can not drift.
Usage: python3 le_mknote.py  (writes the note into research/)"""
import datetime
import glob
import math
import os
import re

from le_lib import HERE, load

ROOT = os.path.join(HERE, "..", "..")
PRE = glob.glob(os.path.join(ROOT, "2026-12-25_which-waves-stay-trapped*prereg.md"))[0]
NOTE = os.path.join(ROOT, "2026-12-25_what-stays-trapped-round-a-lines-end-is-an-atom-and-not-an-electron-a-trap-that-sits-at-nought-by-itself-needs-a-bias-with-three-numbers-and-ours-has-four-and-every-trap-that-stays-put-costs-far-more-than-an-electron-weighs_result.md")

plain, answer, phase, twins, bill, top = (load(n) for n in ("plain", "answer", "phase", "twins", "bill", "pass"))
hole = {n: load("hole_%d" % n) for n in (1, 2, 6)}
three, four, shape = load("twist_three"), load("twist_four"), load("twist_plain")


def p10(v, digits=1):
    """A number as a power of ten."""
    k = math.floor(math.log10(abs(v)))
    m = v / 10 ** k
    if round(abs(m), digits) >= 10:
        m, k = m / 10, k + 1
    return ("$%." + str(digits) + "f\\times10^{%d}$") % (m, k)


D = dict(TIME=datetime.datetime.now(datetime.timezone.utc).strftime("%H:%MZ"), PRE="research/" + os.path.basename(PRE))

one = plain["one end, opposite charge"]
first, second = one["first and second rate below the free one, parts in a million, closed"]
miss = one["worked over measured minus one, first and second"]
u, udep = plain["92 ends"]["rate: closed, own solver, own solver with the nucleus's size, measured"], plain["92 ends"]["depth worked over measured minus one: point, with size"]
ends = plain["ends for a rate of nought"]
ball = plain["a ball with the bias switched off"]
xmin = ball["smallest radius that traps, own lengths: closed, own solver"]
bowl_cost = ball["the bias's bowl over that ball: GeV, electron weights"][1]
D.update(P1="%.1f" % first, P2="%.2f" % second, HMISS="%.0f" % math.ceil(max(map(abs, miss)) * 1e6), XMIN="%.3f" % xmin[0], BALL=p10(bowl_cost),
         R41="%.5f" % one["depths, first over second: closed, measured"][0], R41M="%.5f" % one["depths, first over second: closed, measured"][1],
         P1M="%.2f" % (one["first in eV: held end, with the proton's recoil, measured"][2] / 510998.95e-6 * (1 + 1 / 1836.152673)),
         U="%.4f" % u[0], UM="%.4f" % u[3], R137="%.3f" % ends["rate with the nearest whole number, 137, on one spot"],
         N0="%.1f" % ends["spread over a nucleus's ball, radius in fm at that number"][0], DN="%.3f" % abs(ends["slope of the rate at nought, per end"]), NM="%.1f" % ends["the same down to minus one"],
         SW1=p10(max(abs(a / b - 1) for a, b in zip(one["the same, own solver"], (first, second)))))
D["P1"] = "%.2f" % first

left, right = answer["left half"], answer["right half"]
pull = answer["the pull of an electron's own wave, squeezed"]
rise = left["rise at 3.5e-29 m: solved, closed step times the logs"]
D.update(RISE="%.2f" % (rise[0] * 100), STEP=p10(left["rise per factor of e in distance, closed"]), STEPR=p10(right["rise per factor of e in distance, closed"]),
         LOOP=p10(left["of that by light's field through pairs"]), POINT=p10(answer["if the grip stayed on one spot (it does not): where the bias would be gone, m"]),
         SINK=p10(max(abs(v["sink of the bias it makes there"]) for v in pull.values())), SHIFT=p10(left["change of the first trapped rate, over the free rate"]),
         SW2="%.1f per cent apart at one voxel, where the closed step leaves out what lies at the ripple's range" % (100 * (rise[1] / rise[0] - 1)))
assert left["lowest value anywhere"] > 0 < right["lowest value anywhere"]

for n in (1, 2, 6):
    g = hole[n]["least grip that gains"]
    D.update({"G%d" % n: "%.2f" % g["grip"], "HG%d" % n: "{:,.0f}".format(g["whole weight, GeV"]), "H%d" % n: "%.1f" % (100 * g["hole's share of the whole"]),
              "GR%d" % n: "%.2f" % (g["least grip over the top quark's, over the electron's"][1] / 1e6)})
g1 = hole[1]["least grip that gains"]
ten = hole[1]["by grip"]["10"]
free10 = ten["whole weight, GeV"] / ten["the same over the free weight"]
wave10 = free10 * ten["trapped rate over the free one"]
hole10 = ten["whole weight, GeV"] * ten["hole's share of the whole"]
assert abs(wave10 + hole10 - ten["whole weight, GeV"]) < 1
D.update(HGEV="%.0f" % g1["whole weight, GeV"], GRE="%.1f" % (g1["least grip over the top quark's, over the electron's"][1] / 1e6), DENT="%.0f" % (100 * (1 - g1["bias at the middle"])),
         I10="{:,.0f}".format(free10), W10="%.0f" % wave10, B10="%.0f" % hole10, O10="%.0f" % (free10 - wave10 - hole10),
         WL="%.0f" % (g1["whole weight, GeV"] * (1 - g1["hole's share of the whole"])), BL="%.0f" % (g1["whole weight, GeV"] * g1["hole's share of the whole"]), GV="%.2f" % (g1["grip"] / math.sqrt(2)))

keep = four["that size for shapes that keep their level: least, middle, largest"]
size = four["that size in own lengths: least, middle, largest"]
window = four["share of the four decades within a hundredth of nought: mean, largest"]
over = four["shapes with that size over 2.5; of these the ones whose bias keeps its level"]
assert four["shapes by number of sizes, over four decades, at which the rate is nought"] == {"1": 200} and three["shapes whose rate lies within 1e-5 of nought"] == 200
assert three["shapes with more trapped waves besides, at -0.98 to 0.98"] == 200 and over[1] == 0
D.update(S4L="%.1f" % size[0], S4H="%.1f" % size[2], WIN="%.2f" % (100 * window[0]))

height = top["height of the pass, TeV"]
part = top["of it: weak field, slope of the bias, bowl, TeV"]
let = top["an electron's wave: angle off the top at which it is let go (rate 0.99), and by how much the height has fallen there, eV"]
D.update(TOP="%.2f" % height, TF="%.2f" % part[0], TS="%.2f" % part[1], TB="%.2f" % part[2], TB1="%.1f" % top["the same in units of the bias's level"], ANGLE=p10(let[0]), LETGO="%.1f" % (let[1] / 1000),
         LEFT="%.0f" % (100 * top["second way, levels on a grid: rate of the first way, of the grid, share of the left half (as heavy as W three times, then a tenth)"][3][2]))
assert all(top["rate at the top within 1e-6 of nought"].values())

D.update(RP="%.5f" % (1 - first / 1e6), RH="%.3f" % (1 - g1["hole's share of the whole"]))
D["PART"] = "%.2f" % (100 * twins["the charge's own field parts the empty and the full state from the other two by, over the free rate: closed, by the integral"][0])
lad = phase["largest miss of the cosine, by width of the stop band"]
D.update(LAD="%.1f per cent" % (100 * lad["0.01"]), LAD5="%.1f" % (100 * lad["0.05"]), CORE=p10(phase["share for it"]))

end = bill["end on a voxel of 3.5e-29 m"]
kink = bill["a kink that N waves share"]
name = "whole weight per wave kind: closed sin(pi nu)/pi, my sum"
charge = bill["charge against bowl"]
after = bill["added after the fixed lines"]
books = bill["hydrogen's books, eV"]
D.update(HELD=p10(end["field outside it if the end is held, electron weights"]), FREE="%.1f" % (100 * end["the same formula for an end that weighs what an electron does, in its weights"]),
         FREEW="%.3f" % end["the same formula for an end that weighs what an electron does, in its weights"], HOLD=p10(end["weight from which on an end counts as held there, GeV"]),
         KS="%.3f" % kink["0.5"][name][0], KO="%.3f" % (0.5 - kink["0.5"][name][0]), KM="%.4f" % kink["0.5"][name][1], KQ="%.4f" % kink["0.25"][name][1], KQC="%.4f" % kink["0.25"][name][0],
         TWOPI="%.3f" % kink["0.5"]["whole over free waves: closed, my sum"][0], PULL="−%.2f" % abs(books["pull, stored in the field"]), MOVE="+%.2f" % books["wave: rest and motion above its free weight"],
         LIGHT="%.2f" % books["light that went off"], DBL="−%.1f" % abs(books["if the shortfall of the rate is added to the field's energy"]),
         CB="%.4f" % charge["sum over the bias's level"], CBX="{:,.0f}".format(charge["sum over the electron's weight"]), RB=p10(charge["radius, m"]), EB="%.2f" % charge["field, bowl, sum, GeV"][2],
         WH="{:,.0f}".format(round(after["the bias's own length, hbar c over the ripple, m; the electron's own length over it"][1], -3)), KEV="%.1f" % list(after.values())[1], PM="1,836")

Q = {
    1600: "**Holds.** Worked over measured, less one: $%.1f\\times10^{-6}$ and $%.1f\\times10^{-6}$. Round uranium %.4f against %.4f. The depth comes out %.2f per cent too large, and %.2f with the nucleus's size let in. *Arithmetic.*" % (miss[0] * 1e6, miss[1] * 1e6, u[0], u[3], 100 * udep[0], 100 * udep[1]),
    1601: "**Holds.** On a nucleus's ball at %s ends, and the lower edge at %s. *Known from print.*" % (D["N0"], D["NM"]),
    1602: "**Holds.** %.4f, and %s electron weights. *Arithmetic.*" % (xmin[0], p10(bowl_cost, 2)),
    1603: "**Holds.** It rises by %.2f per cent on a left half and by %.3f on a right one, and sinks nowhere. The electron's own grip, squeezed, takes %s off. The rate moves by %s." % (rise[0] * 100, right["rise at 3.5e-29 m: solved, closed step times the logs"][0] * 100, D["SINK"], D["SHIFT"]),
    1604: "**Holds.** %s alone, %s for two and %s for six. The electron's grip is %s and %s million times too small, alone and with six." % (D["G1"], D["G2"], D["G6"], D["GR1"], D["GR6"]),
    1605: "**Fails in its last clause.** The lightest weighs %s GeV, %.2f million electron weights. But there the hole takes %s per cent and not a fifth. It takes a fifth at a grip of 8 and two fifths at 14." % (D["HGEV"], g1["whole over the electron's weight"] / 1e6, D["H1"]),
    1606: "**Holds,** for all 200.",
    1607: "**Fails in the size.** All 200 shapes pass nought once and only once. Those that keep the bias at its level do so between %.2f and %.2f own lengths. But of those that dip at the middle %d lie above 2.5, up to %.2f. Within a hundredth of nought come %.2f per cent, and %.2f at the most. The rate runs from +1 to −1 for one hand of the twist and the other way for the other." % (keep[0], keep[2], over[0], size[2], 100 * window[0], 100 * window[1]),
    1608: "**Holds.** %s TeV, %.1f times the bias's level, %.1f million electron weights, and an electron's wave stays within %s of a radian." % (D["TOP"], top["the same in units of the bias's level"], top["the same in electron weights"] / 1e6, D["ANGLE"]),
    1609: "**Holds as worded, with a catch.** The field parts the twins by %s per cent. Three waves without charge give two states for one end, and four for one pair if the number of waves in all stays even or stays odd. From the second pair on there are twice as many for every further pair, unless a rule fixes the evenness at each end." % D["PART"],
    1610: "**Holds, with a remark.** The ladder agrees to %.1f per cent if its stop band is 1 per cent as wide as its pass band. At 2 it misses by %.1f and at 5 by %.1f, so the cosine is a law for narrow stop bands. The electron's is narrow. A core of a voxel's size: %s." % (100 * lad["0.01"], 100 * lad["0.02"], 100 * lad["0.05"], D["CORE"]),
    1611: "**Holds.** My sum misses the closed form by %s, %s and %s per cent at a quarter, a half and three quarters. *Known from print.*" % tuple("%.2f" % (100 * abs(kink[k][name][1] / kink[k][name][0] - 1)) for k in ("0.25", "0.5", "0.75")),
    1612: "**Holds.** %s, and %s per cent." % (D["HELD"], D["FREE"]),
    1613: "**Holds.** %s m, %s GeV, %.2f million times shorter, %s times too heavy. *Arithmetic.*" % (D["RB"], D["EB"], charge["electron's own length over the radius"] / 1e6, D["CBX"]),
    1614: "**Holds** (section 6). *Remark:* where nothing heavy holds the end, as in positronium, the whole is light, but only because both weights were put in.",
}
quoted = dict(re.findall(r'^- (Q\d+): "(.*)"$', open(PRE).read(), re.M))
assert len(quoted) == 15 == len(Q)
D["LINES"] = "\n".join('- Frozen (Q%d): "%s" %s' % (n, quoted["Q%d" % n], Q[n]) for n in sorted(Q))
text = open(os.path.join(HERE, "le_note_template.txt")).read()
for k, v in D.items():
    text = text.replace("{{%s}}" % k, v)
missing = re.findall(r"{{\w+}}", text)
assert not missing, missing
open(NOTE, "w").write(text)
print(os.path.basename(NOTE), len(os.path.basename(NOTE)), "characters,", len(text.split()), "words")
