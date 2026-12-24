"""Fills the result note on what could hold voxel and gap at one energy from the saved outputs in this folder, and stops if a verdict does not follow from them.
Usage: bo_mknote.py <repository root> <clock> <test note> <its commit> <out>"""
import glob, json, math, os, re, sys
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__)); root, clock, prereg, commit, out = sys.argv[1:6]
J = lambda name: json.load(open(os.path.join(HERE, name + ".json")))


def sci(x, n=0):
    a, b = (("%." + str(n) + "e") % x).split("e"); return "$%s\\times10^{%d}$" % (a, int(b))


V, R = {}, {}; paper, check, count, sea, flat, strong = J("paper"), J("check"), J("count_10"), J("sea")["voxel or gap, strength one half"], J("flat"), J("flat_1.0")
size = {5: 10, 7: 14, 10: 20}; at = {n: J("setting_%d_0" % m) for n, m in size.items()}; S = "setting of the dial, v/a"; Z = "weight with the dial at nought, v/R"

# Q519
for n, m in size.items():
    q = at[n]; assert q["radius in grains"] == n and q["strength"] == .5 and abs(q["share"] - .5) < 1e-9
    d, w = (np.array(sum((J("setting_%d_%d" % (m, p))[k] for p in (1, 2, 3)), [])) for k in ("dial, v/a", "level nearest nought among the even waves, v/R")); o = np.argsort(d); assert len(d) == 33 and abs(d[o][0] + .4) < 1e-9 and abs(d[o][-1] - .4) < 1e-9
    turns = np.nonzero(np.diff(np.sign(w[o])))[0]; assert len(turns) == 1 and d[o][turns[0]] < q[S] < d[o][turns[0] + 1]
    even, second, odd = (np.array(q[k]) for k in ("levels of the even waves nearest nought, v/R", "a second search at right angles to those found", "levels of the odd waves nearest nought, v/R"))
    assert (abs(np.r_[even[:2], odd[:2]]) < 1e-6).all() and min(abs(np.r_[even[2:], second, odd[2:]])) >= 1; R.update({"S%d" % n: "%.4f" % q[S], "N%d" % n: "%.2f" % min(abs(np.r_[even[2:], second, odd[2:]])), "Z%d" % n: "%.3f" % q[Z], "A%d" % n: "%.3f" % q["the same in v/a"], "P%d" % n: "%.3f" % q["weight for each unit of the dial"]})
    t = J("speed_%d" % m)["top speed along cube axis, face diagonal, body diagonal, over v"]; assert max(t) / min(t) - 1 < .0011; R["T%d" % n] = "%.3f" % np.mean(t)
n0, n1 = (count["below nought at the two ends of the dial"][k] for k in ("-0.4", "0.4")); assert n0 - n1 == 2 and count["even waves"] == 4000
zone = {n: [J("zone_%d_6_%d_4" % (size[n], p)) for p in range(4)] for n in (5, 7)}; assert all(sum(z["places"] for z in v) == 111 for v in zone.values()); least = {n: min(z["least"][0][0] for z in v) for n, v in zone.items()}; assert min(least.values()) >= .2
V["Q519"] = "**Holds.** The weight changes sign once along 33 places of the dial at each of the three sizes. The four levels left at the setting are under $10^{-7}$ v/R, and the next ones lie at %s or more. At all other places tried the least is %.2f and %.2f v/R." % (R["N10"], least[5], least[7])

# Q520
off = {n: {k: abs(at[n][S] / flat[k]["setting, v/a, mean over the wall's place"] - 1) for k in flat} for n in (5, 10)}; more = at[10][Z] / at[5][Z]
assert max(off[5].values()) <= .30 and max(off[10].values()) <= .15 and at[5][Z] >= .4 and more >= 1.7
wall = [flat[k]["setting, v/a, mean over the wall's place"] for k in ("cube face", "face diagonal", "body diagonal")]
V["Q520"] = "**Holds,** two of its parts by little. A flat wall gives %.4f, %.4f and %.4f v/a along a cube face, a face diagonal and a body diagonal. The settings lie %.0f, %.0f and %.0f per cent from these at 5 grains, and %.0f, %.1f and %.0f per cent at 10. With the dial at nought the electron weighs %.3f v/R at 5 grains, and %.2f times as much at 10." % (
    *wall, *[100 * off[5][k] for k in ("cube face", "face diagonal", "body diagonal")], *[100 * off[10][k] for k in ("cube face", "face diagonal", "body diagonal")], at[5][Z], more)
R["TIGHT"] = "%.0f" % (100 * max(off[10].values())); places = flat["cube face"]["at each place of the wall, eighths of a step"]; assert max(places) == places[0] and min(places) == places[4] and abs(places[4] + .13) < .01 and .3 < 1 - at[10][S] / -.13 < .36
R.update(FLAT0="%.3f" % places[0], FLAT4="%.3f" % places[4]); hard = {n: J("setting_%d_0_1.0" % size[n]) for n in (5, 7)}; assert all(q["strength"] == 1. and 2.9 < q[Z] / at[n][Z] < 3.1 for n, q in hard.items()); R.update(X5="%.3f" % hard[5][S], X7="%.3f" % hard[7][S])

# Q521
rows = J("triangle_14")["rows"]; ratio = {x: [r["square over sum of squares"] for r in rows if abs(r["share"] - x) < 1e-6] for x in (.47, .45)}; assert all(len(v) == 4 for v in ratio.values()) and any(abs(r - 1) > .1 for v in ratio.values() for r in v)
for x in ratio: assert all((r["square over sum of squares"] < 1) == (r["dial off by"] < 0) for r in rows if abs(r["share"] - x) < 1e-6)
V["Q521"] = "**Fails as worded.** The square of the weight over that sum runs from %.2f to %.2f at a share of 0.47 and from %.2f to %.2f at 0.45, too small on one side of the setting and too large on the other. Section 5 says why." % (min(ratio[.47]), max(ratio[.47]), min(ratio[.45]), max(ratio[.45]))
legs = {round(r["share"], 2): r for r in J("legs_14")["by share"]}; width = [r["weight for each unit of the dial"] for r in legs.values()]; miss = max(r["largest miss of the parabola over the square"] for r in legs.values()); assert miss < .002 and .003 < max(width) / min(width) - 1 < .004
R.update(PARA="%.1f" % (100 * miss), MOVE47="%.1f" % legs[.47]["that over the square of the offset"], MOVE45="%.1f" % legs[.45]["that over the square of the offset"], LEG47="%.2f" % legs[.47]["the same for each unit of share"], LEG45="%.2f" % legs[.45]["the same for each unit of share"])

# Q522
draw = [J("random_%d" % n) for n in range(4)]; assert all(p["pairs"] == 500 for p in draw); differ = sum(p["pairs that differ"] for p in draw); one, two = (sum(p["of them with one state on every voxel and gap, with two"][k] for p in draw) for k in (0, 1)); assert differ == one + two and differ < 200 and 10.5 < 2000 / differ < 11.5
old = [json.load(open(os.path.join(HERE, "..", "sides", "count_%d.json" % n)))["levels turn over when voxel and gap trade places"] for n in range(4)]; assert sum(p["media"] for p in old) == 2000 and all(v == 0 for p in old for v in p["the whole number differs between the two sides, by offset"].values())
V["Q522"] = "**Fails, narrowly.** %d of 2,000 pairs differ, %.1f per cent: %d of the 1,000 with one state on each voxel and gap, %d of the 1,000 with two." % (differ, differ / 20, one, two); close = min(p["level nearest nought at the eight places in any of them"] for p in draw); assert close > 1e-6; R["CLOSE"] = sci(close)

# Q523 to Q526
row = paper["by spacing"]; coarse, fine = row["5e-28"], row["1.62e-35"]; known = paper["measured"]; pot, methanol = coarse["pot: amount for each unit of space the same to, oldest light"], coarse["pot: the same, methanol"]
assert pot <= 1e-17 and methanol <= 1e-22 and known["space grown since the oldest light"] > 1e9
V["Q523"] = "**Holds.** To %s while space grew %s-fold, and to %s over the %.1f-fold growth since the methanol lines." % (sci(pot), sci(known["space grown since the oldest light"], 1), sci(methanol), known["space grown since the methanol lines"]); R.update(POT=sci(pot), GREW=sci(known["space grown since the oldest light"], 1))
assert all(r["pile: power of the rate of expansion"] >= .25 and r["pile: electron then over today"] >= 10 and r["pile: that over what clocks allow"] >= 1e4 for r in row.values())
V["Q524"] = "**Holds.** The power is %.2f, the electron would have been %.0f times as heavy, and its weight would now change by %s of itself a year, %s times what clocks allow." % (coarse["pile: power of the rate of expansion"], coarse["pile: electron then over today"], sci(coarse["pile: changes a year"]), sci(coarse["pile: that over what clocks allow"])); R["PILE"] = "%.0f" % coarse["pile: electron then over today"]
ask = [x for r in row.values() for x in r["whole turns: exponent asked for, from c/R and from the surface speed over R"]]; cost = paper["whole turns: least published, pi over 2 alpha; Maxwell's equations everywhere, pi over alpha"]; assert 33 <= min(ask) and max(ask) <= 53 and round(cost["measured"][0]) == 215 and int(cost["measured"][1]) == 430 and cost["at the Z's level"][0] / max(ask) >= 3
V["Q525"] = "**Holds.** It asks for %.1f to %.1f. With the charge as strong as at the Z's level the least cost is %.0f, still %.1f times too much." % (min(ask), max(ask), cost["at the Z's level"][0], cost["at the Z's level"][0] / max(ask)); R.update(COST="%.0f" % cost["measured"][0], COSTZ="%.0f" % cost["at the Z's level"][0]); assert round(min(ask)) == 35 and round(max(ask)) == 52
heavy, grain = coarse["half grain: electron over the measured one with a grain of the Planck length"], coarse["half grain: grain that would give the measured weight"]; assert heavy >= 1e7 and grain < 1e-42 and .9e8 < 1.616255e-35 / grain < 1.1e8 or 8e7 < 1.616255e-35 / grain < 9e7
V["Q526"] = "**Holds.** %s times too heavy, and the grain would have to be %s m." % (sci(heavy), sci(grain, 1)); R["GRAIN"] = sci(grain, 1)

# the rest
all_, partner = check["all even waves at once, 5 grains, at the setting"], J("partner"); near = all_["levels nearest nought, v/R"]; assert abs(near[0] - at[5]["levels of the even waves nearest nought, v/R"][0]) < 1e-9 and abs(near[2] / at[5]["levels of the even waves nearest nought, v/R"][2] - 1) < 1e-9
assert check["one state everywhere, largest miss from the textbook formula"] < 1e-12 and check["half a repeat with time run backward changes the medium by, at a share of"]["0.5"] < 1e-14 and check["half a repeat with time run backward changes the medium by, at a share of"]["0.45"] > .1 and check["arithmetic in other units, largest difference"] < 1e-8
assert partner["a step from voxel to gap changes the medium by"] == 0 and partner["levels at nought in the middle"] == 8 and all(abs(x - .1) < 1e-9 for x in partner["eight levels nearest nought with voxel and gap unlike by"]["0.1"]) and J("sea")["voxel less gap"] == 0
e = sea["energy, v/a"]; assert all(x > y for x, y in zip(e, e[1:])); R.update(ALL="4,000", NEAR=sci(near[0], 1), NEXT="%.2f" % near[2], BELOW="{:,}".format(n0), ABOVE="{:,}".format(n1), PARTNER="eight", SLOPE="%.2f" % -sea["slope at -0.13"], MARK=sci(coarse["mark in the sea's energy, over the natural hbar c / R^4"]), CHARGE="%.0f" % paper["charge at which an electron would take on weight by itself, pi/3, over the measured"])

lines = []
for x in open(os.path.join(root, prereg), encoding="utf-8").read().split("\n"):
    m = re.match(r'^- ([A-Z]\d+): "(.*)"\s*$', x)
    if m: lines.append('- Frozen (%s): "%s" %s' % (m.group(1), m.group(2), V[m.group(1)]))
assert len(lines) == 8 and sum("**Holds" in x for x in lines) == 6 and sum("**Fails" in x for x in lines) == 2


def one_note(pattern):
    found = glob.glob(os.path.join(root, "research", pattern)); assert len(found) == 1, (pattern, found); return os.path.relpath(found[0], root)


def place(path, quote):
    text = open(os.path.join(root, path), encoding="utf-8").read().split("\n"); hits = [i + 1 for i, x in enumerate(text) if quote in x.replace("**", "")]; assert hits, (path, quote); return '- `%s`:%d: "%s"' % (path, hits[0], quote)


states, push, balance, coat, film = one_note("2026-12-24_one-electron-on-the-voxels-surface*_result.md"), one_note("2026-12-24_a-steady-one-sided-push*_result.md"), one_note("2026-12-24_what-holds-the-balance*_result.md"), one_note("2026-12-24_one-smooth-surface-does-not-carry*_result.md"), one_note("2026-12-24_round-voxels-joined-by-smooth-necks*_result.md")
sources = [place(states, "Electrons without weight then come in even numbers, never one."), place(states, "It would have to hold the *share*, and not only the push."), place(states, "The voxels' share has to sit within 3 parts in $10^{16}$ of a point that is no longer one half and that nothing marks out."),
           place(push, "The push can be steady, but the weight cannot come from a rate of forming."), place(push, "But every new voxel would have to be born with the same trim."), place(balance, "By 0.310, 0.314 and 0.315 a wave, so about 29 waves."), place(coat, "About 43 sheets reach the electron's weight."), place(film, "shifting by half the repeat trades voxels for gaps and turns every level into its opposite.")]
text = open(os.path.join(HERE, "bo_note_template.txt"), encoding="utf-8").read(); R.update(CLOCK=clock, PREREG=prereg, COMMIT=commit, FROZEN="\n".join(lines), SOURCES="\n".join(sources))
for k, v in R.items():
    assert "<<%s>>" % k in text, k
    text = text.replace("<<%s>>" % k, v)
assert "<<" not in text, text[text.index("<<"):][:40]
open(out, "w", encoding="utf-8").write(text.rstrip("\n") + "\n"); print("written", len(text.split("\n")), "lines")
