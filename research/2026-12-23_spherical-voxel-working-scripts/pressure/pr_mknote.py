"""Fills the result note on a steady push from the saved outputs in this folder, and stops if a verdict does not follow from them.
Usage: pr_mknote.py <folder of outputs> <repository root> <clock> <test note> <its commit> <out>"""
import glob, json, math, os, re, sys

F, root, clock, prereg, commit, out = sys.argv[1:7]


def J(name):
    return json.load(open(os.path.join(F, name + ".json")))


def sci(x, n=0):
    a, b = (("%." + str(n) + "e") % x).split("e")
    return "$%s\\times10^{%d}$" % (a, int(b)) if float(a) != 1 or n else "$10^{%d}$" % int(b)


def ripples(net, grid):
    rows = [r for part in range(4) for r in J("ripples_%s_%d_6_%d_4" % (net, grid, part))["rows"]]
    assert len(rows) == 109
    middle = [r for r in rows if not any(r["k"])]
    assert len(middle) == 1
    return middle[0], [r for r in rows if any(r["k"])]


def window(rows, key):
    return min(-r[key][0] for r in rows if r[key][0] is not None), min(r[key][1] for r in rows if r[key][1] is not None)


paper, V, R = J("paper"), {}, {}
films = {n: [J("family_%s_%d" % (n, g)) for g in grids] for n, grids in (("four", (20, 28)), ("three", (20, 28)), ("eight", (24, 28)))}
ROWS = "offset: share, surface, bend, last step of the search"

# Q500 and Q501
slopes = {n: [q["slope of surface over twice the bend"] for q in v] for n, v in films.items()}
assert all(abs(x - 1) < .02 for v in slopes.values() for x in v)
V["Q500"] = "**Holds.** %.3f, %.3f and %.3f times twice the bend, in that order, on the finest covering of each." % tuple(slopes[n][-1] for n in ("four", "three", "eight"))
fall = {}
for n, v in films.items():
    for q in v:
        r = q[ROWS]
        assert all(r["+0.00"][1] > r[k][1] for k in ("-0.10", "-0.05", "+0.05", "+0.10"))
        assert all(1.2 < -x < 3.5 for x in q["bend's slope by interval"])
    fall[n] = [min(-x for x in v[-1]["bend's slope by interval"]), max(-x for x in v[-1]["bend's slope by interval"])]
V["Q501"] = "**Holds.** The surface drops from %.4f to %.4f at 0.10 off on the four-port net, and likewise on the others. The bend falls by %.2f to %.2f, %.2f to %.2f and %.2f to %.2f. On the eight-port net the balanced share is %.3f, not one half." % (
    films["four"][-1][ROWS]["+0.00"][1], films["four"][-1][ROWS]["+0.10"][1], *fall["four"], *fall["three"], *fall["eight"], films["eight"][-1]["share inside"])

# Q502 to Q504
rip = {"four": ripples("four", 14), "three": ripples("three", 14), "eight": ripples("eight", 12)}
finer = {"four": ("four_20_6_0_109", "four_20_6_50_109"), "three": ("three_18_6_0_109", "three_18_6_32_109"), "eight": ("eight_16_6_0_109", "eight_16_6_18_109", "eight_20_6_0_109")}
finer = {n: [J("ripples_" + x)["rows"][0] for x in v] for n, v in finer.items()}
assert all(r["free"] < 0 for middle, rest in rip.values() for r in rest)
V["Q502"] = "**Holds** at all 216 waves on each net. The best of them still loses %.1f, %.1f and %.1f, in units of one over the radius squared." % tuple(-max(r["free"] for r in rip[n][1]) for n in ("four", "three", "eight"))
middle, rest = rip["four"]
assert middle["sealed and held"] > 0 and min(r["sealed and held"] for r in rest) > 0 and finer["four"][0]["sealed and held"] > 0
assert min(r["sealed and held"] for r in [rip["three"][0]] + rip["three"][1]) > 0 and all(q["sealed and held"] < 0 for q in (rip["eight"][0], finer["eight"][0], finer["eight"][2]))
V["Q503"] = "**Holds.** The least gain is %.2f at the middle (%.2f on a finer covering) and %.2f elsewhere. The three-port net does the same with room to spare. *The eight-port net does not:* there one ripple loses %.2f to %.2f." % (
    middle["sealed and held"], finer["four"][0]["sealed and held"], min(r["sealed and held"] for r in rest), *sorted(-q["sealed and held"] for q in (rip["eight"][0], finer["eight"][0], finer["eight"][2]))[::2])
held = {n: window([m] + r, "window, held") for n, (m, r) in rip.items()}
only = {n: window([m] + r, "window, voxels held") for n, (m, r) in rip.items()}
fine = {n: window(v, "window, held") for n, v in finer.items()}
assert all(.3 < x < 5 for w in list(held.values()) + list(fine.values()) for x in w)
V["Q504"] = "**Holds.** a and b are %.2f and %.2f on the four-port net, %.2f and %.2f on the three-port net, %.2f and %.2f on the eight-port net. Finer coverings move these by a tenth at most, but for the last, which is %.2f there." % (*held["four"], *held["three"], *held["eight"], fine["eight"][1])
assert abs(fine["four"][0] - held["four"][0]) < .1 and abs(fine["four"][1] - held["four"][1]) < .1 and abs(fine["three"][1] - held["three"][1]) < .1 and abs(fine["eight"][0] - held["eight"][0]) < .1
for n, tag in (("four", "4"), ("three", "3"), ("eight", "8")):
    for w, more in ((held[n], ""), (only[n], "V")):
        R["A%s%s" % (tag, more)], R["B%s%s" % (tag, more)] = "-%s" % format(w[0], "#.2g"), "+%s" % format(w[1], "#.2g")
R["E8HELD"] = "%d of the 216" % (2 * sum(r["held only"] < 0 for r in rip["eight"][1]))
assert all(r["held only"] > 0 for n in ("four", "three") for r in rip[n][1]) and all(rip[n][0]["held only"] < 0 for n in rip)
assert min((r["window, voxels held"][1], any(r["k"])) for r in [middle] + rest)[1]                     # what gives way first is not the same everywhere

# Q505
w = J("weight_45")
size = [abs(J("weight_%d" % g)["average bend, times stiffness over P R^2"]) for g in (20, 28, 45)]
least, most = [abs(x) for x in w["bend by place, least and most, over the average"]]
film = w["pushed films"][1]
assert all(abs(x / .147 - 1) < .03 for x in size) and w["share gained, times stiffness over P R^3"] > 0 and w["one sign everywhere"] and most / least < 3
assert abs(film["share gained"] - .02) < 1e-3 and abs(film["electron's level"] / abs(film["average bend"]) - 1) < .05
V["Q505"] = "**Holds.** %.4f on the finest covering. The pushed side grows by %.4f $PR^3/\\kappa$. The most bent place is bent %.2f times as much as the least. The electron's level is %.4f and the average bend %.4f." % (
    size[-1], w["share gained, times stiffness over P R^3"], most / least, film["electron's level"], abs(film["average bend"]))
by = w["by tension: push for a unit of share, average bend for a unit of share"]
K = {float(k): v[0] for k, v in by.items()}
turn = [abs(v[1]) for v in by.values()]
assert max(turn) - min(turn) < .003
drop = (K[0.0] - K[3.0]) / 3
assert abs(K[0.0] - drop * 3.3 - K[3.3]) < .01
R.update(KH="%.2f" % (K[0.0] / turn[2]), GH="%.2f" % (drop / turn[2]), GC="%.1f" % (K[0.0] / drop), UNEVEN="%.2f" % (most / least), LEVEL="%.4f" % film["electron's level"], BEND="%.4f" % abs(film["average bend"]))
R["ROUGH"] = "%.2f, %.2f and %.2f" % tuple(J("weight_%d" % g)["pushed films"][1]["most over least bend, evened out: read off, and by the solution"][0] for g in (20, 28, 45))

# Q506
gain = {}
for net, g, m in (("four", 14, 4), ("four", 20, 3), ("three", 14, 4), ("three", 18, 3)):
    flat = J("sea_%s_%d_%d_0" % (net, g, m))
    for off in ("0.05", "0.10"):
        q = J("sea_%s_%d_%d_%s" % (net, g, m, off))
        for key in ("energy at t = 0.35", "energy at t = 0.5", "energy of 30 waves a voxel"):
            gain[net, g, off, key] = q[key] - flat[key]
assert all(v > 0 if "t = " in k[3] else v < 0 for k, v in gain.items())
V["Q506"] = "**Holds.** On the four-port net the alike film lies lower by %.3f and %.3f at 0.35, and by %.3f and %.3f at 0.5, in units of Planck's constant over two pi times the surface speed over the radius. On the three-port net it is %.3f, %.3f, %.3f and %.3f. With thirty waves filled it lies higher by %.2f and %.2f, and %.2f and %.2f." % (
    *[gain["four", 20, o, "energy at t = " + t] for t in ("0.35", "0.5") for o in ("0.05", "0.10")], *[gain["three", 18, o, "energy at t = " + t] for t in ("0.35", "0.5") for o in ("0.05", "0.10")],
    *[-gain[n, g, o, "energy of 30 waves a voxel"] for n, g in (("four", 20), ("three", 18)) for o in ("0.05", "0.10")])
R["S45"], R["S40"] = "%.3f" % gain["four", 20, "0.05", "energy at t = 0.35"], "%.3f" % gain["four", 20, "0.10", "energy at t = 0.35"]

# Q507
W, S = paper["W asked by"], [paper["by spacing"][k] for k in ("5.0e-28", "5.5e-31", "8.0e-32")]
mag, col = W["magnet, surface answering at 100 GeV"], W["collisions"]
assert mag >= 1e35 and col >= 1e36
for s in S:
    assert s["W of the expansion's push"] < 1e-24 and s["expansion's push falls short, magnet"] > 1e58
V["Q507"] = "**Holds.** %s J/m³ for the magnet and %s for collisions. The expansion's push does %s at the coarsest spacing, and less at finer ones." % (sci(mag, 1), sci(col, 1), sci(S[0]["W of the expansion's push"], 1))
# Q508
q = paper["not a rate"]
soft = [q["cavitating, a push that acts squared"], q["cavitating, a push that acts cubed"]]
assert q["over what clocks allow"] >= 1e5 and all(x["over what clocks allow"] >= 100 and x["over what methanol allows"] >= 1000 for x in soft)
V["Q508"] = "**Holds.** %s times faster for the rate itself. Through the logarithm %s to %s times faster than clocks allow, and %s to %s times more than the methanol lines allow." % (
    sci(q["over what clocks allow"], 1), *["{:,.0f}".format(round(x, -2)) for x in (soft[1]["over what clocks allow"], soft[0]["over what clocks allow"], soft[1]["over what methanol allows"], soft[0]["over what methanol allows"])])
# Q509
allowed = [s["flaws: share allowed by light"] for s in S]
assert allowed[0] < 1e-25 and allowed[2] > 1e-17 and abs(S[0]["offset"] / 2.8e-16 - 1) < .03 and abs(S[2]["offset"] / 4.5e-20 - 1) < .03
V["Q509"] = "**Holds.** Light allows %s at the first spacing and %s at the second." % (sci(allowed[0], 1), sci(allowed[2], 1))

for n, s in enumerate(S, 1):
    R.update({"OFF%d" % n: sci(s["offset"], 1), "LP%d" % n: sci(s["least push, collisions"], 1), "NP%d" % n: sci(s["push at natural stiffness, Pa"], 1), "PN%d" % n: sci(s["push over natural"], 1),
              "ES%d" % n: sci(s["expansion's push falls short, magnet"], 1), "CB%d" % n: sci(s["voxels in the critical bubble"], 1), "FL%d" % n: sci(allowed[n - 1], 1)})
free = paper["no push, the medium picks a side by itself"]
assert min(s["W at natural stiffness"] for s in S) / col > 1e17 and free["falls short, magnet"] > 1e10
old = q["expansion then over now, oldest light"]
R.update(GROW="23,000" if 22500 < old < 23500 else "?", SHORT="%d" % math.floor(math.log10(S[0]["expansion's push falls short, magnet"])), WMAG=sci(mag, 1), WCOL=sci(col, 1), WHIGGS=sci(paper["W of the Higgs field in standard theory"], 1),
         NEAR=sci(S[0]["least stiffness over natural, collisions"]), DARK=sci(paper["expansion's push"], 1), WEXP=sci(S[0]["W of the expansion's push"], 1),
         KM3="%.0f" % (S[0]["space for each electron that would use up the expansion's push, m^3"] / 1e9), RATE=sci(q["weight as the rate, change a year"], 1), RATEX="400,000" if 3.9e5 < q["over what clocks allow"] < 4.2e5 else "?",
         LOGX="1,100 to 1,700" if soft[1]["over what clocks allow"] > 1050 and soft[0]["over what clocks allow"] < 1750 else "?", METH="%s to %s" % (sci(soft[1]["since redshift 0.89"], 1), sci(soft[0]["since redshift 0.89"], 1)),
         OLD="%.1f to %.1f" % (100 * soft[1]["since the oldest light"], 100 * soft[0]["since the oldest light"]), SMOOTH=sci(paper["new voxels in a cube of 1 kpc since the oldest light, unevenness"]),
         LEP="%.0f" % S[1]["the same as time at light's speed, hours"], RB=sci(paper["radius of the bend"], 1), ST1="%.0f" % S[0]["time a start would last if the offset were starts on their way, s"],
         ST2="%.2f" % S[1]["time a start would last if the offset were starts on their way, s"], EX1="%.0f" % S[0]["minus log of the offset"], EX3="%.0f" % S[2]["minus log of the offset"],
         CHOOSE=sci(free["falls short, magnet"]), GRAV=sci(col / 2 / paper["expansion's push"]))
c = [J("check_14"), J("check_20")]
ball = c[0]["ball, levels of L"]
assert abs(ball[0] + 2) < .02 and max(abs(x) for x in ball[1:4]) < .03 and max(abs(x - 4) for x in ball[4:9]) < .06
part = [[r["level from the surface gained"] / r["level"] for r in x["moved film"]] for x in c]
assert all(abs(x - 1) < .07 for v in part for x in v) and max(abs(x - 1) for x in part[1]) < max(abs(x - 1) for x in part[0])
R.update(BALL="%.3f, %.3f at worst, and %.2f to %.2f" % (ball[0], max(ball[1:4], key=abs), min(ball[4:9]), max(ball[4:9])), MOVED="%.3f and %.3f" % (part[0][0], part[1][0]), MOVED2="%.2f and %.2f" % (max(part[0][1:]), max(part[1][1:])))

lines = []
for x in open(os.path.join(root, prereg), encoding="utf-8").read().split("\n"):
    m = re.match(r'^- ([A-Z]\d+): "(.*)"\s*$', x)
    if m:
        lines.append('- Frozen (%s): "%s" %s' % (m.group(1), m.group(2), V[m.group(1)]))
assert len(lines) == 10


def one(pattern):
    found = glob.glob(os.path.join(root, "research", pattern))
    assert len(found) == 1, (pattern, found)
    return os.path.relpath(found[0], root)


def place(path, quote):
    text = open(os.path.join(root, path), encoding="utf-8").read().split("\n")
    hits = [i + 1 for i, x in enumerate(text) if quote in x.replace("**", "")]
    assert hits, (path, quote)
    return '- `%s`:%d: "%s"' % (path, hits[0], quote)


film_note, speeds, pairs = one("2026-12-24_on-the-matched-surface-light-stays-free*_result.md"), one("2026-12-24_nothing-in-the-matched-surface-ties*_result.md"), one("2026-12-24_on-the-matched-surface-two-photons*_result.md")
size_note, growth = one("2026-12-24_nothing-in-the-medium-sets-the-voxels-size*_result.md"), one("2026-12-23_what-sets-the-level-not-the-whole-net*_result.md")
sources = [place(film_note, "On a soap film the bend is the pressure difference between the two sides over twice the tension."), place(film_note, "Why the sides are almost alike and not quite is open."),
           place(pairs, "That asks for neighbors closer than $5.5\\times10^{-31}$ m"), place(speeds, "One figure in section 4 is withdrawn: voxels closer than $8\\times10^{-32}$ m for electrons of 2.3 PeV"),
           place(size_note, "a long wave is scattered out of its line at sigma^2 k^4/(2 pi n) in each unit of length"), place(growth, "growth has to be new spheres"), place(growth, "the change would be 3.26e-11 or 3.53e-11 a year"),
           place("manuscript/ave-kb/common/form-deriving-value-importing.md", "dark energy = a real DC offset (the latent heat of substrate crystallization; a genuine medium pressure)"),
           place("manuscript/ave-kb/vol2/particle-physics/ch01-topological-matter/hollow-vortex-binding.md", "closed by the surface tension of the void↔vacuum boundary.")]
text = open(os.path.join(F, "pr_note_template.txt"), encoding="utf-8").read()
R.update(CLOCK=clock, PREREG=prereg, COMMIT=commit, FROZEN="\n".join(lines), SOURCES="\n".join(sources))
for a, b in R.items():
    text = text.replace("<<%s>>" % a, b)
assert "<<" not in text, text[text.index("<<"):][:40]
assert "?" not in (R["GROW"], R["RATEX"], R["LOGX"])
open(out, "w", encoding="utf-8").write(text.rstrip("\n") + "\n")
print("written", len(text.split("\n")), "lines")
