"""Fills the result note on the thirds from the saved outputs in this folder, and stops if a verdict does not follow from them.
Usage: th_mknote.py <repository root> <clock> <test note> <its commit> <out>"""
import glob, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__)); root, clock, prereg, commit, out = sys.argv[1:6]
J = lambda name: json.load(open(os.path.join(HERE, name + ".json")))


def sci(x, n=0):
    a, b = (("%." + str(n) + "e") % x).split("e"); return "$10^{%d}$" % int(b) if n == 0 and a == "1" else "$%s\\times10^{%d}$" % (a, int(b))


def third(x, near=2e-3):
    """A charge as a whole number of thirds, if it lies that near to one."""
    n = round(3 * x); assert abs(x - n / 3) < near, x; return {0: "0", 1: "1/3", 2: "2/3", 3: "1"}[abs(n)] if n >= 0 else "-" + {1: "1/3", 2: "2/3", 3: "1"}[-n]


V, R = {}, {}; wall, points, slanted, square, slip, knot, turns, sums, check = (J(n) for n in ("wall", "points", "slanted", "square", "slip", "knot", "turns", "sums", "check")); media, shared = J("media_30"), J("shared_30")

# Q700
at, FLAT, NET, STEP = wall["at a step of a third"], "flat walls, lightest wave over the medium's own", "net of 7 grains, the same", "step of the twist up to whole turns"; f = at[FLAT]; assert not all(.45 <= x <= .55 for x in f) and .35 <= at[NET] <= .65
lo, hi = wall["the step at strength one half stays between"]; assert hi < .45 and [min(r["dial"] for r in wall["strength one half"]), max(r["dial"] for r in wall["strength one half"])] == [-1.6, .6]; R.update(LOW="%.2f" % lo, HIGH="%.2f" % hi)
free = {r["strength"]: r["step of the twist there, up to whole turns"] for r in wall["weightless on a flat wall"]}; assert free[.15] > 1 / 3 > free[.2] and abs(check["twist"]["step, up to whole turns"] - 1 / 3) < 1e-4; R["THIRD"] = "%.3f" % check["twist"]["strength"]
R.update(STRONG=" | ".join("%g" % s for s in free), BARS="---|" * len(free), FREE=" | ".join("%.2f" % x for x in free.values()))
row = lambda dial, step, r: "| %s | %s | %s | %.2f |" % (dial, step, ", ".join("%.2f" % x for x in r[FLAT]), r[NET]); by = {r["dial"]: r for r in wall["strength one half"]}
R["WALL"] = "\n".join([row("-1.0", "%.2f" % by[-1.][STEP], by[-1.]), row("%.2f" % at["dial"], "**1/3**", at)] + [row(str(d), "%.2f" % by[d][STEP], by[d]) for d in (-.3, -.1, .1, .6)])
V["Q700"] = "**Fails as worded.** At a step of a third the lightest wave has %.2f, %.2f and %.2f of the medium's own weight on the three flat walls, the first of them outside the range, and %.2f on the net. No dial gives a step of half a turn at this strength, so the second half cannot be tried. And with another strength a weightless electron does have a step of a third." % (*f, at[NET])

# Q701
lines = knot["on the boundary"]; assert len(lines) == 5 and all(len(v["thirds left, twenty placings"]) == 20 and not any(v["thirds left, twenty placings"]) for v in lines.values()); most = max(v["crossings, least and most for one line"][1] for v in lines.values())
V["Q701"] = "**Holds,** for all hundred placings, with up to %d crossings to a line. (*Arithmetic*, once the crossings are counted right.)" % most

# Q702
s, w = slip["shares"], slip["whole units, period three"]; assert len(s) == 10 and len(w) == 20; a, b = max(r["off r/p, up to whole units"] for r in s), max(r["off whole units"] for r in w); assert a < 1e-3 and b < 1e-3; whole = [round(r["charge"]) for r in w]
V["Q702"] = "**Holds.** Off r/p by %s at most, and off a whole number by %s at most. Of the twenty, %s and the rest nothing. Draws without a gap were passed over, %d of them." % (sci(a), sci(b), {1: "one carries a whole unit"}[sum(map(abs, whole))], sum(r["draws passed over for want of a gap"] for r in w))

# Q703
fixed = max(v["farthest from the rule"] for v in points.values()); assert len(points) == 6 and fixed < 1e-3; name = {"bite of a sixth": "with a bite, one corner back by a sixth", "bite of a third": "with a bite, one corner back by a third"}
R["SHAPES"] = "\n".join("| %s | %s | %s | %d |" % (name.get(k, k), ", ".join(map(str, v["turns in sixths"])), ", ".join(third(x) for x in v["charges"]), v["total"]) for k, v in points.items()); assert all(abs(v["their sum"] - v["total"]) < 1e-3 and sum(v["turns in sixths"]) == 6 for v in points.values())
kind = lambda k: [m for m in media["each"] if m["kind"] == k]; first, half, uneven = kind("a turn of a third only"), kind("the net's half turn as well"), kind("one direction stronger"); assert (len(first), len(half), len(uneven)) == (30, 15, 5)
sharp = max(o for m in first for o, t in zip(m["off the rule"], m["turns in sixths"]) if t in (2, -2)); blunt = max(o for m in first for o, t in zip(m["off the rule"], m["turns in sixths"]) if t in (1, -1)); assert sharp < 1e-3 < .01 < blunt < .03


def pairs(m):
    """Each corner that turns by a sixth taken together with the next such corner round the patch, off the rule."""
    off = [x - 2 * k / 3 - round(x - 2 * k / 3) for x, k in zip(m["charges"], m["turns in sixths"]) if k in (1, -1)]
    return [abs(off[i] + off[i - 1]) for i in range(len(off))]


pair = max(x for m in first for x in pairs(m)); assert pair < 1e-3 and sum(len(pairs(m)) for m in first) == 70; back = max(o for m in half for o in m["off the rule"]); assert back < 1e-3
R.update(SHARP=sci(sharp), BLUNT="%.3f" % blunt, PAIR=sci(pair), HALF=sci(back)); R["PASSED"] = str(sum(m["draws passed over for want of a gap"] for m in first if m["shape"] == "triangle"))
V["Q703"] = "**Fails in part.** Fixed charges: off by %s at most over the six shapes. With hopping the triangles hold, and so does every corner where the edge turns by a third, to %s. Corners where it turns by a sixth miss by up to %.3f." % (sci(fixed), sci(sharp), blunt)

# Q704
cost = min(m["least cost of any change with the patch"] / m["the medium's own gap"] for m in first); assert cost > .5; e = shared["each"]; share = [x for m in e for x in m["the one electron's share at each corner"]]; spread = [x for m in e for x in m["squared spread from changes that cost less than half the gap, with the one electron"]]
assert len(e) == 5 and all(abs(x - 1 / 3) < 1e-3 for x in share) and all(abs(x / (2 / 9) - 1) < .05 for x in spread) and max(x for m in e for x in m["the same with the three levels empty"]) < 1e-12
V["Q704"] = "**Holds.** The least cost of any change is %.2f of the medium's own gap. One electron on three places is at each of them a share of %.4f to %.4f, with a squared spread of %.4f to %.4f; with the places empty the spread is nought." % (cost, min(share), max(share), min(spread), max(spread))

# Q705
q = square; one = q["one unit to a voxel, every voxel of the patch's edge emptied"]["charge for a step along the lower edge"]; two = q["two units to a voxel, one of them passed at the edge"]; ends = q["a piece of a line"]["end charges"]
assert abs(one - .5) < 1e-3 and abs(two["charge for a step along the lower edge"]) < 1e-3 and all(abs(x - .5) < 1e-3 for x in two["corner charges"] + ends); off = [o for m in uneven for o in m["off the rule"]]; assert min(off) > .01; edge = [abs(x) for x in check["corners"]["charge for a step along each edge, one direction stronger"]]; R["EDGE"] = "%.2f" % max(edge)
V["Q705"] = "**Holds.** Half a unit on every step of the square's edges with one unit to a voxel; with two, neutral edges and %.4f at each corner; %.4f at each end of the line. With one direction stronger every corner misses a third, by %.3f to %.2f." % (two["corner charges"][0], ends[0], min(off), max(off))

# Q706, Q707
st = {k: (v["states"], v["steps"]) for k, v in knot["states"].items()}; four = "the neutron's four rings"; B = "Borromean rings"
assert st["a plain ring"] == (1, []) and st["two linked rings"] == (2, [2]) and st["(2,3)"] == (3, [3]) and st["figure-eight"] == (5, [5]) and st["(2,5)"] == (5, [5]) and st[B] == (16, [4, 4]) and st[four] == (40, [2, 2, 10])
V["Q706"] = "**Holds.** 1, 2, 3, 5, 5 and 16. The neutron's four rings have 40, in halves and tenths."
op = knot["openings"]; through = lambda shape: {k: {b: c for b, c in v.items() if any(c)} for k, v in op[shape].items()}; bo, ne = through(B), through(four); assert all(list(v.values()) == [[0, 2]] for v in bo.values()) and len(bo) == 3
assert all(sorted(v.values()) == [[0, 2], [1, 1]] and v["line 4"] == [1, 1] for v in ne.values()) and [op[k]["through its own opening"] for k in ("(2,3)", "(2,5)", "(3,2), the same knot laid the other way")] == [[-3, 3], [-5, 5], [-2, 2]]
V["Q707"] = "**Holds,** counted on the calculated shapes. *Added after:* the same knot as (2,3), laid the other way round, goes through its opening only twice."
R["KNOTS"] = "\n".join(["| plain ring | the electron as a ring | 1 | none | nothing |", "| two linked rings | set beside it only | 2 | halves | the other ring, once |", "| (2,3) | the electron as a winding | **3** | **thirds** | itself, three times, all one way |", "| (2,5) | the proton as a winding | 5 | fifths | itself, five times, all one way |",
                         "| Borromean rings | the proton as three rings | 16 | quarters | one other ring, in and out again |", "| these with a fourth ring through all three | the neutron | 40 | halves and tenths | the fourth ring, once through each |"])

# Q708
ring, weigh, full = sums["shortest ring round 1, 2, 3 and 4 full lines, over the radius"], sums["weights as length"], sums["full ports, three to one"]; assert ["%.2f" % x for x in ring.values()] == ["12.57", "16.57", "18.57", "20.57"] and weigh["Borromean rings over a plain ring"] < 10 and weigh["(2,5) over (2,3)"] < 2
assert full["with the odd port shut, how many alike ports carry a share"] == [0, 2] and full["with the odd port full"] == [3]; R.update(RINGS=", ".join("%.2f" % x for x in ring.values()), BORRO="%.1f" % weigh["Borromean rings over a plain ring"])
V["Q708"] = "**Holds.** %s; %.1f plain rings; %.2f. (*Arithmetic.*)" % (R["RINGS"], weigh["Borromean rings over a plain ring"], weigh["(2,5) over (2,3)"])

# Q709, Q710
t = turns; assert t["kinds found"] == 32 and t["odd ones"] == t["odd numbers that divide a number of turns, so the only odd sets there can be anywhere in such a medium"] == t["odd ones among these"] == [1, 3] and t["each three lies flat and even round a turn of a third"] and t["all of these have a turn of a third"] and t["in four dimensions"]["alike places"] == 5
V["Q709"] = "**Holds,** over the 32 kinds and {:,} sets of three. {} kinds are even enough for light, and all of them have the turn.".format(t["sets of three looked at"], {5: "Five"}[t["kinds even enough for light"]])
c = t["N copies can be exactly alike on both sides, for every whole share"]; assert [int(k) for k, v in c.items() if v] == [1, 3, 5, 7] and len(c) == 8 and t["for any whole share at all"] == c and t["charges that balance, for N copies"]["3"] == ["2/3", "-1/3"]; V["Q710"] = "**Holds.**"

# Q711
n, m2 = sums["neutron over proton for fast electrons"], sums["mean square charge of up and down"]; assert n["three loops of +1/3, and of 0 in the neutron"] == "0" and m2 == {"whole charges handed round three places": "1/2", "thirds": "5/18"}; far, near = n["measured at 0.195 and 0.825 of the momentum"]; assert (round(near, 2), round(far, 2)) == (.46, .72) or (near, far) == (.455, .724)
V["Q711"] = "**Holds.** (*Arithmetic* set beside published figures.) A caution: the second half excludes only charges averaged in this simple way, not whole charges as such; for those the test is light on quarks (Rindani)."

# sections 5, 6 and 12
cut = sums["ports shut for each square of the cube's edge"]; assert cut["square to a port"] == min(cut.values()); R["CUT"] = "%.2f, against %.2f and %.2f for the two next best," % tuple(cut.values()); assert sums["of it for each step of each of its six edges"] == [1 / 3] * 4
angles = [abs(x) for x in slanted["row on the cut left out"]["charges"]]; assert all(abs(x - y) < 1e-3 for x, y in zip(angles, (1 / 6, 1 / 3, 1 / 2)))
R["THREE"] = "\n".join("| %d | %s | %d | %s | %s |" % (r["electrons on the three corners"], ", ".join(r["charges of the corners"]), r["sum"], r["particle with this charge"].replace("Delta++", "Delta (++)").replace("Delta+", "Delta (+)").replace("Delta0", "Delta (0)").replace("Delta-", "Delta (-)"), {"whole": "whole (**wrong**)", "half and odd": "half and odd"}[r["spin if only the electrons bring half a unit each"]]) for r in sums["three corners"])
assert [r["sum"] for r in sums["three corners"]] == [2, 1, 0, -1] and all(r["spin if every corner holds one electron or one neutrino"] == "half and odd" for r in sums["three corners"]); z = sums["sizes"]; R.update(PULL=sci(z["an edge at the grain's own strength over the strong force's steady pull"]), ACROSS=sci(z["voxels across a proton of 0.84 fm at a spacing of 5e-28 m"]))
k = check["corners"]; draws = [k["draw 1"], k["draw 3"]]; assert all(abs(d["total"] - 1) < 1e-9 for d in draws); R.update(ROWS=sci(max(d["farthest apart in how full a place is"] for d in draws)), TURN=sci(max(d["gap places a third of a turn apart differ by"] for d in draws)), PHASE=sci(check["slips"]["farthest from r/p up to whole units, either sense"]))
for shape, by_ in check["knots"].items():                                                                                                                                                      # what whole numbers, one by one, allow: the product over the steps of what each step shares with the modulus
    from math import gcd
    for n_, count in by_.items():
        want = 1
        for step in st[shape][1]: want *= gcd(step, int(n_))
        assert count == want, (shape, n_, count, want)
halls = wall["check against the wall's sideways conduction"]; miss = max(abs((r["step of the twist, whole turns"] + r["sideways conduction"] + .5) % 1 - .5) for r in halls); assert len(halls) == 5 and miss < .02; R["HALLS"] = "%.3f" % miss

# the frozen lines
rows = []
for x in open(os.path.join(root, prereg), encoding="utf-8").read().split("\n"):
    m = re.match(r'^- (Q\d+): "(.*)"\s*$', x)
    if m: rows.append('- Frozen (%s): "%s" %s' % (m.group(1), m.group(2), V[m.group(1)]))
assert len(rows) == 12 and sum("**Holds" in x for x in rows) == 10 and sum("**Fails" in x for x in rows) == 2; R["LINES"] = "\n".join(rows)

# sources: every quote has to stand on the line it is cited from
note = open(os.path.join(root, prereg), encoding="utf-8").read(); corpus, published = note.split("From the corpus and the branch:")[1].split("Published, looked up before this note was fixed:"); LIVING = "WHERE-IT-STANDS"


def stands(path, quote):
    text = open(os.path.join(root, path), encoding="utf-8").read().split("\n"); return text, [i + 1 for i, x in enumerate(text) if quote in x.replace("**", "")]


def one(pattern):
    found = glob.glob(os.path.join(root, "research", pattern)); assert len(found) == 1, (pattern, found); return os.path.relpath(found[0], root)


sources = []
for path, line, quote in re.findall(r'^- `([^`]+)`:(\d+): "(.*)"\s*$', corpus, re.M):
    text, found = stands(path, quote); assert found, (path, quote)
    if LIVING in path: head = [x for x in text[:found[0]] if x.startswith("## ")][-1]; sources.append('- `%s`, section %s: "%s"' % (path, head.split()[1].rstrip("."), quote))
    else: assert int(line) in found, (path, line, found); sources.append('- `%s`:%s: "%s"' % (path, line, quote))
assert len(sources) == 11
for pattern, quote in (("2026-12-24_a-pot-at-the-boil-holds*_result.md", "in the medium whose gap is its voxel with time run backward"), ("2026-12-25_a-vacuum-that-flows*_result.md", "voxels have to change neighbors"),
                       ("2026-12-24_half-spin-and-exclusion-both-come*_result.md", "half spin for particles without charge, such as the neutron and the neutrinos")):
    path = one(pattern); found = stands(path, quote)[1]; assert found, (path, quote); sources.append('- `%s`:%d: "%s"' % (path, found[0], quote))
R.update(CLOCK=clock, PREREG=prereg, COMMIT=commit, QUOTES="\n".join(sources), PUBLISHED=published.strip())

text = open(os.path.join(HERE, "th_note_template.txt"), encoding="utf-8").read()
for k, v in R.items():
    assert "@@%s@@" % k in text, k
    text = text.replace("@@%s@@" % k, v)
assert "@@" not in text, text[text.index("@@"):][:40]
open(out, "w", encoding="utf-8").write(text.rstrip("\n") + "\n"); print("written", len(text.split("\n")), "lines", len(text.split()), "words")
