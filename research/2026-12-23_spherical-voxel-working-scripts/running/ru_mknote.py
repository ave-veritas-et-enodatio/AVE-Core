"""Fills the result note on renormalization and the electron's lightness from the saved numbers in out/, and stops if a verdict does not follow from them.
Usage: ru_mknote.py <repository root> <clock> <test note> <its commit> <out>"""
import glob, json, math, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
root, clock, first, commit, out = sys.argv[1:6]
sys.path[:0] = [os.path.join(HERE, "..", "ohms")]
import oh_ceiling                                            # noqa: E402
load = lambda name: json.load(open(os.path.join(HERE, "out", name + ".json")))
known, room, light, row = load("known"), load("room"), load("lines_light"), load("lines_row")
FIXED = ("5e-28 m", "5.5e-31 m", "1.6e-35 m")                # the spacings of the test note
FOUR = "3.5e-29 m"                                           # what four ports allow, added after
ALL = ("5e-28 m", FOUR, "5.5e-31 m", "1.6e-35 m")
E, M, LOSS, LINE = "electric", "magnetic", known["asked for, nepers"], 2 / (3 * math.pi)
COAT, WEIGHT = 174.1, 510998.95e-9
V, R = {}, {}
cells = lambda f, names=ALL: " | ".join(f(n) for n in names)
listed = lambda v: ", ".join(v[:-1]) + " and " + v[-1]
to = lambda v, f: f % min(v) if f % min(v) == f % max(v) else (f + " to " + f) % (min(v), max(v))
grown = lambda x: 100 * (math.exp(x) - 1)

# Q922: the known forces. "change" is the grip at the voxel over the one at 173 GeV, so a positive one means an electron that got lighter on the way out
change = {n: known[n]["grip at the voxel over grip at 173 GeV, nepers"] for n in ALL}
way = {n: known[n]["largest on the way, nepers"] for n in ALL}
assert all(abs(change[n]) < .1 and way[n] < .1 for n in ALL) and 12.7 < LOSS < 12.8
V["Q922"] = "**Holds.** In nepers the grip at the voxel over the one at 173 GeV is %s. At the largest on the way it is off by %.3f." % (listed(["%+.4f" % change[n] for n in FIXED]).replace("-", "−"), max(way[n] for n in FIXED))

# Q923: full grips
full = {n: [known[n]["full grip at the voxel"][g]["GeV"] for g in ("1.0", "3.0")] for n in ALL}
assert all(100 < full[n][0] < 250 and full[n][1] / full[n][0] < 1.6 for n in ALL)
assert all(abs(known[n]["full grip, another method"][g] / known[n]["full grip at the voxel"][g]["grip at 173 GeV"] - 1) < 1e-9 for n in ALL for g in ("1.0", "3.0"))
V["Q923"] = "**Holds.** %s GeV. A start with three ends %s times as high." % (listed(["%.0f" % full[n][0] for n in FIXED]), listed(["%.2f" % (full[n][1] / full[n][0]) for n in FIXED]))

# Q924: pairs in fields
kinds = {k: load("fields_" + k + "_0") for k in ("phase_0.3", "phase_1", "matrix_0.3", "matrix_1")}
none = load("fields_phase_0_0")
far = "P over |J| at the farthest place, mean over the fields, for the four beats and the four times"
assert sum(k["fields"] for k in kinds.values()) == 200 and all(k["voxels"] == 128 and k["hand matrix off by"] < 1e-14 for k in kinds.values())
least = [k["smallest P over |J| of all"] for k in kinds.values()]
assert min(least) > 1 and max(abs(x - 1) for x in none[far]) < 1e-14 and min(x for k in kinds.values() for x in k[far]) > 1.01
beats = [[k[far][i] for k in kinds.values()] for i in range(4)]
V["Q924"] = "**Holds,** both halves. The smallest ratio anywhere is %.4f. At the farthest place it is 1 without a field, to 15 digits. With fields its mean is %s, %s, %s and %s at the four beats, from the slowest to the quickest." % (
    min(least), to(beats[0], "%.3f"), to(beats[1], "%.2f"), to(beats[2], "%.1f"), to(beats[3], "%.0f"))

# Q925: the trial's joint by beat
j = load("ladder_joint")
beat, held = j["beats, in hops"], j["over the joint at the slowest beat"]["trial's row of six"]
assert all(abs(x - 1) < .01 for b, x in zip(beat, held) if b <= 1 / 30) and abs(j["trial's row of six"][0] / j["its level at rest"] - 1) < 1e-6
at = dict(zip(beat, held))
V["Q925"] = "**Holds.** Against its value at rest it is %.4f at a hundredth of a hop and %.4f at a thirtieth. After that it falls: %.2f at a tenth, %.2f at three tenths, %.2f at one." % (at[.01], at[1 / 30], at[.1], at[.3], at[1.])

# Q926: the ladder
rest = load("ladder_rest")
loss = [rest["%g decades" % s]["loss, nepers"] for s in (0, 1, 2, 3)]
drift = max(rest[k]["loss, nepers"] for k in rest if k.endswith("decades")) - min(rest[k]["loss, nepers"] for k in rest if k.endswith("decades"))
per = room["per neper, one to three decades, over 2/3pi"]
assert drift / LOSS < .02 and abs(loss[0] - LOSS) < 1e-8 and .05 < per["load"][E] - 1 < .09 and -.05 < per["load"][M] - 1 < -.03 and abs(per["plain"][E] - 1) < .004
speeds = [load("ladder_load_%d" % s)["electron's speed for waves so long"] for s in range(4)]
assert max(speeds) - min(speeds) < 1e-2 and all(abs(load("ladder_plain_%d" % s)["electron's speed for waves so long"] / (4 / 3) - 1) < 2e-4 for s in range(4))
V["Q926"] = "**The first half holds** (*arithmetic*): by %.0f parts in ten million. **The second half fails:** it is %.4f a neper, %.1f per cent too much. My ladder's electron is faster than the waves of its lower rungs (section 5). With all of them equally fast it is %.1f per cent too much (*added after*)." % (
    1e7 * drift / LOSS, LINE * per["load"][E], 100 * (per["load"][E] - 1), 100 * (per["plain"][E] - 1))

# Q927: how far the six may be spread
spread = {n: room[n]["six a side for every kind: decades of spread at most"] for n in ALL}
times = {n: [x for t in room[n]["the same all the way to 174 GeV, over light's line"].values() for x in t.values()] for n in ALL}
assert all(2.5 < x < 4.5 for x in spread["5e-28 m"]["light"].values()) and all(1.8 < x < 3 for x in times["5e-28 m"])
V["Q927"] = "**Holds.** %s decades, and %s times what the line has." % (to(spread["5e-28 m"]["light"].values(), "%.1f"), to(times["5e-28 m"], "%.1f"))

# Q928: gains
gain = {n: room[n]["gain if the stretch ends at the coat"] for n in ALL}
g0, g1 = gain["5e-28 m"], gain["1.6e-35 m"]
assert all(1.15 < g0[k]["gain"] < 1.25 and 1.5 < g0[k]["misses by, in errors"] < 2.5 and g1[k]["misses by, in errors"] < 1.5 for k in ("tau", "bottom"))
V["Q928"] = "**Holds** (*arithmetic*). %.2f and %.2f times, off by %.1f and %.1f errors. At Planck's length %.2f and %.2f times, off by %.1f and %.1f." % tuple(g[k][w] for g in (g0, g1) for w in ("gain", "misses by, in errors") for k in ("tau", "bottom"))

# Q929: one wave by its weight
one = load("ladder_one")
above, below = [one[k]["per neper, from each to the next"][1:] for k in ("store above the balance", "store below")]
assert not all(abs(x / LINE - 1) < .02 for x in above + below) and all(abs(v[-1] / LINE - 1) < .02 for v in (above, below))
whole = [(v["weight in hops and load"][5][1] - v["weight in hops and load"][1][1]) / math.log(100) for v in (one["store above the balance"], one["store below"])]
mean = [(a + b) / 2 for a, b in zip(above, below)]
assert above[0] > LINE > below[0] and all(abs(x / LINE - 1) < .03 for x in mean)
V["Q929"] = "**Fails over the range that I had fixed.** Over the whole range it is %.4f for a store above the balance and %.4f for one below, %.0f per cent too much and %.0f too little. From 0.003 of a hop down to 0.001 it is %.4f and %.4f, within 2 per cent. A heavier wave still sees the net, with opposite sign on the two sides of the balance. The mean of the two sides is %s." % (
    whole[0], whole[1], 100 * (whole[0] / LINE - 1), 100 * (1 - whole[1] / LINE), above[-1], below[-1], to(mean, "%.3f"))

# sections 1 and 3
assert max(way[n] for n in ALL[:3]) < .03
below174 = known[FOUR]["light alone down to the electron's own level, nepers"] - known[FOUR]["light alone down to 174 GeV, nepers"]
today = {n: grown(-change[n] + below174) for n in ALL}
part = lambda k: cells(lambda n: "%.2f" % abs(known[n]["made by"][k]))
asked = known["strength asked for"]
top = {n: known[n]["electron against top, nepers gained by the top on the way out"] for n in ALL}
R.update(SMALL="%.0f" % grown(way[FOUR]), SMALLP="%.0f" % grown(way["1.6e-35 m"]), BIG="%.0f" % grown(way[FOUR]), FULLP="%.0f" % full["1.6e-35 m"][0], FULL="%.0f" % full["5e-28 m"][0],
         DEC=cells(lambda n: "%.1f" % known[n]["decades"]), PW=part("weak force"), PR=part("rest of the charge"), PT=part("top quark on the coat"),
         PALL=cells(lambda n: "%s by %.3f" % ("heavier" if change[n] < 0 else "lighter", abs(change[n]))),
         F1=cells(lambda n: "%.0f" % full[n][0]), F3=cells(lambda n: "%.0f" % full[n][1]), BELOW="%.0f" % grown(below174), TODAY=to(today.values(), "%.0f"), TODAY1="%.0f" % today["5e-28 m"],
         ENDS="%.0f or %.0f GeV at $3.5\\times10^{-29}$ m" % tuple(full[FOUR]), TOPGAIN=to([math.exp(x) for x in top.values()], "%.1f"),
         TOPREST="%.0f,000" % (oh_ceiling.COAT * .9369 / WEIGHT / math.exp(top[FOUR]) / 1e3), WEAK="%.0f" % round(asked[FOUR]["against light, 3 alpha / 2 pi"], -1))
assert all(known[n]["made by"]["bottom quark and tau on the coat"] < 1e-4 for n in ALL)

# section 4
R.update(LEAST="%.4f" % min(least), FAR1=to(beats[0], "%.3f"), FAR3=to(beats[2], "%.1f"))

# section 5
plain = room["load of all heavy waves by spread, for a charge of one"]["plain"]
R.update(PER="%.2f" % rest["nepers at each place"], LOSSES=" | ".join("%.3f" % x for x in loss),
         SOFT=" | ".join("%.2g" % (j["over the joint at the slowest beat"]["ladder, %d decades" % s][beat.index(1 / 30)]) for s in range(4)),
         LOADE=" | ".join("%.1f" % plain[str(s)][E] for s in range(4)), LOADB=" | ".join("%.1f" % plain[str(s)][M] for s in range(4)),
         SHARES=" | ".join("%.0f %%" % (100 * 8 * max(plain[str(s)].values()) / room[FOUR]["one over the strengths"]["light"]) for s in range(4)),
         DRIFT="%.0f millionths of the 12.7" % (1e6 * drift), EQUAL="%.1f" % (100 * (per["plain"][E] - 1)), FASTER=to([100 * (x / (4 / 3) - 1) for x in speeds], "%.0f"), MISS="%.0f" % (100 * (per["load"][E] - 1)), MISSB="%.0f" % (100 * (1 - per["load"][M])))
R["SOFT"] = " | ".join("%.2f" % x if x > .01 else ("%.0e" % x).replace("e-0", "$\\times10^{-") + "}$" for x in (j["over the joint at the slowest beat"]["ladder, %d decades" % s][beat.index(1 / 30)] for s in range(4)))
assert rest["asked for"] == LOSS and abs(rest["nepers at each place"] * 12 + math.log(1 / 1) - LOSS) < .2
for key, k in (("SPL", "light"), ("SPS", "strong force"), ("SPW", "weak force"), ("SPR", "rest of the charge")):
    R[key] = cells(lambda n: to(spread[n][k].values(), "%.1f"))
some = [x for n in ALL for k in spread[n] for x in spread[n][k].values()]
lowest = [min(min(spread[n][k].values()) for k in spread[n]) for n in ALL]
R.update(TIMES=cells(lambda n: to(times[n], "%.1f")), SPMIN="two", SPMAX="three")
assert 1.95 < min(lowest) and max(lowest) < 3.05 and 10 < room[FOUR]["decades from there to 174 GeV"] < 10.6
own = room[FOUR]["rows as long as each weight asks: decades at most"]
R.update(OWNL=to(own["light"].values(), "%.1f"), OWNS=to(own["strong force"].values(), "%.1f"),
         OWNGEV="{:,.0f} to {:,.0f}".format(*sorted(round(room[FOUR]["first step's level, GeV"] * 10 ** -x / 1e3, -3) for x in own["strong force"].values())))
half_dB = -20 * math.log10(at[.1])
assert .4 < half_dB < .6 and room["rows only as long as each weight asks"]["nepers by kind"]["t"] < 1

# section 6
end = lambda n, e: room[n]["by lower end"][e]
for key, e in (("X0", "174.1 GeV"), ("X1", "26000 GeV"), ("X2", "175000 GeV"), ("X3", "2.2e+06 GeV")):
    R[key] = cells(lambda n: "%.2f (%.1f)" % (end(n, e)["exponent"], end(n, e)["dB a decade"]))
grips = [end(n, "174.1 GeV")["over the top quark's grip"] for n in ALL]
quick = room[FOUR]["four-wave contacts"]
ten = lambda x: "$%s10^{%d}$" % ("" if round(x / 10 ** math.floor(math.log10(x))) in (1, 10) else "%.0f\\times" % (x / 10 ** math.floor(math.log10(x))), math.floor(math.log10(x)) + (round(x / 10 ** math.floor(math.log10(x))) == 10))
limits = room["limits carried to today, TeV"]
R.update(GTOP="%.0f" % max(grips), GTOPP="%.0f" % min(grips), GTOPS=to(grips, "%.0f"), GTOPE=to([end(n, "2.2e+06 GeV")["over the top quark's grip"] for n in ALL], "%.0f"),
         TOPSHORT="%.0f" % asked[FOUR]["against what the top quark does at 173 GeV"], EDM="{:,.0f}".format(round(limits["electric moment, strength 4 pi"], -2)), MEG="%.0f" % round(limits["muon to electron and light, strength 4 pi"], -1),
         GAINS=to([gain[n][k]["gain"] for n in ALL for k in ("tau", "bottom")], "%.2f"), GAMMA=", ".join("%.2f" % end(n, "174.1 GeV")["exponent"] for n in (FOUR,)),
         GAMMA1="%.2f" % end(FOUR, "26000 GeV")["exponent"], GAMMA2="%.2f" % end(FOUR, "2.2e+06 GeV")["exponent"],
         OHMS="%.0f to %.0f" % (end(FOUR, "174.1 GeV")["resistor, ohms"] / 1e3, end(FOUR, "2.2e+06 GeV")["resistor, ohms"] / 1e3),
         HALFDB="%.0f to %.0f" % (end(FOUR, "174.1 GeV")["dB a decade"] / 2, end(FOUR, "2.2e+06 GeV")["dB a decade"] / 2),
         OFF="%.1f to %.1f" % (2 - end(FOUR, "2.2e+06 GeV")["exponent"] / 2, 2 - end(FOUR, "174.1 GeV")["exponent"] / 2),
         SETS="%.1f or %.1f" % tuple(min(end(FOUR, e)["partners for both halves of all 24 kinds at every level, at most"].values()) for e in ("175000 GeV", "2.2e+06 GeV")),
         OUTMAX="%.2f" % max(abs(x) for x in list(change.values()) + list(way.values())))
assert round(limits["electric moment, strength 1"]) == 175 and round(limits["muon to electron and light, strength 1"]) == 26 and round(4 * math.pi / .9369) == 13
assert max(end("1.6e-35 m", e)["partners for both halves of all 24 kinds at every level, at most"]["rest of the charge"] for e in room["1.6e-35 m"]["by lower end"]) < 1
assert float(R["OUTMAX"]) < .1 * LOSS

# section 7
R.update(Q2="%.0f" % quick["one half"]["voxel's level over it"], Q4="%.0f" % quick["both halves"]["voxel's level over it"], QD2="%.1f" % quick["one half"]["decades"], QD4="%.1f" % quick["both halves"]["decades"],
         QE2=ten(quick["one half"]["binds at, GeV"]), QE4=ten(quick["both halves"]["binds at, GeV"]))

# section 8
middle = load("lines_middle")
assert middle["second way, largest difference"] < 1e-14 and abs(middle["16 a side"]["lines on a contact, squared"] / middle["12 a side"]["lines on a contact, squared"] - 1) < 1e-3
trial = [8 * row["8 a side"]["lines on a contact, squared, all sixteen"], 8 * 6 * middle["16 a side"]["lines on a contact, squared"]]      # flow on every contact alike, or by the ports alone
own6 = light["own part beside six a side"]
both = [(x + y) ** .5 for x in (own6["the same if the waves follow the field in full"], own6["lines squared by light's noise"]) for y in trial]
ends = (6 * row["8 a side"]["charge on a voxel, squared"][0]) ** .5
place = (6 * middle["16 a side"]["charge on a voxel, squared"][0]) ** .5
assert 2 < min(both) and max(both) < light["no row"]["lines squared by light's noise"] ** .5 and ends > 3 and 4 * (2 / math.pi) ** .5 * ends > 2 * 4
sits = row["the electron's half on the voxel's side, by place"]
R.update(SWING="±%.1f to ±%.1f" % (min(both), max(both)), PLACESWING="±%.1f" % place, SWINGL="±%.1f" % light["no row"]["lines squared by light's noise"] ** .5, LANES="%.0f" % light["no row"]["lanes at least"], LANES6="%.0f" % light["own part beside six a side"]["lanes at least"],
         ENDSWING="±%.1f" % ends, FIRSTPLACE="%.0f" % (100 * sits[0]))

# section 10
now = [oh_ceiling.ceiling(x)[M] for x in (lambda y, w, g, l: (l / 8, g / 3, w / 3, y / 3))(*oh_ceiling.lines(3.5e-29))]
span = []
for i in range(201):
    y, w, g, l = oh_ceiling.lines(3.5e-29 * (1.616e-35 / 3.5e-29) ** (i / 200))
    span.append(min(oh_ceiling.ceiling(x)[M] for x in (l / 8, g / 3, w / 3, y / 3)))
assert round(span[-1]) == 12 == round(min(span)) and round(max(span)) == 15 and 13 < min(now) < 14
R["CEIL"] = listed(["%.0f" % x for x in now])

# section 11
off = [abs(v["here"] / v["published"] - 1) for k in ("against the table, from 1,000 GeV", "against the table, from 91 GeV") for v in known[k].values()]
assert max(off) < .006
R.update(TABLE="%.1f" % (100 * max(off)), REST="$%.4f\\times10^{-6}$" % (1e6 * j["its level at rest"]))

frozen = dict(re.findall(r'^- (Q\d+): (".*")$', open(os.path.join(root, first), encoding="utf-8").read(), re.M))
assert sorted(frozen) == sorted(V) == ["Q%d" % n for n in range(922, 930)]
R["FROZEN"] = "\n".join("- Frozen (%s): %s %s" % (k, frozen[k], V[k]) for k in sorted(V))


def quoted(pattern, quote):
    (path,) = glob.glob(os.path.join(root, "research", pattern))
    text = open(path, encoding="utf-8").read().split("\n")
    hits = [i + 1 for i, x in enumerate(text) if quote in x.replace("**", "")]
    assert hits, (path, quote)
    return '- `%s`:%d: "%s"' % (os.path.relpath(path, root), hits[0], quote)


R["SOURCES"] = "\n".join(quoted(p, q) for p, q in (
    ("2026-12-25_a-port-can-pass-some-fifteen-waves*_result.md", "The six stays a number put in"),
    ("2026-12-24_nothing-in-the-medium-sets-the-voxels-size*_result.md", "$3.5\\times10^{-29}$ on the four-port net"),
    ("2026-12-25_the-electron-in-the-vacuums-noise-one-port*_result.md", "About an eighth of the electron."),
    ("2026-12-25_if-a-port-takes-only-one-line*_result.md", "One line to a port pulls against 1/137."),
    ("2026-12-25_if-a-port-takes-only-one-line*_result.md", "The push comes out too strong."),
    ("2026-12-25_several-lines-on-every-contact*_result.md", "1/137 asks for at least 41 lanes on a contact of the cubic net, 50 on the four-port net and 64 on the three-port net")))
text = open(os.path.join(HERE, "ru_note_template.txt"), encoding="utf-8").read()
R.update(CLOCK=clock, FIRST=first, COMMIT=commit)
for k, x in R.items():
    assert "<<%s>>" % k in text, k
    text = text.replace("<<%s>>" % k, x)
assert "<<" not in text and "—" not in text and "→" not in text, text[text.index("<<"):][:40] if "<<" in text else ""
open(out, "w", encoding="utf-8").write(text.rstrip("\n") + "\n")
print("written", len(text.split("\n")), "lines")
