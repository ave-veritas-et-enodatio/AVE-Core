"""Fills the result note of the step on the line that neutrons and neutrinos end from the saved outputs, and refuses if any fixed line's verdict no longer follows from them.
Usage: nl_mknote.py <folder of outputs> <repository root> <clock> <prereg> <commit> <what a second run showed, a text file> <out>"""
import glob, json, os, re, sys

F, root, clock, prereg, commit, twice, out = sys.argv[1:8]
HERE = os.path.dirname(os.path.abspath(__file__))
J = lambda n: json.load(open(os.path.join(F, n + ".json"), encoding="utf-8"))


def one(p):
    r = glob.glob(os.path.join(root, "research", p))
    assert len(r) == 1, (p, r)
    return os.path.relpath(r[0], root)


def find(f, exc):
    h = [i + 1 for i, l in enumerate(open(os.path.join(root, f), encoding="utf-8").read().split("\n")) if exc.lower() in l.replace("**", "").lower()]
    assert h, (f, exc)
    return h[0]


minus = lambda t: t.replace("-", "−")
fix = lambda x, n: minus("%.*f" % (n, x))
comma = "{:,}".format
cells = lambda xs: " | ".join(xs)


def sci(x, n=0):
    a, b = ("%.*e" % (n, x)).split("e")
    return ("$%s\\times10^{%d}$" % (a, int(b))) if a != "1" else "$10^{%d}$" % int(b)


# ---------------------------------------------------------------- Q1808, Q1809
count, even = J("count"), J("even")
assert count["all fit by line ends"] and len(count["fourteen"]) == 14 and len(count["do not fit by charge, of the fourteen"]) == 6
assert all(even[str(N)]["possible"] == (N % 2 == 0) for N in range(1, 13)) and even["3"]["ways that can be right at once"] == 8
ABOVE, WAYS = "above charges that exclude", "how two crossings count, by the lines at their two ports: mean over the rest"
three, four, known = ([J("upto_%d_%d%s" % (N, s, tail)) for s in range(8)] for N, tail in ((3, ""), (4, ""), (3, "_count")))
t3, tk = [d[ABOVE] for d in three], [d[ABOVE] for d in known]
assert max(t3) - min(t3) < 1e-6 and 0 < min(t3) < .002 and all(abs(d[ABOVE]) < 1e-6 for d in four) and min(tk) > 5e-5
assert all(sum(v[0] < -.999 for v in d[WAYS].values()) == 8 and sum(v[0] > .999 for v in d[WAYS].values()) == 1 for d in three)

# ---------------------------------------------------------------- Q1810
PAIR, OPP = "above ends that exclude", "how far two crossings are from counting opposite"
pairs = {P: [J("pairs_%s_%d" % (P, s)) for s in range(8)] for P in ("0.5", "1.5", "4")}
every = [d for ds in pairs.values() for d in ds]
assert len(every) == 24 and min(d[PAIR] for d in every) > -1e-4
good = {P: sum(abs(d[PAIR]) < 1e-3 for d in ds) for P, ds in pairs.items()}
assert min(good.values()) >= 3
lev = {P: J("pairlevels_" + P) for P in pairs}
for d in lev.values():
    assert abs(d["the rule, worked exactly, contacts at their best"] - d["ends that exclude, by waves, phases of the contacts at their best"]) < 1e-7
exact = max(abs(d["the rule, worked exactly, contacts at nought"] - d["ends that exclude, by waves, phases of the contacts nought: the level, and the least that one more wave costs"][0]) for d in lev.values())
gains = [d["they lie higher by"] for d in lev.values()]
quarter = J("quarter")
off = [J("pairs_1.5_%d_level4" % s) for s in range(3)]

# ---------------------------------------------------------------- Q1811, Q1812
kinds = [J(n) for n in ("kinds_0.3_1_0.0", "kinds_1.0_1_3.0", "kinds_2.0_1_2.0")]
worst = max(d["largest difference"] for d in kinds)
assert worst < 1e-7
coat = {k: J("coat_" + k) for k in ("1.0", "3.0", "8.5", "8.5_cost1.0", "8.5_cost4.0")}
SHARE, HOPS = "they are level at S over K2", "they are level at S, in hops"
shares = [coat[k][SHARE] for k in ("1.0", "3.0", "8.5")]
assert .2 < shares[1] < shares[0] < .6 and shares[2] < .2
scan = {round(p["S over K2"] * 8.5, 3): p for p in coat["8.5"]["scan"]}
slips = [0, .425, .85, 1.7, 3.4, 5.1, 8.5]

# ---------------------------------------------------------------- Q1813 to Q1815
num = J("numbers")
held, sky, nu, odd = num["held"][0], num["sky"][0], num["neutrino"], num["odd rings"]
ring, shared, line, label = (held[k] for k in ("a wrong ring costs, strands alone, hops", "a wrong ring costs, if the right-hand label may take a share, hops", "one line on a contact costs, hops", "and with its label's half unit"))
assert 12 < shared < ring < 20 and .2 < line < label < .4 and shared / label > 30
a3, a2 = held["1/strength of the strong push"], held["1/strength of the weak push"]
lighter = [137.035999 / a3 * 15 / 8, 137.035999 / a3 * 15 / 8 + 137.035999 / a2 * 3 / 4]                # as in nl_numbers.py: a line of light costs U/2
gap = sorted((12 * u * r / 2) ** .5 for u, r in ((line, ring), (label, shared)))                       # three rings around a new wall, each held with half of what a wrong ring costs
assert abs((12 * line / lighter[0] * 9.4) ** .5 - 2.12) < .02
gmu = [sky["G mu / c^4 for one hop on a contact's length"], sky["as a wide string with pairs at one hop"], sky["for all in one row of rings"]]
assert 5e-14 < min(gmu) and max(gmu) < 5e-12 and nu["weight with pairs at 4 hop, eV"] > .45
loop = held["the smallest closed loop, six wrong rings round one contact, hops"]
assert loop > 50
neutron = odd["neutrons, a crystal with blades 1 cm apart and 92 per cent contrast"]["lines for a square meter at most"]
assert neutron > 1e-8 and 1.5 < 1 / neutron < 2.5                                                   # the fixed line said one in 1e8 square meters: it fails
earth = odd["the Earth's core as a brake"]
a = count["atoms"]
assert not any(a[x]["odd"] for x in ("cesium-133", "rubidium-85", "rubidium-87", "strontium-88")) and all(a[x]["odd"] for x in ("strontium-87", "ytterbium-171", "potassium-40", "lithium-6", "helium-3"))
near = num["sky"][1]["voxels apart at which a row of rings meets the limit of the pulsars, m"], 1.973269804e-16 / (2 * sky["pulsars now, G mu / c^4 = 1e-10: pairs at, GeV"])
fine = J("finer")
fh, fs = fine["held"], fine["sky"]
fgmu = [fs["G mu / c^4 for one hop on a contact's length"], fs["as a wide string with pairs at one hop"], fs["for all in one row of rings"]]
assert fh["voxels apart, m"] == 1e-31 and min(fgmu) > 1e-8 and fine["the pulsars' limit on pairs, hops"] < .05 < fine["neutrino, for 0.05 eV: pairs at, hops"] < .2
rings, wave, flip = J("rings"), J("wave"), J("flip")
assert rings["bubbles with an odd number of odd walls, where such a line would end"] == 0 and max(d["largest change of any level with the second line"] for d in flip.values()) < 3e-14
stuck = wave["400 bubbles"]["every port flips and the line is held"]["voxels that each wave fills"]
assert wave["400 bubbles"]["voxels"] == 2704 and max(stuck) < 70 and wave["400 bubbles"]["no flip, or the line takes it up"]["voxels that each wave fills"][0] > 2703

# ---------------------------------------------------------------- added after: crossings that also know how a charge lies on the voxel
place = {P: [J(os.path.basename(x)[:-5]) for told in ("own", "port") for x in sorted(glob.glob(os.path.join(F, "place_%s_%s_*.json" % (told, P))))] for P in ("0", "1.5")}
MEAN, RMS, MOST = "mean, times one for the same port and times minus one for different ones", "degrees off, root mean square", "degrees off, at most"
down, deep = [-d[PAIR] for d in place["0"]], [-d[PAIR] for d in place["1.5"]]
assert len(down) == 4 and len(deep) == 2 and max(down) - min(down) < 1e-5 and min(down) > .1 and min(deep) > .05
between = [d["two crossings by different ports"] for d in place["0"]]
assert max(b[MOST] for b in between) < 90
kept, turned = ([d["by the same port, " + x][MEAN][0] for d in place["0"] for x in names] for names in (("patterns alike",), ("half units alike", "neither alike")))
assert min(kept) > .99 and max(turned) < -.7
PLACETEXT = ("Let a crossing also know the place that the charge takes on the voxel: its pattern, and which way its half unit points. Then the same small piece goes %s hop below ends that exclude, from all %d starts, and with pairs of 1.5 hops by %s. "
             "Down there two crossings by different ports still count nearly minus, some %s degrees off and never more than %s. What changes is how two charges count that come by the same port one after the other, one plain and one turned. "
             "That may be a push between charges on top of a minus that is nearly kept, or another rule altogether. A small piece without a closed ring cannot tell.") % (
    fix(down[0], 3), len(down), " and ".join(sorted({fix(x, 3) for x in deep})), fix(max(b[RMS] for b in between), 0), fix(max(b[MOST] for b in between), 0))

free = J("free")
FREE = [-free[x][ABOVE] for x in ("ten charges, no pairs", "pairs of 1.5 hops")]
assert FREE[0] > max(down) and FREE[1] > max(deep)                                                  # nothing can lie lower than all signs plain
nine = free["nine charges, the three lowest levels"]
assert nine["charges that exclude"][1] - nine["charges that exclude"][0] < 1e-9 and nine["all signs plain"][1] - nine["all signs plain"][0] > .1

best_off = min(d[PAIR] for d in off)
OFF = ("With every place dearer by 4 hops only some %s of the ten charges are left, and without pairs that is where something else lies lower (section 9CL). " % fix(off[0]["charges, mean"], 1))
if best_off < -1e-4:
    OFF += "It is so with pairs of 1.5 hops as well: the best of 3 starts lies %s hop below exclusion. So pairs do not make up for the balance." % fix(-best_off, 3)
else:
    assert all(abs(d[PAIR]) < 1e-3 for d in off)
    OFF += "With pairs of 1.5 hops all 3 starts end on the minus even there, within %s hop." % sci(max(abs(d[PAIR]) for d in off))

V = {
    "Q1808": "**Holds.** All fourteen fit by line ends, and so do the quarks and the gluon. By charge the %s do not." % ", the ".join(count["do not fit by charge, of the fourteen"]).replace("W, the pions", "W, the charged pion"),
    "Q1809": "**Fails in part.** Even numbers only: holds. Fours: all 8 starts reach exclusion. Threes: all 8 stay above it, but by %s hop and not by 0.002." % fix(t3[0], 6),
    "Q1810": "**Holds.** All %d end there, within %s hop, and none lower." % (sum(good.values()), sci(max(abs(d[PAIR]) for d in every))),
    "Q1811": "**Holds,** to %s hop, for three settings." % sci(worst),
    "Q1812": "**Fails in part.** They change places once in each case, as said. The share is %s, %s and %s, and the last is outside of what I had fixed." % tuple(fix(x, 3) for x in shares),
    "Q1813": "**Holds.** %s to %s hops for a wrong ring, %s to %s for a line, %s to %s times." % (fix(shared, 1), fix(ring, 1), fix(line, 2), fix(label, 2), fix(shared / label, 0), fix(ring / line, 0)),
    "Q1814": "**Holds.** Strings between %s and %s. A neutrino tied as strongly as the top quark would weigh %s eV with pairs at one hop and %s at four." % (sci(min(gmu)), sci(max(gmu)), fix(nu["weight with pairs at 1 hop, eV"], 1), fix(nu["weight with pairs at 4 hop, eV"], 2)),
    "Q1815": "**Fails in part.** No wave without weight, a closed loop costs %s hops, and the atoms are as said: holds. The interferometers leave room for far more lines, about one in two square meters." % fix(loop, 0),
}
fz = []
for x in open(os.path.join(root, prereg), encoding="utf-8").read().split("\n"):
    q = re.match(r'^- (Q\d+): "(.*)"\s*$', x)
    if q:
        fz.append('- Frozen (%s): "%s" %s' % (q.group(1), q.group(2), V.pop(q.group(1))))
assert len(fz) == 8 and not V

files = {"TEST": prereg, "LINKS": one("2026-12-24_half-spin-and-exclusion-both-come-from-one-yes-or-no-rule*_result.md"), "LIVING": "research/2026-12-23_spherical-voxel-effort_WHERE-IT-STANDS.md"}
src = [tuple(x.split("|", 1)) for x in open(os.path.join(HERE, "nl_quotes.txt"), encoding="utf-8").read().strip().split("\n")]
hold = {"CLOCK": clock, "PREREG": prereg, "COMMIT": commit, "FROZEN": "\n".join(fz), "PAIRSTARTS": str(len(every)), "PAIRNEAR": sci(max(abs(d[PAIR]) for d in every)), "LOOP": fix(loop, 0), "LIGHTER": "%s to %s" % (fix(lighter[0], 0), fix(lighter[1], 0)), "GAP": "%s to %s" % tuple(fix(x, 1) for x in gap),
        "THREES": fix(t3[0], 5), "THREESCOUNT": fix(min(tk), 5), "GOODA": str(good["0.5"]), "GOODB": str(good["1.5"]), "GOODC": str(good["4"]), "GAINS": cells(["0.754"] + [fix(x, 3) for x in gains]), "OFFBALANCE": OFF,
        "QUARTER": fix(quarter["the pairs of the middle voxel half a turn off cost"], 3), "SLIPS": cells("%g" % s for s in slips), "READS": cells(fix(scan[s]["an end that reads the lines gains"], 2) for s in slips),
        "PLAIN": cells(fix(scan[s]["an end that reads nothing gains"], 2) for s in slips), "CROSSB": fix(coat["8.5"][HOPS], 2), "CROSSCOSTA": fix(coat["8.5_cost1.0"][HOPS], 1), "CROSSCOSTB": fix(coat["8.5_cost4.0"][HOPS], 1),
        "ALPHAS": fix(held["1/strength of the strong push"], 1), "ALPHASNEXT": fix(held["the same with the next term"], 1), "KSTRAND": fix(held["a strand's hold on a ring, hops"], 1), "RING": fix(ring, 1), "RINGSHARED": fix(shared, 1), "LINE": fix(line, 2), "LINELABEL": fix(label, 2),
        "LOOSEA": fix(ring / line, 0), "LOOSEB": fix(shared / label, 0), "KINDS": sci(worst), "KINDSRUNS": "three", "GMULOW": sci(min(gmu)), "GMUHIGH": sci(max(gmu)), "STRINGD": "%.0f to $%.0f\\times10^{-30}$" % (min(near) * 1e30, max(near) * 1e30),
        "NUHIGH": fix(nu["weight with pairs at 1 hop, eV"], 1), "NULOW": fix(nu["weight with pairs at 4 hop, eV"], 1), "NUTIE": fix(nu["for 0.05 eV with pairs at 4 hops at the ceiling: a tie of, GeV"], 0), "ODDWALLS": fix(100 * rings["share of walls with an odd number of corners"], 0),
        "STUCK": "%.0f to %.0f" % (min(stuck), max(stuck)), "PLACEOWN": fix(down[0], 2), "PLACETEXT": PLACETEXT, "FRING": "%s to %s" % (fix(fh["a wrong ring costs, if the right-hand label may take a share, hops"], 1), fix(fh["a wrong ring costs, strands alone, hops"], 1)), "FLINE": "%s to %s" % (fix(fh["one line on a contact costs, hops"], 2), fix(fh["and with its label's half unit"], 2)), "FGMU": "%s to %s" % (sci(min(fgmu)), sci(max(fgmu))), "FNU": fix(fine["neutrino, for 0.05 eV: pairs at, hops"], 2), "FREE": fix(FREE[0], 2), "FREEPAIRS": fix(FREE[1], 2), "EARTHKM": comma(int(round(earth["lines apart at least, m"] / 1e5) * 100)), "SHAREC": fix(shares[2], 3), "EXACTWAVES": sci(exact), "TWICE": open(twice, encoding="utf-8").read().strip(),
        "SOURCES": "\n".join('- `%s`:%d: "%s"' % (files[f], find(files[f], q), q) for f, q in src)}
t = open(os.path.join(HERE, "nl_note_template.txt"), encoding="utf-8").read()
for k, v in hold.items():
    assert "<<%s>>" % k in t, k
    t = t.replace("<<%s>>" % k, v)
assert "<<" not in t, re.findall("<<[A-Z0-9]+>>", t)
assert "\u2014" not in t and "\u2013" not in t, "a long dash"
open(out, "w", encoding="utf-8").write(t)
print("written", len(t.split("\n")), "lines;", {k: v for k, v in hold.items() if k not in ("FROZEN", "SOURCES", "PREREG")})
