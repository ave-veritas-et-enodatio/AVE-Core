"""The figures of the result note, worked from the saved outputs. Every verdict on a fixed line is an assert here. Usage: fp_figures.py <repository root>"""
import json, math, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
load = lambda name: json.load(open(os.path.join(HERE, name + ".json")))
ONE, OPPOSITE, BESIDE, ALL = "1_0_0_0", "1_-1_0_0", "1_1_0_0", "1_1_1_1"   # one line; one line and another strand's line against it; the same beside it; one of every strand


def factors(n, nodes, flow):
    name = {5: "five_5_%d_%s", 6: "six_6_%d_%s"}.get(n, "layers_%d_%%d_%%s" % n) % (nodes, flow)
    return load(name)["factor"] if os.path.exists(os.path.join(HERE, name + ".json")) else {}


def cost(n, flow, x, nodes=1):
    """Cost of a flow for each layer, times the voxels of the layer."""
    return n * math.log(factors(n, nodes, "0_0_0_0")[x] / factors(n, nodes, flow)[x])


def curve(n, flow=ONE):
    """Points for the chart."""
    a, b = factors(n, 1, "0_0_0_0"), factors(n, 1, flow)
    return sorted((float(x), cost(n, flow, x)) for x in a if x in b)


def endless(place=0):
    sys.path.insert(0, HERE)
    import fp_tree
    return [(k / 200, fp_tree.cost(k / 200)[place]) for k in range(74, 178, 2)]


def crossing(flow, sizes, goal, low, high):
    """The weight at which the cost times voxels grows by the factor goal between two sizes, on a straight line between the weights worked."""
    grid = sorted((float(x), cost(sizes[1], flow, x) / cost(sizes[0], flow, x)) for x in factors(sizes[0], 1, flow) if x in factors(sizes[1], 1, flow) and low <= float(x) <= high)
    for (a, p), (b, q) in zip(grid, grid[1:]):
        if (p - goal) * (q - goal) <= 0:
            return a + (b - a) * (p - goal) / (p - q)


def values(root):
    v, tree, check, shares = (load(k) for k in ("voxel", "tree", "check", "shares"))
    f = lambda x, d=2: ("%%.%df" % d % x).replace("-", "−")
    grow = lambda flow, x, a=2, b=4, nodes=1: cost(b, flow, x, nodes) / cost(a, flow, x, nodes)
    # Q772
    ends = v["one line of every strand can end"]
    assert v["listed twice"] and all((ends["%d ports, %d strands" % (z, N)] > 0) == (N <= z) for z in range(2, 9) for N in range(2, 9))
    four = v["four strands, four ports"]; assert (four["states"], four["nodes"], four["every port taken"]) == (265, 48, 216)
    # Q773
    left = v["numbers of strands left for each number of ports"]; assert [left[str(z)] for z in range(2, 7)] == [[], [], [4], [4], [4, 6]]
    # Q774
    one, two = v["one end"], v["two ends"]; none = four["by taken ports, without nodes"]
    assert all((one[str(t)] > 0) == (t in (1, 3)) for t in range(5)) and all(two[str(t)] == none[str(t)] == 0 for t in (1, 3))
    full, pairs = check["the same with every contact taken"], check["two ends and the two opposite ones, every contact taken"]; assert not full and pairs["16"] > 0
    # Q775
    low, high = tree["edges"]["4 ports, 4 strands"]["with nodes"]; assert abs(low - 1 / 3) < 1e-12 and abs(high - 8 / 9) < 1e-12
    assert [round(100 * tree["shares"][x]["contacts taken"]) for x in ("0.4", "0.6", "0.8")] == [23, 58, 85]
    # Q776: fails at 0.5 and holds elsewhere
    g = {x: grow(ONE, x) for x in ("0.2", "0.5", "0.6", "0.7")}; assert g["0.2"] > 1.5 and g["0.5"] > 1.15 and max(g["0.6"], g["0.7"]) < 1.15
    # Q777
    let_go, tied = crossing(ONE, (2, 4), 2 ** .5, .2, .6), crossing(ONE, (2, 4), 2 ** .5, .65, 1.5); assert .30 < let_go < .42 and .78 < tied < 1.05
    pair = grow(BESIDE, "1.5"); assert abs(pair - 1) < .15
    # Q778: the first half fails, the second holds
    ratio, bare = cost(4, ONE, "0.6") / cost(4, OPPOSITE, "0.6"), cost(4, ONE, "0.6", 0) / cost(4, OPPOSITE, "0.6", 0); assert abs(ratio / .375 - 1) > .05 and abs(bare / .5 - 1) < .05
    # added after
    feel = lambda n, x: (cost(n, BESIDE, x) - cost(n, OPPOSITE, x)) / (cost(n, BESIDE, x) + cost(n, OPPOSITE, x))
    assert abs(cost(4, BESIDE, "0.6", 0) / cost(4, OPPOSITE, "0.6", 0) - 1) < 1e-9
    out = {"GROW 0.2": f(g["0.2"]), "GROW 0.5": f(g["0.5"]), "GROW 0.6": f(g["0.6"]), "GROW 0.7": f(g["0.7"]), "LET GO": f(let_go), "TIED": f(tied), "PAIR": f(pair), "RATIO": f(ratio), "BARE": f(bare),
           "PAIRS FULL": "{:,}".format(pairs["16"])}
    for x in ("0.2", "0.4", "0.5", "0.6", "0.65", "0.7", "0.75", "0.8", "0.9", "1.5"):
        for n in (2, 4, 5, 6):
            for name, flow in (("ONE", ONE), ("OPP", OPPOSITE), ("BES", BESIDE)):
                try:
                    out["%s %d %s" % (name, n, x)] = f(cost(n, flow, x))
                except KeyError:
                    pass
            try:
                out["FEEL %d %s" % (n, x)] = f(feel(n, x)); out["RATIO %d %s" % (n, x)] = f(cost(n, ONE, x) / cost(n, OPPOSITE, x))
            except KeyError:
                pass
    for x in ("0.3", "0.4", "0.5", "0.6", "0.7", "0.8", "0.9"):                                       # added after: from five voxels to six, whose cells close alike
        try:
            out["STEP " + x] = f(grow(ONE, x, 5, 6))
        except KeyError:
            pass
    for x, c in tree["cost of a flow times voxels, endless net"].items():
        out["END " + x] = f(c["with nodes"][0])
    for x, s in shares.items():
        out["TAKEN " + x], out["NODES " + x] = "%.0f" % (100 * s["contacts taken"]), ("%.1f" % (100 * s["voxels that are nodes"]))
    alpha = 1 / 38.6
    out.update({"PART": f(3 / 8 * alpha, 4), "WHOLE": f(15 / 8 * alpha, 3), "TOO STRONG": "%.0f" % (.1 / (3 / 8 * alpha))})
    return out


def more_sources(note):
    return [
        (note("2026-12-25_does-a-voxel-with-four-ports-force-three-partners*_prereg.md"), "I read the first as: one line fills a port."),
        (note("2026-12-25_an-electron-is-two-weightless-waves-of-opposite-hand*_result.md"), "two ports"),
        (note("2026-12-25_line-ends-without-a-twist*_result.md"), "a twist on the wire that the vacuum has grounded, one whole step below ground."),
    ]


if __name__ == "__main__":
    for k, x in values(sys.argv[1]).items():
        print(k, x)
