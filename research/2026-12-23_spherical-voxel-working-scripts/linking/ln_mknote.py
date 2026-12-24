"""Fills the result note of the step on linking from the saved outputs in this folder, and refuses if any fixed line's verdict no longer follows from them.
Usage: ln_mknote.py <folder of outputs> <repository root> <clock> <prereg> <commit> <out>"""
import glob, json, math, os, re, sys
F, root, clock, prereg, commit, out = sys.argv[1:7]
J = lambda n: json.load(open(os.path.join(F, n + ".json"), encoding="utf-8"))
ALL = lambda p: [json.load(open(f, encoding="utf-8")) for f in sorted(glob.glob(os.path.join(F, p + ".json")))]


def one(p):
    r = glob.glob(os.path.join(root, "research", p)); assert len(r) == 1, (p, r); return os.path.relpath(r[0], root)


def find(f, exc):
    q = open(os.path.join(root, f), encoding="utf-8").read().split("\n"); h = [i + 1 for i, l in enumerate(q) if exc in l.replace("**", "")]; assert h, (f, exc); return h[0]


def sci(x, n=1): a, b = (f"%.{n}e" % x).split("e"); return "%s\\times10^{%d}" % (a, int(b))


# Q400 and Q401
rules, light = J("rules"), J("light")
for b in rules.values(): assert b["angles in degrees, of 720 tried, at which every pair of loops can be at rest"] == [0., 180.] and b["moves for which the relabelling fails"] == 0
moves = sum(b["moves tried on random patterns"] for b in rules.values()); worst = light["largest difference between the two rules, over all levels"]; assert set(rules) == {"8 voxels", "64 voxels"} and worst < 1e-11
low = dict((r[0], r[1]) for r in light["lowest level against the angle per line, both closing strengths 1, stores 0.02"]); assert abs(low[0] - low[180]) < 1e-9 and min(low[k] for k in (30, 60, 90, 120, 150)) > low[0] + .5
# Q402
flat = {n: J("loops_" + n) for n in ("four_14", "four_22", "three_14")}
for n, d in flat.items():
    assert not any(d["voxel loop twists"] + d["gap loop twists"]) and d["net crossings between loops of one kind"] == 0 and d["the same read the other way is the opposite"] and d["crossings, voxel loop through gap neck: values seen"] == [-1, 0, 1]
    assert all(r == dict(contacts=k, voxels=k, closed=True) for k in [6 if n[:4] == "four" else 10] for r in d["the contacts that cross form one closed ring"])
assert len(flat["four_14"]["voxel loop twists"]) + len(flat["four_14"]["gap loop twists"]) == 8
# Q403 and Q406
L4, L3, L18 = ALL("lines_four_14_150_*"), ALL("lines_three_14_*"), ALL("lines_four_18_*"); W4, W3 = ALL("wave_four_14_150_*"), ALL("wave_three_14_*"); tot = lambda q, k: sum(x[k] for x in q)
assert len({x["part"] for x in L4}) == len(L4) == 4 and tot(L4, "lines") >= 500 and all(x["agree"] == x["lines"] for x in L4 + L3 + L18)
seen = [min(x["twists seen"][0] for x in L4), max(x["twists seen"][1] for x in L4)]; laid = max(x["loops laid, least and most"][1] for x in L4)
OPP, TW, OWN = "wave's sign is the opposite of the rule's", "rule's sign is that of the twists", "the film code's own spins give the same sign"
assert len({x["part"] for x in W4}) == len(W4) == 4 and tot(W4, "lines") >= 500 and all(x[k] == x["lines"] for x in W4 + W3 for k in (OPP, TW, OWN)); werr = max(x["largest part of theirs out of line"] for x in W4 + W3)
# Q404
w4, w3 = J("wind_four_14"), J("wind_three_14"); KEY = "times round (neck, ring), full twists, sign: all handles alike"
for w in (w4, w3): d = {tuple(r[0]): r[1:] for r in w[KEY]}; assert len(d) == len(w[KEY]) and all(v == [p * q, (-1) ** (p * q)] for (p, q), v in d.items()) and d[(1, 1)] == [1, -1] and d[(2, 3)] == [6, 1]
# Q405
E4, E3 = ALL("ends_four_*"), ALL("ends_three_*")
for d in E4 + E3:
    vox = (2 if d["net"] == "four" else 4) * d["block"] ** 3; sw = vox * (4 if d["net"] == "four" else 1)
    assert d["swaps tried"] == sw == d["swaps that count minus"] and d["full turns that count minus"] == d["full turns tried, voxel necks and gap necks"] and d["pairs of a loop and a hop that count opposite"] == d["pairs of loops that count opposite"] == 0 and d["the strips differ only by circles round points with no end"] and d["pairs of hops: sharing none, and of these those that count opposite"][1] == 0
    assert d["net"] == "three" or (d["necks of each kind tried, of all"] == [[4, 4], [4, 4]] and len(set(d["pairs of hops: sharing a voxel, and of these those that count opposite by order"])) == 1)
sw4, sw3 = tot(E4, "swaps tried"), tot(E3, "swaps tried"); tn4, tn3 = [sum(sum(d["full turns tried, voxel necks and gap necks"]) for d in E) for E in (E4, E3)]
# Q407
part = J("parted")["rows"]
for rule, f, swap, re_, im in part: assert (abs(re_ - swap) < 1e-9 and abs(im) < 1e-9) == (f == 0) and (abs(re_ + swap) < 1e-9 and abs(im) < 1e-9) == (f == .5)
# Q408
hop = J("hop"); a, b = hop["reads the same when time runs backward"], hop["the line's direction reverses with time"]; big, small = "largest first-order link of the two lowest", "smallest"; assert a[big] < 1e-12 and b[small] > .05 and a["draws"] == b["draws"] == 200
# Q409
grow = J("grow"); g0, g1 = grow["start"], grow["grown"]; LIKE = "hop pairs that both enter or both leave a shared voxel and count opposite by order, of all such"
assert (g0["voxels"], g1["voxels"] - g0["voxels"], g1["contacts"] - g0["contacts"]) == (64, grow["arrivals"], 2 * grow["arrivals"]) and g1["rings"] - g0["rings"] == g1["handles"] - g0["handles"] == grow["arrivals"] == 128 and grow["whose sign is the same after"] == grow["old lines drawn at random"] == 200
for g in (g0, g1): assert g["contacts"] == 2 * g["voxels"] and g["swaps tried"] == 4 * g["voxels"] and g["swaps that count plus"] == g["loop pairs that count opposite"] == g["loop and hop pairs that count opposite"] == g["hop pairs that share none and count opposite"] == 0 and g[LIKE][0] == g[LIKE][1]
# Q410
gain = J("gain"); assert gain["all lowest are even"] and gain["all of one sign"] and gain["smallest gap"] > 0 and {r[0] for r in gain["rows"]} >= {.01, 10} and {r[1] for r in gain["rows"]} == {0, .5, .9, .99}
weak = {r[1]: -2 - r[2] for r in gain["rows"] if r[0] == .01}; ease = weak[.5] / weak[0]; assert 1.85 < ease < 2.05
# Q411
sp = J("speeds"); al = 1 / 137.035999; cl = [x for r in sp["light's speed over root(u K), three smallest rates in four directions"] for x in r[2:]]; root323 = math.sqrt(32 / 3); vend = sp["an end's top speed over its hop"]
assert all(abs(x / root323 - 1) < .01 for x in cl) and all(max(abs(x) for x in r[:2]) < 1e-3 for r in sp["light's speed over root(u K), three smallest rates in four directions"]) and abs(vend / 2.309 - 1) < .01; r4 = sp["end over light where making an end costs nothing (hop = cost/4)"]; heq = sp["hop over cost at which the two would be equal"]
ur = math.pi * al * math.sqrt(32); assert abs(ur ** 2 / sp["store over closing strength at light's measured strength"] - 1) < 1e-3; vr = (4 / math.sqrt(3)) * ur / root323; assert abs(vr / (4 * math.pi * al) - 1) < 1e-9 and r4 > 500 and heq > .25
ratio = lambda t: (4 / math.sqrt(3)) * t / (root323 * ur * 63 / 8 * t ** 6); assert abs(sp["closing strength over hop^6 / cost^5"] - 63 / 8) < 1e-9 and abs(ratio(.25) / r4 - 1) < 1e-3 and abs(ratio(heq) - 1) < 1e-3                                # t in units of an end's cost
# Q412
cn = J("counts"); r_ = [cn[k] for k in cn if k.startswith("at ")]; yr = sorted(x["years between arrivals at one voxel"] / 1e9 for x in r_); beat = sorted(x["in one beat"] / 1e6 for x in r_); cr = sorted(x["speed of light if finished arrivals were the only closing, m/s"] for x in r_); assert 4 < yr[0] < yr[1] < 5 and beat[0] > 1
# Q413
tb = J("table"); bad = tb["do not fit odd charge = half spin"]; assert tb["particles"] == 14 and len(bad) == 6 and not tb["do not fit odd baryons plus leptons = half spin"]

V = {
    "Q400": "**Holds.** Of 720 angles tried on each block only those two let every pair rest. Loops of one kind have no net crossing with each other, measured on the film (Q402), so alone they would allow any angle.",
    "Q401": "**Holds** for all %s moves tried on random patterns of lines. Worked out in full on one handle, %d states at %d random settings, the levels agree to $%s$. *Added after:* an angle in between would cost energy, the lowest level going from %.2f to as high as %.2f. So light by itself settles on nought or half a turn, and cannot tell which." % (format(moves, ","), light["states"], light["settings tried"], sci(worst, 0), low[0], max(low.values())),
    "Q402": "**Holds** for all eight necks of a repeat, on two coverings. The six contacts that cross a gap neck's loop make one closed ring. *Added after:* the same on the three-port net, where the rings are of ten.",
    "Q403": "**Holds** for %d lines of %d. They have from %d to %d full twists, %d of them an odd number, and were built from up to %d loops. *Added after:* the same for %d of %d on a finer covering, and for %d of %d on the three-port net, where only %d are odd." % (tot(L4, "agree"), tot(L4, "lines"), seen[0], seen[1], tot(L4, "odd"), laid, tot(L18, "agree"), tot(L18, "lines"), tot(L3, "agree"), tot(L3, "lines"), tot(L3, "odd")),
    "Q404": "**Holds** on all %d handles of a repeat. *Added after:* the same on %d handles of the three-port net." % (w4["handles"], w3["handles"]),
    "Q405": "**Holds.** All %s swaps and all %d full turns count minus, on closed blocks of 54 and 128 voxels, with ends set down at %d random choices of place. Nothing about ends was put in. Hops that share a voxel count opposite by order, hops that share none do not, and loops never do. Under the plain rule every sign is plus as a matter of course. *Added after:* on the three-port net all %d swaps and %d turns count minus." % (format(sw4, ","), tn4, len(E4), sw3, tn3),
    "Q406": "**Holds** for %d lines of %d. *Added after:* the same for %d of %d on the three-port net. The one sign between them is the one that every unit with exclusion has when it goes once round a closed way (*standard*). So the end of a line and the wave of section 9AQ are the same kind of unit, as far as signs go." % (tot(W4, OPP), tot(W4, "lines"), tot(W3, OPP), tot(W3, "lines")),
    "Q407": "**Holds, and is bookkeeping.** With another amount of flux parked in the neck the turn is no sign at all, but an angle in between.",
    "Q408": "**Holds.** In %d random cases of each kind the link is below $%s$ in the first and between %.2f and %.1f in the second, in units of the hop." % (a["draws"], sci(a[big] * 1.05), b[small], b[big]),
    "Q409": "**Holds.** Voxels %d to %d, contacts %d to %d, independent rings and handles %d to %d. All 200 old lines keep their sign, all loops can still rest together, and all %d swaps on the grown net count minus." % (g0["voxels"], g1["voxels"], g0["contacts"], g1["contacts"], g0["handles"], g1["handles"], g1["swaps tried"]),
    "Q410": "**Holds** at all %d settings. The lowest state has no change of sign anywhere, and the lowest odd state lies above it by at least $%s$ of a hop." % (len(gain["rows"]), sci(gain["smallest gap"])),
    "Q411": "**Holds.** Light: %.4f where the root of 32/3 is %.4f, with exactly two waves in each of four directions. The end: %.4f. The end is at least %.0f times as fast, and more the more an end costs." % (max(cl), root323, vend, math.floor(r4)),
    "Q412": "**Holds.** Once in %.1f to %.1f billion years, and %.1f to %.1f million in each beat, by which measured rate of expansion one takes." % (yr[0], yr[1], beat[0], beat[1]),
    "Q413": "**Fails, as expected.** Six of the fourteen do not fit: %s and %s." % (", ".join(bad[:-1]).replace("neutrinos, W, charged", "the neutrinos, the W, the charged").replace("pion, neutron, deuterium", "pion, the neutron, and the nuclei of deuterium").replace(" nucleus", ""), bad[-1].replace(" nucleus", "")),
}
fz = []
for x in open(os.path.join(root, prereg), encoding="utf-8").read().split("\n"):
    q = re.match(r'^- (Q\d+): "(.*)"\s*$', x)
    if q: fz.append('- Frozen (%s): "%s" %s' % (q.group(1), q.group(2), V.pop(q.group(1))))
assert len(fz) == 14 and not V
box, flat_, live = one("2026-12-24_spin-one-half-and-exclusion-as-black-boxes*_result.md"), one("2026-12-24_on-the-matched-surface-light-stays-free*_result.md"), "research/2026-12-23_spherical-voxel-effort_WHERE-IT-STANDS.md"
src = [(box, "A contact passes a wave with half a unit of turning about its own axis, either way round."), (box, "Two hops through different ports of one voxel count opposite by their order."), (box, "At the ports neither sign brings the other."), (box, "one turn leaves the ties twisted and two do not"), (flat_, "Exclusion, the two-part wave and the sea are put in."), (one("2026-12-24_a-steady-one-sided-push*_result.md"), "That bend is the electron's weight."), (one("2026-12-24_the-books-heat-story*_result.md"), "Voxels have to arrive cold and in order, with less than $10^{-28}$ units of entropy each."), (one("2026-12-22_contact-pattern-medium-the-sign-that-gives-exclusion_result.md"), "It gives exclusion."), (live, "May light's magnetic part pass through voxels and gaps, while its electric part rides the surface?"), (live, "May the half unit of turning at a contact be named as an input, as Planck's constant is?")]
R = dict(CLOCK=clock, PREREG=prereg, COMMIT=commit, FROZEN="\n".join(fz), SOURCES="\n".join('- `%s`:%d: "%s"' % (f, find(f, x), x) for f, x in src), ARR=grow["arrivals"], OLDM=grow["of these with a minus before"], GV=g1["voxels"], CREEP="$%s$" % sci(cr[0], 0), EASE="%.1f" % ease, VR="%.4f" % vr, HS="%.1f" % (1 / vr), R4="%.0f" % math.floor(r4), HEQ="%.2f" % heq, LALL=tot(L4 + L3 + L18, "lines"), WALL=tot(W4 + W3, "lines"), WERR=sci(werr, 0), LIKE=g1[LIKE][0])
X = open(os.path.join(F, "ln_note_template.txt"), encoding="utf-8").read()
for x, y in R.items(): X = X.replace("<<%s>>" % x, str(y))
assert "<<" not in X, X[X.index("<<"):][:40]; open(out, "w", encoding="utf-8").write(X.rstrip("\n") + "\n"); print("written", len(X.split("\n")), "lines,", len(X.split()), "words")
