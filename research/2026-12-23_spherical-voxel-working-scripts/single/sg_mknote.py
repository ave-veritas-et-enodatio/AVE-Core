"""Fills the result note of the step on ends that reach into voxel and gap from the saved outputs in this folder, and refuses if any fixed line's
verdict no longer follows from them. Usage: sg_mknote.py <folder of outputs> <repository root> <clock> <prereg> <commit> <out>"""
import glob, json, math, os, re, sys

F, root, clock, prereg, commit, out = sys.argv[1:7]
J = lambda n: json.load(open(os.path.join(F, n + ".json"), encoding="utf-8"))
ALL = lambda p: [json.load(open(f, encoding="utf-8")) for f in sorted(glob.glob(os.path.join(F, p + ".json")))]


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
    return "$%s\\times10^{%d}$" % (a, int(b)) if a != "1" else "$10^{%d}$" % int(b)


pm = lambda x, n: "±%.*f" % (n, abs(x))
minus = lambda words: re.sub(r"(?<![\w{])-(\d)", r"−\1", words)

# Q429
S = J("states")
assert S["states at the lowest"] == 4 and S["they are the four of spin one half"] < 1e-12
off = max(max(S["worst miss"].values()), S["they are the four of spin one half"])
pair = {k: v[0] for k, v in S["two lightest ends at rest, turned inside out"].items()}
assert off < 1e-12 and abs(pair["shared flow"] + 1) < 1e-9 and abs(pair["electric current"] - 1) < 1e-9
formula = max(S["medium against the formulas of the test note, worst of 200 waves and costs"].values())
assert formula < 1e-12
# Q430
R = ALL("random_*")
total = lambda flow, key: sum(r[flow][key] for r in R)
assert len(R) == 4 and total("shared flow", "media") == total("electric current", "media") == 2000 and total("shared flow", "without a gap") == total("electric current", "without a gap") == 0
odd = total("shared flow", "odd")
assert odd >= 200 and total("electric current", "odd") == 0
unlike, unlike_all = total("plus and minus not alike", "odd"), 2000 - total("plus and minus not alike", "without a gap")
# Q431
rows = [r for d in ALL("first_*") for r in d["rows"]]
agree = sum(r["agree"] for r in rows)
rest = sum(r["found"] == "at rest" and round(r["pairs_of_levels_that_change"]) == 1 for r in rows)
said_rest = [r for r in rows if r["rule"] == "at rest"]
assert len(rows) == 300 and agree >= 270 and all(r["agree"] for r in said_rest)
# Q432
W = {f: J("wall_%s_24_12_full" % f) for f in ("shared", "electric", "still")}
far, still_far, four = J("wall_shared_2_48_full"), J("wall_still_2_48_full"), J("wall_still_24_48_short")
w = W["shared"]
speeds = w["speed along 0, 22.5, 45 degrees"]
assert max(w["at rest"][:4]) < .02 < .4 < w["at rest"][4] and w["places with a level within 0.02 of nought"] == [[0, 0]] and all(abs(v - 1) < .1 for v in speeds) and w["least level further than 0.5 from rest"] >= .4
assert W["electric"]["least level anywhere"] >= 1.5
still = min(W["still"]["least level anywhere"], still_far["least level anywhere"])
assert W["still"]["places with a level within 0.02 of nought"] == [] and still > .1 and min(still_far["at rest"][0], still_far["at the shortest wave"][0]) > .1   # this part of the line fails
assert four["places with a level within 0.02 of nought"] == [[0, 0], [12, 12]] and max(four["at rest"][:4] + four["at the shortest wave"][:4]) < 1e-3
assert far["at rest"][3] < 1e-6
K = J("window")
six = {k: [K["no sliding or stepping, " + k][s]["cost at rest"] for s in ("three with one half wave", "three with two")] for k in ("full", "short")}
assert abs(six["full"][0] - six["full"][1]) < 1e-9 and abs(six["short"][0] - six["short"][1]) < 1e-9 and -.5 < six["full"][0] < .5 < six["short"][0]
window = K["as used, full"]
assert abs(window["at rest"]["cost at rest"]) < 1e-9 and window["three with one half wave"]["cost at rest"] < -2.5
# Q433
N, N7, N4 = J("net_10_full_shared_2p5"), J("net_14_short_shared_2p5"), J("net_10_short_shared_2p5")
assert (N["radius in grains"], N["states at a grain"], N7["radius in grains"], N7["states at a grain"]) == (5, 48, 7, 8)
assert all(n["how many within 0.3 v/R, up and down together"] == 4 and n["next one in v/R"] >= 1 for n in (N, N7))
Z = [r for d in ALL("zone_10_4_*") for r in d["level in v/R, distance from the middle times R, place"]]
assert len(Z) == 35 and min(r[0] for r in Z) >= .2 and min(r[1] for r in Z) > .4
level = lambda n: n["levels there in v/R, each up and down"][0]
# the same medium in the script of section 9AY
O = {n: json.load(open(os.path.join(root, one("2026-12-23_spherical-voxel-working-scripts/onemedium/a_%d.json" % n)), encoding="utf-8"))["equal shares"] for n in (5, 7)}
ours = {5: N4, 7: N7}
assert all(abs(level(ours[n]) / O[n]["signed levels, each up and down"][0] - 1) < .02 and abs(ours[n]["next one in v/R"] / O[n]["next"] - 1) < 1e-3 for n in O)
# Q434
E = J("net_10_full_electric_5")
assert E["levels there"] == 0 and E["looked within, in v/R"] == 5 and E["level nearest nought in v/R"] > 5 and E["states at a grain"] == 48
# Q435
SK = {}
for d in ALL("skin_20_*_1p2"):
    e = d["levels there in v/R, each up and down"]
    SK[round(d["share of the voxels"], 3), round(d["share of the core"], 2)] = (e[0] if e else None, abs(e[2]) if len(e) > 2 else None)
    assert len(e) in (0, 2, 4) and (not e or abs(e[0] - e[1]) < 1e-6)
line = {s: v for (s, c), v in SK.items() if c == .2}
assert sorted(line) == [.4, .43, .46, .5, .524, .53, .56, .6] and all(v[0] > 0 for s, v in line.items() if s <= .5) and all(v[0] < 0 for s, v in line.items() if s >= .524) and min(v[1] or 1.2 for v in line.values()) >= .3
assert abs(line[.524][0]) < .01
# Q436
P = [r for d in ALL("flows_*_4") for r in d["rows"]]
wrong = [r for r in P if r["rule says one at rest"] != r["one at rest"]]
assert len(P) == 400 and len(wrong) == sum(d["wrong"] for d in ALL("flows_*_4")) and len(wrong) > 20   # this line fails
by = lambda some, n: sum(r["states of the lightest minus end"] == n for r in some)
assert by(P, 2) + by(P, 4) == 400
small = [r for r in P if r["shared"] + r["electric"] <= 1 + 1e-9]
assert not [r for r in wrong if r in small]
# worked by hand, for section 6
least_turn = math.degrees(math.asin(3 / (math.sqrt(2) * 6))) / 90
slide = 1 + K["more sliding strength that takes the cost from plus to minus one half"]
thick = {(r["share of the voxels"], r["share of the core"]): r["thickness in grains"] for r in J("thickness_20")["skins"]}

V = {
    "Q429": "**Holds.** The four lie at %.2f, the others at 0 and %.2f. The worst miss is %s." % (min(S["levels of an end that turns freely"]), max(S["levels of an end that turns freely"]), sci(off)),
    "Q430": "**Holds.** None of 2,000 with an electric current, %d of 2,000 with a shared flow: about one in two." % odd,
    "Q431": "**Holds, but only just:** %d of 300. Where the rule names the single wave at rest it is right every time, %d of %d. All misses are among the other %d media." % (agree, len(said_rest), len(said_rest), 300 - len(said_rest)),
    "Q432": "**Fails, in its last part.** *Shared flow:* holds. Two levels to a wall lie at %.4f at rest, the top speeds are %.3f to %.3f, and further out nothing lies under %.2f. *Electric current:* holds; the least level is %.1f. *No sliding or stepping:* **fails.** There is no weightless wave at all. The least level is %.2f, and sides of 48 grains do not change that. Section 5 says why." % (w["at rest"][0], min(speeds), max(speeds), math.floor(100 * w["least level further than 0.5 from rest"]) / 100, W["electric"]["least level anywhere"], still),
    "Q433": "**Holds.** With 5 grains and all 24 ways the levels lie at %s, twice each, and the next at ±%.1f. With 7 grains and the four lowest ways they lie at %s, and the next at ±%.1f. On the grid of places the least level is %.2f v/R." % (pm(level(N), 2), N["next one in v/R"], pm(level(N7), 2), N7["next one in v/R"], min(r[0] for r in Z)),
    "Q434": "**Holds.** The nearest level is at %.0f v/R." % E["level nearest nought in v/R"],
    "Q435": "**Holds.** The electron's weight passes nought at a share of about 0.52: it is %.2f v/R at 0.50, %.3f at 0.524 and %.2f at 0.53, with the sign saying on which side of the balance it lies. The next levels there are at ±%.1f." % (line[.5][0], line[.524][0], line[.53][0], line[.524][1]),
    "Q436": "**Fails.** %d of 400 places are wrong, three times as many as allowed. Section 5 says why." % len(wrong),
}
assert len(wrong) == 60
fz = []
for x in open(os.path.join(root, prereg), encoding="utf-8").read().split("\n"):
    q = re.match(r'^- (Q\d+): "(.*)"\s*$', x)
    if q:
        fz.append('- Frozen (%s): "%s" %s' % (q.group(1), q.group(2), minus(V.pop(q.group(1)))))
assert len(fz) == 8 and not V

show = lambda v, n=2: "none within 1.2" if v is None else pm(v, n)
skins = ["| none: the whole voxel | 0.50 | %s | %s |" % (show(SK[.5, 0.][0]), show(SK[.5, 0.][1]))]
skins += ["| %.1f | %s | %s | %s |" % (thick[s, c], ("%.3f" % s) if s != .5 else "0.50", show(SK[s, c][0], 3 if s != .5 else 2), show(SK[s, c][1])) for s, c in ((.524, .2), (.5, .2), (.5, .3), (.5, .35), (.5, .4))]

live = "research/2026-12-23_spherical-voxel-effort_WHERE-IT-STANDS.md"
wires = one("2026-12-24_a-line-with-a-current-out-along-one-edge*_result.md")
wall_note = one("2026-12-24_one-electron-on-the-voxels-surface-means*_result.md")
partner = one("2026-12-24_with-a-partner-voxel-and-gap*_result.md")
src = [
    (wires, "It has to be a current."),
    (wires, "a two-wire line in differential mode"),
    (wires, "an end that only walks on the surface has other light waves too"),
    (wires, "The end's own magnet is far too small"),
    (wall_note, "needs a wall whose two sides send it back half a turn apart"),
    (wall_note, "the two-part wave with spin tied to motion, exclusion's sign, a half-full sea"),
    (partner, "a second electron of the same weight would have shown in the electron's magnetism 85,000 times over"),
    (live, "A single wave of the electron's kind lives only on a wall between two media that send it back half a turn"),
    (live, "photons on such ride the surface of the voxels"),
    (live, "Because we don't know what's inside of the voxel."),
]
outputs = [f for f in os.listdir(F) if f.endswith(".json")]
R_ = dict(
    CLOCK=clock, PREREG=prereg, COMMIT=commit, FROZEN="\n".join(fz), WRONG="%d" % len(wrong), ODD="%d" % odd, UNLIKE="%d" % unlike, UNLIKEALL="{:,}".format(unlike_all),
    HALF="%d" % by(P, 2), HALFWRONG="%d" % by(wrong, 2), THREE="%d" % by(P, 4), THREEWRONG="%d" % by(wrong, 4), SIXFULL="%.2f" % six["full"][0], SIXSHORT="%.2f" % six["short"][0], STILL="%.2f" % still,
    REST="%d" % rest, LEASTTURN="%.2f" % least_turn, NEXT=minus("%.1f" % window["three with one half wave"]["cost at rest"]), SLIDE="%.1f" % slide, SKINS="\n".join(skins),
    RUNS="%d" % len(outputs), FORMULA=sci(formula), THICK=sci(far["at rest"][0]), THIN="%.4f" % w["at rest"][0], MISS=sci(max([n["miss"] for n in (N, N7, N4)] + [d["miss"] for d in ALL("skin_20_*")])),
    OTHER="%.3f and %.3f" % tuple(abs(O[n]["weight"]) for n in (5, 7)), OURS="%.3f and %.3f" % tuple(abs(level(ours[n])) for n in (5, 7)),
    SOURCES="\n".join("- `%s`:%d: \"%s\"" % (f, find(f, e), e) for f, e in src),
)
t = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "sg_note_template.txt"), encoding="utf-8").read()
for k, v in R_.items():
    assert "<<%s>>" % k in t, k
    t = t.replace("<<%s>>" % k, v)
assert not re.search(r"<<[A-Z]+>>", t), re.findall(r"<<[A-Z]+>>", t)
open(os.path.join(root, out), "w", encoding="utf-8").write(t)
print("ok", len(t))
