"""Fills the result note of the step on one kind of voxel from the saved outputs in this folder, and refuses if any fixed line's verdict no longer follows from
them. Usage: ok_mknote.py <folder of outputs> <repository root> <clock> <prereg> <commit> <largest relative difference of the two workings, as a number> <out>"""
import glob, json, math, os, re, sys

import numpy as np

F, root, clock, prereg, commit, twice, out = sys.argv[1:8]
HERE = os.path.dirname(os.path.abspath(__file__))
J = lambda n: json.load(open(os.path.join(F, n + ".json"), encoding="utf-8"))
near = lambda a, b, tol=1e-9: abs(a - b) < tol


def one(p):
    r = glob.glob(os.path.join(root, "research", p))
    assert len(r) == 1, (p, r)
    return os.path.relpath(r[0], root)


def find(f, exc):
    h = [i + 1 for i, l in enumerate(open(os.path.join(root, f), encoding="utf-8").read().split("\n")) if exc in l.replace("**", "")]
    assert h, (f, exc)
    return h[0]


def sci(x, n=0):
    a, b = (f"%.{n}e" % x).split("e")
    return "$%s\\times10^{%d}$" % (a, int(b))


def signed(x, n=2):
    return "%+.*f" % (n, x) if round(x, n) else "%.*f" % (n, 0)


def words(xs):
    xs = list(xs)
    return ", ".join(xs[:-1]) + " and " + xs[-1]


# ---------------------------------------------------------------- the fixed lines
# Q462
L = J("levels")
PLUS, MINUS = "largest difference, signs that multiply to plus", "to minus"
assert L["1 charges"]["levels"] == 2 ** 4 * 16 and L["2 charges"]["levels"] == 2 ** 4 * math.comb(16, 2)          # seats times places: each pattern that counts occurs once
worst = max(L["1 charges"][MINUS], L["2 charges"][PLUS])
assert worst < 1e-8 and L["1 charges"][PLUS] > 1 and L["2 charges"][MINUS] > 1
eight = L["8 charges"]
BEST = eight["excluding, lowest, signs that multiply to plus"]
assert near(eight["lowest"], BEST, 1e-8) and eight["to minus"] - BEST > 1 and L["check: two charges on the star, with seats on two of the neighbors as well, turns of 100 degrees"] < 1e-12
# Q463
half_, whole = ({d["degrees"]: d["lowest"] for d in (json.load(open(f)) for f in glob.glob(os.path.join(F, "star_%s_*.json" % u)))} for u in ("0.5", "1"))
top = J("star_0.5_120")["excluding, lowest"]
still = J("star_0_0")["lowest"] - top
S = J("still")
block = (S["none turns"] - S["all turn"]) / 4
assert near(half_[120.0], top) and near(half_[0.0] - top, still) and .5 <= still <= 3 and block >= .3 and near(S["all turn"], BEST, 1e-8) and near(S["one does not turn"], S["one does not turn, of the second kind"], 1e-8)
# Q464
a = sorted(half_)
e = [half_[x] - top for x in a]
low = a[int(np.argmin(e))]
assert a[0] == 0 and a[-1] == 180 and len(a) >= 28 and abs(low - 120) <= 5 and all(p > q for p, q, x in zip(e, e[1:], a[1:]) if x <= 120) and all(p < q for p, q, x in zip(e, e[1:], a) if x >= 120)
# Q465
b = sorted(whole)
w = [whole[x] - top for x in b]
turn = b[int(np.argmin(w))]
assert b[0] == 0 and b[-1] == 180 and len(b) >= 28 and min(w) >= .2 and 50 < turn < 62 and near(whole[120.0], whole[0.0], 1e-8)
# Q466: fails in its last figure
E = {k: v for k, v in J("even").items() if k.startswith("store")}
assert len(E) == 12 and all(len(v["above rest, by kinds of ring with half a turn"]) == 7 and min(v["above rest, by kinds of ring with half a turn"].values()) > 0 for v in E.values())
here = E["store 4, swap 1.5"]["above rest, by kinds of ring with half a turn"]
nearest, all_four = min(here.values()), here["(0, 1, 2, 3)"]
assert .005 <= nearest <= .1
chance = [x for k in range(4) for x in J("random_%d" % k)["above rest"]]
assert len(chance) == 100 and min(chance) > 0 and J("random_0")["voxels"] == 432
P = J("flip")
grid = P["endless net at the balance, swap 1.5, by grid of wave numbers"]
flip = grid["24"]
two = P["check: sum on a grid of 5^3 and all levels of a block of 5^3 cells with the same wave numbers"]
assert abs(flip - grid["16"]) < 1e-3 and flip > .3 and abs(two[0] - two[1]) < 1e-10                                  # above 0.3: this figure of the line fails
# Q467: fails
C = J("ceiling")
ups = {float(k.split()[1]): min(v.values()) for part in (C, C["added, stronger swaps"]) for k, v in part.items() if k.startswith("swap")}
assert min(ups.values()) > 0 and min(ups) == .25 and max(ups) == 40 and C["swap 4"]["(0, 1, 2, 3)"] > 0
strong = min((x for x in ups if x >= 2), key=ups.get)
below = C["added, the store below which rest is no longer the lowest"]
# Q468: fails in the speed
LEVELS = "least levels above nought, by phase from cell to cell along the string"
SPEED = "speed of the lowest wave between phases of 0.1 and 0.2, by the least level squared"
s3 = [J("string_3_%d" % n) for n in (12, 16)]
s5 = [J("string_5_%d" % n) for n in (12, 16)]
nought = [d[LEVELS]["0.0000"][0] for d in s3]
assert all(d[LEVELS]["0.0000"][1] < 1e-3 and d[LEVELS]["0.0000"][2] > 1 for d in s3) and nought[1] < nought[0] / 10   # two strings, one wave each way on each, and the next level in the bulk
speed = [d[SPEED] / d["top speed"] for d in (s3[1], J("string_3.5_16"), J("string_3.8_20"))]
assert speed[0] < .95 and speed[0] < speed[1] < speed[2] < 1 and abs(s3[0][SPEED] - s3[1][SPEED]) < 1e-3              # not within 5 per cent: this part of the line fails
least5 = [d[LEVELS]["0.0000"][0] for d in s5]
bulk5 = s5[1]["the same with no string"]["0.0000"]
assert near(bulk5, 1) and min(least5) > .5 * bulk5
# Q469
Z = {s: J("zone_%g" % s) for s in (.5, 1, 1.5, 2)}
assert all(z["places where levels meet"] == 1 and z["places where the least level is lowest"][0]["levels at nought there"] == 4 for z in Z.values())
stiff = {M: {n: abs(J("phase_%g" % M)[n]["stiffness for each voxel"]) for n in ("6", "24")} for M in (3.5, 4.5)}
fall = {M: v["6"] / v["24"] for M, v in stiff.items()}
assert min(fall.values()) >= 100
cut = J("cut_4")["cuts"]
slope = [v["levels"][1][0] / v["wave number"][1] for v in cut.values()]
assert max(slope) - min(slope) < 1e-3 and near(slope[0], 2, 1e-3)
# Q470
T = J("step")
for s in (.5, 1, 1.25, 1.5, 2, 3):
    t = T["swap %g" % s]
    m = t["strongest wave the ports can carry"]
    assert near(m, max(4, 2 * (1 + s), 4 * s * math.sqrt(2 / 3)), 1e-8) and near(t["by hand"], m, 1e-8)
    assert t["1 per cent below"]["gain for each voxel"] > 1e-6 and near(t["1 per cent below"]["gain for each voxel"], t["1 per cent below"]["by hand"], 1e-8) and abs(t["1 per cent above"]["gain for each voxel"]) < 1e-10
    assert near(t["at the balance"]["gain for each voxel"], (m - 4) ** 2 / (4 * m), 1e-8)
RATE = "light's rest rate in c/d"
rate = {s: T["swap %g" % s][RATE]["mean over all directions"] for s in (1.25, 1.5, 2)}
assert all(.01 <= r <= .2 for r in rate.values()) and sorted(T["swap 1.5"][RATE]["along the axes"])[1] < 1e-2 < sorted(T["swap 1.5"][RATE]["along the axes"])[2]

# ---------------------------------------------------------------- added after
Y = J("places")
gain = {k: v["gain by turning"] for k, v in Y.items()}
star = [next(g for k, g in gain.items() if k.startswith("star, %d places" % n)) for n in (1, 2, 3, 4)]
four = [next(g for k, g in gain.items() if k.startswith("block of 4, %d places" % n)) for n in (1, 2, 3, 4)]
eight_ = [next(g for k, g in gain.items() if k.startswith("block of 8, %d places" % n)) for n in (1, 2)]
assert star[0] < 0 < star[1] < star[2] < star[3] and abs(four[0]) < 1e-9 < four[1] and eight_[0] < 0 < eight_[1]
for n in (1, 2, 3, 4):                                                                                              # the formula of section 5
    v = next(v for k, v in Y.items() if k.startswith("star, %d places" % n))
    assert near(v["turning"], -2 * n, 1e-12) and near(v["not turning"], -math.sqrt((n + 1) * (n + 2)), 1e-12)
    v = next(v for k, v in Y.items() if k.startswith("star of three ports, %d places" % n))
    assert near(v["turning"], -math.sqrt(3) * n, 1e-12) and near(v["not turning"], -(n + 1), 1e-12) and (v["gain by turning"] > 0) == (n > 1)
FLOOR = "gain by turning for each voxel, at least"
floor = {(M, s): J("bound_%g_%g" % (M, s)) for M, s in ((4, 1), (4, 1.25), (4, 1.5), (4, 2), (3.5, 1.5), (4.5, 1.5))}
for d in floor.values():
    every = [x for k, v in d["by number of charges on the star"].items() for x in (v if isinstance(v, list) else [v])]
    assert len(every) == 13 and near(d["floor for a pair of voxels"], min(every)) and near(d[FLOOR], (min(every) - d["a pair of voxels that turn, exact"]) / 2)
assert all((d[FLOOR] > .04) == (k != (4, 1)) for k, d in floor.items())
G = [v for M in range(1, 7) for v in J("gain_%d" % M)["gain by swap"].values()]
assert len(G) == 24 and min(G) > 0
first, last = S["none turns"] - S["only one turns"], S["one does not turn"] - S["all turn"]
assert first > 1 and last > 1
g = {d["degrees"]: d["lowest"] for d in (json.load(open(f)) for f in glob.glob(os.path.join(F, "together_*.json")))}
c = sorted(g)
assert c[0] == 0 and c[-1] == 180 and near(g[120.0], S["all turn"], 1e-8) and near(g[0.0], S["none turns"], 1e-8) and all(g[x] > g[y] for x, y in zip(c, c[1:]) if y <= 120) and all(g[x] < g[y] for x, y in zip(c, c[1:]) if x >= 120)
R, B = J("rule_star"), J("rule_block")
AXES = [", no own rule, up and down along (%s)" % x for x in ("0, 0, 1", "1, 1, 1")]
above = lambda d: (min(d["turning" + x] for x in AXES) - d["turning, own rule"], d["not turning, own rule"] - d["turning, own rule"], min(d["not turning" + x] for x in AXES) - d["turning, own rule"])
assert min(above(R) + above(B)) > 0
alone = [R["turning" + x] - R["not turning" + x] for x in AXES]
alone_block = [B["not turning" + x] - B["turning" + x] for x in AXES]
assert min(alone) > 0 and "%.1f" % alone[0] == "%.1f" % alone[1] and min(alone_block) > 0
assert above(R)[2] < .05 and near(above(R)[1], still)
neither = J("bound_4_1.5_neither")
assert neither["the voxels have their own rule"] is False and all(d["the voxels have their own rule"] is True for d in floor.values()) and neither[FLOOR] < 0
W = J("weak")                                                                                                       # a weak swap, to second order
less = {}
for M in (4, 4.5, 5, 6):
    h, d = W["by hand, a voxel of the endless net"]["store %g" % M], W["closed nets, a voxel"]["store %g" % M]
    assert all(near(h["48 points a side"][k], x, 1e-6) for k, x in h["96 points a side"].items()) and len(d) == 3
    h, big = h["96 points a side"], d["12 cells a side"]
    less[M] = h["voxels do not turn"] - h["voxels turn"]
    assert all(near(x["both rules"], x["turning alone"], 1e-8) and near(x["own rule alone"], x["neither"], 1e-8) for x in d.values())                      # the voxel's own rule plays no part
    off = max(abs(big["both rules"] - h["voxels turn"]), abs(big["neither"] - h["voxels do not turn"]))
    assert off < (1e-3 if M == 4 else 1e-5)
    if M == 4:
        weaknet = off
assert less[4] > less[4.5] > less[5] > less[6] > 0
EXACT = "exact, at a swap of 0.1"
lone, block4 = W["small systems, all together"]["one voxel with its four neighbors"], W["small systems, all together"]["closed block of 4"]
weakexact = 100 * max(abs(x["second order"] / x[EXACT] - 1) for d in (lone, block4) for x in d.values())
assert weakexact < .5 and len(lone) == len(block4) == 4
assert min(lone, key=lambda k: lone[k][EXACT]) == "turning alone" and min(block4, key=lambda k: block4[k][EXACT]) == "both rules"
Q = {k: J("plain_" + k) for k in ("star", "block")}
apart = {k: [v["neither lies higher by"] for v in d.values()] for k, d in Q.items()}
assert all(list(d) == ["swap %g" % s for s in (0, .5, 1, 1.25, 1.5, 2, 3)] for d in Q.values()) and all(abs(v[0]) < 1e-9 and all(p < q for p, q in zip(v, v[1:])) for v in apart.values())
assert near(apart["star"][4], above(R)[2], 1e-6) and near(apart["block"][4], above(B)[2], 1e-6)
K = J("counts")
odd = K["endless net, swap 1.5"][1] + K["endless net, swap 1.5"][3]
assert .32 < odd < .34
both = [K["block of 4, voxels that turn"]] + K["block of 4, charges that exclude, for each pattern with this lowest level"]
assert len(both) == 2 and max(abs(x - y) for x, y in zip(*both)) < 1e-12
I = J("inner")
inner = max(v["largest difference from the voxels with their own rule, each level four times"] for k, v in I.items() if k.startswith("two voxels"))
assert inner < 1e-12 and len(I) == 8 and near(*I["block of 4, two charges, lowest"])
A = J("anyhow")
starts = [x for v in A.values() for x in v["gain for each voxel, from six random starts"]]
assert all(max(v["gain for each voxel, from six random starts"]) <= v["the most, by hand"] + 1e-10 for v in A.values()) and len(starts) == 12
# the net of section 9AG, by its own script
sys.path[:0] = [HERE, os.path.join(HERE, "..", "storebalance")]
import ok_voxel, store_net  # noqa: E402
rng = np.random.default_rng(3)
for M, s in ((4, 1.5), (3.2, .7), (5, 2.5)):
    for k in rng.normal(size=(5, 3)) * 2:
        theirs = np.linalg.eigvalsh(store_net.matrix(store_net.hops(s), M, k)[0])[4:]
        ours = np.sort(ok_voxel.sizes(ok_voxel.half(ok_voxel.REST, (ok_voxel.PORTS[1:] - ok_voxel.PORTS[0]) @ k, M, s)))
        assert abs(theirs - ours).max() < 1e-12
# the widest spacing that the net of section 9AG allows, by swap, from that note's own table
balance = one("2026-12-24_four-alike-ports-balanced-against-the-voxels-own-store-give-one-electron*_result.md")
table = [l for l in open(os.path.join(root, balance), encoding="utf-8").read().split("\n") if l.startswith("| Swap | 0.5 | 1 | 1.5 | 2 | 3 |") or l.startswith("| grain under, m |")]
assert len(table) == 2
wide = dict(zip((.5, 1, 1.5, 2, 3), (float(x) * 10 ** float(y) for x, y in re.findall(r"\$([\d.]+)\\times10\^\{(-?\d+)\}\$", table[1]))))
assert len(wide) == 5 and near(wide[1.5], 1.5e-31, 1e-40)
HBAR, LIGHT, NEWTON, ELECTRON = 1.054571817e-34, 299792458.0, 6.67430e-11, 9.1093837139e-31
trim = ELECTRON * LIGHT * wide[1.5] / HBAR * 4 * 1.5 / 3                                                             # rest energy over a hop, with the electron's top speed 4 s t d/3 hbar set to light's
KEY = "hops for each contact length of one string"
weight = {s: J("weigh_4_12" + ("" if s == 1.5 else "_%g" % s))[KEY] for s in wide}
assert abs(J("weigh_4_16")[KEY] / weight[1.5] - 1) < .02
sky = {s: weight[s] * 3 / (4 * s) * HBAR * NEWTON / LIGHT ** 3 / d ** 2 for s, d in wide.items()}
assert all(sky[s] > 1e-10 for s in (.5, 1, 1.5, 2)) and sky[3] < 1e-10 and sky[2] < 1.2e-10

V = {
    "Q462": "**Holds.** The largest difference of any level is %s hop. With eight charges, which have 205,920 ways to stand, both lowest levels are %.8f. The half of the patterns that counts is the one whose signs multiply to minus for one charge, and to plus for two and for eight." % (sci(worst), BEST),
    "Q463": "**Holds.** It is %.2f hop on the star, and %.2f hop a voxel on the closed block, where I had about 1.4 by head." % (still, block),
    "Q464": "**Holds.** Above the best level lie %s hop at 0, 30, 60, 90, 110, 130, 150 and 180 degrees." % words("%.3f" % (half_[float(x)] - top) for x in (0, 30, 60, 90, 110, 130, 150, 180)),
    "Q465": "**Holds.** The best turn for a whole unit is near %.0f degrees, as I had by head, and there it lies %.2f hop above. At 120 degrees a whole unit does no better than no turn at all." % (turn, min(w)),
    "Q466": "**Fails, in its last figure only.** Flipping one contact costs %.2f hop. The rest holds: rest is the lowest in all twelve cases. At the balance with a swap of 1.5 half a turn through two of the four kinds of ring costs %.3f hop a voxel, and through all four %.3f. The 100 random patterns lie %.3f to %.3f above rest." % (flip, nearest, all_four, min(chance), max(chance)),
    "Q467": "**Fails, and in favor of the chain: there is no ceiling.** At a swap of 4 half a turn through every six-ring lies %.3f hop a voxel above rest. See section 4." % C["swap 4"]["(0, 1, 2, 3)"],
    "Q468": "**Fails, in the speed only.** At $M=3$ there is one wave each way on each string. At rest its level is %s and %s hop on nets of 12 and 16 cells, so it goes to nought. Its speed is %.2f of the electron's top speed. At $M=5$ there is none: the lowest levels lie at %.2f and %.2f, where the bulk begins at 1." % (sci(nought[0]), sci(nought[1]), speed[0], *least5),
    "Q469": "**Holds.** The stiffness for each voxel falls from %s to %s at $M=3.5$, some %s-fold, and from %s to %s at $M=4.5$, some %s-fold." % (*(sci(stiff[3.5][n], 1) for n in ("6", "24")), "{:,.0f}".format(round(fall[3.5], -3)), *(sci(stiff[4.5][n], 1) for n in ("6", "24")), "{:,.0f}".format(round(fall[4.5], -2))),
    "Q470": "**Holds.** The strongest wave is %s at swaps of 0.5, 1, 1.25, 1.5, 2 and 3, as by hand, and so is what running in step gains. Light's rest rate at the balance is %s $c/d$ at swaps of 1.25, 1.5 and 2. At exactly 1.5 it is an odd case: along two of three axes there is no hold on light at all. At swaps of 1 or less the balance lies just at the edge." % (words("%.4g" % T["swap %g" % s]["strongest wave the ports can carry"] for s in (.5, 1, 1.25, 1.5, 2, 3)), words("%.3f" % r for r in rate.values())),
}
fz = []
for x in open(os.path.join(root, prereg), encoding="utf-8").read().split("\n"):
    q = re.match(r'^- (Q\d+): "(.*)"\s*$', x)
    if q:
        fz.append('- Frozen (%s): "%s" %s' % (q.group(1), q.group(2), V.pop(q.group(1))))
assert len(fz) == 9 and not V

live = "research/2026-12-23_spherical-voxel-effort_WHERE-IT-STANDS.md"
notch = one("2026-12-25_a-voxel-with-four-fixed-ports-and-half-a-unit-of-turning*_result.md")
src = [(prereg, "Put it all on one kind of voxel"),
       (notch, "The notch is put in, and the medium would rather do without."),
       (notch, "That new voxels come one at a time may tie half spin to exclusion"),
       (balance, "One electron, and no special direction."),
       (balance, "Nothing holds the balance."),
       (balance, "A fast electron outruns light along the cube axes."),
       (one("2026-12-25_where-lines-break-by-themselves-free-light-needs-the-rule*_result.md"), "Without the minus light stops."),
       (one("2026-12-25_new-voxels-that-keep-starting-in-the-gaps*_result.md"), "Of the chain in section 6 one link has no maker yet"),
       (live, "where did that creep in from? Because we don't know what's"),
       (live, "be read as the voltage and the current of one wave at a port."),
       (live, "Fixed ports are the working model from here."),
       (live, "electron”. What does standard physics say that we aren’t looking at through a physical vacuum lens?"),
       (live, "around the expansion of the universe. And if the way that the new voxels are being permutated throughout the material could"),
       (live, "holds for lines without a label only (question 120).")]
minus = lambda t: t.replace("-", "−")
hold_ = {"CLOCK": clock, "PREREG": prereg, "COMMIT": commit, "FROZEN": "\n".join(fz), "STAR": "%.2f" % still, "FLOOR": "%.2f" % floor[4, 1.5][FLOOR], "FIRST": "%.2f" % first, "LAST": "%.2f" % last, "WHOLE": "%.2f" % min(w), "TRIM": sci(trim),
         "FLIP": "%.2f" % flip, "CLOSE": "%.3f" % ups[strong], "LOWSTORE": words("%.1f" % below["swap %g" % s] for s in (1, 1.5, 2, 3)), "SLOW": "%.2f" % speed[0], "NEARER": words("%.2f" % x for x in speed[1:]),
         "PLACES": minus(" | ".join(map(signed, star))), "PLACESFOUR": minus(" | ".join(map(signed, four))), "PLACESEIGHT": minus(" | ".join(map(signed, eight_))), "FLOORS": words("%.2f" % floor[4, s][FLOOR] for s in (1.25, 1.5, 2)),
         "FLOORSIDE": words("%.2f" % floor[M, 1.5][FLOOR] for M in (3.5, 4.5)), "SHORT": "%.2f" % -floor[4, 1][FLOOR], "SLIGHT": "%.2f" % above(R)[2], "PLENTY": "%.1f" % above(B)[2], "NEITHER": "%.2f" % -neither[FLOOR], "RESTLEVEL": "%.2f" % E["store 4, swap 1.5"]["rest"], "LEAST": "%.2f" % min(G), "MOST": "%.1f" % max(G), "BLOCK": "%.2f" % block, "RULESTAR": " | ".join("%.2f" % x for x in above(R)),
         "RULEBLOCK": " | ".join("%.2f" % x for x in above(B)), "INNER": sci(inner), "ALONE": "%.1f" % alone[0], "ALONEBLOCK": "%.1f to %.1f" % (min(alone_block), max(alone_block)), "SKY": words(sci(sky[s], 1) for s in sorted(sky)),
         "RUNS": str(len(glob.glob(os.path.join(F, "*.json")))), "WORST": "the same to the last digit" if float(twice) == 0 else "within %s of the first" % sci(float(twice)), "STARTS": "twelve", "WEAK": "%.3f" % less[4], "WEAKSIDE": words("%.3f" % less[M] for M in (4.5, 5)), "STARNEI": "%.3f to %.2f" % (apart["star"][1], apart["star"][-1]), "BLOCKNEI": "%.1f to %.0f" % (apart["block"][1], apart["block"][-1]),
         "WEAKNET": sci(weaknet), "WEAKEXACT": "%.1f" % weakexact, "SOURCES": "\n".join('- `%s`:%d: "%s"' % (f, find(f, q), q) for f, q in src)}
assert strong == 8
t = open(os.path.join(HERE, "ok_note_template.txt"), encoding="utf-8").read()
for k, v in hold_.items():
    assert "<<%s>>" % k in t, k
    t = t.replace("<<%s>>" % k, v)
assert "<<" not in t, re.findall("<<[A-Z]+>>", t)
assert "—" not in t, "a long dash"
open(out, "w", encoding="utf-8").write(t)
print("written", len(t.split("\n")), "lines;", {k: v for k, v in hold_.items() if k not in ("FROZEN", "SOURCES", "PREREG")})
