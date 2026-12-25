"""The figures of the result note, worked from the saved outputs. Every verdict on a fixed line is an assert here. Usage: ga_figures.py <repository root>"""
import json, math, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
load = lambda name: json.load(open(os.path.join(HERE, name)))


def values(root):
    v, g, c, h, m, t, b, r = (load(n + ".json") for n in ("voxel", "gather", "count", "hand", "higgs", "top", "blind", "road"))
    near = lambda x, y, d=1e-9: abs(x - y) < d
    span = lambda xs, f: " to ".join(f % x for x in (min(xs), max(xs)))
    # Q745
    for K, row in v["one grain"].items():
        K = int(K); assert near(row["lowest"], -(K + 2) / 4) and near(row["spin left over"], (K - 1) / 2, 1e-7) and row["states"] == K and all(near(s, 1 / K) for s in row["share of each kind"])
    # Q746
    net = v["a net, energy a grain"]; most = v["most kinds for which one alone can come first"]
    assert min(map(float, net)) == .1 and max(map(float, net)) == 20 and v["pattern lower with eight kinds at every pull"] and 5 <= most["value"] < 6
    # Q747
    cube = {k: [w[n]["lowest"] for n in "123"] for k, w in g["three ends on a cube"].items()}
    assert max(cube["plain"]) - min(cube["plain"]) < 1e-9 and cube["twisted"][0] > cube["plain"][0] + .1 and cube["twisted"][1] > cube["plain"][0] + .1 and near(cube["twisted"][2], cube["plain"][0])
    # Q748
    side = g["a grain of the medium of section 9CE"]; room = [side[s]["bare twist may cost up to"] for s in ("cheap side", "dear side")]
    assert g["traces: twisted end times bare twist less twice a plain end, largest"] < 1e-9 and [round(x, 1) for x in room] == [7.9, 6.7]
    # Q749
    assert all(w["lights"] == 0 for w in c["no label"].values()) and all(w["lights"] == 1 and near(w["the neutral, label up and down"][0], 0) and near(w["the neutral, label up and down"][1], -1) for w in c["a label"].values())
    thirds = [n for n, w in c["a label"].items() if w["a phase, label up and down"] and near(3 * w["a phase, label up and down"][0], round(3 * w["a phase, label up and down"][0]), 1e-6) and not near(w["a phase, label up and down"][0], round(w["a phase, label up and down"][0]), 1e-6)]
    coat = c["four strands, a right-hand coat"]; assert thirds == ["4"] and (coat["waves"], coat["free"], coat["lights"], coat["of the free ones, wholly on the three phases"]) == (21, 12, 1, 8) and near(coat["of the free ones, the left hand's label"], 3) and coat["the same free waves as with pairs on that terminal"] < 1e-9
    # Q750, Q751
    rows = {float(k): w for k, w in h["coats"].items() if .3 <= float(k) <= 3}
    neutral = [w["weight over M_X"][k] for w in rows.values() for k in ("neutral, up", "neutral, down")]; phase = [w["weight over M_X"][k] for w in rows.values() for k in ("phase, up", "phase, down")]
    assert min(neutral) > .1 and max(neutral) < .3 and min(phase) > .2 and max(phase) < .4
    limit = [w["y over the strands' strength where the left hand comes in"] for w in rows.values()]
    assert min(limit) > .9 and max(limit) < 1.1 and all(w["own mirror image, y = 3 times"] > .1 for w in rows.values())
    # Q752
    both = c["four strands, both coats"]; assert both["free"] == 9 and both["lights"] == 1 and near(both["the neutral"][1], -1, 1e-6) and near(both["voltages: phase, left up, left down, right up, right down"][0], 2 / 3, 1e-6)
    W = c["W beside Z"]; assert near(W["single units on the left"]["W over Z over cos"], 1, 1e-5) and near(W["like pairs on the left"]["W over Z over cos"], .7071, 1e-3)
    scale = m["inputs"]["the ground's scale, GeV"]; trim = [m["inputs"]["Higgs particle, GeV"] ** 2 / 2 / (x * scale) ** 2 for x in (max(neutral), min(neutral))]; assert 1e-23 < trim[0] < trim[1] < 1e-21
    # Q753
    ask, zero = m["Higgs particle asked for, GeV"], m["where the measured push vanishes, power of ten of GeV"]
    assert 126 < ask["push nought at the scale"] < 129 and 126 < ask["with the published last part"] < 129 and 10.5 < zero["as measured"] < 12.5 and 10.5 < zero["with the published last part"] < 12.5
    middle = ask["push nought at the scale"]; err = math.sqrt(sum(max(abs(ask[a] - middle), abs(ask[z] - middle)) ** 2 for a, z in (("top quark +0.33", "top quark -0.33"), ("strong push +0.0009", "strong push -0.0009"), ("scale three times lower", "scale three times higher"))))
    # added after
    top = t["coats"]; mid = top["0.591"]; hand = "weight squared of a left-hand plain end over M_X^2: carriers, twisted ends, sum"; two = "two strands less one, energy a grain: carriers, twisted ends, sum"
    level = [w["pull at which the two are equal"] for w in top.values()]; own = t["strength of the coat in the medium of section 9CE"]["cheap side"]["push of plain ends on each other, energy a grain"]
    blind = b["with the top quark"]["lowest filling"]; assert blind["free waves"] == 9 and blind["lights"] == 0 and blind["on each hand"] == [1., 0.] and b["carriers alone"]["lowest filling"]["lights"] == 1
    turned = b["with the top quark and a preference, in units of that one"]; assert turned["0.9"]["lights"] == 0 and turned["1.1"]["lights"] == 1 and turned["1.1"]["free waves"] == 12
    ways = r["odd road over even road that the measured weights at 10^12 GeV ask for"]
    f = lambda x, d=2: ("%%.%df" % d % x).replace("-", "−")
    return {"EIGHT": f(-v["one grain"]["8"]["lowest"], 1), "KINDS": f(most["value"]), "KINDS PULL": f(most["at a pull of"]), "PATTERN 3": f(net["3"]["all eight in a pattern"]), "ALONE 3": f(net["3"]["one of eight held alone"]),
            "CUBE": f(cube["plain"][0]), "CUBE ONE": f(cube["twisted"][0]), "CUBE TWO": f(cube["twisted"][1]), "NEUTRAL": span(neutral, "%.2f"), "PHASE": span(phase, "%.2f"), "LIMIT": span(limit, "%.2f"),
            "TRIM": "$%.0f\\times10^{-23}$ to $%.0f\\times10^{-22}$" % (trim[0] / 1e-23, trim[1] / 1e-22), "ASK NOUGHT": f(middle, 1), "ASK": f(ask["with the published last part"], 1), "ERR": f(err, 1), "SIGMAS": f((ask["with the published last part"] - 125.2) / err, 1),
            "ZERO": f(zero["as measured"], 1), "ZERO PART": f(zero["with the published last part"], 1), "TOP NEEDED": f(m["added after: the top quark that would fit the measured Higgs particle, GeV"]["with the last part"], 1),
            "COAT": f(t["strength of the coat in the medium of section 9CE"]["cheap side"]["v"]), "TOP PULL": f(t["top quark's pull at the ground's scale"], 3), "LEVEL": span(level, "%.2f"), "HAND CARRIERS": f(mid[hand][0], 3), "HAND TOP": f(mid[hand][1], 3), "HAND SUM": f(mid[hand][2], 3), "HAND RATIO": f(-mid[hand][1] / mid[hand][0], 1),
            "WIRE CARRIERS": f(1e4 * mid[two][0] / own, 1), "WIRE TOP": f(1e4 * mid[two][1] / own, 1), "WIRE SUM": f(1e4 * mid[two][2] / own, 1), "WIRE RATIO": f(-mid[two][1] / mid[two][0], 0), "PREFER": f(1e4 * b["preference for like ends at which one kind comes first"]["over the ends' own push in the medium of section 9CE"], 0),
            "WR": f(h["strengths"]["labels"] / h["strengths"]["strands"]), "ROAD DOWN": f(ways["down over electron"], 1), "ROAD STRANGE": f(ways["strange over muon"], 1), "ROAD BOTTOM": f(ways["bottom over tau"], 1)}


def more_sources(note):
    return [(note("2026-12-25_a-voxel-with-four-fixed-ports-and-half-a-unit-of-turning*_result.md"), "This job uses up a voxel's half unit."),
            (note("2026-12-25_a-voxel-with-four-fixed-ports-and-half-a-unit-of-turning*_result.md"), "If the turn could adjust itself, it would run down to none"),
            (note("2026-12-25_where-lines-break-by-themselves*_result.md"), "light can run only if a full twist in a line counts minus"),
            (note("2026-12-25_an-electrons-charge-is-a-voltage*_result.md"), "With the strengths as measured, the trembling of the carriers then picks one strand, one label and one hand"),
            (note("2026-12-25_an-electron-and-a-quark-can-be-the-same-thing*_result.md"), "the quark weighs 2.56, 0.24 and 0.69 times what the lepton does")]


if __name__ == "__main__":
    print(json.dumps(values(sys.argv[1]), indent=1, ensure_ascii=False))
