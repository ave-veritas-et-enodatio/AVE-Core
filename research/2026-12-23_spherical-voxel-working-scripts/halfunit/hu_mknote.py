"""Fills the result note of the step on where half a unit comes from from the saved outputs in this folder, and refuses if any fixed line's verdict no longer follows from them.
Usage: hu_mknote.py <folder of outputs> <repository root> <clock> <prereg> <commit> <what a second run showed, a text file> <out>"""
import glob, json, os, re, sys

F, root, clock, prereg, commit, twice, out = sys.argv[1:8]
HERE = os.path.dirname(os.path.abspath(__file__))
J = lambda n: json.load(open(os.path.join(F, n + ".json"), encoding="utf-8"))


def one(p):
    r = glob.glob(os.path.join(root, "research", p))
    assert len(r) == 1, (p, r)
    return os.path.relpath(r[0], root)


def find(f, exc):
    h = [i + 1 for i, l in enumerate(open(os.path.join(root, f), encoding="utf-8").read().split("\n")) if exc in l.replace("**", "")]
    assert h, (f, exc)
    return h[0]


def sci(x, n=0):
    a, b = (f"%.{n}e" % x).split("e")
    return "$%s\\times10^{%d}$" % (a, int(b))


minus = lambda t: t.replace("-", "−")
two = lambda x: minus("%.2f" % x)
three = lambda x: minus("%.3f" % x)
signed = lambda x: "0" if abs(x) < 5e-4 else minus("%+.3f" % x)
NUMBER = "none one two three four five six seven eight nine ten eleven twelve".split()

# ---------------------------------------------------------------- Q479 to Q481: tables of positions and signs
L, P = J("levels"), J("parts")
HANDS = "mirror images", "both to the right"
PLUS, MINUS = "signs that multiply to plus", "signs that multiply to minus"


def fits(d):
    """The levels are those of charges that exclude for half of all patterns of signs, and not for the other half."""
    assert max(d[PLUS], d[MINUS]) > 1
    return min(d[PLUS], d[MINUS])


miss = [fits(L["two voxels, %s, %d charges" % (h, n)]) for h in HANDS for n in range(1, 8)]
for h in HANDS:
    miss.append(fits(L["block of 4, %s, 1 charge" % h]))
    assert L["block of 4, %s, 1 charge" % h][MINUS] < 1e-8                                           # one charge goes with minus, so two go with plus and three with minus
    a, b = (L["block of 4, %s, %d charges" % (h, n)] for n in (2, 3))
    miss += [abs(a["lowest"] - a["excluding, " + PLUS]), abs(b["lowest"] - b["to minus"])]
q479 = max(miss)
q481 = max(fits(L["two voxels, pointer for port and place, no own rule, %d charges" % n]) for n in range(1, 8))
exclude, plain = P["charges that exclude"], P["no pointer"]
q480 = max(abs(P["both"] - exclude), abs(P["the third of a turn alone"] - plain), abs(P["the minus alone"] - plain))
assert q479 < 1e-8 and q481 < 1e-8 and q480 < 1e-6 and round(plain - exclude, 3) == .754
swap, clicks = L["two charges change places by way of one voxel"], L["moves from port to port that make crossings count minus"]
assert swap["choices of three ports"] == 24 and swap["the pointer is back and counts minus in all of them"] and swap["one charge alone: back and plus in all of them"]
paths = J("paths")
wander = paths["the whole click"]
assert not any(x["pointer not back"] for x in paths.values()) and wander["changed places"]["plus"] == wander["where they began"]["minus"] == 0
assert not any(paths[k][at]["minus"] for k in ("the third of a turn alone", "the minus alone") for at in ("changed places", "where they began"))
assert len(clicks) == 6 and [k for k, v in clicks.items() if v] == ["turn: %s, sign at the port crossed: unlike the others" % t for t in ("right", "left")] and L["the click with the junction against a turn of one half"] < 1e-15
pairsame = max(L["two voxels, no pointer, %d charges: difference from charges that exclude" % n] for n in range(1, 8))
assert pairsame < 1e-10

# ---------------------------------------------------------------- Q482 to Q484: one voxel with its four neighbors
above = lambda family, seeds, more="": [J("search_%s_%d%s" % (family, s, more))["above charges that exclude"] for s in seeds]
TWELVE = range(1, 13)
alike, free, whole, half, eight, phase = above("alike", TWELVE), above("free", TWELVE), above("whole", TWELVE), above("half", range(1, 4)), above("eight", range(1, 3)), above("one", range(1, 4))
assert max(map(abs, alike)) < 1e-4 and min(free) > -1e-4 and sum(x < .01 for x in free) >= 6 and min(whole) >= .1
assert max(map(abs, free)) < 1e-4 and max(whole) - min(whole) < 1e-4 and max(map(abs, half + eight)) < 1e-4 and .2 < min(phase) < plain - exclude      # more than the fixed lines asked for, but the text says it
minusmiss = max(J("search_%s_%d" % (f, s))["how far crossings by two ports are from counting minus"] for f in ("alike", "free") for s in TWELVE)
assert minusmiss < .01
filling = {n: min(above("free", (1, 2), "_%d_charges" % n)) for n in range(4, 10)}
filling[10] = min(free)
assert all(abs(filling[n]) < 1e-4 for n in (4, 8, 10)) and all(-.2 < filling[n] < -.05 for n in (5, 6, 7, 9)) and abs(above("free", (1,), "_15_charges")[0] - filling[5]) < 1e-3
without = {n: P["%d charges" % n]["no pointer"] - P["%d charges" % n]["charges that exclude"] for n in range(4, 10)}
strength = {s: [J("strength_%s_%d" % (s, k)) for k in (1, 2)] for s in ("0.5", "1.0", "2.0", "3.0")}
swaps = {s: (min(d["above charges that exclude"] for d in x), x[0]["no pointer, above charges that exclude"]) for s, x in strength.items()}
swaps["1.5"] = min(free), plain - exclude
assert max(abs(x) for x, _ in swaps.values()) < 1e-4 and min(y for _, y in swaps.values()) > .03

# ---------------------------------------------------------------- Q485: closed nets
nets = {(net, family): [s for f in glob.glob(os.path.join(F, "closed_%s_%s_*.json" % (net, family))) for s in json.load(open(f, encoding="utf-8"))["starts"]] for net, family in (("pair", "alike"), ("pair", "half"), ("block", "half"), ("block", "alike"), ("block", "free"), ("block", "one"))}
blockfour = nets["block", "alike"] + nets["block", "free"]
assert len(nets["pair", "alike"]) == 24 and len(nets["block", "half"]) == 12 and nets["block", "alike"] and nets["block", "free"] and len(nets["block", "one"]) == 6
best = {net: min(map(float, J("closed_%s_%s" % (net, k))["charges that exclude: level and number of patterns of signs"])) for net, k in (("pair", "half_1_6"), ("block", "half_1_3"))}
pair = [s["level"] - best["pair"] for s in nets["pair", "alike"]]
assert min(pair) < -1e-4 and abs(min(pair) - min(s["level"] - best["pair"] for s in nets["pair", "half"])) < 1e-6
lower = sum(x < -1e-4 for x in pair)
assert all(abs(s["level"] - best["block"]) < 1e-4 for s in nets["block", "half"] + blockfour + nets["block", "one"])
blockminus = max(max(s["how far crossings by two ports are from counting minus"]) for s in nets["block", "alike"])
assert blockminus < .01
chart = {k: v for f in glob.glob(os.path.join(F, "map_*.json")) for k, v in json.load(open(f, encoding="utf-8")).items()}
assert len(chart) == 20 and min(chart, key=chart.get) == "60 60 0" and abs(chart["60 60 0"] - best["block"]) < 1e-6
following = sorted(chart.values())[1] - chart["60 60 0"]
assert following > 0
gains = {n: L["block of 4, no pointer, %d charges, lowest for the best signs" % n] - (best["block"] if n == 8 else L["block of 4, mirror images, %d charges" % n]["lowest"]) for n in (2, 3, 8)}
assert min(gains.values()) > .1

# ---------------------------------------------------------------- Q486: what is left over
left = J("left_20")
mirror, same = left["mirror images"], left["both the same way round"]
opposite = lambda x: x["left-over halves"] < -.7
first_alike = next(x for x in mirror if x["left-over halves"] > .2)
gap = first_alike["level"] - mirror[0]["level"]
assert opposite(mirror[0]) and .005 < gap < .3 and same[0]["left-over halves"] > 0
leftblock = left["closed block of 4, lowest level"] - best["block"]
assert leftblock > .01

# ---------------------------------------------------------------- Q487 and what was added to it: whole states
W, whole_ = J("ways"), J("whole")
KINDS = [v for k, v in W.items() if k.startswith("way ")]
states = lambda charge, more="whole states of 32": [k[charge][more] for k in KINDS]
TOGETHER = "whole by turns and film together, best of the film's ways"
assert W["ways found"] == 16 and len(KINDS) == 4 == W["different ones, up to signs at the contacts"]
assert states("charges with half a unit").count(32) == 1 and 32 not in states("charges without") + states("charges with half a unit", TOGETHER) + states("charges without", TOGETHER)
bare, pointer = whole_["half a unit"], whole_["the pointer"]
BACK, EXCHANGED = "the film run backwards twice, by number of charges", "the film run backwards and charges exchanged twice, by number of charges"
assert bare["states of one voxel"] == 32 and (bare["ways to turn"], bare["different ones"]) == (16, 4) and sum(all(w["whole by turns, by number of charges"]) for w in bare["ways"]) == 1
assert pointer["states of one voxel"] == 64 and sum(all(w["whole by turns, by number of charges"]) for w in pointer["ways"]) == 2
assert pointer[EXCHANGED] == [1] * 5 and pointer[BACK] == [1, -1] * 2 + [1] and bare[EXCHANGED] == [-1] * 5
FILMS = "all ways to run the film backwards"
ALL, TURNS = "done twice, all that can be had", "those that go together with the turns"
swings = [[-1, 1, -1, 1, -1], [1, -1, 1, -1, 1]]
for d in (bare, pointer):
    assert d[FILMS]["the film run backwards"][ALL] == swings                                         # never plus at every number of charges
assert [1] * 5 in pointer[FILMS]["the film run backwards and charges exchanged"][TURNS] and bare[FILMS]["the film run backwards and charges exchanged"][TURNS] == [[-1] * 5]
changes = max(x for d in (bare, pointer) for x in d["how much the rules of two joined voxels change under it"].values())
assert changes < 1e-10

# ---------------------------------------------------------------- worked a second time by the routine of section 9CI
again = [json.load(open(f, encoding="utf-8")) for f in glob.glob(os.path.join(F, "again_*.json"))]
cases = {k: abs(v["second way"] - v["first way"]) for d in again for k, v in d["each"].items()}
searches = len(glob.glob(os.path.join(F, "search_*.json")))
assert len(cases) == 14 + 4 + 3 + searches + sum(len(x) for x in nets.values()) + 20 + 2 * len(strength) and max(cases.values()) < 1e-5, (len(cases), max(cases.values()))

V = {
    "Q479": "**Holds.** To %s hop. Section 4 says what the part on two voxels can show and what it can not." % sci(q479),
    "Q480": "**Holds.** The three levels without exclusion are %s hops, and with both parts it is %s." % (minus("%.6f" % plain), minus("%.6f" % P["both"])),
    "Q481": "**Holds.** To %s hop." % sci(q481),
    "Q482": "**Holds.** All twelve random starts end within %s hop of it, and none lower." % sci(max(map(abs, alike))),
    "Q483": "**Holds.** All twelve end within %s hop of it." % sci(max(map(abs, free))),
    "Q484": "**Holds.** All twelve random starts end %s hop above." % three(min(whole)),
    "Q485": "**Fails in its first part.** On two voxels %d of 24 random starts end lower, by up to %s hop. On two voxels alone exclusion makes no difference, which I had not seen (section 4). The second part holds: the click lies lowest on the map, and the next kind of move %s hop higher." % (lower, three(-min(pair)), three(following)),
    "Q486": "**Holds.** Opposite, and %s hop below the lowest one with the two alike. If both turn the same way round, the lowest level is more alike than opposite: %s, where alike is +0.25 and opposite −0.75." % (three(gap), signed(same[0]["left-over halves"])),
    "Q487": "**Fails in its count.** There are four different ways and not three. The rest holds: just one leaves all 32 states whole if the charge has half a unit, none does if it has none, and none does if the film run backwards counts as well.",
}
fz = []
for x in open(os.path.join(root, prereg), encoding="utf-8").read().split("\n"):
    q = re.match(r'^- (Q\d+): "(.*)"\s*$', x)
    if q:
        fz.append('- Frozen (%s): "%s" %s' % (q.group(1), q.group(2), V.pop(q.group(1))))
assert len(fz) == 9 and not V

G, H, I = (one("2026-12-25_" + n + "*_result.md") for n in ("a-voxel-with-four-fixed-ports-and-half-a-unit-of-turning", "one-kind-of-voxel-with-four-fixed-ports", "on-this-voxel-exclusion-comes-by-itself"))
LIVING = "research/2026-12-23_spherical-voxel-effort_WHERE-IT-STANDS.md"
src = [tuple(x.split("|", 1)) for x in open(os.path.join(HERE, "hu_quotes.txt"), encoding="utf-8").read().strip().split("\n")]
src = [({"TEST": prereg, "9CG": G, "9CH": H, "9CI": I, "LIVING": LIVING}[f], q) for f, q in src]
at = {(p, b["from port"]): (b["to port"], b["sign"]) for p in range(1, 5) for b in L["the click by port"]["port %d" % p]}
page = open(os.path.join(HERE, "the_click.html"), encoding="utf-8").read()                         # the page to try by hand has to play the same table
assert json.loads(re.search(r"const TURN=(\[\[.*?\]\]);", page).group(1)) == [[at[p, b][0] - 1 for b in range(1, 5)] for p in range(1, 5)] and all((s == -1) == (p == b) for (p, b), (_, s) in at.items())
assert "24 of 24 random starts" in page and len(alike + free) == 24
ends = lambda xs: "0, to %s" % sci(max(map(abs, xs))) if max(map(abs, xs)) < 1e-4 else three(min(xs))
hold = {"CLOCK": clock, "PREREG": prereg, "COMMIT": commit, "FROZEN": "\n".join(fz), "FOURSTARTS": str(len(alike + free)), "WHOLESTARTS": NUMBER[len(whole)], "PLAIN": three(plain - exclude), "WHOLE": three(min(whole)), "PHASE": three(min(phase)), "BLOCKHALF": NUMBER[len(nets["block", "half"])], "BLOCKFREE": NUMBER[len(nets["block", "free"])].capitalize(), "BLOCKALIKE": NUMBER[len(nets["block", "alike"])], "BLOCKMINUS": sci(blockminus),
        "BLOCKONE": NUMBER[len(nets["block", "one"])], "BLOCKALL": str(len(nets["block", "half"] + blockfour + nets["block", "one"])),
        "STATES": str(pointer["states of one voxel"]), "BARE": str(bare["states of one voxel"]), "PAIRLOW": three(-min(pair)), "PAIRSAME": sci(pairsame), "POINTS": str(len(chart)), "NEXT": three(following), "BLOCKLEVEL": minus("%.6f" % best["block"]),
        "GAIN2": two(gains[2]), "GAIN3": two(gains[3]), "GAIN8": two(gains[8]), "NONE": minus("%.3f" % plain), "BOTH": minus("%.3f" % P["both"]), "MANY": NUMBER[len(clicks)], "GOOD": NUMBER[sum(clicks.values())],
        "CLICKS": "\n".join("| crossing by port %d | %s |" % (p, " | ".join("stays, with a minus" if at[p, b] == (b, -1) else "goes to %d" % at[p, b][0] for b in range(1, 5))) for p in range(1, 5)),
        "SEARCHES": "\n".join("| %s | %s | %s |" % x for x in (("four ways to stand, the ports alike", len(alike), ends(alike)), ("four ways, each port in its own way", len(free), ends(free)), ("the three ways of one whole unit, without the still one, ports alike", len(whole), ends(whole)),
                                                            ("two ways, which is half a unit, each port in its own way", len(half), ends(half)), ("eight ways, each port in its own way", len(eight), ends(eight)), ("no pointer, but a phase for each port and each number of charges", len(phase), three(min(phase))), ("no pointer, and nothing in its place", "none needed", three(plain - exclude)))),
        "MINUSMISS": sci(minusmiss), "FILLINGS": " | ".join(signed(x) for x in filling.values()), "FILLWORDS": open(os.path.join(HERE, "hu_fillwords.txt"), encoding="utf-8").read().strip(), "LEFTGAIN": three(gap), "SWAPPED": "{:,}".format(wander["changed places"]["minus"]), "HOME": "{:,}".format(wander["where they began"]["plus"]),
        "SWAPS": "\n".join("| %s | %s |" % (name, " | ".join(signed(swaps[s][i]) for s in sorted(swaps))) for i, name in enumerate(("the pointer ends at", "no pointer"))),
        "LEFTBLOCK": "On the closed block of four the same miss costs %s hop, so there the vacuum leaves that half alone." % three(leftblock),
        "OTHERWAY": sci(max(cases.values())), "OTHERMANY": str(len(cases)), "TWICE": open(twice, encoding="utf-8").read().strip(), "WAYS": str(W["ways found"]), "KINDS": str(len(KINDS)), "ALIKE": sci(changes),
        "NINE": three(-filling[9]), "DEEPEST": two(-min(filling.values())), "LEASTPLAIN": "%.1f" % min(without.values()), "MOSTPLAIN": "%.1f" % max(without.values()),
        "SOURCES": "\n".join('- `%s`:%d: "%s"' % (f, find(f, q), q) for f, q in src)}
more = {"Q479": sci(q479)}                                              # for the entries in the shared documents
t = open(os.path.join(HERE, "hu_note_template.txt"), encoding="utf-8").read()
for k, v in hold.items():
    assert "<<%s>>" % k in t, k
    t = t.replace("<<%s>>" % k, v)
assert "<<" not in t, re.findall("<<[A-Z0-9]+>>", t)
assert "—" not in t, "a long dash"
open(out, "w", encoding="utf-8").write(t)
print("written", len(t.split("\n")), "lines;", {k: v for k, v in {**hold, **more}.items() if k not in ("FROZEN", "SOURCES", "PREREG", "CLICKS", "SEARCHES")})
