"""Fills the result note on how many waves light's line can bear from the saved numbers in out/, and stops if a verdict does not follow from them.
Usage: oh_mknote.py <repository root> <clock> <test note> <its commit> <out>"""
import glob, json, math, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
root, clock, first, commit, out = sys.argv[1:6]
sys.path[:0] = [HERE]
import oh_ceiling                                            # noqa: E402
load = lambda name: json.load(open(os.path.join(HERE, "out", name + ".json")))
c, mid, check = json.loads(json.dumps(oh_ceiling.out)), load("middle"), load("check")
assert c == load("ceiling")
E, M = "electric", "magnetic"
V, R = {}, {}
inside = lambda x, a, b: bool(a <= x <= b)
near, far = c["5.5e-31 m"], c["5e-28 m"]
one, top, six = c["load of one wave"], near["waves a side at most"]["light"], near["light's line taken up by six"]
to = lambda a, b, f="%.1f": (f + " to " + f) % (a, b)

# Q915: the tool
grow, want = c["Q915: added by each halving"], c["Q915: expected"]
later = ("0.2 to 0.1", "0.1 to 0.05", "0.05 to 0.025")
assert all(abs(grow[s][k] / want - 1) < .03 for s in (E, M) for k in later) and abs(grow[E]["0.4 to 0.2"] / want - 1) < .03 < grow[M]["0.4 to 0.2"] / want - 1 < .07
V["Q915"] = "**Holds for long light.** From a wave number of 0.2 on down, for a port of length one, the halvings add %s on the electric side and %s on the magnetic one. From 0.4 to 0.2 the magnetic side adds %.3f, %.0f per cent too much, because light so short still sees the net." % (
    ", ".join("%.4f" % grow[E][k] for k in later), ", ".join("%.4f" % grow[M][k] for k in later), grow[M]["0.4 to 0.2"], 100 * (grow[M]["0.4 to 0.2"] / want - 1))

# Q916: loads add
q01 = mid["along (1, 0, 0), field (0, 1, 0)"]["q = 0.1"]
steps = c["Q916: added by each wave, third to eighth"]
stray = max(abs(x / q01[s] - 1) for s in (E, M) for x in steps[s])
assert len(steps[E]) == 6 and stray < .02 and .30 < one[E] < .32
V["Q916"] = "**The first half holds, the second fails.** No pair strays from the others by more than %.1f per cent. The short rows stray most, since their electron is still heavy. The electric load of one wave is %.3f, where I had said 0.30 at the most." % (100 * stray, one[E])

# Q917: the two sides
ratio, fast = one[M] / one[E], c["light on loads alone"]
assert 1.02 < ratio < 3 and abs(fast ** 2 / ratio - 1) < 1e-9
V["Q917"] = "**Holds.** It is %.2f times, so light would run %.2f times as fast." % (ratio, fast)

# Q918: the ceiling
assert 8 < top[M] < 45 and top[M] < top[E] and all(.13 < x < .75 for x in six.values())
V["Q918"] = "**Holds.** It is %.1f waves, on the magnetic side. The electric side would be full at %.1f. Six take up %.0f per cent of the magnetic side and %.0f of the electric one." % (top[M], top[E], 100 * six[M], 100 * six[E])

# Q919: no listed number brings the two speeds together
d = c["one setting changed"]
listed = ("ports .05", "ports .2", "wound .25", "wound 1", "j .5", "j 2", "store 3.7", "store 4.3")
speeds = [d[k][n] for k in listed for n in ("light on loads alone", "the same with the ends, at the ceiling")]
assert min(speeds) > 1.01 and d["tied 1.35"]["light on loads alone"] > 1 > d["tied 1.4"]["light on loads alone"]
V["Q919"] = "**Holds for the settings that it lists, and only for those.** With them light would run %.2f to %.2f times as fast as the electron. But I had left a number out, and with that one changed light is as fast (section 6). So its opening words, \"no one number of the row\", are wrong." % (min(speeds), max(speeds))

# Q920 and Q921
lines = near["waves a side at most"]
assert near["three forces, most over least"] < .12
V["Q920"] = "**Holds** (*arithmetic*). They are %.1f, %.1f and %.1f waves, %.0f per cent from least to most. For voxels $5\\times10^{-28}$ m apart it would be %.0f per cent." % (
    lines["strong force"][M], lines["weak force"][M], lines["rest of the charge"][M], 100 * near["three forces, most over least"], 100 * far["three forces, most over least"])
rise = c["Q921: electric load against the trial's"]
assert all(1 < x < 1.6 for x in rise.values())
V["Q921"] = "**Holds.** It rises %.2f-fold and %.2f-fold." % (rise["ports .025"], rise["wound .08"])

# sections 1 and 3
other = c["second ways"]
assert abs(other["electric, steady field"] / one[E] - 1) < 1e-4 and abs(other["magnetic, by energy"] / one[M] - 1) < 2e-3
assert all(max(v) / min(v) - 1 < 3e-5 for v in other["three directions"].values())
last = {s: steps[s][2:] for s in (E, M)}
weak = c["all steps weaker or stronger"]
lone = load("one")["q = 0.025"]
surplus = one[M] - one[E], weak[".01"]["load of one wave"][M] - weak[".01"]["load of one wave"][E], lone[M] - lone[E]
assert max(surplus) - min(surplus) < 2e-3 and all(abs(weak[s]["load of one wave"][M] - weak[s]["load of one wave"][E] - .1378) < 1.1e-3 for s in ("1", ".5", ".25", ".1", ".05", ".03", ".02", ".01"))
low1, low2 = [min(x["waves a side at most"][k][M] for k in x["waves a side at most"]) for x in (near, far)]
R.update(OHMS="%.0f" % near["ohms"]["whole line"], TOP="%.0f" % top[M], TOP1="%.1f" % top[M], TOPE="%.0f" % top[E], TOPE1="%.1f" % top[E], SIXB="%.0f" % (100 * six[M]), SIXE="%.0f" % (100 * six[E]),
         TOPQ="%.0f" % weak[".25"]["waves a side at most"][M], AE="%.2f" % one[E], AB="%.2f" % one[M], AE4="%.4f" % one[E], AB4="%.4f" % one[M],
         AE4B="%.4f" % other["electric, steady field"], AB4B="%.4f" % other["magnetic, by energy"], STEPE=to(min(last[E]), max(last[E]), "%.4f"), STEPB=to(min(last[M]), max(last[M]), "%.4f"),
         AE01="%.4f" % q01[E], AB01="%.4f" % q01[M], ENDE="%.2f" % c["ends"][E], ENDB="%.2f" % c["ends"][M], LINE="%.1f" % near["one over the strength"]["light"], RATIO="%.2f" % ratio, FAST="%.2f" % fast,
         SURPLUS="%.3f" % surplus[0], SURPLUSW="%.3f" % surplus[1], SURPLUS1="%.3f" % surplus[2], OWNOHMS="%.0f" % near["ohms"]["own part with six"], OWNSPEED="%.2f" % near["its speed against the electron's"],
         ALL="%d" % (8 * 3 * 2 * 6), LOW1="%.0f" % low1, LOW2="%.0f" % low2)
assert R["TOP"] == "15" and R["TOPQ"] == "10" and round(weak[".02"]["waves a side at most"][M]) == 6 and (R["LOW2"], R["LOW1"]) == ("12", "15") and near["its speed against the electron's"] < 1

# section 4
row = lambda k: "| %s | %.1f | %.1f | %.1f | %.1f |" % (k if k == "light" else "the " + k, near["one over the strength"][k], near["waves a side at most"][k][M], far["one over the strength"][k], far["waves a side at most"][k][M])
R["CEILINGS"] = "\n".join(row(k) for k in ("light", "strong force", "weak force", "rest of the charge"))
R["ALONE"] = "%.0f" % (8 * top[M])
own = [x / 3 / (2 * one[M]) for x in (11 / (2 * math.pi) * math.log(28.81), 22 / 3 / (2 * math.pi) * math.log(19.82))]
assert inside(own[0], 1.8, 2.4) and inside(own[1], 1, 1.5)
span = c["lowest line, any spacing"]
R["ANYLOW"], R["ANYTOP"] = "%.1f" % span["least"], "%.1f" % span["most"]
assert inside(span["least"], 12, 12.5) and inside(span["most"], 14.5, 15.4) and inside(top[M], 15, 16) and inside(far["waves a side at most"]["light"][M], 15, 16.2)
order = ("4", "2", "1", ".5", ".25", ".1", ".02", ".01")
R["STRENGTHS"] = " | ".join("%.1f" % weak[s]["waves a side at most"][M] for s in order)
R["SIXES"] = " | ".join("%.0f %%" % (100 * weak[s]["taken up by six"][M]) for s in order)
assert weak[".02"]["waves a side at most"][M] > 6 > weak[".01"]["waves a side at most"][M]

# section 5
HOP, WEIGHT, COAT = 1.973269804e-16, 510998.95e-9, 174.1
need = {"T": [math.log(COAT / WEIGHT)] * 2, "H": [math.log(HOP / s / WEIGHT) for s in (5.5e-31, 5e-28)], "C": [math.log((HOP / s) ** 2 / WEIGHT / COAT) for s in (5.5e-31, 5e-28)], "N": [math.log(COAT / .05e-9)] * 2}
least = {k: [math.exp(n / w) for n, w in zip(v, (low1, low2))] for k, v in need.items()}
pair = lambda v, f: f % v[0] if f % v[0] == f % v[1] else (f + " and " + f) % tuple(v)
for k, f in (("T", "%.1f"), ("H", "%.0f"), ("C", "%.0f"), ("N", "%.0f")):
    R["NEP" + k], R["N" + k], R["R" + k] = pair(need[k], "%.1f"), pair([n / math.log(9) for n in need[k]], "%.0f"), pair(least[k], f) + " to one"
R["COATN"] = "%.0f" % (need["C"][0] / math.log(9))
assert R["COATN"] == "32" and inside(min(least["C"]), 90, 110) and inside(max(least["C"]), 90, 110) and need["C"][0] / math.log(9) > 2 * top[M] and inside(need["N"][0] / math.log(9), low2, low1)

# section 6
s = c["a line of loads alone, light as fast as the electron"]
name = {"2": "2", "1": "1", ".25": "1/4", ".1": "1/10", ".02": "1/50"}
said = {"9": "nine to one", "2.25": "2.25 to one", "2.5": "2.5 to one"}
R["SETTLED"] = "\n".join("| %s%s | %s | %.3f | %.1f | %.1f |" % (name[k.split()[1]], "*" if k.startswith("ports") else "", said[k.split()[2]], s[k]["tied"], s[k]["waves a side"][M], s[k]["nepers over the row"])
                         for k in ("wound 2 9", "wound 1 9", "wound 1 2.25", "ports 1 9", "ports 1 2.5", "wound .25 9", "wound .1 9", "wound .02 9"))
trial, net = s["wound 1 9"], [s[k]["tied"] for k in ("wound .1 9", "wound .03 9", "wound .02 9")]
assert all(abs(v["waves a side"][E] / v["waves a side"][M] - 1) < .01 for v in s.values()) and max(net) - min(net) < 1e-3
R.update(TIED="%.2f" % trial["tied"], LOADS="%.0f" % trial["waves a side"][M], LOADS1="%.1f" % trial["waves a side"][M], NET="%.2f" % net[-1], THREE="%.1f, %.1f and %.1f" % tuple(near["one over the strength"][k] for k in ("rest of the charge", "weak force", "strong force")))
ties = [v["tied"] for v in s.values()]
R["SECOND"] = "%.0f to %.0f" % tuple(100 * (x - 1) / (x + 1) for x in (min(net), max(ties)))
assert inside(s["wound .02 9"]["nepers over the row"], 12.7, 13.1) and s["wound 1 2.25"]["nepers over the row"] > need["T"][0] > s["ports 1 2.5"]["nepers over the row"] and s["ports 1 9"]["nepers over the row"] > need["T"][0]
look = load("look")
assert look["sets"] == 165 and look["slower than the electron, by tied"]["1.0"] == [2, 55] and 6 * 2 * 6 == 72 and 6 * 2 * 15 == 180

# section 8: the row of section 9AL and the stack of section 9AM, each a single row; the same levels as in the scripts of those sections
old = load("older")
was = lambda *p: json.load(open(os.path.join(HERE, "..", *p)))
levels = {"row": [was("hold", "row_%d.json" % n)["no field"] for n in (4, 8)], "coat": [was("coat", "through.json")[n][0] for n in ("4", "8")]}
assert all(abs(x - y) < 1e-12 for k in levels for x, y in zip(levels[k], old[k]["level at rest with 4 and 8 waves"]))
KINDS = {"light": 8, "strong force": 3, "weak force": 3, "rest of the charge": 3}
full = lambda k, n, w, f: (n * old[k]["one"][M] + old[k]["ends"][M] - oh_ceiling.OPEN) * KINDS[f] / w["one over the strength"][f]
assert max(full("row", 29, w, f) for w in (near, far) for f in KINDS) < .95 and min(full("coat", 43, w, f) for w in (near, far) for f in KINDS) > 1.09
R.update(ROWL="%.0f" % (100 * full("row", 29, far, "light")), ROWS="%.0f" % (100 * full("row", 29, far, "strong force")),
         STACKL="%.0f" % (100 * full("coat", 43, far, "light")), STACKS="%.0f" % (100 * full("coat", 43, far, "strong force")))
assert 43 * old["coat"]["one"][M] / near["one over the strength"]["light"] < .2

# section 9
assert check["largest difference"] < 2e-15
R["NOUGHT"] = "1 part in a billion"
assert abs(mid["along (1, 0, 0), field (0, 1, 0)"]["magnetic sum at q = 0"]) < 1e-9
cover = max(abs(x) for x in check["finer covering over the usual one, less 1"].values())
assert cover < 3e-4
R["COVER"] = "3 parts in 10,000"

frozen = dict(re.findall(r'^- (Q\d+): (".*")$', open(os.path.join(root, first), encoding="utf-8").read(), re.M))
assert sorted(frozen) == sorted(V) == ["Q%d" % n for n in range(915, 922)]
R["FROZEN"] = "\n".join("- Frozen (%s): %s %s" % (k, frozen[k], V[k]) for k in sorted(V))


def quoted(pattern, quote):
    (path,) = glob.glob(os.path.join(root, "research", pattern))
    text = open(path, encoding="utf-8").read().split("\n")
    hits = [i + 1 for i, x in enumerate(text) if quote in x.replace("**", "")]
    assert hits, (path, quote)
    return '- `%s`:%d: "%s"' % (os.path.relpath(path, root), hits[0], quote)


R["SOURCES"] = "\n".join(quoted(p, q) for p, q in (
    ("2026-12-25_voxel-and-gap-can-be-the-left-wound*_result.md", "The six is a number put in by hand"),
    ("2026-12-25_voxel-and-gap-can-be-the-left-wound*_result.md", "If the coat alone joined them, the electron's weight would go as one over the coat's level, and it would take 32 waves."),
    ("2026-12-25_equal-top-speeds-do-not-fix*_result.md", "All known charged matter gives 21 with the W counted and 46 without."),
    ("2026-12-25_three-strands-on-every-contact*_result.md", "What the filled sea gives by itself is 1.0 of the 33.2 that is asked for"),
    ("2026-12-24_the-two-top-speeds-set-equal-by-hand*_prereg.md", "to $2.5\\times10^{-20}$ if the electron is the faster")))
text = open(os.path.join(HERE, "oh_note_template.txt"), encoding="utf-8").read()
R.update(CLOCK=clock, FIRST=first, COMMIT=commit)
for k, x in R.items():
    assert "<<%s>>" % k in text, k
    text = text.replace("<<%s>>" % k, x)
assert "<<" not in text and "—" not in text and "→" not in text, text[text.index("<<"):][:40] if "<<" in text else ""
open(out, "w", encoding="utf-8").write(text.rstrip("\n") + "\n")
print("written", len(text.split("\n")), "lines")
