"""The figures of the two result notes, worked from the saved outputs. Every verdict on a fixed line is an assert here, also for a line that fails. Usage: od_figures.py"""
import json
import math
import os

HERE = os.path.dirname(os.path.abspath(__file__))
load = lambda name: json.load(open(os.path.join(HERE, name + ".json")))
LAWS = ("plain", "closing", "opening", "square root", "fourth root", "shut")
UNEVEN = ("Weaire-Phelan", "cubes, shaken", "random 1", "random 2", "random 3")
HBARC, VOXEL, PULL = 0.1973269804, 3.5e-14, 0.9            # GeV fm, fm, GeV per fm


def power(v, d=1):
    e = math.floor(math.log10(abs(v)) + 1e-12)
    m = round(v / 10 ** e, d)
    if m >= 10:
        m, e = m / 10, e + 1
    return "$%.*f\\times10^{%d}$" % (d, m, e)


def steps(foam, law):
    """What one more voxel of distance costs at 2 to 4, 4 to 6 and 6 to 8 voxels, the mean over three directions; each load's own cost alone is taken off."""
    r = {(p["axis"], p["far"]): p for p in load("walls_%d_%s" % (foam, law.replace(" ", "_")))["pairs"]}
    left = lambda k, f: r[k, f]["energy"] - sum(r[k, f]["each alone"])
    return [sum((left(k, b) - left(k, a)) / (r[k, b]["distance"] - r[k, a]["distance"]) for k in range(3)) / 3 for a, b in ((2, 4), (4, 6), (6, 8))]


def sync():
    """What a trip round a ring of walls leaves of a phase, by the size of the ring in fm: for color's plain load, by the recursion without quarks, and for one charge of light."""
    m = load("mix")["three phases that mix, for the measured pull"]
    start = [m["stiffness at the voxel"]] + m["stiffness left after each doubling"]
    color = [(VOXEL * 2.0 ** n, math.exp(-4 / 3 / (2 * x))) for n, x in enumerate(start)]
    color = [c for c in color if c[0] < .99 * m["size of blocks in fm"][0]] + [(s, math.exp(-c)) for s, c in zip(m["size of blocks in fm"], m["cost of one line"])]
    return color, math.exp(-4 * math.pi / 137.036 / 2)


def side(root=None):
    """The note on a quark's odd side."""
    out, f = {}, lambda x, d=2: "%.*f" % (d, x)
    # Q1513: two of its numbers fail
    s = {law: [steps(n, law) for n in (1, 2)] for law in LAWS}
    share = {law: [v[2] / v[0] for v in s[law]] for law in LAWS}
    for law in LAWS:
        for n in (1, 2):
            w = load("walls_%d_%s" % (n, law.replace(" ", "_")))
            assert abs(w["even flow kept"] - 1) < 1e-10 and w["worst load lost"] < 4e-3 and w["voxels"] == 13824
    assert not all(.17 <= x <= .22 for x in share["plain"]) and .16 < sum(share["plain"]) / 2 < .17
    assert all(x <= .3 for x in share["closing"] + share["opening"])
    assert not any(.85 <= x <= 1.15 for x in share["shut"]) and all(.7 < x < .76 for x in share["shut"])
    assert all(abs(x - .42) <= .1 for x in share["square root"]) and all(abs(x - .65) <= .1 for x in share["fourth root"])
    box = load("check_1")
    far = box["shut"]["steps at 12 to 16, 16 to 20, 20 to 24"], box["plain"]["steps at 12 to 16, 16 to 20, 20 to 24"]
    assert all(.048 < x < .054 for x in far[0]) and all(x < .0006 for x in far[1])
    assert all(abs(box[law]["share"] - sum(share[law]) / 2) < .055 for law in LAWS)
    by_head = {"plain": "0.17", "closing": "0.17, far out", "opening": "0.17, far out", "square root": "0.42", "fourth root": "0.65", "shut": "1, far out"}
    said = {"plain": "plain, voltage in step with flow", "closing": "saturating, closing", "opening": "saturating, opening", "square root": "voltage as the square root of the flow", "fourth root": "voltage as the fourth root", "shut": "**shut, a voltage that stays**"}
    out["WALLS"] = "\n".join("| %s | %s | %s | %s | %s |" % (said[law], " and ".join(f(x) for x in share[law]), f(box[law]["share"]), by_head[law], {"plain": "yes", "closing": "yes", "opening": "yes", "square root": "just not", "fourth root": "no", "shut": "**no**"}[law]) for law in LAWS)
    out["SHUT STEPS"] = ", ".join(f(sum(x[k] for x in s["shut"]) / 2, 3) for k in range(3))
    out["PLAIN STEPS"] = ", ".join(f(sum(x[k] for x in s["plain"]) / 2, 4) for k in range(3))
    out["SHUT FAR"], out["PLAIN FAR"] = ", ".join(f(x, 3) for x in far[0]), ", ".join(f(x, 4) for x in far[1])
    out["SHUT SHARES"], out["PLAIN SHARES"] = " and ".join(f(x) for x in share["shut"]), " and ".join(f(x) for x in share["plain"])
    # Q1514: the start fails, the rest holds
    m = load("mix")
    lost = {k: [abs(x) for x in m["lost at a doubling"][k]["worked, by stiffness at the start"].values()] for k in ("three phases that mix", "two labels that mix", "one phase by itself")}
    assert all(.0937 < x < .0947 for x in lost["three phases that mix"]) and all(.0624 < x < .063 for x in lost["two labels that mix"]) and max(lost["one phase by itself"]) < 1e-12
    one, three = m["one phase by itself, 44 doublings from 5.1"], m["three phases that mix, for the measured pull"]
    assert abs(one["left"] / 5.1 - 1) < 1e-6 and abs(one["two lines against one"] - 4) < 1e-6
    begin = three["stiffness at the voxel"]
    assert not abs(begin - 5.1) <= .2 and 4.39 < begin < 4.41
    size, two = three["size of blocks in fm"], three["two alike against one"]
    at = min(range(len(size)), key=lambda i: abs(size[i] / (VOXEL * 2.0 ** 47) - 1))
    assert 2.0 <= two[at] <= 2.15 and abs(size[at] / (VOXEL * 2.0 ** 47) - 1) < 1e-9
    exact = m["lost at a doubling"]["exact law of long waves, three and two"]
    assert abs(exact[0] - .0966) < 1e-4
    out["START"], out["START STRENGTH"] = f(begin), f(4 * math.pi * begin, 1)
    out["LOST THREE"], out["LOST TWO"] = "%.4f to %.4f" % (min(lost["three phases that mix"]), max(lost["three phases that mix"])), "%.4f to %.4f" % (min(lost["two labels that mix"]), max(lost["two labels that mix"]))
    color, light = sync()
    left = dict((round(a, 3), b) for a, b in color)
    out["BLOCKS"] = "\n".join("| %s | %s | %s | %s | %s |" % (f(a), f(c, 2 if c < 10 else 0), f(t), f(o), ("%.2f" % math.exp(-c) if math.exp(-c) > .1 else "%.3f" % math.exp(-c) if math.exp(-c) > .01 else power(math.exp(-c), 0))) for a, c, t, o in list(zip(size, three["cost of one line"], two, three["one and its opposite side by side against one"]))[:5])
    out["SYNC START"], out["SYNC LIGHT"] = f(color[0][1]), f(light)
    pull = m["pull by stiffness at the voxel, GeV per fm"]
    out["PULLS"] = "\n".join("| %s | %s | %s |" % (k, f(4 * math.pi * float(k), 1), "%.0f" % v if 10 < v < 1000 else f(v) if .01 < v <= 10 else power(v)) for k, v in pull.items() if k in ("3.00", "3.50", "4.00", "4.50", "5.00", "5.50"))
    # Q1515
    n = load("numbers")
    v, more = n["the strong push at the voxel"], n["one per cent more strength at the voxel"]["pull grows by"]
    own, thirds = n["the voxel's own pull"], m["a count in threes alone"]["how finely the strength has to be set for 44 doublings"]
    assert 2.86 <= v["stiffness of a wall for the odd parts"] <= 2.96 and 36.0 <= v["one over the strength"] <= 37.2 and 1.6 <= more <= 1.75 and abs(own["GeV per fm"] / 1.6e26 - 1) < .02 and thirds < 1e-15
    out.update({"VOXEL STIFF": f(v["stiffness of a wall for the odd parts"]), "VOXEL STRONG": f(v["one over the strength"], 1), "ONE PER CENT": f(more), "OWN": power(own["GeV per fm"]), "OWN SHARE": power(own["measured over own"], 0), "THIRDS FINE": power(thirds, 0)})
    out["DOUBLINGS"] = f(v["doublings to half a femtometer"], 0)
    fine = n["the strong push at 1e-31 m"]
    out["FINE STIFF"], out["FINE CHANNELS"], out["FINE DOUBLINGS"] = f(fine["stiffness"]), f(fine["channels"], 0), f(fine["doublings to half a femtometer"], 0)
    p = n["the three pushes at the voxel, one over the strength"]
    out["CHANNELS LIGHT"], out["CHANNELS COLOR"] = f(p["channels, light and color"][0], 0), f(p["channels, light and color"][1], 0)
    out["CHANNELS LOST"], out["CHANNELS LOST QUARKS"] = f(2 * math.pi * exact[0]), f(2 * math.pi * exact[0] * 7 / 11)
    # Q1516
    r = load("rungs")
    assert abs(r["ratio"] - .589) < 1e-3 and abs(r["spreading alone"]["ratio"] - .185) < 1e-3 and abs(r["bundled alone"]["ratio"] - .819) < 1e-3
    pulls = [x["pull, GeV per fm"] for x in r["both"]]
    assert all(.7 <= x <= 1.2 for x in pulls) and all(abs(x["steps, MeV"][0] - 563) < .01 and abs(x["steps, MeV"][1] - 331.7) < .01 for x in r["both"])
    out["RUNG PULLS"] = "%.2f to %.2f" % (min(pulls), max(pulls))
    out["RUNG SIZES"] = ", ".join(f(x) for x in r["both"][1]["distance apart in each level, fm"])
    out["ALIKE AT"] = f(r["both"][1]["distance at which both pull alike, fm"])
    # Q1524
    c = n["screening, from the sum over levels"]
    assert abs(c["as charges alone, two spin directions"] - 1 / 3) < 1e-5 and abs(c["of it as magnets"] - 4) < 1e-5 and abs(c["a wave like the strong push's own"] - 11 / 3) < 1e-5 and abs(c["an electron's two halves, filled levels count the other way"] + 2 / 3) < 1e-5
    # Q1518 and Q1519
    b = load("blind")
    signed, alike = b["with the sign of the order"], b["all orders alike"]
    assert signed["largest change under twenty turns drawn at random"] < 1e-12 and signed["two voxels change places, marks that exclude"] == "stays as it is" and alike["largest change under twenty turns drawn at random"] > 1 and alike["two voxels change places, marks that exclude"] == "changes its sign"
    assert all((w > 0) == (int(k) % int(q) == 0) for q, row in b["blind units by phases and sides"].items() for k, w in row.items())
    g = b["turns of the five places that a whole unit does not notice"]
    assert g["parts"] == [8, 3, 1] and g["directions"] == 12 and not g["of them mix a side with an end"] and g["if a voxel could mix a side with an end"] == 24
    assert all(abs(x + 1 / 3) < 1e-9 for x in g["its charges, for the three sides and the two ends"][:3]) and all(abs(x - .5) < 1e-9 for x in g["its charges, for the three sides and the two ends"][3:])
    # Q1520 to Q1522
    five = load("five")
    plain = {k: r for k, r in five.items() if k != "one voxel" and r["three at each seam and four at each corner"]}
    assert len(plain) == 7 and all(r["seams that touch five different voxels"] == r["seams"] for r in plain.values())
    for k in UNEVEN:
        r = plain[k]
        assert (r["two books"]["free numbers"], r["two books"]["counts in"]) == (1, []) and max(abs(x + 1 / 3) for x in r["two books"]["charges"]["a side"]) < 1e-9 and max(abs(x - .5) for x in r["two books"]["charges"]["an end"]) < 1e-9
        assert (r["phases and labels"]["free numbers"], r["phases and labels"]["counts in"]) == (4, [])
    assert plain["Kelvin"]["two books"]["free numbers"] == 4 and all((r["one book"]["free numbers"], r["one book"]["counts in"]) == (0, [5]) for r in plain.values())
    assert five["one voxel"]["ways"] == 32 and five["one voxel"]["the same list as one family with its opposites"]
    names = {"Kelvin": "Kelvin's", "Weaire-Phelan": "Weaire and Phelan's", "cubes, shaken": "cubes, shaken", "random 1": "random 1", "random 2": "random 2", "random 3": "random 3", "three-port net, swollen": "three-port net, swollen"}
    out["FIVES"] = "\n".join("| %s | %d | %d | %d | %d | %s |" % (names[k], r["seams"], r["seams that touch five different voxels"], r["two books"]["free numbers"], r["phases and labels"]["free numbers"], "fives" if r["one book"]["counts in"] == [5] else "?") for k, r in plain.items())
    # Q1523: holds, but the guess was wrong
    swaps, shift = [x for n in (1, 2, 3) for x in load("swap_%d" % n)["swaps"]], []
    for x in swaps:
        for what in ("two books", "phases and labels"):
            assert x[what]["the unit of the lost seam can be handed on"] and x[what]["an end that moves to another voxel can be mended"] and x[what]["counts in"] == []
        k = x.get("units that shift to hand it on, fewest found and proven lower bound")
        if k:
            assert abs(k[0] - k[1]) < 1e-6
            shift.append(k[0])
    assert sorted(set(shift)) == [3, 5] and len(swaps) == 18 and len(shift) == 9
    other = [x for n in (1, 2, 3) for x in load("check_3")["fewest units, by the program and by looking through all pairs, foam %d" % n]]
    assert [a for a, _ in other] == shift and all(q == a or (a == 5 and q == "more than 4") for a, q in other)
    out["SWAPS"], out["SHIFT"] = str(len(swaps)), "3 in %d and 5 in %d of the %d" % (shift.count(3), shift.count(5), len(shift))
    # second ways
    c2, c3, c4 = load("check_2"), load("check_3"), load("check_4")
    assert abs(c2["one over the strong push's strength at the voxel, closed form"] / v["one over the strength"] - 1) < 1e-8 and all(abs(a / b - 1) < 1e-7 for a, b in c2["one doubling, cost of one line and of two alike, two ways"])
    assert abs(c2["bottom steps by stepping outward, MeV"][0] - 563) < .01 and abs(c2["bottom steps by stepping outward, MeV"][1] - 331.7) < .01 and abs(c2["two labels, stiffness lost at a doubling from 12, by adding up over the turn"] - .0626) < 1e-3
    assert c3["random 1"] == c3["random 3"] == {"one book": 0, "two books": 1, "phases and labels": 4} and c3["Kelvin"] == {"one book": 0, "two books": 4, "phases and labels": 10}
    turns = c4["largest change of a whole unit under finite turns"]
    assert turns["three with three, two with two, no turn of all in all"] < 1e-12 and min(turns["the same with a turn of all left in"], turns["sides mixed with ends"]) > .5
    # added after the fixed lines: a whole unit under the seam's own turns and mirrors, and what saving energy would pick
    u, c5 = load("signs"), load("check_5")
    turns, mirrors = [x for x in u["moves"] if x["turn or mirror"] == "turn"], [x for x in u["moves"] if x["turn or mirror"] == "mirror"]
    assert len(turns) == len(mirrors) == 6 and u["marks of a whole unit"] == 5 and u["line ends on the four strands that one side mark changes"] == [2] and u["worst miss of blindness"] < 1e-12
    assert [sum(x["marks that share"][k] < 0 for x in turns) for k in ("sides", "ends", "both")] == [3, 3, 0] and all(x["marks that share"]["both"] == -1 for x in mirrors)
    assert all(v == 1 for x in u["moves"] for v in x["marks that exclude"].values())
    for x in u["lowest level"]:
        k = x["strength of a unit over the cost of a mark"]
        assert abs(x["signed orders"] - c5["signed orders, strength %s" % k]) < 1e-9 and abs(x["all orders alike"] - c5["all orders alike, strength %s" % k]) < 1e-9 and x["all orders alike"] < x["signed orders"]
        if k == 1:
            out["LOW SIGNED"], out["LOW ALIKE"] = "−" + f(-x["signed orders"]), "−" + f(-x["all orders alike"])
    out["WALL VOLT"] = f(PULL * 1e9 * VOXEL * 1e6, 1)         # millionths of an electronvolt for a whole load through one wall
    return out


def tools(root=None):
    """The note on three-phase tools."""
    out, f = {}, lambda x, d=2: "%.*f" % (d, x)
    t, n = load("threephase"), load("numbers")
    # Q1525
    c = t["clarke"]
    assert abs(c["ratio"] - 3 ** .5) < 1e-12 and max(c["length of a phase"]) - min(c["length of a phase"]) < 1e-12 and [round(abs(x)) for x in c["angles, degrees"]] == [0, 120, 120]
    assert abs(c["of it alpha and beta"]["with its opposite"] / c["pull, all eight"]["with its opposite"] - .25) < 1e-12 and abs(c["of it the six"]["with its opposite"] - 1) < 1e-12 and abs(c["two among three over a quark and its opposite"] - .5) < 1e-12
    # Q1526
    states = t["switch states"]
    assert len(states) == 8 and all(abs(s["common mode"] - s["charge"]) < 1e-12 for s in states) and sorted(s["state"] for s in states if abs(s["alpha"]) + abs(s["beta"]) < 1e-9) == ["000", "111"]
    # Q1527
    five, mutual = n["five alike places, nothing mutual"], n["a mutual part between the three sides"]
    assert .066 <= five["color at the Z"] <= .075 and .05 <= mutual["mutual over self"] <= .07
    out.update({"FIVE COLOR": f(five["color at the Z"], 3), "FIVE WEAK": f(five["weak angle's sine squared at the Z"], 4), "FIVE SOFTER": f(100 * five["color softer than alike by"], 0), "MUTUAL": f(100 * mutual["mutual over self"], 1), "SIDES RATIO": f(mutual["sides' common part over their odd parts"]), "FIVE PULL": power(five["pull against the measured one, quark weights as they are"], 0), "FIVE ALIKE": f(five["one over the strength at the voxel"], 1)})
    p = n["the three pushes at the voxel, one over the strength"]
    out["THREE"] = "%.1f for the count, %.1f for the weak push and %.1f for the strong one" % (p["count"], p["weak"], p["strong"])
    meet = n["where the pushes meet, two at a time"]
    out["MEET"] = ", ".join(power(meet[k]["m"]) for k in ("count and weak", "count and strong", "weak and strong"))
    # Q1528: the sheet's number fails
    w, foams = t["wye over half the delta"], t["whole lines on the foam"]
    assert abs(w["equal sides"] - 2 / 3 ** .5) < 1e-12 and w["most and least of 20,000 triangles drawn at random"][0] <= w["equal sides"] + 1e-12
    ratio = [x["wye over half the delta, mean, least, most"][0] for x in foams]
    assert all(1.08 <= x <= 1.16 for x in ratio)
    assert abs(t["plain walls"]["three loads less each alone"] / t["plain walls"]["half the sum over pairs"] - 1) < 1e-9
    sheet = [t["lines that may thin out, in sides"][k]["three"] for k in ("net of 20", "net of 40 steps to a side")]
    cost = sheet[1]["cost, from the flow"]
    assert not 1.3 <= cost <= 1.5 and 1.5 < cost < 3 ** .5 and all(abs(s["cost, from the flow"] - s["cost, from the voltage"]) < .002 for s in sheet)
    out.update({"FOAM WYE": " and ".join(f(x) for x in ratio), "FOAM ANGLE": " and ".join(dict.fromkeys("%.0f" % x["angle between two arms, mean and spread"][0] for x in foams)), "FOAM SPREAD": "%.0f" % foams[0]["angle between two arms, mean and spread"][1], "FOAM LONGER": f(100 * (foams[0]["way through the foam over the straight one"] - 1), 0), "SHEET": f(cost), "SHEET LESS": "%.0f" % (100 * (1 - cost / 3 ** .5))})
    # Q1529: one of its counts fails by one
    r, k = t["flicker"]["directions reached, of 8"], load("check_4")["directions reached, from long products"]
    assert r["three swaps"] == r["two swaps"] == 4 and r["three swaps, one side's phase free to run ahead"] == r["three couplers"] == 8 and r["two couplers"] == 3
    assert k == {"three swaps": 4, "three swaps and one side's phase": 8, "three couplers": 8, "two couplers": 3, "two couplers and one side's phase": 8}
    chance = t["flicker"]["by chance"]
    assert abs(chance["all six alike"]["zero"] - 1) < 1e-12 and max(chance["all six alike"]["alpha and beta, longest and shortest"]) < 1e-12 and all(abs(x["zero"] - 1) < 1e-12 for x in chance.values())
    out["NINE IN TEN"] = f(chance["nine times in ten as it was"]["alpha and beta, longest and shortest"][0])
    miss = t["flicker"]["with the phase kept, how far off by the number of rounds"]
    assert 8 < miss["10"] / miss["100"] < 12 and 9 < miss["100"] / miss["1000"] < 11
    out["MISS"] = ", ".join("%s after %s rounds" % (("%.2g" % miss[q]), "{:,}".format(int(q))) for q in ("10", "100", "1000"))
    out["FREEZE"] = f(3.935 / 6)
    out["VOXEL STIFF"] = f(n["the strong push at the voxel"]["stiffness of a wall for the odd parts"])
    # sync
    color, light = sync()
    find = lambda fm: min(color, key=lambda x: abs(math.log(x[0] / fm)))[1]
    out["SYNC"] = "\n".join("| %s | %s | %s |" % (name, f(light), ("%.2f" if v > .1 else "%.3f" if v > .01 else "%.4f") % v) for name, v in (("a voxel, $3.5\\times10^{-29}$ m", color[0][1]), ("$1.2\\times10^{-24}$ m", find(3.5e-14 * 2 ** 15)), ("$1.2\\times10^{-18}$ m", find(3.5e-14 * 2 ** 35)), ("0.15 fm", find(.154)), ("0.31 fm", find(.308)), ("0.62 fm", find(.616)), ("1.2 fm", find(1.23))))
    # second ways
    c2, c4 = load("check_2"), load("check_4")
    assert abs(c2["mutual over self to first order"] - mutual["mutual over self"]) < .006 and abs(c2["five alike places, color at the Z to first order"] - five["color at the Z"]) < .003 and abs(c4["wye at equal sides, by search"] - 3 ** .5) < 1e-9
    out["FIRST ORDER"] = "%s and %s per cent" % (f(c2["five alike places, color at the Z to first order"], 3), f(100 * c2["mutual over self to first order"], 1))
    return out


if __name__ == "__main__":
    for name, what in (("side", side), ("tools", tools)):
        print("==", name)
        for key, v in what().items():
            print("%-20s %s" % (key, v))
    print("held: Q1515, Q1516, Q1518 to Q1522, Q1524 to Q1527; failed in a number: Q1513, Q1514, Q1523 (its guess), Q1528 (the sheet), Q1529 (one count)")
