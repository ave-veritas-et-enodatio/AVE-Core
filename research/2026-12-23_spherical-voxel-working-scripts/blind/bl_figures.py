"""The figures of the result note, worked from the saved outputs. Every verdict on a fixed line is an assert here. Usage: bl_figures.py"""
import json, math, os

HERE = os.path.dirname(os.path.abspath(__file__))
load = lambda name: json.load(open(os.path.join(HERE, name + ".json")))


def power(v, d=1):
    e = math.floor(math.log10(abs(v)) + 1e-12)
    m = round(v / 10 ** e, d)
    if m >= 10:
        m, e = m / 10, e + 1
    return "$%.*f\\times10^{%d}$" % (d, m, e)


TOGETHER, APART = "one mixture for all four strands", "quark strands and the electron's mixed separately"
# what is changed: the marks that go with it, how many spin and label states each has, and the words
CHANGES = ((("a pair of ends",), (10,), 1), (("one end",), (11,), 4), (("four ends, one set",), (8,), 1), (("six ends",), (6,), 1), (("three ends",), (9,), 4))


def values(root):
    c, n, k = load("counts"), load("node"), load("check")
    f = lambda x, d=1: ("{:,.%df}" % d).format(x).replace("-", "−")
    # Q888
    ways = c["ways that no mixture of families changes, by families and sets"]["3"]
    assert all(ways[s][r] == 0 for s in ("1", "2") for r in (TOGETHER, APART)) and ways["3"][TOGETHER] == 5540 and ways["3"][APART] == 816
    few = c["family part of a few ends, any mixture"]
    assert few == {"1": 0, "3": 1}                                # the electron's one end never balances, a proton's three can
    # Q889
    least = c["least number of sets"]
    assert [least[str(i)][TOGETHER] for i in range(1, 7)] == [1, 1, 3, 1, 5, 3] == [i // math.gcd(i, 4) for i in range(1, 7)] and [least[str(i)][APART] for i in range(1, 7)] == list(range(1, 7))
    assert min(i for i in range(1, 7) if least[str(i)][TOGETHER] > 1 and least[str(i)][APART] > 1) == 3
    # Q890
    kind = {name: v["ways"]["1"] for name, v in c["family part, by likeness and sets"].items()}
    order = ("none", "any swap of the three", "three directions, the turns of a voxel with four ports", "three directions, all directions alike", "any mixture")
    assert [kind[o] for o in order] == [81, 14, 7, 3, 0] and kind["round the three, and a phase of a third of a turn between them"] == 0
    # Q891
    shell = c["twelve kinds, at most one end each"]
    assert shell["states"] == 4096 and shell["ends in the ones that no mixture changes"] == [0, 12] and c["places left empty on a voxel that has let go of twelve lines, by lanes"]["3"] == [0]
    # Q892
    w = c["weights over the electron's"]
    assert round(w["muon"]) == 207 and round(w["tau"]) == 3477
    one = c["one voxel, from four ends of the first family on"]
    assert one["blind"]["the empty voxel, most it can ever hold"] == 0 and one["blind"]["numbers of ends among them"] == [4] and one["with a favorite of a hundredth"]["the empty voxel, most it can ever hold"] > 1e-5
    assert one["mixing of families only turns the blind rule's phase, difference"] == 0 and one["the same for a favorite"] > 1 and len(one["blind"]["numbers of ends of the first family among them"]) == 5
    assert all(c["what each term does to the number of ends"][t] == 0 for t in ("a hop", "a push", "a weight, left half to right half", "a change of family"))
    # Q893
    rows = {tuple(r["marks"]): r for r in n["twelve kinds, by marks"]}
    ground = rows[()]["lowest"][0]
    cost = {m: r["lowest"][0] - ground for m, r in rows.items() if m and r["lowest"]}
    assert abs(ground + 3492.4) < .05 and c["ways to take twelve ends that treat all twelve kinds alike"] == 1 and rows[()]["lowest"][1] > ground + 1000
    cheapest = sorted(cost, key=cost.get)
    assert cheapest[0] == (10,) and round(cost[10,]) == 765 and round(100 * cost[10,] / -ground) == 22 and 780 < cost[11,] < 950 and round(cost[8,]) == 945 and round(100 * cost[8,] / -ground) == 27
    head = n["by head, no spin and no label"]
    assert all(abs(rows[m]["lowest"][0] - head[name]["level"]) < 1e-6 for name, m in (("nothing marked", ()), ("a pair", (10,)), ("a set of four", (8,))))
    levels = ["| nothing, the quiet state | 1 | %s | | |" % f(ground)]
    for (name,), marks, turns in CHANGES:
        many = rows[marks]["states that mixtures make of one"] * turns * (1 if marks == (6,) else 2)       # too many or too few
        levels.append("| %s too many or too few | %s | %s | %s | %.1f |" % (name, f(many, 0), f(rows[marks]["lowest"][0]), f(cost[marks]), 100 * cost[marks] / -ground))
    # no sector with two or more marks comes near
    wide = min(v for m, v in cost.items() if len(m) > 1)
    assert wide > 1500
    # Q894
    fav = c["a favorite"]
    life, share = fav["3.5e-29 m"]["life at full strength, years"], fav["3.5e-29 m"]["largest share"]
    assert 1.85e23 < life < 1.95e23 + 1e21 and share < 3e-6
    free = 5e-28 * (fav["5e-28 m"]["life at full strength, years"] / 2.4e34) ** .25
    at = lambda d: (life * (3.5e-29 / d) ** 4, min(1., (free / d) ** 2))
    table = "\n".join("| $%s$ | %s | %s |" % (name, power(at(d)[0]), said) for d, name, said in (
        (5e-28, r"5\times10^{-28}", "1 in %s" % f(1 / at(5e-28)[1] / 1e6, 0) + " million"), (3.5e-29, r"3.5\times10^{-29}", "%.1f in a million" % (at(3.5e-29)[1] * 1e6)),
        (1e-30, "10^{-30}", "%.1f in 1,000" % (at(1e-30)[1] * 1e3)), (free, "%.1f\\times10^{%d}" % (free / 10 ** math.floor(math.log10(free)), math.floor(math.log10(free))), "any"))) 
    enough = free / math.sqrt(.002)
    loose = c["favorites without a pattern"]
    assert loose["life at full strength, years"] > 1e60 and 1e38 < loose["voxels a proton averages over"] < 1e39 and loose["largest shift from voxel to voxel that lets electrons run ten hours at 100 GeV"] < 3e-10
    # Q895
    nu = c["neutrinos as their own opposites"]
    assert nu["smallest changes in protons and neutrons, and in leptons"] == [[0, 6], [1, 3], [2, 0]] and nu["without them"] == [[3, 3]] and nu["a proton that ends with three light ends, years"] > 1e90
    # second ways
    assert k["fillings, sum over all marks"] == 2 ** 48 and k["one set, ways left, by projector"]["any mixture"] == 0 and abs(k["twelve kinds, first square by hand"] - 2587200) < 1e-6
    assert k["life at 3.5e-29 m by the other way, years"] > 5e22
    six = k["node, every kind on its own"]
    return {
        "LOWEST": f(ground), "PAIR": f(cost[10,]), "PAIR SHARE": f(100 * cost[10,] / -ground, 0), "WAVE": f(cost[11,]), "WAVE SHARE": f(100 * cost[11,] / -ground, 0), "SET": f(cost[8,]), "SET SHARE": f(100 * cost[8,] / -ground, 0),
        "WIDE": f(wide, 0), "LEVELS": "\n".join(levels), "SECTORS": len(rows), "LARGEST": f(max(max(r["tables"]) for r in rows.values()), 0), "SIX": len(six), "SIX SIZE": f(max(v["fillings"] for v in six.values()), 0),
        "LIFE": power(life), "SHARE": "%.1f in a million" % (share * 1e6), "SHARE TWO": "%.1f in a million" % (k["largest share by the other way"] * 1e6), "SHARES": table, "ENOUGH": power(enough), "FREE": power(free),
        "CROWD": "$10^{%d}$" % math.floor(math.log10(loose["voxels a proton averages over"])), "EMPTY": power(one["with a favorite of a hundredth"]["the empty voxel, most it can ever hold"]),
        "SHIFT": power(loose["largest shift from voxel to voxel that lets electrons run ten hours at 100 GeV"], 0),
        "THREE LIGHT": "$10^{%d}$" % math.floor(math.log10(nu["a proton that ends with three light ends, years"])), "OPPOSITE": "$10^{%d}$" % math.floor(math.log10(nu["a neutron that turns into its opposite in a nucleus, years"])),
    }


def more_sources(note):
    living = "research/2026-12-23_spherical-voxel-effort_WHERE-IT-STANDS.md"
    return [
        (living, "electron is a line's end *and nothing besides*. If it has places of its own on a voxel"),
        (living, "It is not enough by itself"),
    ]


if __name__ == "__main__":
    for key, v in values(None).items():
        print("%-12s %s" % (key, v))
    print("every verdict on Q888 to Q895 holds")
