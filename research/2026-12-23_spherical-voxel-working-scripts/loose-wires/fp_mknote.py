"""Fills the result note on loose wires from the saved outputs, and refuses if any fixed line's verdict no longer follows from them.
Usage: fp_mknote.py <folder of outputs> <repository root> <clock> <prereg> <commit> <what a second run showed, a text file> <question> <out>"""
import json
import math
import os
import re
import sys

F, root, clock, prereg, commit, twice, question, out = sys.argv[1:9]
HERE = os.path.dirname(os.path.abspath(__file__))
R = "research/"
R16 = R + "2026-12-26_a-line-with-two-alike-wires-gives-an-end-half-a-unit-and-exclusion-from-one-count-and-no-uneven-foam-parts-its-two-states-but-the-filling-is-put-in-and-dear-and-a-still-foam-stays-out-for-fast-things_result.md"
R14 = R + "2026-12-25_a-lines-end-beside-its-partner-lines-end-has-half-a-unit-and-excludes-its-like-from-one-count-and-our-rule-for-lines-follows-but-that-vacuum-costs-too-much-and-an-uneven-foam-must-not-stand-still_result.md"
PG = R + "2026-12-26_a-lines-end-with-two-wires-is-turned-by-half-a-turn-at-every-foam-wall-where-it-changes-wires-and-one-light-electron-can-come-out-of-it-but-the-simplest-filling-gives-electron-and-positron-the-wrong-mirror-sign_result.md"
GD = R + "2026-12-25_an-electron-and-a-quark-can-be-the-same-thing-the-loose-end-of-one-line-on-four-strands-and-the-odd-strand-is-the-one-the-vacuums-own-filling-sits-on-but-the-filling-is-put-in_result.md"
J = lambda n: json.load(open(os.path.join(F, n + ".json"), encoding="utf-8"))
fix = lambda x, n=0: "%.*f" % (n, x)
HOP = 1.054571817e-34 * 2.99792458e8 / 2 / 3.5e-29              # joule


def span(v, n=0):
    a, b = fix(min(v), n), fix(max(v), n)
    return a if a == b else "%s to %s" % (a, b)


cubic, kelvin, ten = J("first_cubic"), J("first_Kelvin"), [J("first_%d" % n) for n in range(10)]
nets = [cubic, kelvin, *ten]
count, strands, rings = J("count"), J("strands"), J("rings")
hk, hu = J("halves_kelvin"), [J("halves_%d" % n) for n in range(4)]
sk, su = J("speed_kelvin"), [J("speed_%d" % n) for n in range(4)]

# ---------------------------------------------------------------- Q1838, Q1839
one = count["one wire, by the units that the gyrators bring"]
OWN, ODD = "own film images", "of these exclude"
assert {u: (r[OWN], r[ODD]) for u, r in one.items()} == {"0": ([25], [0]), "2": ([25], [6]), "4": ([19], [0]), "6": ([17], [2])}
LANE, TWO, TRIED = "one lane: on a strand, between strands, partner ends", "two lanes, no gyrator: partner ends", "gyrators tried in one lane"
s = count["strands"]
assert s["1"][LANE] and s["2"][LANE] and not s["3"][LANE] and not s["4"][LANE] and all(s[n][TWO] for n in "1234")
ways = {n: len({tuple(x[:2]) for x in s[n][LANE]}) for n in "12"}

# ---------------------------------------------------------------- Q1840
NO, KINDS, OVER, EVERY = "no gyrator", "cheapest over all pushes", "foursome or pair over the cheapest, least over all pushes", "the same with the cheapest place for each"
assert all(n[NO][KINDS] == ["(0, 0, 0, 1)", "(0, 1, 0, 0)"] and n[NO][OVER] > 4 and n[NO][EVERY] > 4 for n in nets)

# ---------------------------------------------------------------- Q1841
P, START, DEAR, ENDS = "one unit, whole in place", "foursome and pair are the two cheapest from a push of", "from this on the dearest corner still beats the cheapest rival", "price of one end there, mean and least and most over the corners, hops"
SAME, NEAR = "one wire alone, two ends on one corner, from", "one wire alone, two ends on neighboring corners, from"
start = [n[P][START] for n in nets]
assert abs(start[0] - .5 ** .5) < 1e-9 and all(.7 <= x <= 1 for x in start[1:]) and 28 < min(start) * 40 and max(start) * 40 < 40
assert .8 < cubic[P][NEAR] < .825 and abs(cubic[P][SAME] - 1) < 1e-9
end = [n[P][ENDS][0] for n in nets]
four = [n[P]["price of foursome and of pair there, hops"] for n in nets]
assert all(abs(a - b) < 1e-12 and abs(a - 2 * e) < 1e-9 for (a, b), e in zip(four, end))

# ---------------------------------------------------------------- Q1842: its first part fails
TWOENDS, SLACK, SHARE = "units that do, by push, up to two partner ends in a wire", "how far the unit may be off, up to 40 partner ends in a wire", "share of the unit that has to go to one voxel, very loose wires: middle, least, most"
loosest = [n[TWOENDS]["1e+03"] for n in nets]
assert all(abs(a - .7075) < .001 and abs(b - 1.414) < .001 for a, b in loosest)
assert all(n["shared evenly"]["corners where a foursome beats a lone partner's end at some push"] == 0 for n in nets)
assert .45 <= kelvin[SHARE][0] <= .55
best = [n[SLACK]["most"] for n in nets]
far = {p: [n[SLACK]["at a push of 10, 100, 1000"][i] for n in nets] for i, p in enumerate((10, 100, 1000))}

# ---------------------------------------------------------------- Q1843
A, B = strands["from a push by the common count of"], strands["with a plain end of one strand as a rival"]
pair = strands["a pair once the foursomes are in, what the differences between strands cost, hops"]["cheaper on two by"]
assert .50 <= A <= .55 and .72 <= B <= .74 and .1 <= pair <= .2
color = strands["the cheapest bundle of all in one lane, light and color do notice it"][1]
second = strands["which second filling"]
all4, on1, on2 = (second[k] for k in ("one end on each strand, two in each lane", "two ends on one strand", "two ends on two strands"))
SEEN, LOOSE, EXCL, COST = "light and color notice it", "the loose ends notice it", "excludes its like", "price at the second push once the foursomes are in, hops"
assert not all4[SEEN] and not all4[LOOSE] and not all4[EXCL] and on1[SEEN] and on2[SEEN]

# ---------------------------------------------------------------- Q1844: its last words hold for the states at rest only
WIRE, HOLE, REST, MIX, SIT, PARTS, AWAY, TIED = ("wire 1 less wire 2 in each half, both spins", "ends less missing ends in each half", "the two states at rest: ends less missing ends",
                                     "do they make the halves as equal shares with opposite signs, remainder of 2", "one half less the other: largest difference in where they sit", "one half less the other: between ends, between missing ends, between the two",
                                     "share of a half that sits elsewhere than the other: by place and wire and kind, by place and wire, by place",
                                     "largest difference between the wires at one place, in each half")
big = lambda rows, k: max(abs(x) for r in rows for x in r[k])
assert len(hk) == 5 and big(hk.values(), WIRE) < 1e-9 and big(hu, WIRE) < 1e-6 and big(hk.values(), HOLE) < 1e-9 and big(hu, HOLE) < .05
assert max(r[MIX] for r in hk.values()) < 1e-9 and max(r[SIT] for r in hk.values()) < 1e-9
alike = hk["all at 1"]
halves = [*hk.values(), *hu]
same = max(max(r[AWAY][1:]) for r in halves)
assert same < 1e-12 and max(max(r[TIED]) for r in halves) < 1e-12
mostly = 50 * (1 + alike[REST][-1])

# ---------------------------------------------------------------- Q1845: the numbers hold, not what I concluded
foams = nets[1:]
assert all(1 <= e <= 2.2 for e in end[1:])
stepk, balk = sk["all steps alike"]["steps, hops"], alike["balance with four levels"]
stepu = [r["price of an end, hops"] / r["all steps alike"]["balance, in steps"] for r in su]
assert abs(balk - 6.47) < .01 and .15 <= min([stepk, *stepu]) and max([stepk, *stepu]) <= .4
fast = [x for r in su for x in r["all steps alike"]["share of light's speed, three directions"]]
speedk = sk["all steps alike"]["share of light's speed"]
assert max(fast) < speedk < .06
NEED = "price it would need to run as fast as light, hops"
need = [r["all steps alike"][NEED] for r in su]
back = sk["walking against the other steps"]
lost = [r["walking less strong than the other steps"]["0.4"]["hand"] for r in su]
kept = [r["walking less strong than the other steps"]["0.7"]["hand"] for r in su]
assert max(lost) < .6 and min(kept) > .97 and back["least level over all waves with kd over 1, hops"] > 1.9
bala = [r["balance"] for r in hu]
balb = [r["balance with this share of the uneven price"]["1.0"]["balance, mean price in steps"] for r in hu]
spread = [100 * r["price from corner to corner, spread over the mean"] for r in hu]
PIN = "a line's end on another voxel of the corner than the gyrator's unit, at the start, costs more by hops: middle, least, most"
rk = [v for k, v in rings.items() if k.startswith("Kelvin")]
rc = [v for k, v in rings.items() if k.startswith("cubic")]
ru = rings["two foams without order, 100 voxels"]
LEFT = "share of the price left"
lower = [1 - v[-1][LEFT] ** .5 for v in (rc, rk)]
assert .02 < min(lower) and max(lower) < .055

V = {
    "Q1838": "**Holds.** Ends that are their own film image and exclude: none of 25 without a gyrator, 6 of 25 with 2 units, none of 19 with 4, 2 of 17 with 6.",
    "Q1839": "**Holds.** One strand: %d of the %d gyrators tried do it. Two: %d of %d. Three and four: none of %d. Two lanes: all four numbers of strands." % (ways["1"], s["1"][TRIED], ways["2"], s["2"][TRIED], s["4"][TRIED]),
    "Q1840": "**Holds.** Foursome and pair cost at least %s times as much as the cheapest, and at least %s times with the cheapest place for each." % tuple(fix(min(n[NO][k] for n in nets) - .0005, 3) for k in (OVER, EVERY)),
    "Q1841": "**The numbers hold, what I concluded does not.** From %s on the cubic net, %s on Kelvin's foam and %s on the ten, %s times the strands' push. One wire: %s to %s. But that the vacuum \"pays for both by itself\" is wrong: nothing holds a foursome together (section 5)." % (
        fix(start[0], 3), fix(start[1], 3), span(start[2:], 3), span([40 * x for x in start]), fix(cubic[P][NEAR], 2), fix(cubic[P][SAME], 1)),
    "Q1842": "**Fails in its first part.** Very loose wires, at a push of 1000, allow %s to %s units with up to two partner ends in a bundle: I had overlooked one with two partner ends and one line's end. With more of them only %s parts in 100 are left either way. The second part holds at every corner of the twelve nets. The third holds: %s on Kelvin's foam." % (
        fix(loosest[0][0], 2), fix(loosest[0][1], 2), fix(100 * far[1000][0], 1), fix(kelvin[SHARE][0], 2)),
    "Q1843": "**The numbers hold, what I concluded for the first filling does not.** %s, or %s with a plain strand's end as a rival, and %s hop. But a foursome of strands is no more held together than any other (section 5)." % (fix(A, 2), fix(B, 2), fix(pair, 2)),
    "Q1844": "**Holds, but for its last words.** Wires: alike to $10^{%d}$ in all nine cases. Ends and missing ends: equal to $10^{%d}$ on Kelvin's foam, to %s parts in 100 without order. The last words are right for the two states at rest, and not for bare ends and bare missing ends (section 7)." % (
        math.ceil(math.log10(max(big(hk.values(), WIRE), big(hu, WIRE)))), math.ceil(math.log10(big(hk.values(), HOLE))), fix(100 * big(hu, HOLE), 1)),
    "Q1845": "**The numbers hold, what I concluded does not.** An end costs %s hops on Kelvin's foam and %s on the ten. It is weightless with steps of %s hop, and %s without order. But then it runs at %s parts in 100 of light's speed at the most. That is a debt (section 6)." % (
        fix(end[1], 2), span(end[2:], 2), fix(stepk, 2), span(stepu, 2), fix(100 * speedk)),
}
frozen = []
for x in open(os.path.join(root, prereg), encoding="utf-8").read().split("\n"):
    q = re.match(r'^- (Q\d+): "(.*)"\s*$', x)
    if q:
        frozen.append('- Frozen (%s): "%s" %s' % (q.group(1), q.group(2), V[q.group(1)]))
assert len(frozen) == 8 and sum(v.startswith("**Holds.**") for v in V.values()) == 3 and sum(v.startswith("**The numbers hold") for v in V.values()) == 3

quotes = [(R16, "With one wire such an end never excludes."),
          (R16, "the strands' push would have to be three to four times as strong as it is."),
          (R16, "**The price is a twin.** The same filling with the wires traded is just as cheap."),
          (R14, "a W ends one line of light and does not exclude, and neutrons and neutrinos exclude and end none."),
          (PG, "**Asked to run as fast as light, its moves can pay the whole price** (*added after*)."),
          (PG, "They make an electron with a fifth of light's speed or less."),
          (GD, "Left to that alone the filling spreads evenly over all four, and no strand is odd.")]
rows = []
for f, q in quotes:
    lines = open(os.path.join(root, f), encoding="utf-8").read().split("\n")
    at = [i + 1 for i, l in enumerate(lines) if q in l]
    assert at, q
    rows.append('- `%s`:%d: "%s"' % (f, at[0], q))

ALT = ("Two panels, the price at rest against how loose the wires are, on foams without order. Left, without a gyrator: a foursome or a pair is dearer than a single line's end or a single partner's end at every looseness. "
       "Right, with one whole unit at each corner: from a push of %s on, 32 times the strands', foursome and pair are the cheapest of all") % fix(sum(start[2:]) / 10, 2)
fields = {
    "CLOCK": clock, "PREREG": prereg, "COMMIT": commit, "ALT": ALT, "FROZEN": "\n".join(frozen), "QUOTES": "\n".join(rows), "TWICE": open(twice, encoding="utf-8").read().strip(), "QUESTION": question,
    "TALLY": "Of the eight fixed lines three hold in full and one but for its last words. In one a number is wrong. In three the numbers hold, but not what I had concluded from them",
    "ENDK": fix(end[1], 2), "ENDJ": fix(end[1] * HOP), "FOURK": fix(four[1][0], 2), "FOURJ": "{:,}".format(round(four[1][0] * HOP)), "SPEEDK": fix(100 * speedk), "SPEEDU": span([100 * x for x in fast]),
    "STARTC": fix(start[0], 2), "STARTK": fix(start[1], 2), "STARTU": span(start[2:], 2), "OHM": span([2 * 25.812807 * x for x in start]), "CORNERS": span([x for n in ten for x in n[P][ENDS][1:]], 1), "DEAREST": span([n[P][DEAR] for n in ten], 1),
    "GIVEC": fix(100 * (1 - rc[-1][LEFT])), "GIVEK": fix(100 * (1 - rk[-1][LEFT])), "REST": str(ru["hold an end"]), "TRIED": str(ru["corners tried"]), "TWIN": fix(16 * end[1]),
    "SLACK": fix(100 * min(best)), "SLACK10": span([100 * x for x in far[10]]), "SLACK1000": fix(100 * max(far[1000]), 1),
    "OWNF": span([n[P][NEAR] for n in nets[1:]], 2), "OWNS": span([n[P][SAME] for n in nets[1:]], 2), "STEPK": fix(stepk, 2), "STEPU": span(stepu, 2), "NEEDK": fix(sk["all steps alike"][NEED]), "NEEDU": span(need),
    "AGAINST": fix(-back["as fast as light at"], 3), "STEPAGAINST": fix(back["steps, hops"], 1), "EDGES": "%s to %s" % tuple(fix(x, 2) for x in back["share of light's speed at -0.32 and -0.36"]), "PINNED": fix(kelvin[PIN][0], 1),
    "SPREAD": span(spread), "BALA": span(bala, 1), "BALB": span(balb, 1), "BLIND": "{:,}".format(strands["bundles that light and color do not notice"]), "COMMON": fix(A, 2), "COLOR": fix(color, 2), "WRONG": fix(pair, 2),
    "FOURTIMES": fix(all4[COST] / on2[COST]), "HOLES": fix(100 * big(hu, HOLE)), "PLACES": "$10^{%d}$" % math.ceil(math.log10(same)), "KINDS": span([100 * r[AWAY][0] for r in hu]), "MOSTLY": fix(mostly),
}
t = open(os.path.join(HERE, "fp_note_template.txt"), encoding="utf-8").read()
for k, v in fields.items():
    assert "<<%s>>" % k in t, k
    t = t.replace("<<%s>>" % k, v)
assert "<<" not in t and "\u2014" not in t and "\u2013" not in t, re.findall(r"<<\w+>>|.{30}[\u2013\u2014].{30}", t)
open(out, "w", encoding="utf-8").write(t)
print(repr({k: v for k, v in fields.items() if k not in ("FROZEN", "QUOTES", "ALT", "TWICE")}))
