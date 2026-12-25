"""Fills the result note on charge pushed onto one voxel from the saved numbers in out/, and stops if a verdict does not follow from them.
Usage: tr_mknote3.py <clock> <out>"""
import json, math, os, re, sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [HERE]
clock, target = sys.argv[1:3]
import tr_count as tc                                        # noqa: E402
import tr_voxel as tv                                        # noqa: E402

load = lambda name: json.load(open(os.path.join(HERE, "out", name + ".json")))
one, check, turned, gate, every, soft, sharp = map(load, ("voxel_one", "voxel_check", "voxel_turned", "voxel_gate", "voxel_alternate", "voxel_soft", "sharp"))
A, B = "row, tied part 1", "row, tied part 1.39"
ROWS, ALL = (A, B), list(tv.KINDS)
edge = {(k, w): load("voxel_edge_%d_%s" % (i, w)) for i, k in enumerate(ROWS) for w in ("one", "mix")}
cage = {(k, w): load("voxel_cage_%d_%s" % (i, w)) for i, k in enumerate(ROWS) for w in ("one", "mix")}
size = {k: load("voxel_size_%d_5" % i) for i, k in enumerate(ROWS)}
same = {k: load("voxel_size_%d_35" % i) for i, k in enumerate(ROWS)}
V = {}
pc = lambda x, n=0: "%.*f" % (n, 100 * x)
HOPS = "ceiling, least along the row", "ceiling, most along the row"
FAR = "every other voxel neutral"
AT = "electron charges at the ceiling, 15 waves a side"
UNIT = "voltage of one electron charge, share of the ceiling, 15 waves a side"


def power(x, digits=1):
    a, b = ("%.*e" % (digits, x)).split("e")
    return "$%s\\times10^{%d}$" % (a, int(b)) if digits or a != "1" else "$10^{%d}$" % int(b)


# Q1324, Q1325: up to the ceiling
low, high = ([one[k][h] for k in ALL] for h in HOPS)
assert all(one[k]["store grows all the way to the first ceiling"] for k in ALL) and all(3 < x < 7 for x in low) and all(3 < x < 7 for x in np.delete(high, 1)) and 7 < high[1] < 7.1
beyond = np.mean(np.array(check[B]["ceiling along the row, every 5 degrees"]) > 7)
V["Q1324"] = ("**Holds but for one end of one row.** The store grows from rest on, everywhere. The ceiling lies at %.2f to %.2f hops along the row with the tied part 1, at %.2f to %.2f with 1.39, and at %.2f and %.2f for the single light wave. "
              "So it is past 7 at %s per cent of the places of one row, by 1 per cent at the most.") % (low[0], high[0], low[1], high[1], low[2], low[3], pc(beyond))
over = [one[k]["the books' charge over the loads', at nine tenths of the ceiling"] for k in ALL]
off = []
for k in ALL:                                                # at 0.95 of the ceiling, where it is furthest off
    x = .95 * one[k][HOPS[0]]
    off.append(one[k]["store at rest, charges a hop"] * x / math.sqrt(1 - .95 ** 2) / float(np.interp(x, one[k]["volts"], one[k]["charge"])) - 1)
    assert off[-1] >= one[k]["the books' charge against the loads', largest part it is off by, up to 0.95"] - 1e-2
assert min(off) > .1 and [x >= 1.5 for x in over] == [True, True, False, True]
V["Q1325"] = "**Holds for both rows and fails for one of the two single light waves.** At nine tenths of the ceiling the factor is %.2f and %.2f for the rows, and %.2f and %.2f for the single wave. At 0.95 of it the books' curve is off by %s, %s, %s and %s per cent." % (
    *over, *(pc(x) for x in off))

# Q1326, Q1327
jump = [one[k]["share of the room in the jump, along the row"] for k in ALL]
left = [one[k]["share of the room left at three ceilings"] for k in ALL]
flat = [x for y in jump for x in y]
assert min(flat) < .4 and max(flat) < .85 and max(left) < .08
V["Q1326"] = "**Fails in its first number and holds in its second.** The jump takes %s to %s per cent, by the place along the row, and %s and %s for the single light wave. At three ceilings %s to %s per cent is left." % (
    pc(min(jump[0] + jump[1])), pc(max(flat)), pc(jump[2][0]), pc(jump[3][0]), pc(min(left), 1), pc(max(left), 1))
ratio = [one[k]["ceiling over the books' formula for this spacing"] for k in ROWS]
assert all(2 < x < 5 for x in ratio)
V["Q1327"] = "**Holds.** %.2f and %.2f times, for the two tied parts. The ceiling is one over the voxel's largest answer at rest, and that is the same for every number of waves." % tuple(ratio)

# Q1328: the cage
small = [edge[k, "one"]["voltage of a small charge in the cage over that with all others at nought"] for k in ROWS]
top = [edge[k, "one"]["ceiling in the cage"] for k in ROWS]
lower = [1 - t / one[k][HOPS[0]] for t, k in zip(top, ROWS)]
half = []
for t, k in zip(top, ROWS):
    r = np.array([x[:-2] for x in cage[k, "one"]["rows"]])
    half.append(float(np.interp(1., r[:, -1], r[:, 0])) / t)
    assert max(x[-2] for x in cage[k, "one"]["rows"]) < 1e-6
assert all(x < 1.2 for x in small) and all(x < .1 for x in lower) and all(1 < x < 1.25 for x in half)
wide = [soft[k]["voltage of a small charge, every other voxel neutral, over that with all others at nought"] for k in ROWS]
far = [edge[k, "one"][FAR]["ceiling"] for k in ROWS]
ways = []
for k, f, s in zip(ROWS, far, wide):
    x = [(c["voltage of a small charge over that with all others at nought"], c["ceiling"]) for c in size[k].values()]
    ways.append(abs(np.polyval(np.polyfit(*np.array(x[-3:]).T, 1), s) / f - 1))
fall = [1 - f / one[k][HOPS[0]] for f, k in zip(far, ROWS)]
assert max(ways) < .015 and all(1.2 < x < 2 for x in wide) and all(.1 < x < .5 for x in fall)
V["Q1328"] = ("**Fails in two of its three numbers, and its kind holds.** In the cage a small charge makes %.2f and %.2f times the voltage. The ceiling is %s and %s per cent lower. Half of the room is taken at %.2f and %.2f of the ceiling. "
              "*Added after:* 34 neighbors are too few. With every other voxel neutral it is %.2f and %.2f times, and the ceiling is about %s and %s per cent lower (section 4).") % (*small, *(pc(x, 1) for x in lower), *half, *wide, *(pc(x) for x in fall))

# Q1329: electron charges
q = sharp["tied part 1.39"]["quiet"]
inverse = tc.lights(np.array(q["one over the three strengths there"]))
count = [edge[k, "mix"][AT]["in the cage"] for k in ROWS]
unit = [edge[k, "mix"][UNIT]["in the cage"] for k in ROWS]
bend = [abs(edge[k, "mix"]["one electron charge: how far from a straight line"]) for k in ROWS]
wide_q = [edge[k, "mix"][AT][FAR] for k in ROWS]
wide_u = [edge[k, "mix"][UNIT][FAR] for k in ROWS]
assert all(28 < x < 140 and .25 < x / inverse < 1.25 for x in count + wide_q) and max(unit + wide_u) < .05 and max(bend) < 1e-3 and q["waves a side"] == 15
V["Q1329"] = ("**Holds.** The ceiling is reached at %.0f and %.0f electron charges, %.2f and %.2f of the %.0f. One electron charge makes %s and %s per cent of the ceiling, and up to there the answer is straight to %.0f and %.0f parts in 100,000. "
              "*Added after:* with every other voxel neutral it is about %.0f and %.0f charges, and %s and %s per cent.") % (*count, *(x / inverse for x in count), inverse, *(pc(x, 1) for x in unit), *(1e5 * x for x in bend), *wide_q, *(pc(x, 1) for x in wide_u))

# Q1330: the bulk
most = [every[k]["largest store over that at rest"] for k in ALL]
at = [every[k]["at, hops a port"] for k in ALL]
assert all(every[k]["grows up to there"] and every[k]["falls after"] for k in ALL) and all(5 < x < 11 for x in at) and 7 < most[0] < 7.3 and all(2 < x < 7 for x in most[1:])
lost = every["least level of a row at k = 0, tied part 1.39"]
levels = lambda v: [lost["%d places" % n][v] for n in (12, 24, 48)]
assert levels("4.6")[2] < .1 * levels("4.6")[0] and levels("5.2")[2] > .85 * levels("5.2")[1]
V["Q1330"] = ("**Fails in one number by 3 per cent, and the rest holds.** The store grows to %.1f and %.1f times for the rows and to %.1f and %.1f for the single light wave, at %.2f to %.1f hops, and then falls with no jump. "
              "The light wave at a row's end is lost at 4.8 hops: at 4.6 its least level still goes to nought as the row gets longer, at 5.2 it stays at %.2f.") % (*most, min(at), max(at), levels("5.2")[2])

# Q1331: the gate
rise = [gate[k]["most that the largest current grows up to the first ceiling"] - 1 for k in ROWS]
past = [max(x for v, x in zip(gate[k]["volts"], gate[k]["largest current over that at rest"]) if v > one[k][HOPS[1]]) for k in ROWS]
sign = [{s for v, s in zip(gate[k]["volts"], gate[k]["sign of the largest current"]) if v > one[k][HOPS[1]]} for k in ROWS]
assert rise[1] < .4 < rise[0] < .5 and max(past) < .5 and sign == [{-1.}, {-1.}]
V["Q1331"] = "**Fails in its first number for the tied part 1, and the rest holds.** Up to the ceiling the largest current grows by %s and %s per cent. Past the last ceiling of the row it is at most %.2f and %.2f of what it is at rest, and it runs the other way." % (*(pc(x) for x in rise), *past)

# Q1332, Q1333
fill = [one[k]["energy to fill"] for k in ALL]
assert all(7 < x < 15 for x in fill)
V["Q1332"] = "**Holds.** %.1f and %.1f hops for the rows, %.1f and %.1f for the single light wave." % tuple(fill)
jit = [soft[k]["own store of %s: jitter of a voxel's charge, electron charges" % s] for k in ROWS for s in ("0.03", "0.1")]
assert all(1 < x < 10 and x / 480 < .02 for x in jit)
finer = [abs(load(f)[k]["own store of %s: jitter of a voxel's charge, electron charges" % s] / soft[k]["own store of %s: jitter of a voxel's charge, electron charges" % s] - 1)
         for f, k in (("voxel_soft_0_40_8", A), ("voxel_soft_0_24_10", A), ("voxel_soft_1_24_10", B)) for s in ("0.03", "0.1")]
assert max(finer) < 1e-5
V["Q1333"] = "**Holds.** %.1f and %.1f electron charges with the tied part 1, %.1f and %.1f with 1.39. That is at most %s per cent of the room of 240 waves." % (*jit, pc(max(jit) / 480, 1))

# everyday units, for the tied part 1.39
d, GEV = q["spacing, m"], 1.602176634e-10                    # joules in one GeV
hop = tc.HOP / d / tv.speeds()[B]                            # GeV
grow = [one[k]["store over store at rest, just before the first ceiling"] for k in ALL]
tenth = [one[k]["the books' charge is within a tenth up to, share of the ceiling"] for k in ALL]
E1 = unit[1] * edge[B, "mix"]["ceiling in the cage"] / 2
Ec, Ef = edge[B, "mix"]["energy up to there, hops"], one[B]["known mix, 15 waves a side: energy to fill, hops"]
hole = d * 299792458. ** 4 / (2 * 6.6743e-11)
r = np.array([x[:-2] for x in cage[B, "mix"]["rows"]])
clamp = tv.PER_FAMILY * float(np.interp(1.25 * edge[B, "mix"]["ceiling in the cage"], r[:, 0], r[:, -1]))
slow = []
for k in ROWS:                                               # by head: coil and store at nine tenths of the ceiling
    v = .9 * one[k][HOPS[0]]
    s = np.interp(v, gate[k]["volts"], gate[k]["stiffness at a turn of 5 degrees, over that at rest"])
    c = np.interp(v, one[k]["volts"], one[k]["store"]) / one[k]["store"][0]
    slow.append((math.sqrt(s / c), 1 / math.sqrt(s * c)))
gap = []
for k in ALL:                                                # energy in, summed over the charge, against energy stored, by the filled levels
    v, c, e = (np.array(one[k][x]) for x in ("volts", "charge", "cost"))
    paid = np.append(0, np.cumsum((v[1:] + v[:-1]) / 2 * np.diff(c)))
    use = (v > 1) & (v < 40)
    gap.append(np.abs(paid[use] / (e + v * c)[use] - 1).max())
block = max(check[k]["largest difference, hops"] for k in ROWS)
turn = max(abs(a - b) for k in ROWS for w in ("a quarter", "half a") for a, b in zip(turned[k]["cost of %s turn, block" % w], turned[k]["cost of %s turn, endless net" % w]))
three = max(abs(x / one[k]["store at rest, charges a hop"] - 1) for k in ROWS for x in (soft[k]["store with all others at nought, charges a hop"], edge[k, "one"]["store in the cage, charges a hop"] * edge[k, "one"]["voltage of a small charge in the cage over that with all others at nought"]))
cold = max(abs(same[k]["35/10/12/0"]["ceiling"] / size[k]["35"]["ceiling"] - 1) for k in ROWS)
assert cold < 1e-4 and max(gap) < .003
base = [one[k]["known mix, 15 waves a side: store at rest, electron charges a hop"] for k in ROWS]
self_q = [one[k]["known mix, 15 waves a side: electron charges at the first ceiling"] for k in ROWS]
snap = [x / tv.speeds()[k] for k in ROWS for x in (edge[k, "one"]["ceiling in the cage"], edge[k, "one"][FAR]["ceiling"])]
F = dict(clock=clock, one_lo=pc(min(unit + wide_u), 1), one_hi=pc(max(unit + wide_u), 1), bend="%.0f to %.0f" % (1e5 * min(bend), 1e5 * max(bend)), miss_lo=pc(min(off)), miss_hi=pc(max(off)), q_all="%.0f" % wide_q[1], q_cage="%.0f" % count[1], q_all_A="%.0f" % wide_q[0], q_cage_A="%.0f" % count[0],
         q_self="%.0f" % self_q[1], channels="%.0f" % (inverse / 2), fill_J=power(Ef * hop * GEV), hole=power(hole / (Ef * hop * GEV), 0), rest_B="%.1f" % base[1], rest_A="%.1f" % base[0], q_clamp="%.0f" % clamp, left_lo=pc(min(left), 1), left_hi=pc(max(left), 1),
         tenth_lo="%.1f" % min(tenth), tenth_hi="%.1f" % max(tenth), grow_lo="%.1f" % min(grow), grow_hi="%.1f" % max(grow), d=power(d), hop=power(hop), volt_lo=power(edge[B, "mix"][FAR]["ceiling"] * hop * 1e9), volt_hi=power(edge[B, "mix"]["ceiling in the cage"] * hop * 1e9),
         volt_books=power(tc.HOP / d * 1e9), ways=pc(max(ways), 1), gate_A=pc(rise[0]), gate_B=pc(rise[1]), speed_A="%.2f" % slow[0][0], ohms_A="%.2f" % slow[0][1], speed_B="%.2f" % slow[1][0], ohms_B="%.2f" % slow[1][1], turned=power(turn, 0), jit_lo="%.0f" % min(jit), jit_hi="%.0f" % max(jit),
         e1=power(E1 * hop), e1J="%.0f" % (E1 * hop * GEV), ec=power(Ec * hop), ecJ=power(Ec * hop * GEV), ef=power(Ef * hop), ledger=pc(max(gap), 1), e1w=power(E1 * hop / 5.1099895e-4), snap_lo="%.1f" % min(snap), snap_hi="%.1f" % max(snap), block=power(block, 0), three=pc(three, 2))
assert 1 < wide_q[1] / (inverse / 2) < count[1] / (inverse / 2) < 1.6 and 3.9 < Ef * hop * GEV / 34e6 < 4.3 and min(flat) > .295 and max(flat) < .655 and 4e14 < edge[B, "mix"][FAR]["ceiling"] * hop < 5.5e14
F["table"] = "\n".join(["| | one voxel, all others held | one voxel, the 34 nearest neutral | one voxel, every other one neutral, rough | all voxels alike, up and down in turn |", "|---|---|---|---|---|",
    "| store at rest, charges a hop for one wave | %.3f | %.3f | %.3f | %.3f |" % (one[B]["store at rest, charges a hop"], edge[B, "one"]["store in the cage, charges a hop"], soft[B]["store with every other voxel neutral"], every[B]["store at rest"]),
    "| ceiling, in hops | %.2f | %.2f | %.1f | none |" % (one[B][HOPS[0]], edge[B, "one"]["ceiling in the cage"], edge[B, "one"][FAR]["ceiling"]),
    "| electron charges there, 15 waves a side | %.0f | %.0f | about %.0f | none |" % (self_q[1], count[1], wide_q[1]),
    "| the store before that | grows %.1f times | grows | grows | grows %.1f times |" % (grow[1], most[1]),
    "| and then | jumps | jumps | jumps | falls smoothly |"])

pre = "".join(open(os.path.join(HERE, "..", "..", f)).read() for f in os.listdir(os.path.join(HERE, "..", "..")) if f.startswith("2026-12-25_what-happens-when-charge-is-pushed") and f.endswith("_prereg.md"))
lines = re.findall(r'^- (Q13\d\d): ("[^"]*")', pre, re.M)
assert [n for n, _ in lines] == ["Q%d" % n for n in range(1324, 1334)] and set(V) == {n for n, _ in lines}
F["lines"] = "\n".join("- Frozen (%s): %s %s" % (n, words, V[n]) for n, words in lines)
text = open(os.path.join(HERE, "tr_note3_template.txt")).read()
for k, v in F.items():
    text = text.replace("{{%s}}" % k, v)
missing = re.findall(r"\{\{.*?\}\}", text)
assert not missing, missing
open(target, "w").write(text)
print(json.dumps({k: v for k, v in F.items() if k not in ("lines", "table")}, indent=0))
print(F["table"])
print(F["lines"])
