"""Fills the result note from the saved outputs, and refuses if any fixed line's verdict no longer follows from them.
Usage: mg_mknote.py <folder of outputs> <repository root> <clock> <prereg> <commit> <what a second run showed, a text file> <question> <out>"""
import json
import os
import re
import sys

import numpy as np

F, root, clock, prereg, commit, twice, question, out = sys.argv[1:9]
HERE = os.path.dirname(os.path.abspath(__file__))
R = "research/"
R16 = R + "2026-12-26_a-line-with-two-alike-wires-gives-an-end-half-a-unit-and-exclusion-from-one-count-and-no-uneven-foam-parts-its-two-states-but-the-filling-is-put-in-and-dear-and-a-still-foam-stays-out-for-fast-things_result.md"
PG = R + "2026-12-26_a-lines-end-with-two-wires-is-turned-by-half-a-turn-at-every-foam-wall-where-it-changes-wires-and-one-light-electron-can-come-out-of-it-but-the-simplest-filling-gives-electron-and-positron-the-wrong-mirror-sign_result.md"
UB = R + "2026-12-25_an-electron-runs-clear-through-voxels-that-have-no-pattern-frozen-as-they-fell-if-its-two-halves-are-also-tied-at-each-contact-but-voxels-then-have-to-be-finer-than-1e-31-m-and-a-net-in-good-order-asks-for-no-less_result.md"
J = lambda n: json.load(open(os.path.join(F, n + ".json"), encoding="utf-8"))
fix = lambda x, n=0: "%.*f" % (n, x)
MINUS = "\u2212"
signed = lambda x, n: fix(x, n).replace("-", MINUS)


def span(v, n=0):
    a, b = (signed(q(np.asarray(v, float).ravel()), n) for q in (min, max))
    return a if a == b else "%s to %s" % (a, b)


def ten(x, n=0):
    """A number in powers of ten, as the notes write it."""
    a, b = ("%.*e" % (n, x)).split("e")
    return "$%s\\times10^{%d}$" % (a, int(b))


own = [J("foam_own_30_%d" % s) for s in range(1, 7)] + [J("foam_own_60_%d" % s) for s in (1, 2)]
uneven = {n: [J("foam_uneven_%d_%d" % (n, s)) for s in range(m)] for n, m in ((30, 16), (60, 12), (120, 8), (240, 4))}
forty = [f for fs in uneven.values() for f in fs]
trend, price, strengths, pushed = J("trend"), J("kelvin_price"), J("kelvin_strengths"), J("kelvin_pushed")
HALF, WEIGHS, REST, FAR = "half of g along three axes", "inertia times own speed squared over rest energy", "rest energy", "half of g less one, for each step of rest energy, from the far levels"
at = lambda f, x: next(r for r in f["above the balance"] if r["above"] == x)
kel = lambda x: next(r for r in price["above"] if r["above"] == x)
every = lambda key, x: np.array([at(f, x)[key] for f in own])

# ---------------------------------------------------------------- Q1846
g0, g1, gk = every(HALF, 1e-3) - 1, every(HALF, 1.), kel(1e-3)["half of g"] - 1
slope = g0 / every(REST, 1e-3)[:, None]
slopek = gk / kel(1e-3)[REST]
assert abs(g0).max() < 2e-3 and abs(gk) < 2e-3 and slope.min() > 2 and slope.max() < 4 and 2 < slopek < 4 and g1.min() > 2 and kel(1.)["half of g"] > 2

# ---------------------------------------------------------------- Q1847: one number of 24 is over
w0, w1, w3 = (every(WEIGHS, x) for x in (1e-3, 1., 3.))
k0, k1, k3 = (kel(x)[WEIGHS] for x in (1e-3, 1., 3.))
assert abs(w0 - 1).max() < 2e-3 and abs(k0 - 1) < 2e-3 and max(w1.max(), k1) < .97 and k3 < .6 and (w3 >= .6).sum() == 1

# ---------------------------------------------------------------- Q1848
fields = [J("field_own_%d_%d" % x) for x in ((30, 1), (30, 2), (30, 3), (60, 1), (60, 2))]
miss, down, others, broken = [], [], [], []
for f in fields:
    for r in f["fields"]:
        low, m = np.array(r["lowest levels, sizes"]), r["whole turns"]
        miss.append(100 * r["miss over half a circling"])
        broken.append(r["the exchange fails by"])
        moves = r["how each moves with the price, over the rest energy"]
        down += moves[:m]
        others += moves[m:]
        assert len(low) == m and min(r["next"]) > low.max()
assert max(map(abs, miss)) < 5 and max(broken) < 1e-14 and max(down) < -.6 and min(others) > .2

# ---------------------------------------------------------------- Q1849
foams = own + forty + [J("foam_image_30_%d" % s) for s in range(4)] + [J("foam_%s_2_%d" % (k, x)) for k in ("screw", "screw-m") for x in (25, 50, 100)] + [J("foam_Kelvin_2_0")]
grips = [f["grip"] for f in foams]
charge = max(g["one half less the other at a place, largest"] / g["charge at a place, largest"] for g in grips)
current = max(g["the two halves' currents added, largest"] / g["current through a wall, largest"] for g in grips)
assert charge < 1e-12 and current < 1e-12 and all(g["walls"] == g["voxels' walls"] for g in grips) and max(g["currents times ways less the speed, largest"] for g in grips) < 1e-12

# ---------------------------------------------------------------- Q1850
OFF = "offset, counted along the hand"
least, offown, _ = trend["foams that are their own image: least level, offset, speeds only a hand allows, largest"]
offs = np.array([abs(f[OFF]) for f in forty])
z, dz, rms = trend["offset times the root of the voxels: mean, its error, root mean square"]
turns = trend["an uneven foam and its image: offsets added, largest"]
p, dp = trend["power of the offset"]
assert least < 1e-6 and offown < 1e-12 and offs.min() > 1e-4 and turns < 1e-9 and abs(z) < 2 * dz and -.7 < p < -.3

# ---------------------------------------------------------------- Q1851
screw = trend["moved along a screw by thousandths, left and right: offsets"]
bend = trend["power of the offset with the shift: all three, each pair"][0]
assert all(a * b < 0 and abs(a + b) < 1e-12 for a, b in screw.values()) and 1.7 < bend < 2.3

# ---------------------------------------------------------------- Q1852
rows = trend["by the number of voxels"]
spreads = [r["spread of the rest energy times the root of the voxels"] for r in rows]
spread, ratio = trend["rest energy's spread times the root of the voxels: all, largest over least of the four sizes"]
real, tiny = trend["a real electron"]["3.5e-29 m"], trend["a real electron"]["Planck length"]
assert ratio < 1.5 and real["seconds between hits at the Sun's speed against the sky's glow"] < 1 and tiny["hits a month"] > 1

# ---------------------------------------------------------------- Q1853: its last clause fails on the foam that is its own image
SPLIT, SHARE, NEAR = "the two spins at rest apart: end, opposite end", "share of a half that sits elsewhere than the other's", "their distances from it"
ends, wires, alike = ({k: J("unlike_%s_30_1_%s" % (k, w)) for k in ("own", "uneven")} for w in ("ends", "wires", "alike"))
e = at(ends["own"], .01)
ge, we = (np.array([e[k][x] for k in ("end", "opposite end")]) for x in (HALF, WEIGHS))
assert abs(ge - 1).max() < .03 and abs(we - 1).max() < .03 and .001 <= ends["own"][SHARE] <= .1
apart = {k: [max(r[SPLIT]) for r in wires[k]["above the balance"]] for k in wires}
assert 1e-4 < min(apart["uneven"][:2]) and max(apart["uneven"][:2]) < 1e-1 and max(apart["own"]) < 1e-12
assert abs(alike["own"]["price where the four levels are nearest"] - own[0]["balance"]) < 1e-5

# ---------------------------------------------------------------- added after: the wires' weight, the push
left = {k: max(wires[k][NEAR]) for k in wires}
WALK, ZERO = "steps across walls and seams alike", "all four alike, has to be nought"
first = {k: J("wires_%s_30_1" % k) for k in wires}
all_wires = [*first.values(), J("wires_Kelvin_2_0"), J("wires_uneven_60_0"), *[J("wires_uneven_120_%d" % s) for s in range(4)]]
assert max(abs(w[ZERO]) for w in all_wires) < 1e-9
small = {h: J("unlike_own_30_1_wires_" + h) for h in ("0.01", "0.001")}
for h, u in small.items():
    assert abs(max(u[NEAR]) / float(h) + first["own"][WALK]) < 1e-3
quarter = np.array(at(small["0.001"], 0.)["end"][HALF]) - 1
hundred = np.array(at(small["0.01"], 0.)["end"][HALF]) - 1
assert 80 < (hundred / quarter).mean() < 120                                   # it falls with the square there
coef = trend["weight that unlike wires leave, for each part of difference in their steps"]
plain = J("check")
assert max(abs(x - 1) for r in plain for k in ("half of g along three axes and a diagonal", "inertia times speed squared over weight") for x in r[k]) < 1e-12
assert max(abs(np.array(f[FAR]) / s - 1).max() for f, s in zip(own, slope)) < 1e-3                     # two ways to the magnet
hands = [J("hands_own_30_%d" % s) for s in (1, 2, 3)]
same = [1e3 * abs(h["the same for plus and minus"]["offset"]) for h in hands]
other = [abs(h["opposite for plus and minus"]["offset"]) for h in hands]
points = [1e3 * h["opposite for plus and minus"]["what is left without it"] for h in hands]
assert min(same) > .5 and max(other) < 1e-14 and min(points) > 1
push = [r for x in ("30_1", "30_2", "60_1") for r in J("push_own_" + x)["pushed"]]
law = "energy over the law's, less one: least and largest"
light = next(v for k, v in pushed.items() if k.startswith("rest energy 0.0056"))
dipole = 3.25 * 3.5e-29 / real["step over hop"]                                 # m: the far levels' part of g, times half the electron's own length
over = dipole / 4.1e-32
assert 250 < over < 350 and abs(np.mean([np.mean(f[FAR]) for f in forty]) - 3.25) < .05

slow = strengths["fourfold level, partner's end three times as slow"]["one over the inertia along an axis, times rest energy"]
hop = real["hop, J"]
balance = np.mean([f["balance"] for f in forty])
own_speed = price["own top speed"]
stepj = {"foams": real["step over hop"] * hop, "Kelvin": 2 / own_speed * hop}
inj = {"foams": balance * stepj["foams"], "Kelvin": price["balance and levels there"][0] * stepj["Kelvin"]}
E0 = 8.1871058e-14
assert 2.5e17 < inj["foams"] / E0 < 3.5e17 and 1.5e17 < inj["Kelvin"] / E0 < 2.5e17

V = {
    "Q1846": "**Holds.** A thousandth of a step above the balance half of $g$ misses one by %s parts in 1,000 on the eight and by %s on Kelvin's foam, that is %s times the rest energy. At one step it is %s." % (
        span(1e3 * g0, 2), fix(1e3 * gk, 2), span([slope.min(), slope.max(), slopek], 1), span([*g1.ravel(), kel(1.)["half of g"]], 2)),
    "Q1847": "**Fails in a single number.** At a thousandth of a step %s on the eight and %s on Kelvin's foam, at one step %s, at three %s. Along one axis of one foam that last number is %s and not under 0.6." % (
        span(w0, 4), fix(k0, 4), span([*w1.ravel(), k1], 2), span([*w3.ravel(), k3], 2), fix(w3.max(), 3)),
    "Q1848": "**Holds.** One, two and three lowest levels on all five foams. Their mean misses by %s parts in 100 of half a circling. *The count is sharp (checked after):* just these levels move against the price, %s times as far as the rest energy does, and all others move with it." % (span(miss, 1), span([-x for x in down], 1)),
    "Q1849": "**Holds** on all %d foams: charges alike to %s of the largest, currents opposite to %s." % (len(foams), ten(charge), ten(current)),
    "Q1850": "**Holds.** On the eight the offset is under $10^{-15}$, on the forty %s to %s of a step. The image in a point turns its sign to $10^{-15}$. The mean times the root of the number is %s ± %s, the power %s ± %s." % (
        fix(offs.min(), 4), fix(offs.max(), 4), fix(z, 4), fix(dz, 4), signed(p, 2), fix(dp, 2)),
    "Q1851": "**Holds,** after a repair (below). %s thousandths of a step, opposite for left and right, with a power of %s." % (", ".join(fix(1e3 * abs(a), 1) for a, _ in screw.values()), fix(bend, 2)),
    "Q1852": "**Holds.** The spread times the root is %s of a step, a factor of %s. The free electron is thrown off every %s seconds, and %s times a month." % (
        span(spreads, 2), fix(ratio, 2), fix(real["seconds between hits at the Sun's speed against the sky's glow"], 1), fix(tiny["hits a month"])),
    "Q1853": "**Fails in part.** *Plus ends against minus ends:* half of $g$ is %s and the inertia %s of its value, for the end and its opposite, and %s parts in 100 of a half sit elsewhere. That holds. *The wires:* on the foam with a hand the two spins at rest are %s of a step apart, as said. On the one that is its own image they are not apart at all. The image trades the two wires, and together with a film run backwards it keeps the two spins alike. *I had overlooked that, and something larger* (section 7)." % (
        span(ge, 4), span(we, 4), fix(100 * ends["own"][SHARE], 1), fix(apart["uneven"][1], 3)),
}
frozen = []
for x in open(os.path.join(root, prereg), encoding="utf-8").read().split("\n"):
    q = re.match(r'^- (Q\d+): "(.*)"\s*$', x)
    if q:
        frozen.append('- Frozen (%s): "%s" %s' % (q.group(1), q.group(2), V[q.group(1)]))
assert len(frozen) == 8 and sum(v.startswith("**Holds") for v in V.values()) == 6

quotes = [(PG, "Whether they meet exactly in a foam without end is open."),
          (PG, "and how light grips such an electron."),
          (R16, "In a quiet vacuum far less is asked (*by hand, added after*): there unlike wires show only as an electric dipole, and at $3.5\\times10^{-29}$ m they may differ by 6 to 9 parts in 1000 for each hop of the tie."),
          (R16, "| a foam that stands still | out, at every size | out, by the hardest cosmic ray alone if voxels are finer than about $5\\times10^{-34}$ m |"),
          (R16, "*Not worked:* what a foam that stands still does to a thing whatever its spin."),
          (UB, "**an electric dipole of $rs/4$ times the electron's charge.**"),
          (UB, "At $3.5\\times10^{-29}$ m it would be 250 times what is measured.")]
lines_of = {f: open(os.path.join(root, f), encoding="utf-8").read().split("\n") for f, _ in quotes}
told = []
for f, q in quotes:
    where = [i + 1 for i, l in enumerate(lines_of[f]) if q in l]
    assert where, q
    told.append('- `%s`:%d: "%s"' % (f, where[0], q.replace("|", "\\|") if q.startswith("|") else q))

ALT = ("Three panels. Left, g against the rest energy: 2 for a light end, up to 6 on Kelvin's foam and 9 on foams without order for a heavy one. Middle, inertia times own top speed squared over rest energy: 1 for a light end, down to 0.3 for a heavy one. "
       "Right, the offset between the two halves at rest, against the number of voxels: scattered about nought and falling as one over the root of the number for forty foams thrown by chance, exactly nought for eight that are their own mirror image")
g_of = lambda v: span(2 * np.asarray(v), 1)
fields_ = {
    "CLOCK": clock, "PREREG": prereg, "COMMIT": commit, "ALT": ALT, "FROZEN": "\n".join(frozen), "QUOTES": "\n".join(told), "TWICE": open(twice, encoding="utf-8").read().strip(), "QUESTION": question,
    "STEPHOP": fix(real["step over hop"], 1), "STEPHOPK": fix(2 / own_speed, 1), "GHEAVY": g_of([*g1.ravel(), kel(1.)["half of g"]]), "MISS1": fix(100 * (1 - w1.min())), "MISS3": fix(100 * (1 - w3.min())),
    "ELSE": fix(100 * ends["own"][SHARE], 1), "SLOPEK": fix(slopek, 1), "SLOPE": span(slope, 1), "SLOPE40": span([f[FAR] for f in forty], 1),
    "PUSHK": fix(1e4 * max(abs(x) for r in light if r["speed over own top speed"] <= .9 for x in r[law])), "PUSHU": fix(1e3 * max(abs(x) for r in push for x in r[law])),
    "GTOP": fix(2 * max(r["half of g"] for r in price["above"]), 1), "GEND": fix(2 * price["above"][-1]["half of g"], 1), "REST": ten(real["rest energy in steps"], 1), "LEFT": ten(real["half of g less one, left over"]), "LEFTP": ten(tiny["half of g less one, left over"]),
    "SEEN": ten(trend["size at which the magnet's left over reaches 1e-12, m"]), "OFF": "%s to %s" % (ten(offs.min(), 1), ten(offs.max(), 1)), "POWER": "%s ± %s" % (signed(p, 1), fix(dp, 1)),
    "UNLIKE30": fix(100 * rows[0]["largest less least of a foam's three speeds, over the mean"]), "UNLIKE240": fix(100 * rows[-1]["largest less least of a foam's three speeds, over the mean"]),
    "SCREW": "%s, %s and %s" % tuple(fix(1e3 * abs(a), 1) for a, _ in screw.values()), "WEIGHTO": fix(left["own"], 3), "WEIGHTU": fix(np.mean(np.abs(wires["uneven"][NEAR])), 2), "COEF": fix(coef, 2), "COEFK": fix(-J("wires_Kelvin_2_0")[WALK], 2),
    "ALIKE": fix(1e17 * real["wires alike in their steps to"], 1), "ALIKEP": fix(1e24 * tiny["wires alike in their steps to"]), "QUARTERG": fix(1e7 * quarter.max()), "DIPOLE": "%d" % (10 * round(over / 10)), "FINE": ten(3.5e-29 / over),
    "SPREAD": fix(spread, 2), "PATH": fix(real["free path of a slow electron, m"] / 1e3), "PATHP": ten(tiny["free path of a slow electron, m"], 1), "HITS": fix(real["seconds between hits at the Sun's speed against the sky's glow"], 1), "HITSP": fix(tiny["hits a month"]),
    "CRAB": ten(real["free path of the Crab's fastest, m"]), "CRABP": ten(tiny["free path of the Crab's fastest, m"], 1), "PRICE": fix(balance, 1), "PRICEJ": "{:,}".format(int(round(inj["foams"], -2))), "PRICEK": "{:,}".format(int(round(inj["Kelvin"], -2))),
    "HANDSAME": span(same, 1), "POINTS": span(points), "INERTIAS": fix(slow[-1] / slow[0]), "CHECKW": fix(-first["own"][WALK] * .1, 3),
}
t = open(os.path.join(HERE, "mg_note_template.txt"), encoding="utf-8").read()
for k, v in fields_.items():
    assert "<<%s>>" % k in t, k
    t = t.replace("<<%s>>" % k, v)
assert "<<" not in t and "\u2014" not in t and "\u2013" not in t, re.findall(r"<<\w+>>|.{30}[\u2013\u2014].{30}", t)
open(out, "w", encoding="utf-8").write(t)
fields_.update({"FOAMS": str(len(foams)), "OFFMAX": fix(offs.max(), 3)})                      # for the living document only
print(repr({k: v for k, v in fields_.items() if k not in ("FROZEN", "QUOTES", "ALT", "TWICE")}))
