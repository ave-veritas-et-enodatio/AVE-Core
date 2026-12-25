"""Fills the result note on a large rotor without cogging from the saved numbers in out/, and stops if a verdict does not follow from them.
Usage: cg_mknote.py <repository root> <day> <clock> <test note> <its commit> <out> [file for the numbers]"""
import json, math, os, re, sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
root, day, clock, first_note, commit, out = sys.argv[1:7]
load = lambda name, folder="out": json.load(open(os.path.join(HERE, folder, name + ".json")))
V, R = {}, {"DAY": day, "CLOCK": clock, "FIRST": first_note, "COMMIT": commit}


def power(x, digits=1):
    e = math.floor(math.log10(x))
    m = f"{x / 10 ** e:.{digits}f}"
    if float(m) == 10:
        m, e = f"{1:.{digits}f}", e + 1
    return "$" + m + r"\times10^{%d}$" % e


two = lambda x: f"{float('%.2g' % x):,.0f}" if x >= 10 else "%.1f" % x
to = lambda v, f: f % min(v) if f % min(v) == f % max(v) else (f + " to " + f) % (min(v), max(v))
span = lambda v: two(min(v)) if two(min(v)) == two(max(v)) else f"{two(min(v))} to {two(max(v))}"
L, row, band = load("ledger"), load("row_12_12"), load("band", "../hidden/out")
smooth, thin = band["smooth, 2 (the lines)"], band["thin walls, 8"]
half = L["%.3f" % smooth["half the weight at KD/v"]]
KS, BOX = ["1.587", "3.175", "4.762", "6.350"], ["16_2", "16_4", "24_6", "24_8"]


def costs(share, n=10, top=60):
    """What a rotor of n numbers gives up, in L^2, to point one way with this share."""
    l = np.arange(top)
    c = np.sqrt((l[:-1] + 1) * (l[:-1] + n - 2) / ((2 * l[:-1] + n - 2) * (2 * l[:-1] + n)))
    C, D = np.diag(c, 1) + np.diag(c, -1), np.diag(l * (l + n - 2.))
    lo, hi = 0., 1e4
    for _ in range(80):
        h = (lo + hi) / 2
        u = np.linalg.eigh(D - h * C)[1][:, 0]
        lo, hi = (h, hi) if u @ C @ u < share else (lo, h)
    return float(u @ D @ u)


# Q962, Q963
p, reach = load("rest_partners")["found"], L["reach in ports"]
assert all(d["largest sum with partners whose spring is the full square"] < 1e-6 * d["spread of the filled levels"] and abs(d["spread with textbook partners"] / d["spread of the filled levels"] - 1) < 1e-9 and len(d["filled levels, hops a place"]) == 10 for d in p.values())
R["PARTNER"] = power(max(d["largest sum with partners whose spring is the full square"] for d in p.values()), 0)
V["Q962"] = "**Holds.** Ten chance arrangements differ by %s and %s of a hop a place on nets of 4 and 6 places a side, and with textbook partners by exactly as much. With partners of the full square at most %s of a hop is left." % (*("%.3f" % p[n]["spread of the filled levels"] for n in "46"), R["PARTNER"])
got = lambda cut, what: [v for k, d in reach.items() if k.startswith(f"steps cut off {cut}, grip") for w, v in d.items() if w.startswith(what)]
at, cell = {n: got("at once", f"levels at one energy, 1 part in {n} ") for n in (31, 150)}, lambda x: 4 / 3 * math.pi * x ** 3 * 2 / (16 / 3 / 3 ** .5)
R["R150"], R["R31"], R["RCARRY"], R["RCARRYF"] = to(at[150], "%.0f"), to(at[31], "%.0f"), to(got("at once", "waves carried"), "%.0f"), to(got("fading", "waves carried"), "%.0f")
R["R150B"], R["R150F"] = to([v for k, d in reach.items() if "box of 60" in k for w, v in d.items() if "in 150 " in w], "%.0f"), to(got("fading", "levels at one energy, 1 part in 150 "), "%.0f")
R["V150"], R["VCARRY"] = span([cell(x) for x in at[150]]), f"{float('%.1g' % np.mean([cell(x) for x in got('at once', 'waves carried')])):,.0f}"
R["R31LOW"], R["R150HIGH"] = "%.0f" % min(at[31]), "%.0f" % max(at[150])
assert min(at[150]) > 15 and R["VCARRY"] == "2,000" and R["RCARRY"] == "9 to 10"
V["Q963"] = f"**Fails, on the far side.** It takes {R['R150']} port lengths, {R['V150']} voxels. The lower number holds."
by = [d["by reach"] for d in load("rest_reach_72")["found"]["found"].values()]
pct = lambda v: to([100 * x for x in v], "%.0f" if min(v) >= .01 else "%.1f" if min(v) > 2e-3 else "%.2f") + " per cent" if min(v) >= 5e-4 else "under %s per cent" % ("%.1g" % (100 * max(v)))
rows = []
for r in ("2.01", "4.01", "8.01", "12.01", "16.01", "20.01", "24.01"):
    rest, turn = [x for d in by for x in d[r]["left of the pull at rest"]], [d[r]["left of the change in turning"] for d in by]
    rows.append(f"| {float(r):.0f} | {two(by[0][r]['voxels in reach'])} | {pct(rest)} | {pct(turn)} |")
    if r == "4.01":
        R["AT4"] = pct(rest)
R["REACH"] = "\n".join(rows)

# Q964
pace = half["first turn at most, full weights"]
xi = smooth["forgets over, K"]
assert pace < .1 and abs(load("row_20_8")["inertia a volume and two-part wave, a hop"] / row["inertia a volume and two-part wave, a hop"] - 1) < 2e-3 and abs(load("row_20_8")["g a volume and two-part wave"] / row["g a volume and two-part wave"] - 1) < 2e-3
R["PACE"], R["QUICKER"] = "%.2f" % pace, "%.0f" % (1 / xi / smooth["half the weight at KD/v"] / pace)
R["SHORT"] = "%.0f" % (100 * (1 - sum(row["share of the inertia by what the change costs, steps of 0.2 hop"][:10])))
V["Q964"] = f"**Fails in its number, and what it was for holds all the more.** In the row the first turn costs at most {pace:.3f} of the full weight, and not 0.1 to 0.5. So not only two rows of that table are out of reach there but all three."
R["RREST"], R["ROWF"], R["HALFBOX"], R["BOTH"] = two(half["pull at rest over the edge at that pace"]), "%.0f" % row["the row's pull in turning over the box's, same size in own lengths"], two(half["pull in turning over the edge, box"]), two(half["both, row"])
R["MATCH"] = R["RREST"]
empty = [L[f"empty space, cut at {c} full weights, half the weight"] for c in (3, 10)]
R["EMPTYPACE"], R["EMPTYREST"], R["EMPTYTURN"] = ("%.2f and %.2f" % tuple(d["first turn at most, full weights"] for d in empty), *(" and ".join(two(d[k]) for d in empty) for k in ("pull at rest over the edge at that pace", "pull in turning over the edge")))
assert all(d["pull at rest over the edge at that pace"] > 20 and d["pull in turning over the edge"] > 20 for d in empty)

# Q965 to Q967
sm, th = ([load(f"box_pairs_{b}_{s}") for b in BOX] for s in (2, 8))
r2, r8 = ([d["over the lock's edge"] for d in x] for x in (sm, th))
assert r2[0] > .4 and r2[1] > 2.6 and r2[2] > 9 and r2[3] > 20 and row["the row's pull in turning over the box's, same size in own lengths"] > 2.5 and r8[1] > .9 and r8[2] > 2.5
V["Q965"] = "**Fails. I was far too low.** In the box it is %s at 1.6, %s at 3.2, %s at 4.8 and %s at 6.3. In the row it is %s times that, and not at most 2.5." % (*map(two, r2), R["ROWF"])
V["Q966"] = "**Fails.** %s at 3.2 lengths and %s at 4.8." % (two(r8[1]), two(r8[2]))
low2, low8 = {float(k): v for k, v in smooth["lowest level by KD/v"].items()}, {float(k): v for k, v in thin["lowest level by KD/v"].items()}
low8[load("box_lowest_16_2_8")["K"]] = load("box_lowest_16_2_8")["mean"]
weigh = lambda t, k: t[min(t, key=lambda x: abs(x - float(k)))]
edge = math.exp(np.interp(0, np.log(r8), [math.log(d["K"]) for d in th]))
there = float(np.interp(edge, sorted(low8), [low8[k] for k in sorted(low8)]))
assert there < .15 and weigh(low2, 1.587) < .15 and r2[0] > 1
V["Q967"] = "**Fails for both.** With thin walls the edge lies at %.1f lengths, where they weigh %.2f. Smooth patches reach it below 1.6 lengths, where they weigh less than %.2f." % (edge, there, weigh(low2, 1.587))
R["TWOKINDS"] = f"{two(r2[1])} and {two(r8[1])}"
head = [a / b for a, b in zip(r2 + r8[1:3], (.16, 1.3, 4.4, 10, .3, .8))]
R["LOW"] = "some %.0f" % (10 * round(np.mean(head) / 10)); assert 15 < min(head) and max(head) < 26
R["SIZES"] = "\n".join(f"| {float(k):.1f} | {two(L[k]['voxels'])} | {weigh(low2, k):.2f} | **{two(a)}** | {two(L[k]['pull in turning over the edge, row'])} | {weigh(low8, k):.2f} | **{two(b)}** |" for k, a, b in zip(KS, r2, r8))
runs = {s: load(f"turn_16_4_{s}")["runs"] for s in (2, 8, 0)}
pick = lambda s, a, b, what="g": [r[what] for r in runs[s] if a <= r["M"] < b]
bins = ((0, .01), (.2, .4), (.5, .65), (.7, .9), (.99, 1.01))
assert all(len(pick(s, a, b)) == 3 for s in (2, 8) for a, b in bins)
R["AGREE"] = "\n".join("| %.1f | %s | %s | %s |" % (np.mean(pick(2, a, b, "M")), *("%.0f" % np.mean(pick(s, a, b)) for s in (2, 8)), "0" if b < .1 else "without bound" if a > .98 else two(np.mean([costs(m) for m in pick(2, a, b, "M")]))) for a, b in bins)
saved = lambda s: [(o["g"] - r["g"]) / costs(r["M"]) for o in runs[s] if o["M"] < .01 for r in runs[s] if r["draw"] == o["draw"] and .2 < r["M"] < .4]
R["SAVE"] = "%.0f" % (np.mean(pick(2, 0, .01)) - np.mean(pick(2, .2, .4)))
R["PAYS"] = "%.0f" % np.mean([costs(m) for m in pick(2, .2, .4, "M")])
R["SECOND"] = f"{two(np.mean(saved(2)))} and {two(np.mean(saved(8)))}"
assert 1.5 < min(saved(0)) and max(saved(0)) < 2.6 and round(np.mean(saved(0))) == 2      # "about twice what locks"
grains = {b: load(f"box_lowest_{b}_0")["lowest level over the grip"] for b in ("16_4", "24_6", "24_8", "24_12")}
R["GRAINW"], R["GRAINM"] = to(grains["16_4"], "%.2f"), "%.2f" % max(map(max, grains.values()))
R["FOLLOW"], R["NOFOLLOW"] = to([r["g"] for r in load("turn_16_4_2_follow")["runs"] if r["M"] < .01], "%.0f"), to(pick(2, 0, .01), "%.0f")
R["LOCAL"] = "%.0f" % max(100 * abs(r["g"] / r["local"] - 1) for b in BOX for s in (2, 8) if os.path.exists(os.path.join(HERE, "out", f"turn_{b}_{s}.json")) for r in load(f"turn_{b}_{s}")["runs"])
R["PAIRS"] = to([100 * d["share of the spread that pairs explain"] for d in sm + th], "%.0f")

# Q968, Q969
low = [load(f"box_lowest_{n}_4_2") for n in (16, 24, 32)]
assert all(len(d["lowest level over the grip"]) == 4 and abs(d["mean"] / low[0]["mean"] - 1) < .25 for d in low)
R["BOXES"] = "%.2f, %.2f and %.2f" % tuple(d["mean"] for d in low)
V["Q968"] = f"**Holds.** {R['BOXES']} of the full weight in boxes of 16, 24 and 32 hops."
j = load("box_jump_24_6_2")
like, by_chance = (j[k]["least size of the exponent"] for k in ("like ones", "chance ones"))
assert max(like) < 30 < min(by_chance)
R["JUMP"], R["JUMPC"] = f"{float('%.1g' % math.exp(min(like))):,.0f}", "%.0f" % min(by_chance)
V["Q969"] = "**Fails in its number.** The chance is at most $e^{-%.0f}$, 1 in %s, and not under $e^{-30}$. Its waves are left behind all the same." % (min(like), R["JUMP"])

# energies
R["PACES"] = "\n".join("| %s | %.3f | %s | %s | %s |" % (("**%.1f, half the weight**" if k not in KS else "%.1f") % float(k), d["first turn at most, full weights"], two(d["pull at rest over the edge at that pace"]), two(d["pull in turning over the edge, row"]), two(d["both, row"])) for k, d in sorted(((k, d) for k, d in L.items() if isinstance(d, dict) and "both, row" in d), key=lambda x: float(x[0])))
assert abs(half["pull at rest over the edge, first turn of one full weight"] - 31) < .1
R["HOLD"], R["HOLDG"], R["STEP"], R["FREE"] = "%.0f" % half["energy of turning, hops a patch, by chance"], power(half["energy of turning, hops a patch, by chance"] * L["hop, GeV"], 0), "%.1f" % half["in step"], power(half["set free by the lock, GeV a voxel"], 0)
R["FULL"], R["LONG"] = "%.2f" % row["full weight, hops"], "%.1f" % row["own length, ports"]

SHORT = {
    "Q962": "with all filled levels at one energy nobody is pulled. Textbook partners take nothing off the pull. Partners whose spring is the full square of the leftovers' steps take all of it, to 1 part in $10^6$, ten draws, steps to nearest neighbors only",
    "Q963": "the pull at rest falls under 1 part in 150 only if steps out to between 6 and 15 port lengths are kept, 500 to 9,000 voxels",
    "Q964": "with its waves along, and no inertia of its own, a rotor's first turn costs at most 0.1 to 0.5 of the full weight, for patches that leave half the weight. Two rows of section 9DR's table are out of reach",
    "Q965": "smooth patches: the pull in turning over the lock's edge is under 0.4 at 1.6 lengths, 0.6 to 2.6 at 3.2, 2 to 9 at 4.8, 5 to 20 at 6.3. In the row 0.4 to 2.5 times as much",
    "Q966": "thin walls: 0.1 to 0.9 at 3.2 lengths, 0.3 to 2.5 at 4.8, so that grains of 3.2 lengths stay free",
    "Q967": "where the pull in turning reaches the edge the leftovers still weigh at least 0.15 of their full weight, with both kinds of patch",
    "Q968": "at 3.2 lengths, smooth, the lowest level changes by less than a quarter from a box of 16 hops to 24 and 32",
    "Q969": "one smooth patch of 4.8 lengths turned at once by 90 degrees among like ones finds its waves in their new state with a chance under $e^{-30}$",
}
R["LINES"] = "\n".join(f"| {q} | {SHORT[q]} | {V[q]} |" for q in SHORT)
text = open(os.path.join(HERE, "cg_note_template.txt"), encoding="utf-8").read()
used = set(re.findall(r"@([A-Z0-9]+)@", text))
assert used <= set(R), used - set(R)
for k, v in R.items():
    text = text.replace(f"@{k}@", v)
assert not re.search(r"@[A-Z0-9]+@", text) and "—" not in text and "→" not in text
open(os.path.join(root, out), "w", encoding="utf-8").write(text)
if len(sys.argv) > 7:
    json.dump(R, open(sys.argv[7], "w"), indent=1)
print("written,", len(text.split()), "words; not used:", sorted(set(R) - used))
