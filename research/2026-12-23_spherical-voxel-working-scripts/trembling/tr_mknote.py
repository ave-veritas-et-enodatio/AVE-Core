"""Fills the result note on the trembling foam from the saved outputs, and refuses if any fixed line's verdict no longer follows from them.
Usage: tr_mknote.py <folder of outputs> <repository root> <clock> <prereg> <commit> <what a second run showed, a text file> <out>"""
import json
import math
import os
import re
import sys

import numpy as np

F, root, clock, prereg, commit, twice, out = sys.argv[1:8]
HERE = os.path.dirname(os.path.abspath(__file__))
LIVE = "research/2026-12-23_spherical-voxel-effort_WHERE-IT-STANDS.md"
J = lambda n: json.load(open(os.path.join(F, n + ".json"), encoding="utf-8"))
fix = lambda x, n: ("%.*f" % (n, x)).replace("-", "−")
comma = "{:,}".format


def sci(x, n=0):
    a, b = ("%.*e" % (n, x)).split("e")
    return ("$%s\\times10^{%d}$" % (a, int(b))) if float(a) != 1 else "$10^{%d}$" % int(b)


def parts(x):
    """At most so many parts in a power of ten, rounded up."""
    n = math.ceil(-math.log10(x))
    m = math.ceil(x * 10 ** n - 1e-9)
    return "%d part%s in $10^{%d}$" % (m, "s" if m > 1 else "", n) if m < 10 else "1 part in $10^{%d}$" % (n - 1)


def rng(ab, n=0):
    """A range that shares one power of ten."""
    k = math.floor(math.log10(ab[0]))
    if ab[1] >= 10. ** (k + 1):
        return "%s to %s" % (sci(ab[0], n), sci(ab[1], n))
    a, b = (fix(x / 10. ** k, n) for x in ab)
    return "%s to $%s\\times10^{%d}$" % (a, b, k)


num = J("limits")
SIZE = list(num["sizes, m"])
P, A, B, C, D = SIZE
one, two, three, chance, own = (num["Q%d" % q] for q in (1824, 1825, 1826, 1828, 1829))

# ---------------------------------------------------------------- Q1824
HE, NE, ATOM, OLD = "spin of a helium-3 lasts, s", "spin of a neutron lasts, s", "electron in an atom like hydrogen, s", "as the step before had it, s"
size = one["size"]
waves = one["length of the wave over 2 pi, m"]
assert 56.5e-15 < waves["helium-3"] < 57.5e-15 and 1.65e-13 < waves["neutron"] < 1.75e-13
assert 3 < size[P][HE][0] < size[P][HE][1] < 300 and size[D][HE][1] < 1e-3 and one["seen, s"] == 216000
agree = one["foam at rest against us at rest, off by"]
assert agree < 1e-6
off = [size[d][ATOM][i] / size[d][OLD][i] for d in SIZE for i in (0, 1)]
assert 5 < min(off) and max(off) < 10

# ---------------------------------------------------------------- Q1825, Q1826
LZ, IRON, PROTON, CRAB = "at most, every event a knock", "the hardest ray as iron", "the hardest ray as proton", "the Crab's electrons"
still = {d: two["size"][d][LZ] for d in SIZE}
assert still[P][1] < 1e-15 and still[D][1] < 1e-18 and all(1 / 3 < still[d][i] / still[P][i] for d in (A, B) for i in (0, 1))
free = two["a whole split could stand still from a size of, m"]
assert free[1] < 1e-60
ray, crab = {d: three["size"][d][IRON] for d in SIZE}, {d: three["size"][d][CRAB] for d in SIZE}
assert ray[P][1] < 1e-15 and crab[P][1] < 1e-9 and crab[D][1] < 1e-12
fast = three["size"][P][IRON][0] / three["size"][P][PROTON][0]

# ---------------------------------------------------------------- Q1827
STRAY = (.05, .1, .15, .2, .28, .4)
WAYS = [k for k in J("place_1_0.1") if k.startswith("crossings")]
place = {s: np.array([[J("place_%s_%g" % (f, s))[w]["stands still, size"] for w in WAYS] for f in "1234"]) for s in STRAY}
assert .5 < place[.1].min() and place[.1].max() < .95                          # the first half holds
assert place[.28].min() > .5                                                   # the second does not: more is left
drawings = J("place_1_0.1")["drawings"]


def together(s):
    """Common part over one drawing on Kelvin's foam, in power, all sets taken together, for each way of counting."""
    sets = [J("place_Kelvin_%g%s" % (s, k)) for k in ("", "_2", "_3", "_4")]
    n = sum(d["drawings"] for d in sets)
    got = []
    for w in WAYS:
        total = sum(np.array(d[w]["sum of the drawings, real and imaginary"]) for d in sets)
        own_ = sum(d[w]["sum of their squares"] for d in sets)
        got.append(((total ** 2).sum() - own_) / (n - 1) / own_)
    return np.array(got), n


kelvin = {s: together(s) for s in STRAY if s <= .28}
kmost = max(abs(v[0]).max() for v in kelvin.values())
assert kmost < .01 and {v[1] for v in kelvin.values()} == {160}
first = max(abs(J("place_Kelvin_%g" % s)[w]["common over one drawing, power"]) for s in STRAY if s <= .28 for w in WAYS)

# ---------------------------------------------------------------- Q1828
mild = {d: chance[d]["at the mildest pace"] for d in SIZE}
assert mild[P][1] < 1e-14 and mild[D][1] < 1e-17
when = {chance[d]["which is, s"] for d in SIZE}
assert len(when) == 1
when = when.pop()

# ---------------------------------------------------------------- Q1829
RAYI, RAYP, EL = "the hardest ray as iron", "the hardest ray as a proton", "the Crab's electrons"
BEATS, EXP, TURNS = "one turn in at most, beats", "exponent at most", "turns a second"
rate = own[RAYI][TURNS]
assert 2e32 < rate < 2.5e32 and 5e29 < own[EL][TURNS] < 6e29
assert 7.5e10 < own[RAYI][BEATS][P] < 8.5e10 and 1.25e7 < own[RAYI][BEATS][C] < 1.35e7 and 3.65e4 < own[RAYI][BEATS][D] < 3.75e4
assert all(m - 1 < own[RAYI][EXP][d] < m for d, m in ((P, 24), (C, 15), (D, 9)))

# ---------------------------------------------------------------- Q1830
APART, SLOPE, LEAN, REST = "two levels of a pair apart by at most, hops", "lowest two apart, over the wave number, hop d", "the lower one points along the way by", "at rest apart by, hops"
paired = [J("way_%s_%s" % (n, k)) for n in ("Kelvin_54", "Weaire-Phelan_64") for k in ("alike", "area")]
pairs = max(r[APART] for d in paired for r in d["hop strength"].values())
assert pairs < 1e-9
uneven = J("way_Weaire-Phelan_64_alike")["corners whose split is over 1e-6 hop"]
assert uneven > .5
loose = max(r[APART] for r in J("way_1_60_alike")["hop strength"].values())
assert loose > 1e-2
net = {(s, k): J("way_%s_64_%s" % (s, k))["hop strength"] for s, k in (("left", "alike"), ("right", "alike"), ("left", "area"))}
screw = {s: J("way_%s-screw_128_alike" % s)["hop strength"] for s in ("left", "right")}
for a, b in ((net["left", "alike"], net["right", "alike"]), (screw["left"], screw["right"])):   # the mirror image has the other one below
    assert all(np.allclose(a[k][SLOPE], b[k][SLOPE], atol=1e-9) and np.allclose(a[k][LEAN], -np.array(b[k][LEAN]), atol=1e-6) for k in a)
slopes = [np.array(d[k][SLOPE]) for d, ks in ((net["left", "alike"], ("1.0", "5.0")), (net["left", "area"], ("5.0",)), (screw["left"], ("0.2", "1.0", "5.0"))) for k in ks]
assert all(s.max() / s.min() < 1.05 for s in slopes)                           # in step with the pace, alike in every direction
weak = [np.array(net["left", k][s][SLOPE]) for k, s in (("alike", "0.2"), ("area", "0.2"), ("area", "1.0"))]
assert min(w.min() for w in weak) < 1e-9 and max(w.max() for w in weak) < .01
mine, moved = [s.mean() for s in slopes[:3]], [s.mean() for s in slopes[3:]]
assert min(moved) < .01 and max(mine) < 1                                      # smaller than fixed at the low end
hand = num["a hand: the lowest two apart by at most, hops for a wave number of 1/d"]
handoff = round(-math.log10(hand / mine[0]))

# ---------------------------------------------------------------- tables
pl = lambda x: comma(int(float("%.2g" % x))) if 1 <= x < 1e5 else sci(x, 1)


def times(ab):
    a, b = ab
    for unit, name in ((86400., "days"), (3600., "hours"), (1., "s"), (1e-3, "thousandths of a second"), (1e-6, "millionths of a second")):
        if a >= .95 * unit or name == "s" and a >= .1 and b >= 1:
            r = lambda x: comma(int(float("%.2g" % x))) if x >= 9.5 else ("%.2g" % x)
            return "%s to %s %s" % (r(a / unit), r(b / unit), name)


row = lambda name, cells: "| " + " | ".join([name] + list(cells)) + " |"
s1 = lambda x: sci(x, 1)
sharerows = "\n".join([
    row("stands still: every one of LZ's events a knock", (s1(still[d][1]) for d in SIZE)),
    row("stands still: the hardest cosmic ray, as iron", (s1(ray[d][1]) for d in SIZE)),
    row("stands still, for electrons alone: the Crab's", (s1(crab[d][1]) for d in SIZE)),
    row("changes by chance, at the mildest pace", (s1(mild[d][1]) for d in SIZE)),
    row("changes by chance, a new pattern every beat, nucleons alone", (s1(chance[d]["at one beat, by nucleons alone"][1]) for d in SIZE)),
    row("the same, with electrons", (s1(chance[d]["at one beat"][1]) for d in SIZE))])
cube = num["in good order at most one corner out of place in a cube of side, m"]
pacerows = "\n".join([
    row("turn the split over, times a second, at least", [s1(rate)] * 5),
    row("one turn in at most, beats", (pl(own[RAYI][BEATS][d]) for d in SIZE)),
    row("exponent of a hump that has to be passed, at most", (fix(own[RAYI][EXP][d], 1) for d in SIZE)),
    row("the same for electrons alone, beats", (pl(own[EL][BEATS][d]) for d in SIZE)),
    row("and the exponent", (fix(own[EL][EXP][d], 1) for d in SIZE)),
    row("in good order instead: at most one corner out of place in a cube of side", ("%s m" % rng(cube[d]) for d in SIZE))])
liferows = "\n".join([
    row("helium-3's spin", [times(size[d][HE]) for d in SIZE] + ["60 hours"]),
    row("a neutron's", [times(size[d][NE]) for d in SIZE] + ["26 minutes"]),
    row("an electron's in an atom", [times(size[d][ATOM]) for d in SIZE] + ["60 s"])])
hundred = lambda x: fix(100 * x, 0)
placerows = "\n".join(row(fix(s, 2), ["%s to %s" % (hundred(place[s].min()), hundred(place[s].max())), hundred(place[s].mean())]) for s in STRAY)
heat = two["heat in the ground, W/kg, if the whole split stood still"][P]
rest = two["the Earth would have come to rest in it within, s"][P]
assert rest[1] < 600
along = num["a foam that goes along with us: split of a spin kept within 1e-10 m, Hz"][P]

V = {
    "Q1824": "**Holds.** Helium-3: %s at the Planck length, %s at the coarse end. The two ways agree to %s. Electrons in atoms: too short by %s." % (times(size[P][HE]), times(size[D][HE]), sci(max(agree, 1e-12)), fix(max(off), 1)),
    "Q1825": "**Holds.** At most %s of the split, and %s at $3.5\\times10^{-29}$ m. A whole split could stand still from voxels of %s m down." % (sci(still[P][1], 1), sci(still[D][1], 1), sci(free[1], 0)),
    "Q1826": "**Holds.** Iron: %s. The Crab's electrons: %s, and %s at $3.5\\times10^{-29}$ m." % (sci(ray[P][1], 1), sci(crab[P][1], 1), sci(crab[D][1], 1)),
    "Q1827": "**Fails in part.** At a stray of 0.1 it is %s to %s parts in 100: holds. At 0.28 it is %s to %s, more than I had fixed. Kelvin's foam: at most %s parts in 100 of the power with %d drawings, holds." % (
        hundred(place[.1].min()), hundred(place[.1].max()), hundred(place[.28].min()), hundred(place[.28].max()), fix(100 * kmost, 1), 160),
    "Q1828": "**Holds.** At the mildest pace, a new pattern every %s s, at most %s at the Planck length and %s at $3.5\\times10^{-29}$ m." % (sci(when, 1), sci(mild[P][1], 1), sci(mild[D][1], 1)),
    "Q1829": "**Holds.** %s times a second, and %s for electrons. Exponents %s, %s and %s." % (sci(rate, 1), sci(own[EL][TURNS], 1), *(fix(own[RAYI][EXP][d], 1) for d in (P, C, D))),
    "Q1830": "**Fails in part.** No hand: every level in pairs to %s hop, holds. With a hand the lowest two do part in step with the pace, but by %s to %s hop, less than I had fixed at the low end." % (sci(pairs), fix(min(moved), 4), fix(max(mine), 2)),
}
frozen = []
for x in open(os.path.join(root, prereg), encoding="utf-8").read().split("\n"):
    q = re.match(r'^- (Q\d+): "(.*)"\s*$', x)
    if q:
        frozen.append('- Frozen (%s): "%s" %s' % (q.group(1), q.group(2), V[q.group(1)]))
assert len(frozen) == 7
good = sum("**Holds.**" in v for v in V.values())
assert good == 5

failed = ["**Q1827, how much stands still.** I had guessed a fifth at the stray where helium melts, and fixed a half as the most. It is %s to %s parts in 100, and it hardly falls any more from there on." % (hundred(place[.28].min()), hundred(place[.28].max())),
          "**Q1830, the size of the hand's effect.** %s hop on the screwed foam and %s to %s on the net with three ways. With weak hops the lowest level of that net is four alike at rest, and in some directions its lowest two do not part at all." % (" to ".join(fix(x, 4) for x in (min(moved), max(moved))), fix(min(mine), 4), fix(max(mine), 2)),
          "**A foam that is none.** The test note named the pattern of manganese's beta form for the foam with a hand. As a foam it does not do: at some of its points six voxels meet and not four. I took the net with three ways from each point in its place, and a screwed Kelvin's foam beside it.",
          "**A first set of drawings that misled.** On Kelvin's foam the first %d drawings left %s parts in 100 of the power at a stray of 0.05. That was chance. I added three more sets for each stray, and all %d together leave %s at the most (*added after*)." % (drawings, fix(100 * first, 1), 160, fix(100 * kmost, 1))]

quotes = [(LIVE, "The two states split by 0.7 to 2.2 hops, and a nucleus would lose the way of its spin in under a thousandth of a second."), (LIVE, "some 48 for twelve kinds like light, and over 14 a swap is too slow for a clear electron"),
          (LIVE, "An even wave passes whole, to $1.6\\times10^{-14}$ of a beat, on every net."), (LIVE, "there is a limit on the other side too, if a half unit hangs on the four voxels of a corner."),
          (LIVE, "That is for an arrangement that lasts. One that trembles makes no fog.")]
rows = []
for f, q in quotes:
    lines = open(os.path.join(root, f), encoding="utf-8").read().split("\n")
    at = [i + 1 for i, l in enumerate(lines) if q in l or q.replace("That is", "that is") in l]
    assert at, q
    rows.append('- `%s`:%d: "%s"' % (f, at[0], q))

ALT = ("Left: the largest part of the split that may change by chance, against how long a pattern lasts, for voxels at the Planck length and at 3.5e-29 m. It rises from 1 in 10^38 at one beat to %s parts in 10^15 at 10^-22 s and falls again for patterns that last longer. "
       "Right: what stands still of the split if voxels sway about places of their own. In foams without order it falls from all to about %s parts in 100 and stays there; in Kelvin's foam it is nothing") % (fix(1e15 * mild[P][1], 0), hundred(place[.28].mean()))
fields = {
    "CLOCK": clock, "PREREG": prereg, "COMMIT": commit, "ALT": ALT, "FROZEN": "\n".join(frozen), "FAILED": "\n".join("- " + x for x in failed), "QUOTES": "\n".join(rows), "TWICE": open(twice, encoding="utf-8").read().strip(),
    "STILLP": parts(still[P][1]), "STILLC": parts(still[D][1]), "CHANCEP": parts(mild[P][1]), "CHANCEC": parts(mild[D][1]), "RATE": sci(rate, 1), "BEATP": sci(own[RAYI][BEATS][P], 0), "BEATC": pl(own[RAYI][BEATS][D]),
    "HAND": sci(hand, 0), "HANDOFF": str(handoff), "PLACEB": "%s to %s" % (hundred(place[.28].min()), hundred(place[.28].max())), "HEP": times(size[P][HE]).replace(" s", ""), "HOLDS": "Five of the seven fixed lines hold, and two fail in part",
    "SHAREROWS": sharerows, "PACEROWS": pacerows, "LIFEROWS": liferows, "PLACEROWS": placerows, "WAVEN": fix(waves["neutron"] * 1e15, 0), "WAVEH": fix(waves["helium-3"] * 1e15, 0), "TWOWAYS": sci(max(agree, 1e-12)), "ATOMOFF": fix(max(off), 0),
    "ATOMP": times(size[P][ATOM]), "LZP": rng(two["size"][P]["events if the whole split stood still"]), "RAYP": sci(ray[P][1], 1), "CRABP": sci(crab[P][1], 1), "CRABC": sci(crab[D][1], 1), "ALPART": "1.6",
    "HEATP": rng(heat), "ALONGP": "%s to %s" % (fix(along[0] / 1e3, 1), fix(along[1] / 1e3, 0)), "DRAWS": str(drawings), "KELNOISE": fix(100 * kmost, 1), "MILD": sci(when, 1),
    "BEATN": parts(chance[P]["at one beat, by nucleons alone"][1]), "BEATE": parts(chance[P]["at one beat"][1]), "QUARK": sci(own[RAYI]["GeV"], 1), "QUARKP": sci(own[RAYP]["GeV"], 1), "CRABRATE": sci(own[EL][TURNS], 1),
    "EXPO": "%s at the Planck length, %s at $10^{-31}$ m and %s at $3.5\\times10^{-29}$ m" % tuple(fix(own[RAYI][EXP][d], 0) for d in (P, C, D)), "WPUNEVEN": hundred(uneven), "PAIRS": sci(pairs), "NOPAIR": fix(loose, 2),
    "HANDNET": "%s to %s" % (fix(min(mine), 4), fix(max(mine), 2)), "HANDSCREW": "%s to %s" % (fix(min(moved), 4), fix(max(moved), 4)), "BOXES": "0.0096 and 0.0094",
}
t = open(os.path.join(HERE, "tr_note_template.txt"), encoding="utf-8").read()
for k, v in fields.items():
    assert "<<%s>>" % k in t, k
    t = t.replace("<<%s>>" % k, v)
assert "<<" not in t and "\u2014" not in t and "\u2013" not in t, re.findall(r"<<\w+>>", t)
open(out, "w", encoding="utf-8").write(t)
print(repr({k: v for k, v in fields.items() if k not in ("FROZEN", "FAILED", "QUOTES", "ALT", "TWICE", "SHAREROWS", "PACEROWS", "LIFEROWS", "PLACEROWS")}))
