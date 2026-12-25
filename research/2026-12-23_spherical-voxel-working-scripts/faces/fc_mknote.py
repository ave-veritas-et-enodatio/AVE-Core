"""Fills the result note on one boundary with two slightly different sides from the saved numbers in this folder, and stops if a verdict does
not follow from them. Usage: fc_mknote.py <repository root> <clock> <first test note> <its commit> <second test note> <its commit> <out>"""
import glob, json, math, os, re, sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from fc_net import flat                                     # noqa: E402

root, clock, first, commit1, second, commit2, out = sys.argv[1:8]
load = lambda name: json.load(open(os.path.join(HERE, name + ".json")))
bend, hold, exact, lag, sort, ends, net, paper = (load(n) for n in ("bend_together", "hold_together", "exact", "lag_together", "sort_together", "ends_together", "net_together", "paper"))
V, R = {}, {}


def sci(x, n=0):
    a, b = (("%." + str(n) + "e") % x).split("e")
    return "$10^{%d}$" % int(b) if n == 0 and a == "1" else "$%s\\times10^{%d}$" % (a, int(b))


row = lambda values, form: " | ".join(form(v) for v in values)
two, three = "{:.2f}".format, "{:.3f}".format
hundreds = lambda v: "{:,.0f}".format(round(v, -2))
inside = lambda x, a, b: bool(a <= x <= b)

# Q550: C over lambda / R, neither side held
FOUR = {14: "level_four_14_3_240_0", 20: "level_four_20_3_240_0", 28: "level_four_28_2_180_0"}; SECOND = {14: "bent_14_3_180", 20: "bent_20_2_180"}; COUNT = ("10", "15", "20", "30", "40")
c = {g: np.array([bend[n][k]["C over lambda"] for k in COUNT]) for g, n in FOUR.items()}; way = {g: np.array([bend[n][k]["C over lambda"] for k in COUNT]) for g, n in SECOND.items()}
new = np.array([bend[FOUR[28]][k]["with the surface's own curvature counted"] for k in COUNT]); old = np.array([bend[FOUR[28]][k]["by the formula of the test note"] for k in COUNT])
apart = max(abs(way[g] / c[g] - 1).max() for g in way); grows = {g: v[-1] / v[0] for g, v in c.items()}
assert all(not inside(v[2], 4.5, 6) for v in c.values()) and all(not inside(g / 16, .9, 1.1) for g in grows.values()) and apart < .05
V["Q550"] = ("**Fails in two of its three parts.** At 20 ripples $C$ is %.2f times $\\lambda/R$ on the finest covering, and %.2f and %.2f on the coarser ones, just under 4.5. From 10 to 40 ripples it grows %.0f-fold and not 16-fold. "
             "The two ways agree to %.0f per cent, so that part holds.") % (c[28][2], c[20][2], c[14][2], grows[28], math.ceil(100 * apart))
R.update(CA=row(c[28], three), CB=row(way[20], three), CC=row(old, three), CD=row(new, three), MISS="%.0f" % (100 * abs(c[28] / new - 1).max()))

# Q551
spread = {g: bend[n]["20"]["spread from point to point"] for g, n in FOUR.items()}; at = lambda n, k="20": bend[n][k]["C over lambda"]; six, three_ports = at("level_six_27_2_100_0"), at("level_three_20_2_200_0")
stretched = at("level_four_20_2_110_2") / at(FOUR[20]) - 1
assert spread[28] < .05 and spread[20] < .05 < spread[14] and abs(six / c[28][2] - 1) > .03 and abs(three_ports / c[28][2] - 1) > .03 and abs(stretched) < .01
V["Q551"] = ("**Fails in its middle part.** From place to place the bend differs by %.1f per cent on the finest covering and %.1f on the next; on the coarsest it is %.1f. With six ports its average is %.0f per cent less than with four, "
             "with three ports %.0f per cent more. A stretch of 2 per cent changes it by %.2f per cent.") % (100 * spread[28], 100 * spread[20], 100 * spread[14], 100 * (1 - six / c[28][2]), 100 * (three_ports / c[28][2] - 1), 100 * abs(stretched))
R.update(STRETCH="%.0f" % (1e4 * abs(stretched)), SIXA=two(six), SIXB=two(bend["level_six_27_2_100_0"]["20"]["with the surface's own curvature counted"]), THREEA=two(three_ports), THREEB=two(bend["level_three_20_2_200_0"]["20"]["with the surface's own curvature counted"]))

# Q552
edge = {g: hold["%d_edge" % g] for g in (20, 28)}; search = {g: load("check_search")[str(g)] for g in (20, 28)}; delta = edge[28]["faces then off by"]
port = [search[g]["rows"]["port"]["10"]["taken off the hold by the film"] for g in (20, 28)]; along = [search[g]["speed squared along a port there"] for g in (20, 28)]
low = [search[g]["rows"]["edge"]["10"]["taken off the hold by the film"] for g in (20, 28)]; seen = [search[g]["faces off the middle by"] for g in (20, 28)]
assert all(inside(x, .13, .22) for x in [delta, edge[20]["faces then off by"]] + seen) and max(low) < .5 and min(along) > 1 and max(port) > .5
V["Q552"] = ("**Holds.** It is $%.3f\\,R$. A full search for the film of least energy gives $%.3f\\,R$. That the film gives way takes %.1f per cent off the hold for this wave, which runs along a cube's edge. "
             "Along a port it takes %.0f per cent off. But there the hold is so strong that the wave is still faster than $X$, %.2f to %.2f times.") % (delta, seen[1], 100 * low[1], 100 * port[1], *(math.sqrt(x) for x in along))
R.update(DELTA=two(delta), KEPT=three(edge[28]["faces off the middle by"]), GIVES=three(delta), FULL=" and ".join(three(x) for x in seen), WHOLE=three(load("check_faces")["faces off the middle by, energy in full"]), KTWO=two(edge[28]["k2 needed, film kept, over kappa R^2"]),
         SQUARES="%.1f" % exact["edge"]["level"]["sum of K^2"], EDGE="%.1f" % exact["edge"]["second change of the sum of K^2, over itself"][-1], PORT="%.0f" % exact["port"]["second change of the sum of K^2, over itself"][-1])

# Q553
raw = {g: lag["%d_83_160_none" % g if g > 14 else "14_83_120_none"]["slowed, X/v"]["0.666"][1] / lag["%d_83_160_voxels" % g if g > 14 else "14_83_120_voxels"]["slowed, X/v"]["0.666"][1] for g in (14, 20, 28)}; ratio = paper["neither held over held fast"]
assert all(inside(x, .8, 1.3) for x in list(raw.values()) + ratio)
V["Q553"] = "**Holds.** It is %.2f times on all three coverings. Carried on to endlessly many points and less what light loses, it is %.2f, %.2f, %.2f and %.2f times for 10, 20, 30 and 40 ripples." % (raw[28], *ratio); assert max(raw.values()) - min(raw.values()) < .005

# Q554
rows = [paper["rows"][n] for n in ("lambda = delta", "lambda = 2 delta")]; every = lambda key: [x for r in rows for x in r[key]]
S, kg, over = every("stillness"), every("boundary for each voxel, kg"), every("behind light, over what light allows")
assert all(inside(x, 3e14, 2e16) for x in S) and all(inside(x, 1300, 13000) for x in over) and [inside(x, 3, 200) for x in kg] == [False] + [True] * 7
V["Q554"] = "**Fails at one corner** (*arithmetic*). The stillness is %s to %s and the lag %s to %s times, both inside. The boundary's mass is %.1f to %.0f kg a voxel, and its least value is under 3." % (sci(min(S), 1), sci(max(S), 1), hundreds(min(over)), hundreds(max(over)), min(kg), max(kg))
wall = paper["the wall of points and springs, if it flows"]; NUMBERS = ("10", "20", "30", "40")
R.update(M1=row(rows[0]["C"], two), M2=row(rows[0]["stillness"], lambda v: sci(v, 1)), M3=row(rows[0]["boundary for each voxel, kg"], lambda v: "%.0f kg" % v), M4=row(rows[0]["behind light, over what light allows"], hundreds),
         M5=row(rows[0]["no setting needed below a spacing of, m"], lambda v: sci(v, 1)), NEED="%.3f" % paper["for a tenth of what voxels held fast leave, the weight off the middle by"], WALLC=two(wall["C"]), WALLS=sci(wall["stillness"], 1), WALLKG="%.0f" % wall["boundary for each voxel, kg"])
assert paper["for a tenth of what voxels held fast leave, the weight off the middle by"] < delta <= .375 and max(ratio) <= 2                 # the rule of the first test note, section 6

# Q555
ring = load("ring"); much = [x["rows"]["160"]["over ripples alone with lambda = z"] for x in ring]; off = max(x["in proportion to the bend, largest departure from the longest ring"] for x in ring); base = [ring[0]["rows"][n]["over ripples alone with lambda = z"] for n in ("40", "80", "160")]
assert off <= .05 and not any(inside(x, .3, 3) for x in base); inner = [x for x in much if inside(x, .3, 3)]
V["Q555"] = ("**Fails in its last part.** Shape and energy at rest are the same, by the make. The half quanta differ in proportion to the bend, to %.1f per cent at worst. But they differ by %.1f times what ripples alone would give, "
             "and by %.1f to %.0f times for other springs and weights. They are less with the heavy ends outside.") % (100 * off, base[-1], min(much), max(much))

# Q556
smooth = [r for r in sort["rows"] if r["slopes"] == "smooth"]; steps = [r for r in sort["rows"] if r["slopes"] == "steps"]; assert len(smooth) == len(steps) == 24
assert all(r["over z^2, lead on the next"] > 0 for r in smooth) and all(r["by turns, over z^2"] < 0 for r in steps); best = sum(r["over z^2, lead on the least"] < 0 for r in steps)
V["Q556"] = ("**Fails.** With slopes that are smooth from place to place, all heavy ends on one side costs most in 24 of 24 cases, as I said. With slopes taken from each place to the next, heavy ends by turns cost more in 24 of 24. "
             "So it turns on the wall's grain, and a wall in which only ripples and even slopes are followed cannot tell.")
R["NONE"] = str(best)

# Q557
left = {g: bend[n]["20"]["left if the share is held"] for g, n in FOUR.items()}; assert max(left.values()) < .03
V["Q557"] = "**Fails, low.** Only %.1f to %.1f per cent is left. So nothing on either side may resist a change of the share." % (100 * min(left.values()), 100 * max(left.values()))

# Q558
quarter = [v for k, v in net["lined"].items() if k.endswith("0.25")]; strong = [v for k, v in net["lined"].items() if k.endswith("1.50")]; assert len(quarter) == len(strong) == 5
lead, opposite, turned, lose = ([v[k] for v in w] for w, k in ((quarter, "least by lot, over one side"), (quarter, "voxels opposite ways, over one side"), (quarter, "least for one piece turned"), (strong, "least by lot, over one side")))
assert min(lead) > 0 and min(o - abs(v["one side"][0] - v["one side"][1]) for o, v in zip(opposite, quarter)) > 0 and min(turned) > 0 and max(lose) < 0
V["Q558"] = ("**Holds in every part.** All on one side lies %.3f to %.3f below the best of 20 drawings, and about %.3f below the voxels lined up opposite ways, in $\\hbar\\sqrt{k/m}$ for each voxel; the turning of a single piece costs %.4f or more. "
             "With 1.5 from face to face the best drawing lies %.3f to %.3f below all on one side.") % (min(lead), max(lead), np.mean(opposite), min(turned), -max(lose), -min(lose))

# Q559
bends = [v for k, v in net["bend"].items() if k.endswith(" 32 phases")]; assert len(bends) == 5; onv, ong, half, odd = ([v[k] for v in bends] for k in ("C, heavy on the voxels' side", "on the gaps' side", "half and half", "half the difference"))
assert not (all(x > 0 for x in onv) and all(x < 0 for x in ong)) and sum(x > 0 for x in onv) == 4 and sum(x < 0 for x in ong) == 1
V["Q559"] = ("**Fails.** With the heavy ends on the voxels' side the voxels bulge in four spreads of five, and with them on the gaps' side the gaps bulge in one of five. $C$ is %.3f on average, but %.3f of that is there with both ends equally heavy: "
             "it comes from the uneven spread. What belongs to the heavy ends is %.3f to %.3f.") % (np.mean(onv), np.mean(half), min(odd), max(odd))
flow = net["spread afresh"]; pushes = net["pieces that keep their neighbors"]["outward pushes over those of a wall that flows"]; even = load("net_even_25"); assert len(pushes) == 5 and flow["walls"] == 20 and max(pushes) < .06
ratio6 = even["push outward on a saddle whose pieces keep their neighbors, over that of one that flows"]
R.update(PUSHA="%.0f" % (100 * min(pushes)), PUSHB="%.0f" % (100 * max(pushes)), PUSHC="%.0f" % (100 * ratio6), FLOWA="%.4f" % flow["push"], FLOWB="%.4f" % flow["its uncertainty"], FLOWC="%.4f" % even["push if rolled up, c"], SOLID=three(np.mean(odd)), TIMES="%.0f" % round(wall["C"] / np.mean(odd), -1), RESIST="%.0f to %.0f" % tuple(100 * f(net["pieces that keep their neighbors"]["share of the bend that an even push leaves"]) for f in (min, max)))

# section 5: the flat walls, and what lines cost
maps = [r for d in (25, 50, 100) for r in load("ends_map_%d" % d)]; wins = lambda f: (sum(r["all on one side is best"] for r in maps if f(r["cross"])), sum(f(r["cross"]) for r in maps)); assert len(maps) == 165 and wins(lambda x: x <= .6) == (105, 105) and wins(lambda x: x >= 1.5) == (0, 30)
R.update(EIGHT="%d of %d" % wins(lambda x: x == .8), ONE="%d of %d" % wins(lambda x: x == 1))
full = sorted((r["cross"], r["rows"]["by turns"] / r["rows"]["all on one side"] - 1) for r in (json.load(open(n)) for n in glob.glob(os.path.join(HERE, "ends_full_*_2.json")))); x, y = np.array(full).T; R["CROSS"] = two(np.interp(0, -y, x)); assert y.max() < 1e-3
line = ends["full_25_2"]["next best, over it"]; assert line[0] == "stripes 8 wide"
kappa, sigma = flat(.25); step = math.sqrt(2 / sigma); size = paper["R, m"]; h, light = 1.054571817e-34, 299792458.
unit = h * light / size / math.sqrt(kappa / sigma)                         # hbar root(k/m) in joule, if ripples run as fast as light
sheet = line[1] * 8 * unit / (step * size) * (math.pi / 4 * 7.6756 / 8 / size); allowed = 1e6 * 1.602176634e-19 / (h * light / (1e6 * 1.602176634e-19)) ** 2   # J a square meter; (1 MeV)^3
R.update(SHEET=sci(sheet), SKY=sci(sheet / allowed), HOT=sci(2 * min(turned) * unit / 1.380649e-23)); assert 1e40 < sheet / allowed < 1e46

# section 4 and others
thin = paper["what the faces' thickness leaves of an even bend"]["28"]; stiff = load("leans_28")["stiff in its plane"]; R.update(THIN="%.0f" % (100 * (1 - thin)), STIFF="%s, %s, %s and %s" % tuple(two(stiff[k]) for k in ("0.25", "0.5", "1.0", "2.0")))
stuff = paper["one side full of something that flows"]; R.update(FULLC=", ".join(two(v) for v in stuff["C, for S = root(kappa rho R) R^2 / hbar"]), FULLS=sci(stuff["stillness"][1], 1)); assert stuff["squares of the lowest notes of a drop and a bubble"] == [8, 12]
coat = 246.22 / math.sqrt(2); share = .51099895e-3 / coat                    # GeV; the electron's part of the weak force's own level, standard
R.update(COAT="%.0f" % coat, SHARE=sci(share, 1), NOW=sci(paper["electron's weight, in hbar v over R"], 0), EASIER=sci(share / paper["electron's weight, in hbar v over R"], 0))
R["OWN"] = "%.1f" % (wall["C"] / (c[28][2] * .155 / 3)); old_step = load(os.path.join("..", "still", "paper"))["linked"]; R.update(MORE="%.0f" % (rows[0]["C"][1] / old_step["average bend times S"][1]), LESS="%.0f" % (old_step["by the average bend"]["over what light allows"][1] / rows[0]["behind light, over what light allows"][1]))

# checks
ck, tb, sd, nt, sl = (load(n) for n in ("check_ring", "check_tube", "check_sides", "check_net", "net_slope_0"))
worst = max(abs(a["by the rule"] / a["from all rates"] - 1) for v in sd.values() for a in v.values()); miss = max(abs(a / b - 1) for v in nt.values() for a, b in zip(v["by the rule"], v["by lot over all on one side, from all rates"]))
alike = max(abs(tb["all points at once"][k] / tb["by waves"][k] - 1) for k in tb["by waves"]); pulls = max(abs(a / b - 1) for a, b in sl["change of the half quanta, and by the pulls"])
finer = max(abs(net["bend"]["%d, 0.25, 108 phases" % s]["C, heavy on the voxels' side"] - net["bend"]["%d, 0.25, 32 phases" % s]["C, heavy on the voxels' side"]) for s in (1, 3))
uneven = max(abs(a / b - 1) for n in SECOND.values() for v in bend[n].values() for a, b in [v["uneven film: change of the half quanta, and foretold"]])
R.update(K1="%.0f" % math.ceil(100 * uneven), K2="%.1f" % (100 * worst), K3="%.0f" % (100 * miss), K4=sci(max(alike, 1e-12)), K5=sci(pulls), K6=sci(finer), K7="%.1f" % (100 * abs(ck["base"]["160"]["outside less inside, times radius for each piece"] / ck["base"]["2560"]["outside less inside, times radius for each piece"] - 1)))
assert worst < .005 and miss < .12 and pulls < 1e-4 and finer < 2e-4

lines = []
for path, commit in ((first, commit1), (second, commit2)):
    for text in open(os.path.join(root, path), encoding="utf-8").read().split("\n"):
        m = re.match(r'^- ([A-Z]\d+): "(.*)"\s*$', text)
        if m: lines.append('- Frozen (%s): "%s" %s' % (m.group(1), m.group(2), V[m.group(1)]))
stand = [x for x in lines if "**Holds" in x]; assert len(lines) == 10 and len(stand) == 3 and sum("**Fails" in x for x in lines) == 7


def one_note(pattern):
    found = glob.glob(os.path.join(root, "research", pattern)); assert len(found) == 1, (pattern, found)
    return os.path.relpath(found[0], root)


def place(path, quote):
    text = open(os.path.join(root, path), encoding="utf-8").read().split("\n")
    hits = [i + 1 for i, x in enumerate(text) if quote in x.replace("**", "").replace("*", "")]; assert hits, (path, quote)
    return '- `%s`:%d: "%s"' % (path, hits[0], quote)


last = one_note("2026-12-25_the-hard-to-shake-boundary*_result.md")
sources = [place(first, "The boundary alone takes the place of links and lump if all three hold:"), place(first, "A reason for the weight on one side counts as a make only if an explicit wall built that way (Q555) is alike at rest and shows the bend."),
           place(second, "a wall with fixed neighbors is too stiff in its own plane, and the boundary has to flow sideways."), place(last, "Links and lump are put in, and nothing here says why a voxel should be heavier than a gap."),
           place(one_note("2026-12-25_the-boundarys-own-shaking*_result.md"), "Between sides that are alike in every respect the shaking leaves no offset."),
           place(one_note("2026-12-25_light-does-not-survive*_result.md"), "The next order of the resistance to bending holds all three."),
           place(one_note("2026-12-25_an-electron-is-two-weightless-waves*_result.md"), "A miss at the ports, a bend of the boundary or its shaking has no place for that."),
           place(one_note("2026-12-25_new-voxels-that-keep-starting*_result.md"), "It needs something solid, for good."),
           place(one_note("2026-12-24_a-steady-one-sided-push*_result.md"), "that pressure of another one starting to form could always be there."),
           place(one_note("2026-12-24_with-a-partner*_result.md"), "The down quark has to feel it 2.73 times as strongly as the electron does.")]
text = open(os.path.join(HERE, "fc_note_template.txt"), encoding="utf-8").read()
R.update(CLOCK=clock, FIRST=first, COMMIT1=commit1, SECOND=second, COMMIT2=commit2, FROZEN="\n".join(lines), SOURCES="\n".join(sources))
for k, v in R.items():
    assert "<<%s>>" % k in text, k
    text = text.replace("<<%s>>" % k, v)
assert "<<" not in text, text[text.index("<<"):][:40]
open(out, "w", encoding="utf-8").write(text.rstrip("\n") + "\n")
print("written", len(text.split("\n")), "lines")
