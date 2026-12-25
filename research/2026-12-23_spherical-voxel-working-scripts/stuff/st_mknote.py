"""Writes the result note of the step on what the vacuum's coat is made of (section 9HF). Every figure comes from out/*.json, every verdict is checked here before it is
written, and every source line is looked up in the file it is quoted from.

Usage: st_mknote.py HH:MMZ"""
import json, os, re, sys

from st_mkprereg import OUT as PREREG, QUOTES, ROOT, lines

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = ("research/2026-12-25_the-vacuums-coat-is-not-made-of-pairs-of-anything-known-nor-of-anything-that-fills-up-at-a-voxel-it-answers-like-a-plain-wave-or-a-slide-and-at-one-voxel-its-level-"
       "lies-176-db-under-its-own-noise_result.md")
J = lambda n: json.load(open(os.path.join(HERE, "out", n + ".json"), encoding="utf-8"))
P, G, X, A, C, U = J("pairs"), J("growth"), J("voxel"), J("arith"), J("check"), J("unknown")
MORE = [("2026-12-23_spherical-voxel-effort_WHERE-IT-STANDS.md", "break that surface of superconduction. To cause recirculation."),
        ("2026-12-23_spherical-voxel-effort_WHERE-IT-STANDS.md", "I think it’s actually the surface or the pores")]
AT = ("5e-28 m", "3.5e-29 m", "Planck length")
f = lambda x, n=2: ("%.*f" % (n, x)).replace("-", "−")
p10 = lambda x, n=1: "$%s\\times10^{%d}$" % ((lambda a, b: (a, int(b)))(*("%.*e" % (n, x)).split("e")))
three = lambda key, n=0: ", ".join(f(G[w][key], n) for w in AT[:2]) + " and " + f(G[AT[2]][key], n)
measured = 125.13

# ---- the verdicts, by the wording fixed beforehand
GAPS = ("0.01", "0.03", "0.1", "0.3", "1.0"); RING = "ripple over twice the gap, less 1"
exact = max(abs(P[k][q][RING]) for k in ("cubic, hands", "cubic, loads", "four-port, loads") for q in GAPS)
fourth = [P["four-port, hands"][q][RING] for q in ("-1.0", "-0.3", "-0.1", "-0.03")]
trim = [P[k + ": trim at 5e-28 m"]["top quark's weight"]["pull over threshold, less 1"] for k in ("cubic", "four-port")]
assert exact < 1e-11 and all(1e-20 < t < 1e-16 for t in trim)
assert min(fourth) > 1e-6 and all(isinstance(P["four-port, hands"][q][RING], str) for q in GAPS)                                   # the case that fails
half, tt = A["Q851"]["half the ripple, GeV"], A["Q851"]["twice the top quark, GeV"]
top, pair = G[AT[0]]["pairs of top quarks: top quark and ripple, GeV"]
assert half < 100.8 and round(half, 1) == 62.6 and round(tt) == 345 and 235 < top < 255 and 265 < pair < 295
share = {w: G[w]["share of the stiffness from the top quark"]["from the growth"] for w in AT}
assert .2 < share[AT[0]] < .4 and max(share.values()) < .45
push = {w: G[w]["self-push there"] for w in AT}; lin = {w: G[w]["ripple without self-push there, GeV"] for w in AT}
one = lambda d: [v for k, v in d.items() if "," not in k]                                                                        # one input moved at a time
assert all(-.012 < v < .004 for v in one(push[AT[0]])) and .004 < max(push[AT[0]].values()) < .0045 and .12 < G["self-push at 125 GeV"] < .14
assert 125 < lin[AT[0]]["as measured"] < 128 and 127 < lin[AT[2]]["as measured"] < 130 and min(lin[AT[0]].values()) < 125 and min(one(lin[AT[2]])) < 127
hard = "ripple with a boundless self-push there, one step deep, GeV"
move = max(abs(G[w][hard] - G[w][k]) for w in AT for k in ("the same with 2, one step deep", "with 2, two steps deep"))
assert 185 < G[AT[0]][hard] < 225 and all(G[w][hard] > 165 for w in AT) and move < 15
turn, single = X["a turn in four directions"], X["one unit and no second"]
coat = {w: X["the vacuum's coat: second unit over the first, less 1"][w] for w in AT}
assert 3 < turn["self-push"] < 30 and 3 < single["self-push"] < 60 and abs(turn["second unit over the first, less 1"] - 2 / 3) < 1e-9 and all(abs(v) < 1e-3 for w in AT for v in coat[w].values())
v0, v1 = X["at 5e-28 m"], X["at 3.5e-29 m"]
wide = C["width at which level and trembling are equal, with the ripple's weight, m"]
assert -185 < v0["in dB"] < -165 and 1e8 < wide / 5e-28 < 1e9 and 1e8 < v0["in voxels"] < 1e9 and v0["to blot out the level at one voxel, eV"] < 1000
q7 = A["Q857"]; scaled = [x for k in q7 if k.startswith("level 0.") for x in q7[k]["scaled ripple, TeV"]]; broad = [x for k in q7 if k.startswith("level 0.") for x in q7[k]["scaled width, TeV"]]
assert 1.1e-7 < q7["share of the W's weight squared"][0] < q7["share of the W's weight squared"][1] < 1.5e-7 and 1.0 < min(scaled) < max(scaled) < 1.6 and .5 < q7["its own height over width"] < 1.5
q8 = A["Q858"]; low, low2 = q8["level of the new push at least, GeV"], q8["if the answer cannot be over 1: limit at 95 per cent of what is left, GeV"]
assert 900 < low < 1200 and 800 < low2 < 900
q9 = A["Q859"]; sets = q9["scale of no self-push, power of ten"]; second = q9["second weak force weighs, GeV, at the lowest and the highest"]
assert 9.5 < sets["as measured"] < 12.5 and 12.5 < max(one(sets)) < 12.6 and min(one(sets)) > 9.5 and second[0] > 1e9 and q9["as measured over allowed"] > 100
need = C["top quark that a coat without a self-push asks for, GeV: strong push 0.1180, 0.1171, 0.1189"]
miss = C["ripple of a coat without a self-push, its uncertainty, and how many of them it is off: top quark 172.57 +- 0.29, and 172.1 +- 0.6"]
assert all(.25 < abs(x - need[w][0]) < .4 for w in AT for x in need[w][1:]) and all(.9 < m[1] < 1.6 for w in AT for m in miss[w])
# the rule of the test note, and the same for unknown parts with the top quark in the same coat
unknown, heavy = min(U["least ripple, GeV"].values()), min(U["least ripple with parts over 100.8 GeV"].values()); assert unknown > measured + 15 and heavy > 180
assert all(abs(v[k] - U[AT[0]][n][k]) < .15 for n, v in U["again with a solver, 5e-28 m"].items() for k in v)
allowed = lambda gev: abs(gev - measured) < 15
assert not any(allowed(G[w][hard]) or allowed(G[w]["pairs of top quarks: top quark and ripple, GeV"][1]) or allowed(tt) or allowed(1000 * min(scaled)) for w in AT) and all(allowed(lin[w]["as measured"]) for w in AT)
own = C["Q853: self-push at the three spacings: first way, by hand, by the quark lane's script"]
assert all(abs(own[w][1] / own[w][0] - 1) < 5e-9 and abs(own[w][2] / own[w][0] - 1) < 1e-4 for w in AT)

LINES = [
    "**Q850 fails in one of its four cases.** Loads on both nets and hands on the cubic net ring at twice the gap to better than 1 part in 100 billion. Hands on the four-port net do not: %s to %s per cent above it, or no balance at all (section 4). The clause on the threshold holds: %s and %s." % (f(100 * fourth[0], 1), f(100 * fourth[-1], 0), p10(trim[0]), p10(trim[1])),
    "**Q851 holds** (*arithmetic* in its first half). Parts of %s GeV against labelled ones excluded up to 100.8. Top quarks at %.0f, or with the known growth a top quark of %.0f and a ripple at %.0f. The line allowed 235 to 255 and 265 to 295." % (f(half, 1), tt, top, pair),
    "**Q852 holds.** The top quark's trembling makes %s, %s and %s per cent of the coat's stiffness for the three spacings. The line allowed 20 to 40 at the first and under 45 at all." % tuple(f(100 * share[w], 0) for w in AT),
    "**Q853 holds for the measured values.** The self-push at $5\\times10^{-28}$ m is %s, and %s to %s with one input moved at a time. With two moved at once it reaches %s, just over the line's 0.004. A coat with none rings at %s and, for the Planck length, at %s GeV. With a top quark of 171.5, one uncertainty under the lighter of its two measured weights, it is %s and %s, half a GeV under the line's ranges."
    % (f(push[AT[0]]["as measured"], 4), f(min(one(push[AT[0]])), 4), f(max(one(push[AT[0]])), 4), f(max(push[AT[0]].values()), 4), f(lin[AT[0]]["as measured"], 1), f(lin[AT[2]]["as measured"], 1), f(lin[AT[0]]["top 171.5"], 1), f(lin[AT[2]]["top 171.5"], 1)),
    "**Q854 holds.** %s GeV for the three spacings, where the line allowed 185 to 225 at the first and over 165 at all. A self-push of 2 instead of a boundless one moves it by %s at the most." % (three(hard, 1), f(move, 1)),
    "**Q855 holds.** %s for a voxel that turns, %s with room for one unit, 5/3 for the second unit of a turn (*arithmetic*). For the coat the second unit costs the same as the first to %s parts in 10,000 as measured, and to %s over all spreads. The line allowed 10." % (f(turn["self-push"], 1), f(single["self-push"], 1), f(1e4 * abs(coat[AT[0]]["as measured"]), 1), f(1e4 * max(abs(x) for x in coat[AT[0]].values()), 1)),
    "**Q856 holds.** %s dB, %.0f million voxels, %.0f eV. The line allowed 165 to 185 dB, 100 to 1,000 million voxels, and under 1,000 eV." % (f(-v0["in dB"], 0), wide / 5e-28 / 1e6, v0["to blot out the level at one voxel, eV"]),
    "**Q857 holds** (*arithmetic*). %s to %s of the W's weight squared, a ripple at %s to %s TeV, and %s to %s TeV broad." % (p10(q7["share of the W's weight squared"][0], 2), p10(q7["share of the W's weight squared"][1], 2), f(min(scaled)), f(max(scaled)), f(min(broad)), f(max(broad))),
    "**Q858 holds by the plain count,** two uncertainties below 1.035: over {:,.0f} GeV. A second count, which cuts off answers over 1, gives {:,.0f}, just under the line's 900.".format(low, low2),
    "**Q859 holds for the measured values.** The self-push vanishes at $10^{%s}$ GeV, and between $10^{%s}$ and $10^{%s}$ with one input moved at a time. That passes the line's upper end by a hair. The second weak force would weigh %s GeV, %s at the lower end, and %s with two inputs moved at once." % (f(sets["as measured"]), f(min(one(sets)), 1), f(max(one(sets))), p10(second[1]), p10(second[1] * 10 ** (min(one(sets)) - sets["as measured"])), p10(second[0]))]

quartic = C["ripple for a store with a quartic part on each voxel 5e-28 m apart, GeV: quartic part, second unit over the first, self-push, ripple"]
STORE = ["| a store that stiffens, %s | %s | %s | %s |" % (w, f(b, 3), f(c), f(d, 0)) for w, (a, b, c, d) in zip(("little", "more", "much"), quartic)]
limit = C["second unit over the first, less 1, for a ripple 15 GeV over the measured one at 5e-28 m"]
hand, big = C["Q854: from a self-push of 200, by hand, one step deep"], G["check: boundless self-push, 1e19 GeV, top quark 175 (published: 180 +- 4 +- 5)"]
bhl = G["check: pairs of top quarks at 1e19, 1e17, 1e15 GeV (published 218 and 239, 223 and 246, 229 and 256)"]
grips = C["Q852: the same measure for pulls squared of 1, 10 and 100 at the voxel's scale"]; blot = C["Q856: blotting the level out at one voxel: from the waves, and shape by shape with the edge at 8 and 12 contacts, and drawn out to no edge"]
e = C["at the electron's own length"]; assert 1.4e12 < e["level over it"] < 1.6e12 and 2.4e5 < e["trembling if the ripple had no weight, eV"] / e["trembling, eV"][0] < 2.5e5
ball = X["to blot out a ball: radius whose cost is the electron's rest energy, m"]; assert 520 < ball / 5e-28 < 540 and .9e12 < 1.973269804e-16 / ball / .51099895e-3 < 2e12

prereg = open(os.path.join(ROOT, PREREG), encoding="utf-8").read()
fixed = dict(re.findall(r'^- (Q\d+): "([^"]*)"$', prereg, re.M)); assert sorted(fixed) == ["Q%d" % n for n in range(850, 860)]
published = prereg.split("Published, looked up for this note:")[1].strip()
pairs3 = [G[w]["pairs of top quarks: top quark and ripple, GeV"][1] for w in AT]
fill = {"CLOCK": sys.argv[1], "PREREG": PREREG, "LINES": "\n".join("- " + x for x in LINES), "STORE": "\n".join(STORE), "SOURCES": lines(QUOTES + MORE), "PUBLISHED": published,
        "tt": f(tt, 0), "t0": f(pairs3[0], 0), "tp": f(pairs3[2], 0), "tp3": "%.0f, %.0f and %.0f" % tuple(pairs3), "half": f(half, 1), "u0": f(unknown, 0), "u1": f(heavy, 0),
        "b0": f(G[AT[0]][hard], 0), "bp": f(G[AT[2]][hard], 0), "b3": three(hard), "p0": f(lin[AT[0]]["as measured"], 1), "p3": "%.1f, %.1f and %.1f" % tuple(lin[w]["as measured"] for w in AT),
        "db": f(-v0["in dB"], 0), "db2": f(-v1["in dB"], 0), "vox": "%.0f" % round(wide / 5e-28 / 1e6, -1), "vox2": "{:,.0f}".format(round(wide / 3.5e-29 / 1e6, -2)), "eb": f(v0["to blot out the level at one voxel, eV"], 0), "eb2": f(v1["to blot out the level at one voxel, eV"], 0),
        "sh": f(100 * share[AT[0]], 0), "shf": f(share[AT[0]], 2), "tc0": "{:,.0f}".format(round(1000 * min(scaled), -1)), "tc1": "{:,.0f}".format(round(1000 * max(scaled), -1)),
        "SET": f(sets["as measured"], 1), "SETL": f(min(one(sets)), 1), "SETH": f(max(one(sets)), 1), "f0": "{:,.0f}".format(low), "f1": "{:,.0f}".format(low2), "fmax": "{:,.0f}".format(round(246.21964 * 1000 ** .5, -2)),
        "o3": "%.1f, %.1f and %.1f" % tuple(miss[w][0][2] for w in AT), "o3b": "%.1f, %.1f and %.1f" % tuple(miss[w][1][2] for w in AT),
        "w1": f(100 * fourth[0], 1), "w3": f(100 * fourth[1], 0), "w10": f(100 * fourth[2], 0), "w30": f(100 * fourth[3], 0), "trc": p10(trim[0]), "trf": p10(trim[1]), "r2": f(A["Q851"]["second ripple by Nambu's rule, GeV"], 0),
        "s1": f(single["self-push"], 1), "s2": f(turn["self-push"], 1), "rt": f(C["ripple for a turn in four directions and for one unit and no second, 5e-28 m, one step deep, GeV"][0], 0), "r1": f(C["ripple for a turn in four directions and for one unit and no second, 5e-28 m, one step deep, GeV"][1], 0),
        "lim": f(1 + limit, 4), "lims": f(C["self-push at the voxel for a ripple 15 GeV under and 15 GeV over the measured one"][AT[0]][1], 3),
        "co": f(1 + coat[AT[0]]["as measured"], 4), "col": f(1 + min(coat[AT[0]].values()), 4), "coh": f(1 + max(coat[AT[0]].values()), 4), "ls": f(push[AT[0]]["as measured"], 4), "lp": f(push[AT[2]]["as measured"], 3),
        "ls0": f(min(one(push[AT[0]])), 4), "ls1": f(max(one(push[AT[0]])), 4), "canc": "{:,.0f}".format(round(turn["self-push"] / abs(push[AT[0]]["as measured"]), -2)),
        "ball": p10(ball), "trim": p10(A["trim of a coat on the voxels"]["over what the top quark's trembling alone adds at 5e-28 m"]), "share0": p10(q7["share of the W's weight squared"][0]), "share1": p10(q7["share of the W's weight squared"][1]),
        "hi": f(q7["scaled over measured, height"], 0), "br": "{:,.0f}".format(round(q7["scaled over measured, width"], -5)), "len": p10(q9["length at which it would set in, m"]), "lenL": p10(1.973269804e-16 / 10 ** max(one(sets)), 0), "lenH": p10(1.973269804e-16 / 10 ** min(one(sets)), 0), "wr": p10(second[1]), "over": f(q9["as measured over allowed"], 0),
        "m3": "%.1f, %.1f and %.1f" % tuple(need[w][0] for w in AT), "h3": "%.1f, %.1f and %.1f" % tuple(hand[w] for w in AT), "c0": f(big["one step deep"], 0), "c1": f(big["from 2, two steps deep"], 0),
        "bhl": ", ".join("%.0f and %.0f" % tuple(x) for x in bhl), "z1": f(100 * grips["1.0"], 0), "z10": f(100 * grips["10.0"], 0), "z100": f(100 * grips["100.0"], 0), "x0": f(blot[0], 3), "x1": f(blot[3], 3)}

if __name__ == "__main__":
    assert len(os.path.basename(OUT).encode()) < 250, len(os.path.basename(OUT))
    t = open(os.path.join(HERE, "st_note_template.txt"), encoding="utf-8").read()
    places = set(re.findall(r"\{([A-Za-z_][A-Za-z_0-9]*)\}", t)); assert places == set(fill), places ^ set(fill)
    for k, v in fill.items():
        t = t.replace("{%s}" % k, v)
    assert "—" not in t and "→" not in t
    open(os.path.join(ROOT, OUT), "w", encoding="utf-8").write(t.rstrip("\n") + "\n")
    print(len(t.split("\n")), "lines", len(t.split()), "words", len(os.path.basename(OUT)), OUT)
