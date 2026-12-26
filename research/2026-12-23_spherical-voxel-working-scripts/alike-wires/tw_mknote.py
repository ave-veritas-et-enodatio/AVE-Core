"""Fills the result note on the line with two alike wires from the saved outputs, and refuses if any fixed line's verdict no longer
follows from them.
Usage: tw_mknote.py <folder of outputs> <repository root> <clock> <prereg> <commit> <what a second run showed, a text file> <out>"""
import json
import math
import os
import re
import sys

F, root, clock, prereg, commit, twice, out = sys.argv[1:8]
HERE = os.path.dirname(os.path.abspath(__file__))
LIVE = "research/2026-12-23_spherical-voxel-effort_WHERE-IT-STANDS.md"
LAST = "research/2026-12-25_a-lines-end-beside-its-partner-lines-end-has-half-a-unit-and-excludes-its-like-from-one-count-and-our-rule-for-lines-follows-but-that-vacuum-costs-too-much-and-an-uneven-foam-must-not-stand-still_result.md"
J = lambda n: json.load(open(os.path.join(F, n + ".json"), encoding="utf-8"))
fix = lambda x, n=0: "%.*f" % (n, x)
comma = "{:,}".format
P, D = "the Planck length", "3.5e-29 m"
WALLS = ("crossings alike", "crossings by wall area")


def sci(x, n=0):
    a, b = ("%.*e" % (n, x)).split("e")
    return "%s\\times10^{%d}" % (a, int(b)) if float(a) != 1 else "10^{%d}" % int(b)


def parts(x):
    """At most so many parts in a power of ten, rounded up."""
    n = math.ceil(-math.log10(x))
    m = math.ceil(x * 10 ** n - 1e-9)
    return "%d part%s in $10^{%d}$" % (m, "s" if m > 1 else "", n) if m < 10 else "1 part in $10^{%d}$" % (n - 1)


def span(v, n=0):
    a, b = fix(min(v), n), fix(max(v), n)
    return a if a == b else "%s to %s" % (a, b)


count, pair, tie, limits = (J(n) for n in ("count", "pair", "tie", "limits"))
kinds = {f: J("kind_%d" % f) for f in range(1, 11)}
kelvin = {n: J("kind_Kelvin_%d" % n) for n in (3, 4, 5, 6)}
large = {f: J("kind_%d_400" % f) for f in (1, 2)}

# ---------------------------------------------------------------- Q1831, Q1832
films = {(w, s): count["films"][w].get("%d pairs of wires swapped" % s) for w in count["films"] for s in (0, 1)}
OWN, ODD, SEES, WAYS, SOME = "ends that are their own film image", "of these exclude", "an odd number of whole turns between a part and its film image", "ways of the film", "ways that let some end exclude"
assert films["one wire", 1] is None and all(x[SEES] == 0 for x in films.values() if x)
assert all(films[w, 0][ODD] == 0 for w in count["films"]) and all(films[w, 1][SOME] == films[w, 1][WAYS] > 0 for w in ("two wires", "three wires"))
five = count["bundles"][-1]
assert (five["up to"], five["bundles"], five["a line's end excludes"], five["a partner's end excludes"], five["neither"], five["both"]) == (5, 80, 14, 14, 52, 0)
least = five["smallest, ends in all and which (line ends in wire 1 and 2, partner ends in wire 1 and 2)"]["a line's end excludes"]
assert least == [4, [1, -1, -1, -1]] and count["the foursome added -9 to 9 times: the end still excludes"]
loose = count["what is loose"]
assert loose["each is a number of ends in wire 1 and in wire 2 and nothing else"] and loose["it excludes its like just if the number of ends is odd"]

# ---------------------------------------------------------------- Q1833
IN, NONE, NEAR, STRONG = "sets where all come in equal pairs, to 1e-9", "sets where no two are equal, to 1e-9", "the least that two neighboring levels are apart, over all sets", "b hops one part in 100 stronger: pairs apart by, middle"
turns = pair["turns"]
assert pair["sets"] == 10 and all(turns[n][IN] == 10 for n in "13") and all(turns[n][IN] == 0 and turns[n][NONE] == 10 for n in "024")
closest = max(turns[n]["levels two by two apart by at most, over all sets"] for n in "13")

# ---------------------------------------------------------------- Q1834
TIES = ("0.01", "0.1", "1", "10")
odd = [tie[w][k]["tie of %s hops" % g] for w in WALLS for k in ("odd", "odd, by chance") for g in TIES]
equal, lean = max(x["two lowest apart"]["most"] for x in odd), max(x["lean apart"]["most"] for x in odd)
assert tie["corners"] == 13021 and equal < 1e-9 and lean < 1e-9
even = [tie[w]["even, on the spot"]["tie of 1 hops"]["two lowest apart"] for w in WALLS]
assert all(.3 <= x["middle"] <= 2 + 1e-9 for x in even) and min(x["least"] for x in even) > .1
split = [tie[w]["one wire: split"]["middle"] for w in WALLS]

# ---------------------------------------------------------------- Q1835: it fails
SMALL, LARGE, OVER, SEAM = "the split is small", "the split is large", "odd over even", "seam by seam the even kind is never ahead: even over odd at most"
ratio = {(c, w): [k[w][c][OVER] for k in kinds.values()] for c in (SMALL, LARGE) for w in WALLS}
assert all(min(v) > 1 for v in ratio.values()) and max(max(ratio[SMALL, w]) for w in WALLS) < 1.5 and min(ratio[LARGE, WALLS[1]]) < 1.5
kel = {w: [k[w][SMALL][OVER] for k in kelvin.values()] for w in WALLS}
assert abs(kel[WALLS[0]][1] - 1) < .05 < abs(kel[WALLS[1]][1] - 1)
assert max(k[w][SEAM] for d in (kinds, kelvin, large) for k in d.values() for w in WALLS) < 1 + 1e-9
hundred = lambda v: span([100 * (x - 1) for x in v])
TOGO, TOGE, AHEAD = "the two line ends share a voxel, odd: least, middle, most", "even, at its best: least, middle, most", "odd is ahead in this at a share of the corners"
assert all(k[w][AHEAD] == 1 for k in kinds.values() for w in WALLS)
share = {n: span([100 * x for k in kinds.values() for w in WALLS for x in (k[w][n][0], k[w][n][2])]) for n in (TOGO, TOGE)}
bigsmall, biglarge = (hundred([k[w][c][OVER] for k in large.values() for w in WALLS]) for c in (SMALL, LARGE))

# ---------------------------------------------------------------- Q1836: the first half holds, the second is off by a power of ten
APART = "wire 2 one part in 100 stronger: apart"
unlike = [tie[w][k]["tie of %s hops" % g][APART]["middle"] for w in WALLS for k in ("odd", "odd, by chance") for g in ("0", "0.01", "0.1", "1")]
assert .0085 < min(unlike) and max(unlike) < .035
alike = {d: [x for v in limits["Q1836, wires alike to"][d].values() for x in v] for d in (P, D)}
stricter = [1e-15 / x for x in alike[P]] + [1e-18 / x for x in alike[D]]
assert 1e-17 < min(alike[P]) and max(alike[P]) < 3e-16 and 1e-20 < min(alike[D]) and max(alike[D]) < 3e-19

# ---------------------------------------------------------------- Q1837
way, LETS, UNDER = limits["Q1837"], "lets a foam stand still", "asks for voxels under, m"
XENON, RAY, CRAB = "LZ's xenon, a quark of 1 GeV", "the hardest ray as iron", "the Crab's electrons"
assert way[XENON][LETS][P] and way[CRAB][LETS][P] and not way[RAY][LETS][P] and max(way[RAY][UNDER]) < 1e-38
assert not any(way[w][LETS][D] for w in way)
fine = min(way[XENON][UNDER] + way[CRAB][UNDER])

price, liquid = limits["price, hops"], limits["in a quiet liquid the wires may differ by this share for each hop of the tie, at most (electron's dipole)"][D]
assert limits["rule for the dipole of unlike wires is off by"] < 1e-3

own = lambda w, s: "%s of %s" % (comma(films[w, s][ODD]), comma(films[w, s][OWN]))
V = {
    "Q1831": "**Holds.** Own film image and excluding, without a swap: one wire %s ends, two wires %s, three wires %s. With a swap: two wires %s, three wires %s, some for every way of the film. Whole turns between a part and its film image: always even." % (
        own("one wire", 0), own("two wires", 0), own("three wires", 0), own("two wires", 1), own("three wires", 1)),
    "Q1832": "**Holds.** 14, 14, 52 and none of 80. The smallest is the foursome.",
    "Q1833": "**Holds.** In pairs to $%s$ for 1 and 3. For 0, 2 and 4 no two of the 42 levels come closer than $%s$ in any set." % (sci(closest), sci(min(turns[n][NEAR] for n in "024"))),
    "Q1834": "**Holds.** Equal to $%s$ hop, and no lean to $%s$ of a distance. With the even tie of one hop the next state lies %s and %s hops higher in the middle, with crossings alike and by wall area." % (sci(equal), sci(lean), fix(even[0]["middle"], 1), fix(even[1]["middle"], 1)),
    "Q1835": "**Fails.** The odd kind is ahead in every foam, but by %s parts in 100 (crossings alike) and %s (by wall area) if the split is small, and by %s and %s if it is large. On Kelvin's foam it is ahead by %s and %s parts in 100." % (
        hundred(ratio[SMALL, WALLS[0]]), hundred(ratio[SMALL, WALLS[1]]), hundred(ratio[LARGE, WALLS[0]]), hundred(ratio[LARGE, WALLS[1]]), fix(100 * (kel[WALLS[0]][1] - 1)), fix(100 * (kel[WALLS[1]][1] - 1))),
    "Q1836": "**Fails in part.** The two states part by %s to %s hop in the middle, for ties from none to one hop: holds. But the wires would have to be alike %s times better than I had fixed: to %s at the Planck length and to %s at $3.5\\times10^{-29}$ m, at the most." % (
        fix(min(unlike), 3), fix(max(unlike), 3), span(stricter), parts(max(alike[P])), parts(max(alike[D]))),
    "Q1837": "**Holds.** At the Planck length $k\\,d$ is $%s$ for a quark in xenon and $%s$ for the Crab's electrons, both under what may stand still. The ray, as iron, asks for voxels under $%s$ to $%s$ m. At $3.5\\times10^{-29}$ m all three rule the still foam out." % (
        sci(way[XENON]["k d"][P]), sci(way[CRAB]["k d"][P]), sci(min(way[RAY][UNDER]), 1), sci(max(way[RAY][UNDER]), 1)),
}
frozen = []
for x in open(os.path.join(root, prereg), encoding="utf-8").read().split("\n"):
    q = re.match(r'^- (Q\d+): "(.*)"\s*$', x)
    if q:
        frozen.append('- Frozen (%s): "%s" %s' % (q.group(1), q.group(2), V[q.group(1)]))
assert len(frozen) == 7 and sum("**Holds.**" in v for v in V.values()) == 5

failed = ["**Q1835, how clearly a foam takes the right kind.** I had expected three times and fixed one and a half. I had taken the arrows of a pointing filling to be tied to the corners' own lean, and those point all ways. But where the filling moves easily its arrows turn to suit each seam, and only closed ways round stand in their way. *The test note said what a failure would mean:* the half unit has to be put in beside the filling. It is not quite so bad, since the right kind is ahead in every foam and can not fall behind in this reckoning. But it is not decided safely.",
          "**Q1836, the limits.** I had fixed them by head. Worked out they are %s times stricter." % span(stricter)]

quotes = [(LAST, "a foam in which each corner has the half turns of Kelvin's, or a vacuum that treats both signs of the partner's end alike."),
          (LAST, "For partner ends to fill the vacuum at all, the strands' push would have to be some three to four times as strong as it is at the voxels' level"),
          (LAST, "The line's end leans 0.16 to 0.22 distances to the side that the spin points to."),
          (LIVE, "**May the half unit move off the corner and into the line?**"),
          (LIVE, "run backwards twice, a film of plain numbers is itself and not minus itself, so no light half can be its own partner"),
          ("research/2026-12-24_a-line-with-a-current-out-along-one-edge-and-back-along-the-other-gives-half-spin-exclusion-and-the-tie-to-motion-by-one-rule-if-the-strip-is-limp-and-its-wires-are-whole_result.md", "**Still put in by hand:** the minus itself, and that a line is a pair of currents.")]
rows = []
for f, q in quotes:
    lines = open(os.path.join(root, f), encoding="utf-8").read().split("\n")
    at = [i + 1 for i, l in enumerate(lines) if q in l]
    assert at, q
    rows.append('- `%s`:%d: "%s"' % (f, at[0], q))

every = [x for v in ratio.values() for x in v]
ALT = ("Left: an end of a line with two wires. In wire 1 the line's end runs round its partner's end one way, in wire 2 the other way; it changes wires on a step, plus one way and minus back. Middle: how far uneven corners part spin up from spin down: with one wire %s hop in the middle, with two wires not at all. "
       "Right: in ten foams the kind of filling that this needs holds more strongly than the other, by %s to %s parts in 100") % (fix(split[0], 1), fix(100 * (min(every) - 1)), fix(100 * (max(every) - 1)))
fields = {
    "CLOCK": clock, "PREREG": prereg, "COMMIT": commit, "ALT": ALT, "FROZEN": "\n".join(frozen), "FAILED": "\n".join("- " + x for x in failed), "QUOTES": "\n".join(rows), "TWICE": open(twice, encoding="utf-8").read().strip(),
    "CORNERS": comma(tie["corners"]), "EQUAL": sci(equal), "ONEWIRE": "%s to %s" % (fix(min(split), 1), fix(max(split), 1)), "LEANLOW": fix(100 * (min(every) - 1)), "LEANHIGH": fix(100 * (max(every) - 1)),
    "FOURC": span(price[D]["a foursome, two of them"]), "FOURB": span(price["1e-31 m"]["a foursome, two of them"]), "PARTC": span(price[D]["a partner's end"]), "PARTB": span(price["1e-31 m"]["a partner's end"]),
    "PAIRC": fix(price[D]["a pair of double ends in one wire, at least"]), "PAIRB": fix(price["1e-31 m"]["a pair of double ends in one wire, at least"]), "GEV": "%s to $%s$" % (fix(price[D]["GeV"][0] / 1e14, 1), sci(price[D]["GeV"][1], 1)),
    "HOLDS": "Five of the seven fixed lines hold, one fails and one fails in part", "FILMODD": comma(films["two wires", 1][ODD]), "FILMOWN": comma(films["two wires", 1][OWN]), "EVENA": fix(even[0]["middle"], 1), "EVENB": fix(even[1]["middle"], 1),
    "LEAN": sci(lean), "LOOSE": str(loose["with pairs as well: loose things"]), "STEPC": span(limits["a foursome's step would have to be worth, hops"][D]),
    "SMALLA": hundred(ratio[SMALL, WALLS[0]]), "SMALLB": hundred(ratio[SMALL, WALLS[1]]), "LARGE": hundred(ratio[LARGE, WALLS[0]] + ratio[LARGE, WALLS[1]]), "SHAREODD": share[TOGO], "SHAREEVEN": share[TOGE],
    "FINE": "$%s$" % sci(fine), "ALIKEP": parts(max(alike[P])), "ALIKEC": parts(max(alike[D])), "LIQUID": span([1000 * x for x in liquid]), "RAYKD": "$%s$" % sci(way[RAY]["k d"][P]), "RAYMAY": "$%s$" % sci(max(way[RAY]["share that may stand still"][P])),
    "RAYSIZE": "$%s$" % sci(max(way[RAY][UNDER]), 1), "EVENMOST": fix(max(x["most"] for x in even), 1), "KELSAME": "1 part in 1000", "BIGSMALL": bigsmall, "BIGLARGE": biglarge,
    "OPEN": "%s" % fix(max(k[w]["names of voxels do not close by at most, radians"] for k in kinds.values() for w in WALLS) / 2 / math.pi, 4), "DIPOFF": "off by $%s$" % sci(limits["rule for the dipole of unlike wires is off by"]),
}
assert all(max(v) - min(v) < 1e-3 for v in kel.values())
t = open(os.path.join(HERE, "tw_note_template.txt"), encoding="utf-8").read()
for k, v in fields.items():
    assert "<<%s>>" % k in t, k
    t = t.replace("<<%s>>" % k, v)
assert "<<" not in t and "\u2014" not in t and "\u2013" not in t, re.findall(r"<<\w+>>", t)
open(out, "w", encoding="utf-8").write(t)
print(repr({k: v for k, v in fields.items() if k not in ("FROZEN", "FAILED", "QUOTES", "ALT", "TWICE")}))
