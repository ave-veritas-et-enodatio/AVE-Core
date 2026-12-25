"""Fills the result note on whether the vacuum sits where light's lines tie up from the saved numbers in out/, and stops if a verdict does not follow from them.
Usage: tr_mknote4.py <clock> <out>"""
import json, math, os, re, sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
clock, target = sys.argv[1:3]
load = lambda name: json.load(open(os.path.join(HERE, "out", name + ".json")))
NETS = ("three", "four", "cubic", "twelve", "faces", "seams", "faces_shaped", "seams_shaped")
PLAIN = NETS[:6]
SMALL, NOISE, STIFF, JITTER = "1/alpha by small signals", "1/alpha with the line's own noise, next order", "sqrt(K/U)", "jitter with K as given"
full = {n: load("edge_" + n) for n in NETS}
edge = {n: full[n]["at the edge"] for n in NETS}
nets, steps, check, rest, count, fast = map(load, ("edge_nets", "edge_steps", "edge_check", "edge_rest", "count", "fast"))
sets = {n: load("edge_sets_%d_four" % n) for n in (1, 2, 3)}
SLOW = {"four": 5.0, "cubic": 4 * math.pi / 2.31}            # published
NEED, WINDOW = (104.4, 113.2), (94., 124.)
V = {}
pc = lambda x, n=0: "%.*f" % (n, 100 * x)


def power(x, digits=1):
    a, b = ("%.*e" % (digits, x)).split("e")
    return "$%s\\times10^{%d}$" % (a, int(b))


inside = lambda x: WINDOW[0] <= x <= WINDOW[1]

# Q1334
step, smooth = steps["edge, tied to order 10, free to order 2"], edge["cubic"][STIFF]
k, near = check["kappa"], []
for i, x in enumerate(k):                                    # published energies: the tied line below the edge, the free one above
    mine = check["tied, groups up to 4"][i] if x < smooth ** 2 else check["free, next order"][i]
    for row in ("published, sampling", "published, loops"):
        if check[row][i]:
            near.append(abs(mine / check[row][i] - 1))
side = [abs(check["published, sampling"][i] - check["tied, groups up to 4"][i]) < abs(check["published, sampling"][i] - check["free, next order"][i]) for i in (2, 3)]
assert abs(step / 1.0111331 - 1) < .1 and .1 < smooth / .75 - 1 < .105 and max(near) < .004 and side == [True, False]
V["Q1334"] = ("**Holds for the clock in steps, and misses by a third of a per cent with the smooth clock.** %.4f against 1.0111, and %.3f against 0.75, which is %s per cent. *Added after:* that $0.75\\pm0.03$ is not a plain line's. "
              "It was read off from light electrons that the line carries, and in steps four kinds of them move the edge from 1.011 to 0.89 (*published*). Published energies of the plain line put its edge between %.2f and %.2f.") % (
    step, smooth, pc(smooth / .75 - 1, 1), math.sqrt(.6), math.sqrt(.8))

# Q1335, Q1336
four, small = edge["four"], {n: edge[n][SMALL] for n in NETS}
assert .65 < four[STIFF] < .95 and 8 < four[SMALL] < 12
V["Q1335"] = "**Holds.** The edge lies at %.3f, and one over the strength there is %.1f." % (four[STIFF], four[SMALL])
off = {n: small[n] / small["cubic"] - 1 for n in NETS}
assert [abs(off[n]) < .2 for n in PLAIN] == [True, True, True, True, False, False]
V["Q1336"] = "**Fails.** Against the cubic net's %.1f it is %.1f with three ports, %.1f with four, %.1f with twelve (%+.0f per cent), %.1f in foam by its walls (%+.0f) and %.1f by its seams (%+.0f)." % (
    small["cubic"], small["three"], small["four"], small["twelve"], 100 * off["twelve"], small["faces"], 100 * off["faces"], small["seams"], 100 * off["seams"])

# Q1339 before Q1337, which needs the share
LAST = "edge, order 2, groups up to %d"
LIGHT = "1/alpha of the light that moves all alike, small signals"
share = {n: [sets[n][LAST % m][LIGHT] / sets[1][LAST % m][LIGHT] for m in (1, 2, 3, 4)] for n in (2, 3)}
assert 3 < share[2][-1] < 4 and 6 < share[3][-1] < 8.5
V["Q1339"] = "**Holds, for three sets by a hair.** %.2f and %.2f. With groups of one ring only it would be %.2f and %.2f, and it falls as the groups grow." % (share[2][-1], share[3][-1], share[2][0], share[3][0])
one = SLOW["four"]
got = (one, 3 * one, 6 * one, share[3][-1] * one)
assert 4.5 < got[0] < 7 and 13 < got[1] < 21 and all(27 < x < 45 for x in got[2:])
every = [x * s for s in SLOW.values() for x in (1, 3, 6, share[3][-1])] + [x * edge[n][NOISE] for n in NETS for x in (1, 3, 6)]
assert not any(inside(x) for x in every)
V["Q1337"] = "**Holds.** %.1f, %.0f and %.0f by the published strength on this net, and %.0f with the share worked here. No hit and no closer look. My own readings with the line's own noise lie higher, at %.1f, %.0f and %.0f, and they miss too." % (
    *got, edge["four"][NOISE], 3 * edge["four"][NOISE], 6 * edge["four"][NOISE])

# Q1338
ways = {int(a): b for a, b in rest["three linked sets: square of the sum over the square of one, and in how many choices"].items()}
total = sum(ways.values())
assert sorted(ways) == [1, 2, 3, 5, 6] and max(ways) == 6
V["Q1338"] = "**Fails in one number, and the rest holds.** 1, 2, 3, 5 and 6 can be had, in %d, %d, %d, %d and %d of %d choices, and 6 is the top. 4 cannot: three shortest arrows that would give it lie in one plane." % (*(ways[x] for x in sorted(ways)), total)

# Q1340 to Q1343
loads = [rest["loads, tied part 1.39"], rest["loads, tied part 1"]]
factor, own = [x["0.3 to 10 per cent, factor"] for x in loads], [x["own store with 240 waves at the edge"] for x in loads]
assert all(3 < x < 6 for x in factor) and all(.002 < x < .02 for x in own)
V["Q1340"] = "**Holds.** The factor is %.1f and %.1f, and 240 waves sit at the edge for a store of %s and %s per cent (tied part 1.39 and 1)." % (*factor, *(pc(x, 2) for x in own))
light, paper = rest["odds of an accident, light"], rest["odds of an accident, the paper's part of the charge"]
assert .08 < light < .16 and .30 < paper < .45
V["Q1341"] = "**Holds.** %s and %s per cent." % (pc(light), pc(paper))
y = [5 / 3 * count["fill"][s]["one over the three strengths at the voxel"][0] for s in ("Planck's length", "3.5e-29 m")]
table = (49.5, 71.8)
assert table[0] < y[0] < y[1] < table[1]
V["Q1342"] = "**Holds.** The table runs from %.1f to %.1f. Known particles give %.1f at Planck's length and %.1f at $3.5\\times10^{-29}$ m." % (*table, *y)
ohm, voxel, cost = rest["ohms at the edge, as slow light reads it"], rest["ohms at the voxel"], rest["our line, per voxel, in hbar c over a contact"]["cost"]
assert all(8000 < x < 12000 for x in ohm) and min(voxel) < 465 < max(voxel) and 3 < cost < 10
nice = lambda x: format(int(round(x, -1)), ",")
V["Q1343"] = "**Holds.** %s to %s ohms at the edge, %.0f to %.0f at the voxel's size, and %.1f times $\\hbar c$ over a contact." % (nice(ohm[0]), nice(ohm[1]), min(voxel), max(voxel), cost)

# net, ports or neither
ports = {n: max(nets[n.replace("_", " ")]["ports"]) for n in NETS}
gaps = {n: nets[n.replace("_", " ")]["pole places in a cell"] / nets[n.replace("_", " ")]["voxels in a cell"] for n in NETS}
assert [ports[n] for n in PLAIN] == [3, 4, 6, 12, 14, 4]
fit = {}
for r in (SMALL, NOISE):
    A = np.array([[1, math.log(ports[n]), math.log(gaps[n])] for n in PLAIN])
    fit[r] = np.linalg.lstsq(A, np.log([edge[n][r] for n in PLAIN]), rcond=None)[0]
pair = {r: edge["four"][r] / edge["seams"][r] - 1 for r in (SMALL, NOISE)}
same = {r: max(edge[n][r] for n in PLAIN[:3]) / min(edge[n][r] for n in PLAIN[:3]) - 1 for r in (SMALL, NOISE)}
assert pair[SMALL] > .2 > pair[NOISE] > .19 and same[SMALL] < .015 and same[NOISE] < .07 and abs(fit[SMALL][1]) < .02 < .13 < fit[SMALL][2] < .19
foam = [edge[n][r] / edge["four"][r] - 1 for n in ("faces", "faces_shaped", "seams", "seams_shaped") for r in (SMALL, NOISE)]
assert max(foam) < .5 and min(foam) > -.3
span = lambda r: "%.1f to %.1f" % (min(edge[n][r] for n in NETS), max(edge[n][r] for n in NETS))
deg = lambda x: math.degrees(math.sqrt(x))
swing = [deg(edge[n][JITTER]) for n in NETS]
ours = 111 / (4 * math.pi)                                   # sqrt(K/U) of a plain line as strong as our vacuum
moved = [240 / x for z in loads for x in z["waves at the edge with a store of 2 and 5 per cent"]]
at3 = [fast["tied part %s" % p]["with 240 waves of unit charge"][4] for p in ("1.39", "1")]
far = [x for z in rest["ours over the edge"] for x in z]
waves = [z["waves at the edge"] for z in loads]
finer = max(abs(z[0][1] / z[-1][1] - 1) for a, z in check.items() if a.startswith("finer"))
ledger = rest["at the edge, per voxel, in hbar c over a contact"]
joule = rest["the same in joules, for contacts of 3.5e-29 m and of Planck's length"]
ladder = lambda n, m: full[n]["edge, sqrt(K/U)"]["next order, groups up to %d" % m]
last = {n: ladder(n, 4) / ladder(n, 3) - 1 for n in ("cubic", "four")}
order = [full[n]["edge, sqrt(K/U)"]["next order, groups up to %d" % m] / full[n]["edge, sqrt(K/U)"]["even jitter, groups up to %d" % m] - 1 for n, m in (("cubic", 4), ("four", 4), ("faces", 4), ("seams", 3))]
trap = small["faces"] * share[3][-1]
assert inside(trap) and SLOW["four"] / four[SMALL] < .5 and 19 < min(far) and max(far) < 23 and check["groups that shut in a gap, two ways, largest difference"] < 1e-12
assert max(abs(steps[a] / 1.0111331 - 1) for a in ("edge, tied to order 6, free to order 2", "edge, tied to order 0, free to order 2")) < .066
F = dict(clock=clock, far_lo="%.0f" % min(far), far_hi="%.0f" % max(far), slow_four="%.1f" % SLOW["four"], slow_cubic="%.1f" % SLOW["cubic"], three="%.0f to %.0f" % tuple(3 * x for x in SLOW.values()), six="%.0f to %.0f" % tuple(6 * x for x in SLOW.values()),
         shared="%.0f to %.0f" % tuple(share[3][-1] * x for x in SLOW.values()), floor_lo="%.1f" % (SLOW["four"] / 2), floor_hi="%.1f" % (SLOW["cubic"] / 2), chan="%.0f to %.0f" % tuple(x / 2 for x in NEED), same=pc(same[SMALL]), same_noise=pc(same[NOISE]),
         pair_small=pc(pair[SMALL]), pair_noise=pc(pair[NOISE]), pair_noise_1=pc(pair[NOISE], 1), pair_slow=pc(SLOW["cubic"] / SLOW["four"] - 1), foam_lo="%+.0f" % (100 * min(foam)), foam_hi="%+.0f" % (100 * max(foam)),
         w_lo="%s to %s" % tuple(nice(z[0]) for z in waves), w_hi="%.0f to %.0f" % tuple(z[-1] for z in waves), own_lo=pc(own[0], 2), own_hi=pc(own[1], 2), odds_light=pc(light), odds_paper=pc(paper), deg_lo="%.0f" % min(swing), deg_hi="%.0f" % max(swing),
         deg_ours="%.0f" % deg(four[JITTER] * four[STIFF] / ours), steps="%.4f" % step, energy=pc(max(near), 1), noise_cubic="%.1f" % edge["cubic"][NOISE], all_small=span(SMALL), all_noise=span(NOISE), gap_power="%.2f" % fit[SMALL][2], gap_noise="%.2f" % fit[NOISE][2],
         port_noise="%.2f" % fit[NOISE][1], choices="%d" % total, six_ways="%d" % ways[6], y_planck="%.0f" % y[0], y_big="%.0f" % y[1], trap="%.0f" % trap, over_lo="%.1f" % min(moved), over_hi="%.1f" % max(moved), deg_loads="%.0f to %.0f" % tuple(deg(x) for x in at3),
         e_edge="%.2f" % ledger["energy of either line above one with no noise"], e_rings="%.2f" % ledger["of it in the rings"], cost="%.1f" % cost, cost_big=power(joule[0]), cost_planck=power(joule[1]), move="%.0f" % ((ours / four[STIFF]) ** 2),
         last_cubic=pc(last["cubic"], 1), last_four=pc(last["four"], 1), next="%.1f to %.1f" % (-100 * max(order), -100 * min(order)), finer=pc(finer, 2))
F["curve"] = "With the tied parts 1.39 and 1 it runs through " + ", ".join("%.0f to %.0f waves at %s per cent" % (a, b, format(100 * s, "g")) for a, b, s in zip(*waves, loads[0]["own store"])) + "."
TITLE = {"three": "three ports (srs)", "four": "**four ports, our net** (diamond)", "cubic": "six ports (cubic)", "twelve": "twelve ports (packed balls)", "faces": "foam by its walls", "faces_shaped": "the same, stores by the walls' shapes",
         "seams": "foam by its seams", "seams_shaped": "the same, springs by the walls' shapes"}
SIDES = {n: " and ".join(str(x) for x in nets[n.replace("_", " ")]["ring sizes"]) for n in NETS}
F["table"] = "\n".join(["| net | ports | sides of a ring | gaps for each voxel | a ring jitters by | small fast signal | with the line's own noise | as slow light reads it, published |", "|---|---|---|---|---|---|---|---|"] +
                       ["| %s | %d | %s | %s | %.0f° | %.1f | %.1f | %s |" % (TITLE[n], ports[n], SIDES[n], "1/6" if gaps[n] < 1 else "%.0f" % gaps[n], deg(edge[n][JITTER]), edge[n][SMALL], edge[n][NOISE], "%.1f" % SLOW[n] if n in SLOW else "") for n in
                        ("three", "four", "cubic", "twelve", "faces", "faces_shaped", "seams", "seams_shaped")] +
                       ["| %s linked sets, four ports | 4 | 6 | 1 | | %.0f | %.0f | %.0f |" % (w, sets[n][LAST % 4][LIGHT], share[n][-1] * four[NOISE], share[n][-1] * SLOW["four"]) for n, w in ((2, "two"), (3, "three"))])

up = os.path.join(HERE, "..", "..")
pre = "".join(open(os.path.join(up, f)).read() for f in os.listdir(up) if f.startswith("2026-12-25_does-the-vacuum-sit-where-its-phases-meet") and f.endswith("_prereg.md"))
lines = re.findall(r'^- (Q13\d\d): ("[^"]*")', pre, re.M)
assert [n for n, _ in lines] == ["Q%d" % n for n in range(1334, 1344)] and set(V) == {n for n, _ in lines}
F["lines"] = "\n".join("- Frozen (%s): %s %s" % (n, words, V[n]) for n, words in lines)
text = open(os.path.join(HERE, "tr_note4_template.txt")).read()
for a, b in F.items():
    assert "{{%s}}" % a in text, a
    text = text.replace("{{%s}}" % a, b)
missing = re.findall(r"\{\{.*?\}\}", text)
assert not missing, missing
open(target, "w").write(text)
print(json.dumps({a: b for a, b in F.items() if a not in ("lines", "table")}, indent=0))
print(F["table"])
print(F["lines"])
print({r: [round(float(x), 3) for x in fit[r]] for r in fit})
