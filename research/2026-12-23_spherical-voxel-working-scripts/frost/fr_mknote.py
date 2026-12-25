"""Fills the result note of the step on new voxels that start in every gap and push, from the saved outputs in this folder, and refuses if any fixed line's verdict no
longer follows from them. Usage: fr_mknote.py <folder of outputs> <repository root> <clock> <prereg> <commit> <worst difference of the two workings> <out>"""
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


def listed(values, form="%.2f"):
    v = [form % x for x in values]
    return ", ".join(v[:-1]) + " and " + v[-1]


LEVELS, WEIGHT, NEXT = "levels there in v/R, each up and down", "electron's weight in v/R", "next one in v/R"
# Q445
S = J("stress_20")
A = S["one stuff"]
even = A["all gaps alike"]
uneven = [A["unequal gaps, drawing %d" % i] for i in range(3)]
MISS = "worst miss of the voxels' pull from its mean, over the mean"
assert S["grains to a voxel radius"] == 10 and S["flat layers against the exact answer, worst miss"] < 1e-13
assert even[MISS] < 1e-13 and abs(even["mean pull in voxels"] / even["mean push in gaps"] - 1) < 1e-13 and even["spread in the gaps over its mean"] < 1e-13
assert all(u[MISS] < 1e-13 and abs(u["mean pull in voxels"] / even["mean pull in voxels"] - 1) < 1e-13 and u["share of the gaps' grains that are pushed"] < .9 for u in uneven)
liquid = A["a thousandth of the stiffness against changes of shape"]["mean pull in voxels"] / even["mean pull in voxels"]
assert liquid < .01
# Q446
U = S["unlike stuff"]
SPREAD, SHARE = "spread there over its mean", "share of the voxels' grains that are pulled"
assert len(U) == 6 and all(u[SHARE] == 1 and u[SPREAD] < .5 for u in U.values())
least = min(u["least and greatest there"][0] / u["mean pull in voxels"] for u in U.values())
spreads = {k: u[SPREAD] for k, u in U.items()}
assert max(spreads, key=spreads.get) == "gaps that hardly resist a change of shape"
# Q447
P = {q: J("push_10_full_" + ("%g" % q).replace(".", "p")) for q in (.2, .6, 1.2, 2.4, 3.0, 4.5)}
good = lambda d, near: 2 * sum(abs(x) < near for x in d[LEVELS]) == 4 and min([abs(x) for x in d[LEVELS] if abs(x) >= near], default=d["looked within, in v/R"]) >= 1
assert all(good(d, .5) for q, d in P.items() if q < 4) and sum(abs(x) < 1 for x in P[4.5][LEVELS]) > 2
many = 2 * sum(abs(x) < 1 for x in P[4.5][LEVELS])
none = [J("push_10_%s_0" % k) for k in ("full", "short")]                                            # no push at all (added after)
assert all(good(d, .5) and max(abs(x) for x in d[LEVELS][:2]) < 1e-12 for d in none)
W = J("window")["full"]
assert all(W["whole number at pushes of"][k] == -1 for k in ("0.2", "0.6", "1.2", "2.4", "3")) and all(W["whole number at pushes of"][k] == 0 for k in ("-0.2", "-0.6", "-4.5")) and W["whole number at pushes of"]["4.5"] == 2
# Q448
O = {k: J("other_10_" + k) for k in ("line_0p6", "moves_0p02", "all_0p02", "uneven_0p6")}
assert all(good(d, .6) for d in O.values()) and O["uneven_0p6"]["stuff"] == max(O["uneven_0p6"]["spreads"], key=O["uneven_0p6"]["spreads"].get)
shift = O["moves_0p02"]["what it takes off the cost of an end in voxels"]
# Q449
G = [J("gaps_10_%d" % i) for i in range(3)]
weak = [g["mean push 0.1, weight in v/R with an end that costs just nothing"] for g in G]
loose = [g["mean push 0.6, weight in v/R with an end that costs just nothing"] for g in G]
AT, THERE = "shift at which the weight is least", "levels there within 1 v/R, each up and down"
assert max(weak) < .1 and all(g["levels within 0.02 v/R, up and down together"] == 4 and len(g[THERE]) == 2 for g in G)
trim = [g[AT] for g in G]
left = max(max(g[THERE]) for g in G)
# Q450
M = [J("room_%d" % i) for i in range(3)]
single, take = sum(m["one wave at rest comes first"] for m in M), sum(m["of them with room for four times v/R at 5 grains"] for m in M)
WIND = "of them where the whole number and the four places do not agree, at 2 and 4 v/R"
assert sum(m["media"] for m in M) == 300 and single == 222 and take >= .85 * single and all(m[WIND] == [0, 0] for m in M)
wound = [r["whole number at pushes of 2 and 4 v/R"][1] for m in M for r in m["rows"] if r.get("pairs of levels that change") == 1 and r["room in units of the speed over a grain"] is not None and r["room in units of the speed over a grain"] >= .8]
assert all(w in (1, -1) for w in wound) and len(wound) + sum(r.get("pairs of levels that change") == 1 and r["room in units of the speed over a grain"] is None for m in M for r in m["rows"]) == take
# Q451
X = {x: J("shield_14_%d" % x) for x in (1, 2, 3, 5, 7, 10)}
seen = {x: d["weight for each unit of cost"] for x, d in X.items()}
assert seen[1] >= .6 and not .02 <= seen[5] <= .09 and seen[10] < .03                                 # the middle part of this line fails
grain = [J("shield_10_5")["weight for each unit of cost"], seen[5], J("shield_20_5")["weight for each unit of cost"]]
assert max(grain) / min(grain) < 1.03
B = J("bend")["share"]
better = {x: B["7 grains, %d v/R" % x] for x in (3, 5, 7, 10)}
assert [round(seen[x] / better[x], 2) for x in (3, 5, 7, 10)] == sorted((round(seen[x] / better[x], 2) for x in (3, 5, 7, 10)), reverse=True)
# Q452
K = J("strength")
pa, short, star = K["pressure for a push of 1 v/R, in Pa"], K["short of it by a factor"], K["over the electron's weight"]
assert 1e86 < pa < 1e88 and short > 1e95 and star < 1e-35
# added after
rows = {q: sorted(r for p in range(4) for r in J("zone_10_%s_%d_4" % (q, p))["level in v/R, distance from the middle times R, place"]) for q in ("0p6", "3")}
assert all(len(r) == 35 for r in rows.values())
least_far = [rows[q][0][0] for q in ("0p6", "3")]
nearest = min(r[1] for r in rows["3"])
assert all(abs(rows[q][0][1] - nearest) < 1e-9 for q in rows)                                        # the lowest are the places nearest the middle
short_weight = [J("push_10_short_0p6")[WEIGHT], J("push_10_short_3")[WEIGHT]]
speed = [(e ** 2 - w ** 2) ** .5 / nearest for e, w in zip(least_far, short_weight)]
H = J("shift_14")
same = max(abs(h["one stuff"]["over the theorem's for one stuff"] - 1) for h in H.values())
assert same < 1e-4 and len(H) == 5
more = []
for stuff in ("gaps 10 times softer", "gaps 10 times stiffer"):
    kept = {k: h[stuff]["over the theorem's for one stuff"] for k, h in H.items()}
    assert max(kept, key=kept.get) == "the net" and min(kept, key=kept.get) == "flat layers"
    more.append(kept["the net"] / kept["flat layers"] - 1)
assert abs(more[0] - more[1]) < 1e-3
# by head: two ends on one grain press each other with stiffness times room squared over 3 (stiffness: the theorem's pull for each unit, 20/9 of that against a change of
# shape). If that may be v over a grain at most, a hard stuff leaves little room for an end. All in units of hbar v and the grain; 1 v/R is 0.2
unit, sky = pa * K["radius in m"] / K["grain in m"], K["push of the measured expansion, in Pa"]
hard = 20 / 9 * 6e99 / unit
room = (3 / hard) ** .5
assert 5e-7 < room < 2e-6 and 5e92 < pa / room < 2e93 and .5e-7 < 2 * .2 / (room * hard) < 2e-7 and abs(2 * .2 / 3 - .13) < .005
assert int(math.log10(.5 * .2 ** 2 * unit / sky)) == 95                                              # the least that is stored, at 1 v/R, over what the sky allows
E = J("ends")["full"]
C = J("check_10")
assert all(v < 1e-13 for k, v in C.items() if "worst miss" in k)
two = C["weight in v/R at a push of 0.6, on the block of eight and on the smallest repeat"]
assert abs(two[0] / two[1] - 1) < 1e-10 and abs(two[1] / short_weight[0] - 1) < 1e-9
wedge = C["winding at a push of 0.6 on a grid of 12, by the wedge and by every wave number"]
assert abs(wedge[0] - wedge[1]) < 1e-12

V = {
    "Q445": "**Holds.** The pull is the same to 14 figures in all four cases, and as strong as the push. With a thousandth of the stiffness %.4f of it is left." % liquid,
    "Q446": "**Holds.** All of the voxels' grains are pulled in all six cases. The pull varies by %s parts in 100 of its mean, in the order named. The least pulled grain still has %.2f of the mean." % (listed([100 * spreads[k] for k in ("gaps 10 times softer", "gaps 10 times stiffer", "gaps that hardly resist a change of shape", "cubic crystal, 0.4 to 1", "cubic crystal, 2.5 to 1", "hollow voxels")], "%.0f"), least),
    "Q447": "**Holds.** The four lie %s v/R from nought. The next is more than 1.6 away, and %.2f at the greatest of the five pushes. At 4.5 there are %d within 1 v/R." % (listed([P[q][WEIGHT] for q in (.2, .6, 1.2, 2.4, 3.0)]), P[3.0][NEXT], many),
    "Q448": "**Holds.** The four lie %s v/R from nought, and the next more than 1.6. A change of the moves by 2 parts in 100 does as much as a push of %.1f. The most uneven stuff is the one whose gaps hardly resist a change of shape." % (listed([O[k][WEIGHT] for k in ("line_0p6", "moves_0p02", "uneven_0p6")]), shift),
    "Q449": "**Holds.** At 0.1 the weight is %s v/R. At 0.6 an end has to cost %s more than just nothing before pair-making; then four levels lie within %.4f v/R of nought and no other within 1." % (listed(weak), listed(trim), left),
    "Q450": "**Holds.** %d of %d, or %.0f of 100." % (take, single, 100 * take / single),
    "Q451": "**Fails, in its middle part.** It adds %.2f, %.3f and %.3f of itself. Section 4 says why." % (seen[1], seen[5], seen[10]),
    "Q452": "**Holds.** It is %s Pa. The expansion's push is short of it by %s times. The pressure in the heaviest stars changes the electron's weight by less than %s of itself." % (sci(pa, 1), sci(short, 1), sci(star, 1)),
}
fz = []
for x in open(os.path.join(root, prereg), encoding="utf-8").read().split("\n"):
    q = re.match(r'^- (Q\d+): "(.*)"\s*$', x)
    if q:
        fz.append('- Frozen (%s): "%s" %s' % (q.group(1), q.group(2), V.pop(q.group(1))))
assert len(fz) == 8 and not V

row = lambda words, weight, far: "| %s | %s | %s |" % (words, weight, far)
far = lambda d: "over %g" % d["looked within, in v/R"] if d[NEXT] >= d["looked within, in v/R"] else "%.2f" % d[NEXT]
table = [row("no push at all, an end that costs just nothing (*added after*)", "0.00", far(none[0]))]
table += [row("push of %g $v/R$" % (5 * q), "%.2f" % P[q][WEIGHT], far(P[q])) for q in (.2, .6, 1.2, 2.4, 3.0)]
table += [row(w, "%.2f" % O[k][WEIGHT], far(O[k])) for k, w in (("line_0p6", "push of 3 $v/R$, felt only along the way an end's line leaves"), ("uneven_0p6", "push of 3 $v/R$, gaps that hardly resist a change of shape"),
                                                               ("moves_0p02", "no change of cost; all moves 2 parts in 100 stronger in voxels and weaker in gaps"), ("all_0p02", "the same, but for the making of pairs, which stays as it is (*added after*)"))]
table.append(row("gaps that push unequally, 0.5 $v/R$ in the mean, three drawings", listed(weak), "not looked for"))
table.append(row("the same, 3 $v/R$ in the mean", listed(loose), "not looked for"))
table.append(row("the same, with the cost at rest shifted by one amount in each drawing", "%.4f or less" % left, "over 1"))

live = "research/2026-12-23_spherical-voxel-effort_WHERE-IT-STANDS.md"
ends = one("2026-12-25_an-end-that-reaches-into-voxel-and-gap*_result.md")
minus = one("2026-12-25_where-lines-break-by-themselves*_result.md")
steady = one("2026-12-24_a-steady-one-sided-push*_result.md")
flow = one("2026-12-25_a-vacuum-that-flows*_result.md")
fog = one("2026-12-25_light-does-not-survive*_result.md")
tied = one("2026-12-25_the-hard-to-shake-boundary-stands*_result.md")
asked = one("2026-12-25_what-is-an-electron*_prereg.md")
hold = one("2026-12-24_a-pot-at-the-boil*_result.md")
src = [
    (live, "that pressure of another one starting to form could always be there."),
    (live, "around the expansion of the universe. And if the way that the new voxels are being permutated throughout the material could"),
    (live, "What do you think? A consistent cavitation"),
    (live, "the vacuum. What if they don't, and it's just the boundary conditions that differ?"),
    (ends, "What new voxels could do is tip the cost."),
    (minus, "The breaking is put in."),
    (steady, "Nothing tells a voxel from a gap."),
    (hold, "every new voxel has to arrive with its own gap"),
    (flow, "It resists no flow anywhere"),
    (fog, "The pattern then has to hold with at least 1.4 to $5\\times10^{45}$ Pa"),
    (tied, "The links hold with about $6\\times10^{99}$ Pa."),
    (asked, "I don’t care about our medium as much as I care about answering “what is an electron”."),
]
R = dict(
    CLOCK=clock, PREREG=prereg, COMMIT=commit, FROZEN="\n".join(fz), TABLE="\n".join(table), ROOM="%.0f" % (5 * W["room for the push"]), TAKE="%d" % take, SPREAD="%.0f" % (100 * max(spreads.values())),
    PA=sci(pa), CLOSER=sci(pa * (5e-28 / 5.5e-31) ** 4), SHORT=sci(short, 1), LIQUID="%.1f" % (1000 * liquid), FIVE="%.3f" % seen[5], FIVES=listed(grain, "%.3f"), BETTER=listed([better[x] for x in (3, 5, 7, 10)], "%.3f"),
    FOUND=listed([seen[x] for x in (3, 5, 7, 10)], "%.3f"), MANY="%d" % many, ZONE="%.2f and %.2f" % tuple(least_far), SPEED="%.1f to %.1f" % tuple(speed), SAME="%d parts in a million" % (int(same * 1e6) + 1),
    DIFFER="%.0f" % (100 * more[0]), PAIRS=listed(E["push 0.6, pulled and pushed"]), PAIRSHARD=listed(E["push 3, pulled and pushed"]), RUNS="%d" % len([f for f in os.listdir(F) if f.endswith(".json")]), WORST=twice, LEFT="%.4f" % left,
    SOURCES="\n".join("- `%s`:%d: \"%s\"" % (f, find(f, e), e) for f, e in src),
)
t = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "fr_note_template.txt"), encoding="utf-8").read()
for k, v in R.items():
    assert "<<%s>>" % k in t, k
    t = t.replace("<<%s>>" % k, v)
assert not re.search(r"<<[A-Z]+>>", t), re.findall(r"<<[A-Z]+>>", t)
open(os.path.join(root, out), "w", encoding="utf-8").write(t)
print("ok", len(t))
