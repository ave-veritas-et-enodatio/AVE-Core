"""Fills the result note of the step on voxels that turn one notch each time a charge crosses a contact, from the saved outputs in this folder, and refuses if any
fixed line's verdict no longer follows from them. Usage: nt_mknote.py <folder of outputs> <repository root> <clock> <prereg> <commit> <largest relative
difference of the two workings, as a number> <out>"""
import glob, json, math, os, re, sys

F, root, clock, prereg, commit, twice, out = sys.argv[1:8]
J = lambda n: json.load(open(os.path.join(F, n + ".json"), encoding="utf-8"))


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


def meets(rows, level):
    """Where a curve given by points crosses a level."""
    return [a + (level - p) / (q - p) * (b - a) for (a, p), (b, q) in zip(rows, rows[1:]) if (p - level) * (q - level) < 0]


# Q453
S = J("swap")
FAR, NEAR = ("farthest from plus", "farthest from minus"), ("nearest to plus", "nearest to minus")
assert all(v["ways"] == 96 and v["neighbors, farthest from as before"] < 1e-14 for v in S.values())
assert all(S["120 degrees, %g units" % u][FAR[1]] < 1e-14 for u in (.5, 1.5, 2.5)) and all(S["120 degrees, %g units" % u][FAR[0]] < 1e-14 for u in (0, 1, 2))
assert all(S["%d degrees, 0.5 units" % a][k] > .7 for a in (60, 90, 180) for k in NEAR)
# Q454
P = J("ports")
GOOD, WAYS = "ways that make every swap one full turn", "ways to choose"
assert P["4"][GOOD] == 2 and P["4"][WAYS] == 81 and sorted(P["4"]["these"]) == [[120.0] * 4, [240.0] * 4] and all(v[GOOD] == 0 for k, v in P.items() if k != "4")
# Q455
L = {k: J("levels_" + k) for k in ("four", "six", "own", "light")}
PLUS, MINUS = "largest difference, signs that multiply to plus", "to minus"
worst = 0
for k, half in (("four", 2), ("six", 3), ("own", 2)):
    assert len(L[k]) == {"four": 5, "six": 7, "own": 9}[k]
    for n, d in L[k].items():
        worst = max(worst, d[PLUS if (int(n) + half) % 2 == 0 else MINUS])                             # the half of the patterns that goes with this number of charges
assert [n for n, d in L["light"].items() if d["levels"]] == ["1", "2", "3", "4"]
worst = max([worst] + [d["largest difference"] for d in L["light"].values() if d["levels"]])
assert worst < 1e-13
for k, V in (("four", 4), ("six", 6)):                                                                 # as many levels as seats have ways times ways to place the charges, so each pattern that counts occurs once
    assert all(d["levels"] == 2 ** V * math.comb(V, int(n)) for n, d in L[k].items())
# Q456
B = J("fill")
HALF, WHOLE = "notch, half a unit", "notch, a whole unit"
assert all(abs(B[n][HALF] - a) < .01 and abs(B[n]["plain"] - b) < .01 for n, a, b in (("1", -3.65, -4), ("2", -5.66, -6.93), ("4", -8, -9.38)))
assert max(abs(d[WHOLE] - d["plain"]) for d in B.values()) < 1e-12 and all(d["miss"] < 1e-8 for d in B.values())
# Q457
N = J("net")
flip = N["one contact flipped, endless net, by grid of wave numbers"]
assert abs(flip["96"] - flip["64"]) < 2e-4 and .197 < flip["96"] < .1975                              # below 0.2: this figure of the line fails
two = N["one contact flipped, by the sum on a grid of 6^3 and by all levels of a block of 6^3 cells with the same wave numbers"]
assert abs(two[0] - two[1]) < 1e-9
far = J("sky")["the same for strings far apart"]
nets = J("sky")["string's energy for each contact length, in t, one spin state, by cells across"]
assert .02 < far < .2 and sorted(nets) == ["16", "20", "24", "28"]
lot = N["1024 voxels, energy for each voxel"]
rest, half = N["energy for each voxel, rest"]["24"], N["energy for each voxel, half a turn through every six-ring"]["12"]
assert lot["random signs, lowest of 100"] > lot["rest"] and half > rest
M = J("medium_24")
FACES = "half turns through squares that face x, y, z: energy above rest for each grain"
above = [v["above"] for s in ("cost +0.5", "cost -0.5") for k, v in M[s][FACES].items() if k != "(0, 0, 0)"]
small = [M[s]["one contact flipped"]["24"] for s in ("cost +0.5", "cost -0.5")]
assert len(above) == 14 and min(above) > 0 and min(small) >= .05
for s in ("cost +0.5", "cost -0.5"):
    b = M[s]["the same, closed block of 6^3 grains"]
    assert abs(b["with half of all levels filled"] - M[s]["one contact flipped"]["6"]) < 1e-9 and abs(J("medium_16")[s]["one contact flipped"]["16"] - M[s]["one contact flipped"]["24"]) < 1e-4
# Q458
A = sorted((d["degrees"], d["share"], d["level"]) for d in (json.load(open(f)) for f in glob.glob(os.path.join(F, "angle_*.json"))) if d["degrees"])
share = {a: s for a, s, _ in A}
assert all(s > .5 for a, s in share.items() if 90 <= a <= 150) and all(s < .5 for a, s in share.items() if a <= 60) and J("angle_0")["share, at most"] < .5 and len(A) == 22
low, high = meets([(a, s) for a, s, _ in A], .5)
level = {a: e for a, _, e in A}
hump = max(level[a] for a in level if 60 < a < 120) - level[120]
assert level[60] < level[120] and abs(level[120] + 8) < 1e-9
t2 = math.tan(math.radians(low / 2))
miss, wrong = (math.sqrt(3) / t2 - 1) / 2, (1 - t2 / math.sqrt(3)) / (1 + t2 / math.sqrt(3))
# Q459
H = sorted((d["J"], d["share"]) for d in (json.load(open(f)) for f in glob.glob(os.path.join(F, "hold_*.json"))))
hold = dict(H)
assert hold[.1] > .5 > hold[-.1] and hold[.4] > .1 and hold[-.4] > .1                                 # the line fails at -0.1 and at both far ends
opposite, alike = meets(H, .5)
# Q460
X = {k: v["4"] if isinstance(v, dict) else v for k, v in J("stranger").items()}
cost = [X[k] - X["eight turnstiles"] for k in ("one that does not turn, among turnstiles", "one with a whole unit, among turnstiles")]
plainer = X["one turnstile among voxels that do not turn"] - X["none turns"]
hole = X["excluding charges, one voxel cut out"] - X["eight turnstiles"]
assert min(cost) >= .5 and abs(cost[0] - cost[1]) < 1e-9 and plainer >= .3 and abs(hole - 2) < 1e-9
# Q461
K = J("sky")
mu = K["G mu/c^2 by contact length in m"]
assert 1e-17 < mu["5e-28"] < 1e-15 and mu["1e-30"] < 1e-10 < mu["1e-31"] and 5.5 < mu["5e-28"] / 1e-17 < 6.5
# added after
D = J("seats")
for name, flip_ in (("one voxel turns the other way", 1), ("two turn the other way", 0), ("3/2 units on each seat", 0)):
    for n, d in D[name].items():
        assert d[PLUS if (int(n) + flip_) % 2 == 0 else MINUS] < 1e-13
control = min(max(d[k] for d in D["control: 110 degrees"].values()) for k in (PLUS, MINUS))
control = min(min(d[PLUS], d[MINUS]) for d in D["control: 110 degrees"].values())
for sign, key in (("minus", None), ("plus", "plain")):
    for name, d in D["twelve ways to sit, a full turn of a voxel counts " + sign].items():
        v, n = (int(x) for x in re.findall(r"\d+", name))
        other = d[key] if key else d["excluding, plus" if (n + v // 2) % 2 == 0 else "excluding, minus"]
        assert abs(d["lowest"] - other) < 1e-9, (sign, name, d)
Y, Z = J("many_8"), J("many_4")
assert abs(Y["2"]["notch"] - Y["2"]["excluding, plus"]) < 1e-9 and abs(Y["2"]["plain"] + 8) < 1e-9 and abs(Y["4"]["plain"] + 16) < 1e-9 and abs(Y["4"]["excluding, plus"] + 8) < 1e-9
assert min(v for k, v in Z["screw thread, charges with half a unit of their own, at most two on a voxel: 2"].items() if k != "lowest") > 1
filled = N["added: other shares of filled levels, energy for each voxel with half a turn through every six-ring, less that at rest"]
assert filled["0.2"] < 0 and filled["0.3"] < 0 and min(filled[k] for k in ("0.05", "0.1", "0.4", "0.5")) > 0
top = N["top speed of a charge, in t d/hbar"]
assert 0 <= 4 / math.sqrt(3) - top < .003

V = {
    "Q453": "**Holds.** With 120 degrees all 96 cases (24 ways, either hand, shut or open at the start) agree to 14 figures.",
    "Q454": "**Holds.** Of the 81 ways to give four ports their turns two will do. None of the others does: 8 ways with three ports, 4,096 with six, 6,561 with eight, and with twelve 244 million (as in an icosahedron) and 4,096 (as in close packing).",
    "Q455": "**Holds.** The largest difference of any level is %s $t$. The half of the patterns that counts is the one whose signs multiply to plus if the number of charges and half the number of voxels are both odd or both even, and to minus otherwise. With light's lines there are one to four charges; none and five leave no way to stand with one line to a contact." % sci(worst),
    "Q456": "**Holds.** It is %.3f, %.3f and %.3f $t$ with the notch, and %.3f, %.3f and %.3f $t$ without. A whole unit gives the plain levels for every number of charges, to 12 figures." % tuple(B[n][k] for k in (HALF, "plain") for n in "124"),
    "Q457": "**Fails, in its first figure only.** The smallest string costs %.3f $t$. A long straight one costs %.3f $t$ for each contact length when its partner is far away (%.3f to %.3f on nets of 16 to 28 cells). The lowest of the 100 random patterns lies %.3f $t$ a voxel above rest, and half a turn through every six-ring %.3f. In the medium of section 9CD the seven ways lie %.2f to %.2f $\\hbar v/a$ a grain above rest, and the smallest string costs %.2f above and %.2f below." % (
        flip["96"], far, nets["16"], nets["28"], lot["random signs, lowest of 100"] - lot["rest"], half - rest, min(above), max(above), *small),
    "Q458": "**Holds.** The share is %.2f at 60 degrees, %.2f at 90, %.2f at 110, %.2f at 130 and %.2f at 150. It passes one half at %.0f and at %.0f degrees." % (*(share[a] for a in (60, 90, 110, 130, 150)), low, high),
    "Q459": "**Fails.** The share is %.2f at $J=0.1\\,t$ but %.2f at $-0.1\\,t$, and %.2f and %.2f at 0.4 and $-0.4\\,t$. See section 4." % (hold[.1], hold[-.1], hold[.4], hold[-.4]),
    "Q460": "**Holds.** Either stranger costs %.2f $t$. One turnstile among voxels that do not turn costs %.2f $t$." % (cost[0], plainer),
    "Q461": "**Holds.** It is %s at $5\\times10^{-28}$ m. The limit is met down to %s m." % (sci(mu["5e-28"], 1), sci(K["contact length in m at which it is 1e-10"], 1)),
}
fz = []
for x in open(os.path.join(root, prereg), encoding="utf-8").read().split("\n"):
    q = re.match(r'^- (Q\d+): "(.*)"\s*$', x)
    if q:
        fz.append('- Frozen (%s): "%s" %s' % (q.group(1), q.group(2), V.pop(q.group(1))))
assert len(fz) == 9 and not V

live = "research/2026-12-23_spherical-voxel-effort_WHERE-IT-STANDS.md"
src = [(one("2026-12-25_can-a-voxel-with-four-fixed-ports-that-turns-one-notch*_prereg.md"), "What excludes comes in pairs, at the ends of strings, from plain parts"),
       (live, "Two hops through two of its ports, made in one order and then in the other,"),
       (live, "Fixed ports are the working model from here."),
       (live, "electron”. What does standard physics say that we aren’t looking at through a physical vacuum lens?"),
       (live, "The ports end up in the same places with the minus and without it. How the voxel was turned decides, order included"),
       (live, "around the expansion of the universe. And if the way that the new voxels are being permutated throughout the material could"),
       (one("2026-12-24_spin-one-half-and-exclusion-as-black-boxes*_result.md"), "Two hops through different ports of one voxel count opposite by their order."),
       (one("2026-12-24_half-spin-and-exclusion-both-come-from-one-yes-or-no-rule*_result.md"), "New voxels hand the rule on and do not make it."),
       (one("2026-12-24_with-four-fixed-ports-the-voxels-lock-in-step*_result.md"), "All voxels lock in step."),
       (one("2026-12-24_a-twist-at-every-contact-makes-the-background-on-diamond*_result.md"), "fit together round every ring only at one angle: 120 degrees on diamond"),
       (one("2026-12-24_a-row-of-touching-voxels-that-turn-in-whole-units*_result.md"), "exclusion does not come with it"),
       (one("2026-12-25_new-voxels-that-keep-starting-in-the-gaps*_result.md"), "Of the chain in section 6 one link has no maker yet")]
hold_ = {"CLOCK": clock, "PREREG": prereg, "COMMIT": commit, "FROZEN": "\n".join(fz), "LOW": "%.0f" % low, "HIGH": "%.0f" % high, "STRANGER": "%.2f" % cost[0], "PLAINER": "%.2f" % plainer, "STRING": "%.3f" % flip["96"],
         "OPPOSITE": "%.2f" % opposite, "ALIKE": "%.2f" % alike, "FAR": "%.2f and %.2f" % (hold[.4], hold[-.4]), "PHASES": "%.0f to %.0f" % (low / 2, high / 2), "MISS": "%.2f" % miss, "WRONG": "%.2f" % wrong,
         "TWO": "$%.2f$" % Y["2"]["notch"], "FOUR": "$%.2f$" % Y["4"]["notch"], "HUMP": "%.2f" % hump, "FILLED": "%.2f and %.2f" % (-filled["0.2"], -filled["0.3"]), "SKY": sci(mu["5e-28"], 1), "RUNS": str(len(glob.glob(os.path.join(F, "*.json")))), "WORST": "the same to the last digit" if float(twice) == 0 else "within %s of the first" % sci(float(twice)),
         "CONTROL": "%.2f" % control, "TOP": "%.3f" % top, "SOURCES": "\n".join('- `%s`:%d: "%s"' % (f, find(f, q), q) for f, q in src)}
t = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "nt_note_template.txt"), encoding="utf-8").read()
for k, v in hold_.items():
    assert "<<%s>>" % k in t, k
    t = t.replace("<<%s>>" % k, v)
assert "<<" not in t, re.findall("<<[A-Z]+>>", t)
open(out, "w", encoding="utf-8").write(t)
print("written", len(t.split("\n")), "lines;", {k: v for k, v in hold_.items() if k not in ("FROZEN", "SOURCES", "PREREG")})
