"""Fills the result note of the step on light and the minus from the saved outputs in this folder, and refuses if any fixed line's verdict no longer follows
from them. Usage: mi_mknote.py <folder of outputs> <repository root> <clock> <prereg> <commit> <out>"""
import glob, json, os, re, sys

F, root, clock, prereg, commit, out = sys.argv[1:7]
J = lambda n: json.load(open(os.path.join(F, n + ".json"), encoding="utf-8"))
SIDES = ("cheap side", "dear side")
ALPHA, HBARC, SUN = 1 / 137.036, 1.973269804e-7, 1.495979e11                                    # hbar c in eV m, the distance to the Sun in m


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


minus = lambda words: re.sub(r"(?<![\w{])-(\d)", r"−\1", words)
two = lambda values, form="%.2f": (form + " and " + form) % tuple(values)

# Q437
O = J("one")
assert O["states at the lowest"] == 1 and O["change of the lightest state under a quarter turn of space"] < 1e-12 and abs(O["plain end lower by"] - 3.515) < 1e-3 and abs(O["plain end lower by"] - O["by hand"]) < 1e-9
form = [O["least of the quadratic forms, " + s]["value"] for s in SIDES]
assert max(form) < -1 and all(O["least of the quadratic forms, " + s]["at the wave"] == [0, 0, 0] for s in SIDES)
cost = O["cost of a plain end"]
# Q438
I = {k: v for k, v in J("instep").items() if isinstance(v, dict)}
for s, n, e in zip(SIDES, (.44, .37), (-1.74, -1.27)):
    r = I[s]
    assert r["kind"] == "in step" and all(abs(x - n) < .03 for x in r["ends to a grain"]) and abs(r["energy a grain"] - e) < .03 and r["starts that reach it"] == r["of"]
    assert abs(r["ends to a grain"][0] - r["by hand"]["ends to a grain"]) < 1e-6 and abs(r["energy a grain"] - r["by hand"]["energy a grain"]) < 1e-6
inside = ["2.9"] + [str(k) for k in range(2, -15, -1)] + ["-14.9"]
assert all(I[k]["kind"] == "in step" for k in inside) and I["3.1"]["kind"] == "empty" and I["-15.1"]["kind"] == "full" and len(I) == len(inside) + 4
softer = [1 - I[s]["stiffness along the three axes"][0] / (3 * I[s]["ends to a grain"][0] * (1 - I[s]["ends to a grain"][0])) for s in SIDES]
assert all(.05 < x < .065 for x in softer)
# Q439
B, T = J("block"), J("tremble_64")
ratio = [B[s]["exact over mean field"] for s in SIDES]
assert min(ratio) >= .5 and max(abs(r - 1) for r in ratio) < .03 and B["cost of half a turn at plus ten over that on the cheap side"] < .1
away = [T[s]["share of grains out of their mean-field state"] for s in SIDES]
assert max(away) < .1
assert max(abs(B[k]["exact with the turn at the seam only"] - B[k]["half a turn"]["exact"]) for k in (*SIDES, "cost of plus ten")) < 1e-12
tower = B["cheap side"]["lowest with charge one and two, above neutral"]
assert abs(tower[1] / tower[0] - 4) < .1 and abs((lambda a, b: (b - a) / a)(*B["cost of plus ten"]["lowest with charge one and two, above neutral"]) - 1) < .15
check = [T[s]["energy a grain of the block of 2 x 2 x 3, as a check"] for s in SIDES]
assert all(abs(c["exact"] - c["mean field with trembling"]) < .1 * abs(c["exact"] - c["mean field"]) for c in check)
# Q440
rows = [r for n in range(3) for r in J("random_%d" % n)["rows"]]
kinds = {k: sum(r["kind"] == k for r in rows) for k in {r["kind"] for r in rows}}
odd = "in step, with a sign that changes from grain to grain"
assert len(rows) == 222 and kinds["in step"] >= 145 and kinds["full"] <= 15 and set(kinds) == {"in step", "full", "empty", odd} and kinds[odd] == 1   # the last words of this line fail
assert all(r["starts that reach it"] == r["of"] for r in rows)
light = "light's rest rate along the three axes, c/a"
rate = sorted(min(r[light]) for r in rows if r["kind"] == "in step")
rare = [r for r in rows if r["kind"] == odd][0]
assert rate[0] > .02 and rare[light][0] > .05 and not [r for r in rows if r["kind"] in ("full", "empty") and light in r]
assert all(r["cost_of_a_plain_end"] < -10 for r in rows if r["kind"] == "full")
over = [r["energy a grain"] - r["by hand, for ends that stand every way alike"] for r in rows]
softest = min(r["least of the quadratic forms"] for r in rows if r["kind"] == "empty")
assert max(over) < 1e-9 and softest > 0
# Q441
N = [J("net_%d" % m) for m in (10, 14)]
assert [n["radius in grains"] for n in N] == [5, 7]
for n in N:
    A = n["stiffness, axis by axis, over that of a solid block"]
    assert n["separate parts of the voxels' side in one repeat"] == 1 and n["amplitude over that of a solid block, least and most"][0] > .5 and min(A[i][i] for i in range(3)) >= .15 and max(A[i][i] for i in range(3)) / min(A[i][i] for i in range(3)) < 1.01
    assert n["light's rest rate, c/a"] >= .1 and n["neck over an eighth of it"] >= 1000
solid, nets = N[0]["light's rest rate, solid block, c/a"], [n["light's rest rate, c/a"] for n in N]
volts = min(nets) * HBARC / 5e-28
grain = min(nets) * HBARC / 1e-18
assert 5.5 < SUN / grain < 6.5
# Q442
P = J("push")
at = [list(P[s]["gives way at"].values()) for s in SIDES]
assert all(len(a) == 1 and .7 < a[0] < 1.5 for a in at) and all(list(P[s]["gives way at"]) == ["in step -> taking turns, whole charges"] for s in SIDES)
assert all(r["kind"] == "in step" and r["starts that reach it, of 16"] == 16 for s in SIDES for r in P[s]["rows"] if r["push"] <= .7 + 1e-9)
at = [a[0] for a in at]
assert all(abs(a - P[s]["by hand"]) < 1e-4 for a, s in zip(at, SIDES))
far = [P[s]["by hand, if the push falls as one over distance"] for s in SIDES]
# Q443
G = J("ring_short_96_24")
last = [G[s]["24"]["ratio"] for s in SIDES]
fall = [G[s]["falls from 12 to 24 by"] for s in SIDES]
fall24 = [J("ring_full_48_24")[s]["falls from 12 to 24 by"] for s in SIDES]
assert max(last) < 1e-4 and min(fall) >= 100 and min(fall24) >= 100 and last[0] < 5e-9 and .5e-6 < last[1] < 2e-6
# Q444
L = J("pull_24")
pull = [L[s]["pairs at rest"]["least pull between like ends of opposite spin"] for s in SIDES]
assert min(pull) > 2 and all(v["least pull between like ends of opposite spin"] >= p - 1e-9 for s, p in zip(SIDES, pull) for v in L[s].values() if isinstance(v, dict))
moving = min(v["least pull between like ends of opposite spin"] for s in SIDES for k, v in L[s].items() if isinstance(v, dict) and k != "pairs at rest")
# finer grids
near = lambda a, b, n: ("%.*f" % (n, a)) == ("%.*f" % (n, b))
assert all(near(L[s]["pairs at rest"]["least pull between like ends of opposite spin"], J("pull_16")[s]["pairs at rest"]["least pull between like ends of opposite spin"], 1) for s in SIDES)
assert all(abs(G[s]["24"]["ratio"] / J("ring_short_64_24")[s]["24"]["ratio"] - 1) < 1e-4 for s in SIDES)
assert all(near(100 * T[s]["share of grains out of their mean-field state"], 100 * J("tremble_32")[s]["share of grains out of their mean-field state"], 1) for s in SIDES)
sea = [J("sea_16")[s]["ends to a grain with the minus, both kinds"] for s in SIDES]
assert all(near(x, J("sea_12")[s]["ends to a grain with the minus, both kinds"], 2) for x, s in zip(sea, SIDES))

V = {
    "Q437": "**Holds.** It is one state, and a quarter turn of space leaves it as it is. It lies %.4f lower. Without a push the energy has no floor at either cost: a wave at rest wins %.1f and %.1f for every end in it." % (O["plain end lower by"], -form[0], -form[1]),
    "Q438": "**Holds.** %.3f and %.3f ends, %.3f and %.3f a grain, as by hand, from every random start. The medium is in step at all %d costs inside the range, empty at 3.1 and full at -15.1." % (*[I[s]["ends to a grain"][0] for s in SIDES], *[I[s]["energy a grain"] for s in SIDES], len(inside)),
    "Q439": "**Holds.** Half a turn costs %.2f, and %.2f in the mean field, on the cheap side; %.2f and %.2f on the dear one. With $K=10$ it costs %.3f. The trembling takes %.1f and %.1f of a hundred grains out." % (*[x for s in SIDES for x in (B[s]["half a turn costs, exact"], B[s]["half a turn costs, mean field"])], B["cost of plus ten"]["half a turn costs, exact"], 100 * away[0], 100 * away[1]),
    "Q440": "**Fails, in its last words.** %d are in step, %d are full and %d are empty. One is none of these. Section 4 says what it is." % (kinds["in step"], kinds["full"], kinds["empty"]),
    "Q441": "**Holds.** With 5 and 7 grains the medium has %s of a solid block's stiffness, alike along the axes to all digits. Light's rest rate is %s $c/a$. A neck is %s times stronger than an eighth of the charging energy." % (two([n["stiffness over that of a solid block"] for n in N]), two(nets, "%.3f"), " and ".join("{:,.0f}".format(round(n["neck over an eighth of it"], -3)) for n in N)),
    "Q442": "**Holds.** It gives way at %s, as by hand. Up to 0.7 every one of 16 random starts ends in step." % two(at),
    "Q443": "**Holds.** At 24 grains it costs %s of the plain rule's on the cheap side and %s on the dear one. From 12 to 24 it falls %s-fold and %.0f-fold." % (sci(last[0]), sci(last[1]), "{:,.0f}".format(round(fall[0], -3)), fall[1]),
    "Q444": "**Holds.** It takes %s, for pairs at rest. Pairs that move need %.1f or more." % (two(pull, "%.1f"), moving),
}
fz = []
for x in open(os.path.join(root, prereg), encoding="utf-8").read().split("\n"):
    q = re.match(r'^- (Q\d+): "(.*)"\s*$', x)
    if q:
        fz.append('- Frozen (%s): "%s" %s' % (q.group(1), q.group(2), minus(V.pop(q.group(1)))))
assert len(fz) == 8 and not V

live = "research/2026-12-23_spherical-voxel-effort_WHERE-IT-STANDS.md"
ends = one("2026-12-25_an-end-that-reaches-into-voxel-and-gap*_result.md")
rule = one("2026-12-24_half-spin-and-exclusion-both-come-from-one-yes-or-no-rule*_result.md")
angle = one("2026-12-22_contact-pattern-medium-one-angle-on-each-sphere_result.md")
review = one("2026-12-22_electrical-review-of-the-contact-pattern-medium_note.md")
coat = one("2026-12-24_one-superconducting-coat*_result.md")
steady = one("2026-12-24_a-steady-one-sided-push*_result.md")
src = [
    (ends, "On the cheap side lines break by themselves,"),
    (ends, "in 222 of 300 media"),
    (rule, "Light does not notice the rule."),
    (rule, "Where there are charges they do differ, and the plain one lies lower"),
    (angle, "This state is a superconductor, and it is the first thing on"),
    (review, "Light is free and Coulomb's law holds. So the vacuum is not in step."),
    (coat, "So empty space is loose across"),
    (steady, "That is too weak by 60 powers of ten at least."),
    (live, "What do you think? A consistent cavitation"),
    (live, "continuous. And for a soliton to form, it would have to be a discontinuity in that. Something has"),
    (live, "new voxel doesn't appear right away, that pressure of another one starting to form could always be there."),
]
R = dict(
    CLOCK=clock, PREREG=prereg, COMMIT=commit, FROZEN="\n".join(fz), SOLID="%.2f" % solid, NETS="%.2f to %.2f" % tuple(nets), EV=sci(volts), GRAIN=sci(grain, 1),
    TIMES="%.0f to %.0f" % tuple(round(a / ALPHA, -1) for a in at), TIMESFAR="%.0f to %.0f" % tuple(round(a / ALPHA, -1) for a in far), PULL=two(pull, "%.1f"), SEA=two(sea),
    SAME="%d" % sum(x > -1e-7 for x in over), SOFTEST="%.2f" % softest,
    EMPTY="%d" % kinds["empty"], FULL="%d" % kinds["full"], STEP="%d" % kinds["in step"], LEAST="%.2f" % rate[0], MOST="%.2f" % rate[-1], MIDDLE="%.2f" % rate[len(rate) // 2],
    ODDFLOW="%.2f" % rare["shared"], ODDLIGHT="%.2f" % rare[light][0], UP="%d" % (222 - kinds["empty"]), STOPPED="%d" % (kinds["in step"] + 1), COSTS=minus(two([cost[s] for s in SIDES], "%.1f")),
    SOFTER="%.0f" % (100 * sum(softer) / 2), NECKS=" to ".join("{:,.0f}".format(round(n["neck over an eighth of it"], -3)) for n in N), RUNS="%d" % len([f for f in os.listdir(F) if f.endswith(".json")]),
    EXACT=minus(two([c["exact"] for c in check], "%.3f")), HARMONIC=minus(two([c["mean field with trembling"] for c in check], "%.3f")), ONE="%.2f" % tower[0], TWO="%.2f" % tower[1],
    FALLFULL="%s and %.0f" % ("{:,.0f}".format(round(fall24[0], -3)), fall24[1]), FALLSHORT="%s and %.0f" % ("{:,.0f}".format(round(fall[0], -3)), fall[1]),
    SOURCES="\n".join("- `%s`:%d: \"%s\"" % (f, find(f, e), e) for f, e in src),
)
t = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "mi_note_template.txt"), encoding="utf-8").read()
for k, v in R.items():
    assert "<<%s>>" % k in t, k
    t = t.replace("<<%s>>" % k, v)
assert not re.search(r"<<[A-Z]+>>", t), re.findall(r"<<[A-Z]+>>", t)
open(os.path.join(root, out), "w", encoding="utf-8").write(t)
print("ok", len(t))
