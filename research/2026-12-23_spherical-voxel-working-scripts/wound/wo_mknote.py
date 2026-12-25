"""Fills the result note on voxel and gap as the two wound forms of one stuff from the saved numbers in out/, and stops if a verdict does not
follow from them.
Usage: wo_mknote.py <repository root> <clock> <test note> <its commit> <out> <clock of the addition> <its test note> <its commit> <clock of the trial>"""
import glob, json, math, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
root, clock, first, commit, out, later, second, committed, trial = sys.argv[1:10]
sys.path[:0] = [HERE]
from bx_mkadd import added                                   # noqa: E402
load = lambda name: json.load(open(os.path.join(HERE, "out", name + ".json")))
layer, cut, contact, zone, plain, again, spread, one, plainest, trim, dials, rules, fades, sheet = [load(n) for n in (
    "layer", "cut", "contact", "zone", "plain", "again", "spread", "one", "plainest", "trim", "dials", "rules", "fades", "sheet")]
light, both = load("light_one_12"), load("light_both_8")
V, R = {}, {}
COAT, ELECTRON = 174.1, .51100e-3                            # GeV
WOUND, PORTS = .5, .4                                        # hops: the wound step, and the four port steps that change sheet


def sci(x, n=1):
    a, b = (("%." + str(n) + "e") % x).split("e")
    return "$%s\\times10^{%d}$" % (a, int(b))


inside = lambda x, a, b: bool(a <= x <= b)
words = lambda xs: ", ".join(xs[:-1]) + " and " + xs[-1]

# Q900: one thin sheet
rest = max(v["levels over the plain ones, over the root of 1 + q squared, less 1: largest"] for k, v in sheet["matched"]["at rest"].items() if k.startswith("winding"))
moving = [sheet["matched"][k] for k in ("in motion, 0.3/R", "in motion, 1/R")]
miss = max(v["levels over the plain ones, over the root of 1 + q squared, less 1: largest"] for m in moving for k, v in m.items() if k.startswith("winding"))
apart = [m["left and right apart, over the light electron's speed"] for m in moving]
same = max(abs(v["left and right apart, over the light electron's speed"] / m["left and right apart, over the light electron's speed"] - 1) for m in moving for k, v in m.items() if k.startswith("winding"))
bent = max(abs(x - 1) for k, v in sheet["bent"].items() if k.startswith("winding") for x in v)
assert max(rest, miss) < 1e-6 and max(apart) < 1e-4 and same < 1e-6 and bent < 2e-12
V["Q900"] = "**Holds.** The largest miss is %s at rest and %s in motion. Left and right stay together to 1 part in 10,000, with the winding and without." % (sci(rest, 0), sci(miss, 0))

# Q901 and Q902: what has to be wound
ratio = [r["ratio"] for r in layer["Q901: weight by sheets of layer a side"].values()]
assert list(layer["Q901: weight by sheets of layer a side"]) == ["4", "6", "8", "10"] and all(.5 < x < 2 for x in ratio) and max(ratio) - min(ratio) < 1e-3
V["Q901"] = "**Holds.** It is %.3f times that at all four." % ratio[0]
rows = layer["Q902: weight by sheets of layer a side"]
step = {name: {int(k): float(v["step rule"]) for k, v in again[name].items()} for name in ("wound up to the meeting", "only the layer wound", "layer not wound")}
bare = {int(k): v for k, v in rows["layer not wound"].items()}
least = rows["largest of four neighbors, least of all"]
assert least == min(max(bare[l] for l in range(L, L + 4)) for L in range(1, 38)) > 1e-3
wound = step["wound up to the meeting"]
assert max(wound[L] for L in wound if L >= 15) < 1e-12 and max(v for k, v in rows["layer wound up to the meeting"].items() if int(k) >= 15) < 1e-12
V["Q902"] = "**Holds.** The least of these largest weights is %.4f hop. Wound up to the meeting the layer gives %s hop with 15 sheets a side and less with more." % (least, sci(wound[15]))
for L in (4, 6, 8, 10):                                      # the second way, where rounding lets it be compared
    assert all(abs(step[n][L] - again[n][str(L)]["levels of the matrix"]) < 2e-15 + 1e-11 * step[n][L] for n in step)
assert all(abs(step[n][L] / again[n][str(L)]["levels of the matrix"] - 1) < 1e-9 for n in step for L in (4,)) and all(abs(step["layer not wound"][L] / bare[L] - 1) < 1e-9 for L in (10, 20, 30, 39, 40))

# Q903: cut apart
sides = [cut[s + ": light waves"] for s in ("voxel's side", "gap's side")]
assert all(len(s) == 2 and [set(w["hand, three directions"]) for w in s] in ([{1}, {-1}], [{-1}, {1}]) for s in sides) and sides[0][0]["hand, three directions"] != sides[1][0]["hand, three directions"]
assert all(cut[s + ", cut off: lowest levels at rest"][3] < 2e-5 < .5 < cut[s + ", cut off: lowest levels at rest"][4] for s in ("voxel's side", "gap's side"))
pair = {float(j): v / float(j) for j, v in cut["level of the pair at the meeting by contact"].items() if float(j) <= .3}
assert all(.95 < x < 1.05 for x in pair.values()) and len(pair) == 7
V["Q903"] = "**Holds.** On each side one sits %.1f sheets from the middle, at the face, and one of the other hand %.1f, at the cut. The pair's level is %.3f to %.3f of the contact." % (
    sides[0][0]["sheets from the voxel's or gap's middle"], sides[0][1]["sheets from the voxel's or gap's middle"], min(pair.values()), max(pair.values()))

# Q904: the weight by the contact
off = [x for v in contact.values() if isinstance(v, dict) for x in v["over the rule, set at 1 hop"].values()]
zero = {int(k.split()[0]): v["nought at"] for k, v in contact.items() if isinstance(v, dict)}
assert all(v["times it dips between 0.15 and 0.6"] == 1 for v in contact.values() if isinstance(v, dict)) and not any(.28 < x < .32 for x in zero.values()) and max(off) > 1.1 and min(off) < .9
even, odd = [[zero[L] for L in zero if L % 2 == r] for r in (0, 1)]
assert max(even) - min(even) < 1e-6 and max(odd) - min(odd) < 1e-6
V["Q904"] = "**Fails, in both parts.** The weight passes nought once each time, but at %.3f hop for an even number of sheets and at %.3f hop for an odd one. Against the rule it is off by factors from %.2f to %.2f." % (even[0], odd[0], min(off), max(off))
worst = 0
for k, v in contact.items():
    if isinstance(v, dict):
        rule = lambda j: abs(1 / j - j / v["nought at"] ** 2)
        e = {float(j): x for j, x in v["weight by contact"].items()}
        if int(k.split()[0]) >= 8:                           # below that the two halves still feel each other's tails
            worst = max(worst, *[abs(e[j] / rule(j) / (e[1.] / rule(1.)) - 1) for j in e])
assert worst < 1e-3
touch = [abs(v["per cent of weight for one per cent of contact"][j]) for v in contact.values() if isinstance(v, dict) for j in ("1.0",)]
near = [abs(contact["8 sheets a side"]["per cent of weight for one per cent of contact"]["0.35"]), abs(contact["9 sheets a side"]["per cent of weight for one per cent of contact"]["0.25"])]
assert inside(min(touch), 1.05, 1.15) and inside(max(touch), 1.25, 1.35) and inside(min(near), 17.5, 18.5) and inside(max(near), 34.5, 35.5)

# Q905: nothing else is light
e, low = zone["at rest: lowest levels"], zone["smallest level away from rest"]
assert e[1] < 1e-5 < .3 < e[2] and low > .5 and zone["wave numbers tried"] == 511
V["Q905"] = "**Holds.** The next level at rest is at %.2f hop. At the 511 other wave numbers the lowest is %.2f, and that is the electron's own wave in motion." % (e[2], low)

# Q906 and Q907: plain steps
ts = (.02, .05, .1, .2, .3)
mixed = [plain["plain steps of %g inside and across" % t] for t in ts]
assert not any(r["alone"] for r in mixed) and plain["no plain steps, contact 1"]["alone"]
lift = [r["electron's own level"] / t for r, t in zip(mixed, ts)]
assert all(inside(x, 1.895, 1.905) for x in lift)
V["Q906"] = "**Holds,** all five times. It is there at wave numbers of %s, for a port of length one, along the cube's edge and along its diagonal." % words(["%g" % round(r["changes at"][0][1], 4) for r in mixed])
bears = plain["contact 1 hop: the most plain step it bears"]
assert inside(bears, .15, .25) and plain["just below that, over the whole zone"]["alone"] and not plain["just above that"]["alone"]
V["Q907"] = "**Holds.** It bears up to %.3f hop, %.0f per cent of the wound step." % (bears, 100 * bears / WOUND)

# the table of section 4
gev = lambda x: "%.2g" % (x * COAT)
R["TABLE"] = "\n".join("| %d | %s | %s | %.4f | %s GeV |" % (L, sci(wound[L]), sci(step["only the layer wound"][L]), step["layer not wound"][L], gev(step["layer not wound"][L])) for L in (4, 10, 20, 39, 40, 80, 120))
share = ELECTRON / COAT
assert inside(share, 2.9e-6, 2.95e-6) and wound[4] > share > layer["Q902: weight by sheets of layer a side"]["layer wound up to the meeting"]["5"]
heavy = [x / share for x in list(bare.values()) + [step["layer not wound"][L] for L in (80, 120)]]
tell = lambda x: "{:,.0f}".format(round(x, -1 if x < 1000 else -2))
a, b = step["layer not wound"][80], step["layer not wound"][120]
many = 120 + (1 / share - 1 / b) / ((1 / b - 1 / a) / 40)
by = [(1 / step["layer not wound"][y] - 1 / step["layer not wound"][x]) / (y - x) for x, y in ((20, 40), (40, 80), (80, 120))]
assert max(by) / min(by) < 1.03                              # one over the thickness, plus a fixed part
nxt = layer["next level, layer not wound"]["40"]
assert inside(nxt / bare[40], 2, 2.3)
anyone = list(spread["layer not wound: largest weight of 37 to 40 sheets, by contact"].values())
faces = [2 * (L + (4.8 - 4) / .2 - .5) for L in (4, 5)]
R.update(TIMESA=tell(min(heavy)), TIMESB=tell(max(heavy)), ONLY="%.3f" % ratio[0], MANY="{:,.0f}".format(round(many, -4)), NEXT40="%.3f" % nxt, ANYA="%.4f" % min(anyone), ANYB="%.4f" % max(anyone), ACROSS="%.0f to %.0f sheets" % tuple(faces), FACE="%.1f" % ((4.8 - 4) / .2 - .5))

# section 5
tail = cut["cut off: light level by sheets of layer"]
assert inside(tail["8"], 1.2e-5, 1.3e-5) and all(abs(tail[str(L)] / tail[str(L + 2)] / 9 - 1) < .01 for L in (4, 6, 8, 10))
assert all(abs(wound[L] / wound[L + 2] / 81 - 1) < .01 for L in (4, 6, 8, 37, 38))
most, at = cut["largest level of the pair, and the contact that gives it"]
more = [-spread[str(w)]["as with a sharp change and this many sheets fewer"] for w in (.5, 1, 2, 3, 4, 6, 8, 12)]
nexts = [spread[str(w)]["next level"] for w in (.5, 1, 2, 3, 4, 6, 8, 12)]
assert sorted(nexts, reverse=True) == nexts
R.update(PAIR="%.3f to %.3f" % (min(pair.values()), max(pair.values())), PAIRTOP="%.2f" % most, PAIRAT="%.2f" % at, EVEN="%.3f" % even[0], ODD="%.3f" % odd[0], PRODUCT="%.4f" % (even[0] * odd[0]),
         SPREADA="%.1f" % -min(more), SPREADB="%.1f" % max(more), NEXTA="%.2f" % nexts[0], NEXTB="%.2f" % nexts[-1])
assert min(more) < 0 < max(more) and abs(even[0] * odd[0] - .09) < 1e-6

# section 6
shifts = [trim["plain steps of %g: least and largest shift that leave the electron alone, and how many of 40 do" % t] for t in (.05, .1, .2, .3)]
assert all(s and s[3]["of them with another wave at the electron's level"] == 0 and s[3]["wave numbers tried"] == 259 for s in shifts) and shifts[3][1] > 1.16
band = trim["stop band of an endless layer at rest, by plain step"]
assert band["0.35"] > .1 and abs(band["0.4"]) < 1e-9 and band["0.45"] < 0
A, B, BETA, TURN = 32.6, 36.4, 2.47, 5.81                    # tellurium: eV A^2 twice, eV A, and one turn of the screw in A
tellurium = [2 * x / (BETA * TURN) for x in (A, B)]          # the plain step x/a^2 over the turning step beta/(2 a), for steps of length a
assert inside(tellurium[0], 4, 5) and inside(tellurium[1], 5, 5.2)
turn, port = [[dials["%d sheets a side" % L][k] for L in (4, 5)] for k in ("wound step", "step through a port with a change of sheet")]
assert rules["plain steps of 0 inside"] == {"mirror": 0, "time run backward": 0, "positron for electron": 0} and abs(rules["plain steps of 0.1 inside"]["positron for electron"] - .2) < 1e-9
R.update(BEARS="%.3f" % bears, BEARSPART="%.0f" % (100 * bears / WOUND), WINDOWS=words(["%.2f" % (s[1] - s[0]) for s in shifts]), PAIRSOF="259", TELLA="%.1f" % tellurium[0], TELLB="%.1f" % tellurium[1],
         TURNA="%.0f" % turn[0], TURNB="%.0f" % turn[1], PORTA="%.0f" % -port[0], PORTB="%.0f" % -port[1])

# section 7
tops = one["contact 0.4 hop: tops between the dips"]
span = lambda w: 2 * w * math.atanh((.8 / 1.4) ** .5)
dips = one["contact 0.4 hop: widths where the weight dips toward nought"]
assert all(inside(b - a, 1.75, 1.95) for a, b in zip(dips, dips[1:])) and [round(t[0], 1) for t in tops[:3]] == [14.2, 16.0, 17.9]
for k, v in plainest.items():
    if isinstance(v, dict):
        L, G = v["voxel's side: light waves"]
        assert L["speed"][0] - G["speed"][0] < 1e-14 and set(L["hand, three directions"]) == {1} and set(G["hand, three directions"]) == {-1} and v["lowest levels at rest"][1] < 1e-5 < .1 < v["lowest levels at rest"][2]
between = [abs(one["contact 0.4 hop"][w]["per cent of weight for one per cent of width"]) for w in ("14", "16", "18", "20", "22", "24")]
assert inside(min(between), 2.5, 3.5) and inside(max(between), 55, 62)
R.update({"WIDE%d" % (i + 1): "%.0f" % span(tops[i][0]) for i in range(3)} | {"TOP%d" % (i + 1): sci(tops[i][1]) for i in range(3)})
falls = [a[1] / b[1] for a, b in zip(tops, tops[1:5])]
assert max(falls) / min(falls) < 1.03 and inside(span(tops[1][0]) - span(tops[0][0]), 3.4, 3.8)
R.update(FALL="%.1f" % (sum(falls) / 4), PLAINNEXT4="%.2f" % plainest["contact 0.4 hop"]["lowest levels at rest"][2], PLAINNEXT1="%.2f" % plainest["contact 1 hop"]["lowest levels at rest"][2],
         PLAINREST="%.2f" % (math.floor(100 * min(plainest[k]["smallest level at 511 other wave numbers"] for k in ("contact 0.4 hop", "contact 1 hop"))) / 100))

# section 8: how far the wound step may follow the coat, from the window of section 9HE for the nepers
nepers = math.log(1 / share)
follow = [100 * nepers * q / t for q in (.032, .036) for t in turn]
assert all(inside(x, 1.8, 2.6) for x in follow)
lengths = {t: light["one side alone, plain steps of %g, mesh 12" % t]["rate 0.25"]["length"] for t in (0, .05, .1)}
assert lengths[0] < 1e-13 and lengths[.05] > 5e-3 and all(r["length"] < 1e-13 for v in both.values() if isinstance(v, dict) for r in v.values())
R["FOLLOW"] = "%.0f" % (sum(follow) / 4)

# section 10
new, old = [[dict((q, a) for q, a, _ in fades[k + ", along 100: wave number, lowest and next level"])[q] for q in (.05, .1, .2, .4)] for k in ("plain contact", "contact of section 9DK")]
assert max(abs(a / b - 1) for a, b in zip(new, old)) < .005 and fades["plain contact: how far time run backward gives something else"] == 0 < .5 < fades["contact of section 9DK: how far time run backward gives something else"]
R.update(SLOWNEW=words(["%.4f" % x for x in new]), SLOWOLD=words(["%.4f" % x for x in old]))

lines = []
for text in open(os.path.join(root, first), encoding="utf-8").read().split("\n"):
    m = re.match(r'^- (Q\d+): "(.*)"\s*$', text)
    if m:
        lines.append('- Frozen (%s): "%s" %s' % (m.group(1), m.group(2), V[m.group(1)]))
assert len(lines) == 8 and sum("**Holds" in x for x in lines) == 7 and "**Fails" in lines[4]
assert all("**Holds" in V[q] for q in ("Q901", "Q902", "Q905", "Q906"))   # what the verdict of section 9 rests on


def one_note(pattern):
    found = glob.glob(os.path.join(root, "research", pattern))
    assert len(found) == 1, (pattern, found)
    return os.path.relpath(found[0], root)


def quoted(path, quote):
    text = open(os.path.join(root, path), encoding="utf-8").read().split("\n")
    hits = [i + 1 for i, x in enumerate(text) if quote in x.replace("**", "")]
    assert hits, (path, quote)
    return '- `%s`:%d: "%s"' % (path, hits[0], quote)


NAMES = {"LAST": one_note("2026-12-25_a-boundary-with-three-ports-does-not*_result.md"), "LAYER": one_note("2026-12-25_a-layer-between-voxel-and-gap*_result.md"),
         "SIDES": one_note("2026-12-25_the-electrons-two-halves-can-sit-on-the-two-sides*_result.md"), "TWINS": one_note("2026-12-25_the-supply-that-gives-the-electron-its-weight*_result.md"),
         "LABEL": one_note("2026-12-25_the-weak-push-takes-hold-of-a-label*_result.md"), "HAND": one_note("2026-12-25_an-electrons-hand-is-a-direction*_result.md"),
         "RIPPLE": one_note("2026-12-25_when-the-vacuums-coat-ripples*_result.md"), "PUSH": one_note("2026-12-24_a-steady-one-sided-push*_result.md"),
         "ASKED": "research/2026-12-21_spherical-voxel-derivation-program_note.md", "BOX": one_note("2026-12-24_the-voxel-as-a-black-box-open*_result.md")}
sources = [quoted(NAMES[k], e) for k, e in (x.split("|", 1) for x in open(os.path.join(HERE, "wo_result_sources.txt"), encoding="utf-8").read().strip().split("\n"))]
text = open(os.path.join(HERE, "wo_note_template.txt"), encoding="utf-8").read()
R.update(CLOCK=clock, FIRST=first, COMMIT=commit, FROZEN="\n".join(lines), SOURCES="\n".join(sources))
R["MARK"], R["ADDED"] = added(root, later, second, committed, trial)
R["LATER"], R["TRIAL"] = later, trial
for k, x in R.items():
    assert "<<%s>>" % k in text, k
    text = text.replace("<<%s>>" % k, x)
assert "<<" not in text and "—" not in text and "→" not in text, text[text.index("<<"):][:40] if "<<" in text else ""
open(out, "w", encoding="utf-8").write(text.rstrip("\n") + "\n")
print("written", len(text.split("\n")), "lines")
