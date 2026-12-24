"""Fills the result note on what tells a voxel from a gap from the saved outputs in this folder, and stops if a verdict does not follow from them.
Usage: sd_mknote.py <repository root> <clock> <test note> <its commit> <out>"""
import glob, json, math, os, re, sys
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__)); root, clock, prereg, commit, out = sys.argv[1:6]
J = lambda name: json.load(open(os.path.join(HERE, name + ".json")))


def sci(x, n=0):
    a, b = (("%." + str(n) + "e") % x).split("e"); return "$%s\\times10^{%d}$" % (a, int(b))


paper, V, R = J("paper"), {}, {}

# Q510
parts = [J("count_%d" % n) for n in range(4)]; like, free = "levels turn over when voxel and gap trade places", "without that rule"; moved = "the whole number differs between the two sides, by offset"
assert all(p[k]["media"] == 500 for p in parts for k in (like, free)) and all(v == 0 for p in parts for v in p[like][moved].values()) and set(parts[0][like][moved]) == {"0.01", "0.1", "1.0"} and all(p[like]["worst miss of the rule"] == 0 for p in parts)
loose = [sum(p[free][moved][k] for p in parts) for k in ("0.01", "0.1", "1.0")]; assert loose[2] >= 200
V["Q510"] = "**Holds.** None of 2,000 at any of the three offsets. Without the rule %d, %d and %d of 2,000." % tuple(loose); R["NOLIKE"] = "%d, %d and %d" % tuple(loose)

# Q511
media = {5: J("middle_10"), 7: J("middle_14"), 10: J("middle_20"), 14: J("gather_28")}; near, far = "levels nearest nought at the balanced share, each up and down", "the next ones"
assert all(q["radius in grains"] == n and q["strength of the two states"] == .5 for n, q in media.items()) and all(len(q[near]) == 2 and max(map(abs, q[near])) <= .25 and min(map(abs, q[far])) >= 1 for q in media.values())
zone = {5: [J("zone_10_6")], 7: [J("zone_14_6_%d_3" % n) for n in range(3)]}; assert all(sum(z["places"] for z in v) == 111 for v in zone.values()); least = {n: min(x[0] for z in v for x in z["least"]) for n, v in zone.items()}; assert min(least.values()) >= .2
V["Q511"] = "**Holds.** The four lie at %.2f, %.2f, %.2f and %.2f v/R, two up and two down, and the next ones at %.1f or more. At all 215 other places the least is %.2f and %.2f v/R." % (*[max(map(abs, media[n][near])) for n in (5, 7, 10, 14)], math.floor(10 * min(min(map(abs, q[far])) for q in media.values())) / 10, least[5], least[7])

# Q512, Q513
miss = {n: -q["offset times radius over grain"] for n, q in media.items()}; assert all(abs(x / .45 - 1) <= .3 for x in miss.values()); spread = (max(miss.values()) - min(miss.values())) / np.mean(list(miss.values())); assert spread <= .15
V["Q512"] = "**Holds.** It is %.2f, %.2f, %.2f and %.2f a/R below one half, which spreads over %.0f per cent." % (*[miss[n] for n in (5, 7, 10, 14)], 100 * spread)
grow = {n: abs(q["weight for each unit of share, over one and a half top speeds"]) for n, q in media.items()}; assert abs(grow[14] / 1.75 - 1) <= .15 and grow[5] > grow[7] > grow[10] > grow[14]
top = media[14]["top speed"]; assert max(top) / min(top) - 1 < .002
V["Q513"] = "**Holds.** %.2f times, %.0f per cent more. Coarser grains give %.2f, %.2f and %.2f, so it closes in as the grain gets finer. The top speed is the same along the three directions to a tenth of a per cent." % (grow[14], 100 * (grow[14] / 1.75 - 1), grow[5], grow[7], grow[10]); assert round(1000 * (max(top) / min(top) - 1)) == 1
for n, q in media.items(): R.update({"W%d" % n: "%.3f" % q[near][0], "Z%d" % n: "%.3f" % q["share without weight"], "O%d" % n: "%.2f" % miss[n], "S%d" % n: "%.2f" % grow[n]})
for n, m in ((5, 10), (7, 14), (10, 20)): q = J("middle_%d_1.0" % m); assert q["strength of the two states"] == 1.; R["O%dX" % n] = "%.2f" % -q["offset times radius over grain"]

# Q514
volt = J("voltage_14")["voltage in v/R"]; assert J("voltage_14")["radius in grains"] == 7 and volt["1.0"]["parted by"] < .05 and abs(volt["0.0"]["parted by"]) < 1e-12 and all(abs(volt[a]["parted by"] / volt["1.0"]["parted by"] / float(a) ** 2 - 1) < .02 for a in ("0.5", "2.0"))
V["Q514"] = "**Holds.** It parts them by %.4f v/R and moves all four together by %.3f. The parting goes as the square of the voltage." % (volt["1.0"]["parted by"], volt["1.0"]["moved together by"])

# Q515, Q516: on the finer covering, and on the coarser one beside it
hand = {(g, net, sh, w, k): J("light_%s_%s_%d_%d_0.15_0.3" % (net, sh, g, w))["waves"][k]["hand"] for g in (14, 20) for net in ("three", "four") for sh in ("0.45", "0.40") for w in (0, 1, 2) for k in ("0.15", "0.3")}
each = lambda sh, w, k: hand[20, "three", sh, w, k] / (.5 - float(sh)) / float(k); size = [abs(each(sh, w, k)) for sh in ("0.45", "0.40") for w in (0, 1, 2) for k in ("0.15", "0.3")]
back = [J("light_three_0.55_14_%d_0.15_0.3" % w)["waves"][k]["hand"] / hand[14, "three", "0.45", w, k] for w in (0, 1, 2) for k in ("0.15", "0.3")]; assert all(abs(x + 1) < 2e-6 for x in back)
assert max(size) / min(size) > 1.15 and sum(x >= .01 for x in size) == 2 and all(abs(each(sh, 0, "0.3")) >= .01 for sh in ("0.45", "0.40")) and all(each(sh, 0, k) < 0 < each(sh, w, k) for sh in ("0.45", "0.40") for w in (1, 2) for k in ("0.15", "0.3"))
V["Q515"] = "**Fails.** It does change sign with the offset. But it grows with the cube of the wave number and not in step with it: along a cube axis g is %.4f at 0.15 and %.4f at 0.3. Along the two diagonals it has the other sign and is smaller, %.4f to %.4f. It reaches 0.01 only along a cube axis at 0.3." % (abs(each("0.45", 0, "0.15")), abs(each("0.45", 0, "0.3")), min(each(sh, w, k) for sh in ("0.45", "0.40") for w in (1, 2) for k in ("0.15", "0.3")), max(each(sh, w, k) for sh in ("0.45", "0.40") for w in (1, 2) for k in ("0.15", "0.3")))
ratio = {g: sorted(abs(hand[g, "four", sh, w, k] / hand[g, "three", sh, w, k]) for sh in ("0.45", "0.40") for w in (0, 1, 2) for k in ("0.15", "0.3")) for g in (14, 20)}; assert ratio[20][-1] < .1 and sum(x >= .1 for x in ratio[14]) == 2
V["Q516"] = "**Holds on the finer covering,** at all twelve places, by %.3f at most. On the coarser one it does not hold at two of the twelve (%.2f and %.2f), where the three-port film's own hand is no larger than what the covering's unevenness makes. By the shape of the four-port net the hand is exactly nought." % (ratio[20][-1], ratio[14][-1], ratio[14][-2])
G = paper["three ports: hand over offset and the cube of wave number times R, small offset"]; b = 2 * (G["100"] - G["110"]); a = G["100"] - b; assert abs((a + b / 3) / G["111"] - 1) < .06 and abs(a + .6 * b) < .02 * abs(G["100"]); R.update(G100="%.3f" % G["100"], G110="+%.3f" % G["110"], G111="+%.3f" % G["111"])
assert all(abs(v["hand"]) < 3e-14 for v in J("light_three_0.5_14_0_0.15_0.3")["waves"].values()) and max(J("parting_covering_%s" % x)["first order of the hand, largest entry"] / J("parting_covering_%s" % x)["square root of what the same entry could be"] for x in ("four_28", "three_28")) < .002

# Q517
burst = paper["burst, hand"]; assert burst["neighbors under"] > 1e-30 * 1e6
V["Q517"] = "**Fails.** With the strength as found the burst says only that neighbors are closer than %s m, which was known. At $5\\times10^{-28}$ m its light would have turned by %s of a radian." % (sci(burst["neighbors under"]), sci(burst["turn across the band at 5e-28 m, rad"])); R["TURN"] = sci(burst["turn across the band at 5e-28 m, rad"])

# Q518
face = [x["over the square of wave number times R"] for x in J("exact_6_5.5_8_face_0.3_0.6")["rows"]]; none = [x["parting"] for w in ("edge", "long") for x in J("exact_6_5.5_8_%s_0.3_0.6" % w)["rows"]]
assert 2 * abs(face[0] - face[1]) / sum(face) <= .15 and min(face) >= .003 and max(map(abs, none)) < 1e-11
part, keep = paper["burst, parting"], paper["share of all ways of lying that still show the burst's polarization after washing out in full"]["set out 0.75, seen more than 0.28"]
assert part["four"]["neighbors under, burst along a face diagonal"] < 1e-30 < part["four"]["if it came along the middle one of all directions"] and .7 < keep < .8 and 8 < paper["bursts needed before all of them lying well is less likely than one in ten"] < 9
V["Q518"] = "**Holds in its first half only.** c is %.4f and %.4f, and along the other two directions there is no difference at all. But a burst does not put voxels closer than $10^{-30}$ m. Light need not be polarized *along* the net's directions to pass, only within about a third of a right angle of them, and three in four ways of lying do that. Section 7 has the figures." % tuple(face)
psi = math.degrees(math.acos(.28 / .75)) / 2; assert 30 < psi < 36
spread_ = J("parting_ways"); C4, C3 = J("parting_covering_four_28")["c"], J("parting_covering_three_28")["c"]; assert abs(J("parting_covering_four_14")["c"] / C4 - 1) < .002 and abs(J("parting_covering_three_20")["c"] / C3 - 1) < .002 and abs(J("parting_ball_40_160")["c"] / C4 - 1) < .02
slope = [J("light_four_0.5_20_1_0.05_0.3_0.6")["waves"][k]["parting along the two directions"] for k in ("0.05", "0.3", "0.6")]; assert all(abs((slope[n] - slope[0]) / (float(k) ** 2 - .0025) / face[n - 1] - 1) < .04 for n, k in ((1, "0.3"), (2, "0.6")))
R.update(C4="%.4f" % C4, C3="%.4f" % C3, HALF="%.0f" % (100 * spread_["half of all directions have more than"]), KEEP="%.0f" % (100 * keep), D4=sci(part["four"]["neighbors under, burst along a face diagonal"], 1), D3=sci(part["three"]["neighbors under, burst along a face diagonal"], 1))

# the rest
s = paper["by spacing"]["5.0e-28"]; sea = J("sea")["0.5"]; assert abs(sea["turned less plain"] - sea["same on a coarser sum"]) < 1e-9 and sea["turned less plain"] > 0 and .8e-8 < s["the same over the Planck length"] < 1.25e-8 and .9e-13 < s["store on the two sides unlike by, for the whole weight"] < 1.1e-13
assert abs(paper["surface speed over v in the two-state medium, 14 grains"] - 1) < .005 and 2.8e-16 < s["offset the weight asks for"] < 3.2e-16 and 2.5e-15 < s["push needed over natural, natural stiffness"] < 3.5e-15
R.update(GRAIN=sci(s["grain if nothing else made the offset, m"], 1), SEA="%.2f" % sea["turned less plain"], PUSH1=sci(s["push of the two seas over the push needed, 1 grains in a radius"]), PUSH14=sci(s["push of the two seas over the push needed, 14 grains in a radius"]), OFF=sci(s["offset the weight asks for"], 1), DIP=sci(s["electric dipole from an outward moment, e cm"]))
flat = J("flat"); assert all(abs(v[0] / v[1] - 1) < 1e-12 for k, v in flat.items() if k.startswith("turned")) and all(abs(abs(x) - math.sin(.1)) < 1e-6 for x in flat["flat wall, sideways 0.1"]); R["FLAT"] = sci(max(map(abs, flat["flat wall, sideways 0.0"])), 1)

lines = []
for x in open(os.path.join(root, prereg), encoding="utf-8").read().split("\n"):
    m = re.match(r'^- ([A-Z]\d+): "(.*)"\s*$', x)
    if m: lines.append('- Frozen (%s): "%s" %s' % (m.group(1), m.group(2), V[m.group(1)]))
assert len(lines) == 9


def one(pattern):
    found = glob.glob(os.path.join(root, "research", pattern)); assert len(found) == 1, (pattern, found); return os.path.relpath(found[0], root)


def place(path, quote):
    text = open(os.path.join(root, path), encoding="utf-8").read().split("\n"); hits = [i + 1 for i, x in enumerate(text) if quote in x.replace("**", "")]; assert hits, (path, quote); return '- `%s`:%d: "%s"' % (path, hits[0], quote)


push, box, angle, film, pairs = one("2026-12-24_a-steady-one-sided-push*_result.md"), one("2026-12-24_the-voxel-as-a-black-box*_result.md"), one("2026-12-24_would-light-notice-the-circulation*_result.md"), one("2026-12-24_on-the-matched-surface-light-stays-free*_result.md"), one("2026-12-24_on-the-matched-surface-two-photons*_result.md")
sources = [place(push, "nothing in the medium yet tells a voxel from a gap, and without that there is no one-sided push."), place(push, "H is 1.75 times the offset over R"), place(push, "A skin whose two faces differ, so that it likes to be slightly bent, gives the same weight with no push"), place(box, "Its weight is how far the open and the short miss each other."), place(angle, "A uniform angle drops out of light's equations"),
           place(film, "the surface is a sheet capacitor, and the space on both sides is the inductor."), place(pairs, "That asks for neighbors closer than $5.5\\times10^{-31}$ m"), place("manuscript/ave-kb/common/ave-analytical-toolkit-index.md", "Γ = -1 perfect short")]
text = open(os.path.join(HERE, "sd_note_template.txt"), encoding="utf-8").read(); R.update(CLOCK=clock, PREREG=prereg, COMMIT=commit, FROZEN="\n".join(lines), SOURCES="\n".join(sources))
for k, v in R.items():
    assert "<<%s>>" % k in text, k
    text = text.replace("<<%s>>" % k, v)
assert "<<" not in text, text[text.index("<<"):][:40]
open(out, "w", encoding="utf-8").write(text.rstrip("\n") + "\n"); print("written", len(text.split("\n")), "lines; light may lie within %.0f degrees" % psi)
