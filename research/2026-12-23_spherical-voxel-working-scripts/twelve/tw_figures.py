"""The figures of the result note, worked from the saved outputs. Every verdict on a fixed line is an assert here. Usage: tw_figures.py <repository root>"""
import json, math, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
load = lambda name: json.load(open(os.path.join(HERE, name + ".json")))


def power(v, d=1):
    e = math.floor(math.log10(abs(v)) + 1e-12)
    m = round(v / 10 ** e, d)
    if m >= 10:
        m, e = m / 10, e + 1
    return "$%.*f\\times10^{%d}$" % (d, m, e)


def values(root):
    c, n, t, k = load("counts"), load("node"), load("tree"), load("check")
    f = lambda x, d=2: ("{:,.%df}" % d).format(x).replace("-", "−")
    # Q880
    rounds = c["one round of the weak push"]
    three = rounds["3"]
    assert three["lines ended"] == 12 and three["lines on each strand"] == three["sets of four"] == three["the number of protons and neutrons is kept up to"] == 3
    assert not three["one can vanish"] and three["hydrogen atoms that can be gone"][0] == 3 and rounds["1"]["one can vanish"] and rounds["1"]["lines ended"] == 4
    # Q881
    allow = c["sets at a time that allow the round"]
    assert allow["1"]["n"] == [1] and allow["1"]["of these with one hydrogen atom safe"] == [] and allow["3"]["n"] == [1, 3] and allow["3"]["of these with one hydrogen atom safe"] == [3]
    # Q882
    voxel, fits = c["one voxel with four ports"], c["numbers of strands that fit, even and four at least"]
    ways = lambda lanes, sets: voxel[str(lanes)]["ways to end this many sets at once"].get(str(sets), 0)
    assert ways(1, 1) == 24 and ways(1, 2) == 0 and ways(2, 2) == 2520 and ways(2, 3) == 0 and ways(3, 3) == 369600
    line, own = fits["an electron is a line's end and nothing besides"], fits["a voxel has standing charges of its own, half before and half after"]
    assert [line[str(i)]["3 families"] for i in range(1, 7)] == [[], [], [4], [4], [4, 6], [4, 6, 8]]
    assert [own[str(i)]["3 families"] for i in range(1, 4)] == [[], [4], [4, 6]] and line["1"]["1 families"] == [4] and 2 * (4 * 50 // 3 // 2) == 66
    # Q883
    assert n["states there"] == 1 and abs(n["lowest"] + 1956.8) < .06 and round(n["least change costs"]) == 172 and round(n["of the lowest, per cent"], 1) == 8.8 and n["states there too"] == 6
    assert all("[0, 0, 4]" in w or "[0, 4, 4]" in w for w in n["levels"][1]["who"]) and all(w.count("strands 0000, label 0, spin 0") == 3 for w in n["levels"][1]["who"])
    one = dict((round(e, 3), many) for e, many in n["one family"]["one family, lowest levels and how many states each"])
    assert one[-17.664] == 1 and one[-14.849] == 6 and n["one family"]["fillings they stand for"] == 65536
    side = k["three families side by side"]["nothing turned + nothing turned + nothing turned"]
    assert abs(side["levels"][0] - n["lowest"]) < 1e-5 and abs(side["levels"][1] - n["next"]) < 1e-5
    # Q884
    alone = c["a lone end on one voxel"]
    for lanes in ("1", "2", "3"):
        for v in alone[lanes]["empty places beside a lone end, all that occur"].values():
            assert all(e % 2 == 1 for e in v)
    assert all(e % 2 == 1 for e in alone["4"]["empty places beside a lone end, all that occur"])
    outside = c["read from outside"]
    assert outside["electron, sets of 4"]["lines counted outward, up to a multiple of 4"] == [1] and outside["electron, sets of 12"]["lines counted outward, up to a multiple of 12"] == [1]
    assert outside["hydrogen atom, sets of 12"]["lines counted outward, up to a multiple of 12"] == [4] and outside["hydrogen atom, sets of 4"]["lines counted outward, up to a multiple of 4"] == [0]
    # Q885
    life, many = c["one at a time"], c["three at once"]
    far = sorted(many["largest spacing, m"].values())
    assert 4.5e18 < life["life at 5e-28 m, years"] < 5.5e18 and 5.5e-32 < life["spacing for the known life, m"] < 6e-32
    assert 1e-18 < far[0] and far[-1] < 1e-17 and min(many["over today's ceiling"].values()) > 1e9 and far[0] < k["three at once, largest spacing from a nucleus, m"] < 1e-17
    # Q886
    twelve, four = "3 lanes, lets go of 12 lines at a time", "1 lane, lets go of 4 lines at a time"
    low, high = t["edges"][twelve]
    assert round(low, 3) == .146 and 1.2 < high < 1.7 and abs(t["edges"][four][0] - 1 / 3) < 1e-9 and abs(t["edges"][four][1] - 8 / 9) < 1e-9
    # Q887
    look = {round(r["x"], 2): r for r in t["looks"][twelve]}
    go = lambda x: look[x]["voxels that let go, share"]
    reach = lambda x: look[x]["reach of the second light, contacts"]
    assert 1 / 3 < go(1.) / 3e-5 < 3 and 10 < reach(1.) < 40 and abs(k["beyond the reach, push between ends of two strands over that between two of one"] + 1 / 3) < 1e-12
    small = [r["voxels that let go, share"] for r in t["looks"][four]]
    assert small[0] < .01 and .15 < small[-1] < .16
    # second ways
    assert max(v["largest difference from tree.json"] for v in k["net in angles"].values()) < 1e-6 and abs(k["upper edge, from where a lone end's weight runs out"] / high - 1) < 1e-3
    table = "\n".join("| %.1f | %.0f | %s | %.0f | %.2f |" % (x, 100 * look[x]["lanes taken"], power(go(x), 0 if x == .3 else 1), reach(x), look[x]["a lone end, weight against none"]) for x in (.3, .6, 1., 1.3, 1.5))
    edge = t["lanes taken at the two edges, 3 lanes and 12 lines"]
    powers = many["life at 5e-28 m, years, power of ten"].values()
    return {
        "LOWEST": f(n["lowest"], 1), "COST": f(n["least change costs"], 1), "SHARE": f(n["of the lowest, per cent"], 1), "WAVE": f(n["one wave more or less costs"], 0), "WAVE SHARE": f(100 * n["one wave more or less costs"] / -n["lowest"], 0),
        "ONE COST": f(2.8146639, 2), "ONE SHARE": f(100 * 2.8146639 / 17.6635217, 0), "LADDERS": n["one family"]["ladders of one family, up to turns"], "TABLES": f(n["tables worked"], 0), "SIDE": f(side["states"] / 1e6, 1),
        "LIFE": power(life["life at 5e-28 m, years"]), "SPACING": power(life["spacing for the known life, m"]), "LIFE FINE": power(life["life at 5e-28 m, years"] * (5e-28 / 3.5e-29) ** 4), "LIFE PLANCK": power(life["life at the Planck length, years"], 0),
        "LIFE TWO": power(k["one at a time, life at 5e-28 m from the strength per proton, years"]), "SPACING TWO": power(k["spacing for the known life from that, m"]),
        "THREE FROM": power(far[0]), "THREE TO": power(far[-1]), "THREE NUCLEUS": power(k["three at once, largest spacing from a nucleus, m"]), "THREE LIFE": "$10^{%d}$" % (10 * math.floor(min(powers) / 10)),
        "LOW": f(low, 3), "HIGH": f(high, 2), "LOW SHARE": f(100 * edge[0], 0), "HIGH SHARE": f(100 * edge[1], 0), "TABLE": table, "GO ONE": "5 in 100,000", "GO SHARE": power(go(1.)), "REACH ONE": f(reach(1.), 0),
        "SMALL FROM": f(100 * small[0], 1), "SMALL TO": f(100 * small[-1], 0), "NEAR": power(look[1.]["the same within the reach"], 0), "SET": f(look[1.]["a whole set on one voxel, weight against none"], 2),
        "LANES FOUR": "%s to %s" % tuple(f(v, 2) for v in t["edges"]["4 lanes, lets go of 12 lines at a time"]),
    }


def more_sources(note):
    living = "research/2026-12-23_spherical-voxel-effort_WHERE-IT-STANDS.md"
    return [
        (living, "light at 1/137 asks for some 50 lines to a contact"),
        (living, r"than $2.1\times10^{-29}$ m on our net and $3.5\times10^{-29}$ m on the four-port net."),
    ]


if __name__ == "__main__":
    for key, v in values(sys.argv[1]).items():
        print("%-16s %s" % (key, v))
    print("every verdict on Q880 to Q887 holds")
