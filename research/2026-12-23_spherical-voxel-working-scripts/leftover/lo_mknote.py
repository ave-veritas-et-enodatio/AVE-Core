"""Fills the result note of the step on the left-over halves from the saved outputs in this folder, and refuses if any fixed line's verdict no longer follows from them.
Usage: lo_mknote.py <folder of outputs> <repository root> <clock> <prereg> <commit> <what a second run showed, a text file> <out>"""
import glob, json, os, re, sys

F, root, clock, prereg, commit, twice, out = sys.argv[1:8]
HERE = os.path.dirname(os.path.abspath(__file__))
J = lambda n: json.load(open(os.path.join(F, n + ".json"), encoding="utf-8"))
A, B, C = -0.0965, 0.0111, 0.00029                                                                  # the strengths that were carried over and used
USED = "%s_%s_%s" % (A, B, C)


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
    return ("$%s\\times10^{%d}$" % (a, int(b))) if float(a) != 1 or n else "$10^{%d}$" % int(b)


minus = lambda t: t.replace("-", "−")
fix = lambda x, n: minus("%.*f" % (n, x))
comma = "{:,}".format

# ---------------------------------------------------------------- Q488
play, blk = J("play"), J("block")
assert play["voxels"] == 128 and play["rings of six"] == 256 and play["crossings"] == 200000 and play["times a ring's sign was found changed"] == 0 and play["all rings at the end as at the start"]
assert play["which sets of ports have a table"] == {k: len(k) % 2 == 0 for k in play["which sets of ports have a table"]} and len(play["which sets of ports have a table"]) == 16
kinds = [blk["%d charges" % n] for n in (1, 2, 3)]
H, W = "change of a sign under H, an energy at random for every way to stand", "the same with a strength at random for every single crossing"
assert max(max(k[H], k[W]) for k in kinds) < 1e-12 and max(max(k["largest mean of a left-over half"], k["largest matrix element of a left-over half between states of the same signs"]) for k in kinds) < 1e-9
assert min(k["change of a sign with a drift of 0.1"] for k in kinds) > .05
moved = play["rings changed after so many moves of a pointer by itself"]

# ---------------------------------------------------------------- Q489, Q490
rows, ends = [], {}
for L, each in ((3, 3), (4, 3), (5, 2)):
    rows.append([2 * L ** 3] + [J("%s_%d_%s_%d" % (kind, L, way, each))[key] for kind, key in (("sum", "a"), ("sum", "b"), ("ring", "c")) for way in ("eoo", "ooo")])


def carried(ys):
    """The endless net by a parabola in one over the number of voxels."""
    import numpy as np
    x = 1 / np.array([r[0] for r in rows], float)
    return float(np.linalg.solve(np.column_stack([x ** 0, x, x ** 2]), ys)[0])


endless = [carried([r[i] for r in rows]) for i in range(1, 7)]
everyone = rows + [[None] + endless]
q489 = all(5e-5 < r[i] < 2e-3 for r in everyone for i in (5, 6))
q490 = all(-.6 < r[i] < -.03 and .003 < r[i + 2] < .3 and r[i + 2] < abs(r[i]) for r in everyone for i in (1, 2))
assert q489 and q490
assert max(abs(endless[i] / x - 1) for i, x in ((0, A), (1, A), (2, B), (3, B), (4, C), (5, C))) < .012

# ---------------------------------------------------------------- Q491
joined = J("joined_%s_%s" % (A, B))
up, down = joined["grip above zero"], joined["grip below zero"]
X, CORNER = ("X1", "X2", "X3"), ("L1", "L2", "L3", "L4")
for d in (up, down):
    o = {k: v[0] for k, v in d["order"].items()}
    assert max(o, key=o.get) in X and max(o[k] for k in X) - min(o[k] for k in X) < 1e-3
ratio = lambda d: max(d["order"][k][0] for k in X) / d["order"]["no wave"][0]
net = lambda d: (max(d["order"][k][0] for k in X) - 1 / 16) / (d["order"]["no wave"][0] - 1 / 16)
assert 1.5 < ratio(up) < 2 < ratio(down) and up["largest ratio found for one state of the level"] < 2
plain = J("plain_%s_%s" % (A, B))
lead, twist = plain["layers"] / plain["no wave"] - 1, plain["lowest wave"] / plain["layers"] - 1
assert plain["no wave"] > plain["corner waves"] > plain["layers"] > plain["lowest wave"]

# ---------------------------------------------------------------- Q492
leaks = {s: J("leak_%s_%d" % (USED, s)) for s in (1, -1)}
limit = {s: d["falls through one half at"] for s, d in leaks.items()}
assert all(.015 < x < .2 for x in limit.values())
crossing = {s: (C / abs(d["energy of a contact"])) ** .5 for s, d in ((1, up), (-1, down))}
signs = J("signs")
assert len(signs["rings"]) == 32 and len({r[0] for r in signs["rings"]}) == 1 and signs["largest commutator of two rings"] < 1e-12 and max(abs(x + 32) for x in signs["lowest level if all rings want plus, and minus"]) < 1e-6

# ---------------------------------------------------------------- Q493
big, small, tiny = J("check_both_4_0.2_0.1"), J("check_both_1_0.2_0.1"), J("check_both_1_0.05_0.025")
assert big["its share of the spread"] < .1 and J("check_whole_4_0.2_0.1")["off by at most"] < 1e-6
fall = small["largest difference, means set equal"] / tiny["largest difference, means set equal"]
strong = J("check_both_1_-0.8_0.06")
assert strong["its share of the spread"] < .02 < strong["share if worked to second order only"] < .05

# ---------------------------------------------------------------- Q494
light, heavy, couple = J("electron_3_4.4_3"), J("electron_3_4.8_3"), J("check_pair_4.4")
rest = max(max(abs(d["second order in the drift"]["k"]), d["second order in the drift"]["largest part of any kind"]) for d in (light, heavy))
assert rest < 1e-9 and max(abs(v) for v in couple["second order"].values()) < 1e-12 < 1e-4 < abs(couple["third order"]["join along the same axis"])
k3 = sorted(abs(d["third order in the drift"]["k"]) for d in (light, heavy))
kg = sorted(abs(d["third order, drift once and grip twice"]["k"]) for d in (light, heavy))
larger = J("electron_4_4.8_2_drift")["third order in the drift"]["k"]

# ---------------------------------------------------------------- Q495
heat = J("heat")
least, wide = heat["at the spacing of the fixed line"], heat["at the most that four ports allow"]
assert 4e-4 < least["least grip in hops"] < 3e-3 and heat["c"] == C
assert all(4e-4 < heat[k]["least grip in hops"] < 3e-3 for k in ("if they may hold as much as light itself", "if they may hold a millionth"))
assert 50 < least["K in MeV"] < wide["K in MeV"] < 60 and wide["least grip in hops"] < least["least grip in hops"]
wrong = heat["cost of a turned contact in GeV at the most that four ports allow, for grips of"]["0.001"]
second = J("second")
assert max(second[k]["largest difference between the two ways"] for k in ("ring", "join")) < 1e-9
here, there = J("sum_3_eee_2_store4.4_swap1.5"), J("sum_3p1_eee_2_store4.4_swap1.5")
assert max(abs(here[k] - there[k]) for k in "ab") < 1e-11

V = {
    "Q488": "**Holds.** No ring changed. In the whole matrices all signs go together with the matrix, and a left-over half has no mean in any direction, to the last digit. With a drift the signs do change.",
    "Q489": "**Holds.** $c$ is %s to %s $\\times10^{-4}$ on 54 to 250 voxels, and %s carried over to the endless net." % (fix(1e4 * min(r[i] for r in rows for i in (5, 6)), 2), fix(1e4 * max(r[i] for r in rows for i in (5, 6)), 2), fix(1e4 * C, 1)),
    "Q490": "**Holds.** $a = %s$ and $b = +%s$, carried over to the endless net." % (fix(A, 3).replace("−", "-"), fix(B, 3)),
    "Q491": "**Fails in part.** The strongest order is at the waves X for both signs, and for a grip below zero it is %s times the order without a wave. For a grip above zero it is only %s times (section 4)." % (fix(ratio(down), 1), fix(ratio(up), 1)),
    "Q492": "**Holds.** At %s of the grip if it is above zero, and at %s if it is below." % (fix(limit[1], 3), fix(limit[-1], 3)),
    "Q493": "**Holds.** To %s per cent of their spread." % fix(100 * big["its share of the spread"], 1),
    "Q494": "**Fails.** It is zero to this order, and I had overlooked why (section 4).",
    "Q495": "**Holds.** At least %s hop." % sci(least["least grip in hops"], 1),
}
fz = []
for x in open(os.path.join(root, prereg), encoding="utf-8").read().split("\n"):
    q = re.match(r'^- (Q\d+): "(.*)"\s*$', x)
    if q:
        fz.append('- Frozen (%s): "%s" %s' % (q.group(1), q.group(2), V.pop(q.group(1))))
assert len(fz) == 8 and not V

POINTER = one("2026-12-25_half-a-unit-can-come-from-whole-ones*_result.md")
LIVING = "research/2026-12-23_spherical-voxel-effort_WHERE-IT-STANDS.md"
src = [tuple(x.split("|", 1)) for x in open(os.path.join(HERE, "lo_quotes.txt"), encoding="utf-8").read().strip().split("\n")]
src = [({"TEST": prereg, "9CJ": POINTER, "LIVING": LIVING}[f], q) for f, q in src]
table = J("table")
order = lambda d: " | ".join(fix(x, 3) for x in (d["order"]["no wave"][0], d["order"]["X1"][0], d["order"]["L1"][0]))
size = lambda r: " | ".join([fix(r[1], 4), fix(r[2], 4), "+" + fix(r[3], 4), "+" + fix(r[4], 4), sci(r[5], 2), sci(r[6], 2)])
close = next(x for x in heat["other spacings"] if x["spacing in m"] == 1.616e-35)
hold = {"CLOCK": clock, "PREREG": prereg, "COMMIT": commit, "FROZEN": "\n".join(fz), "LEAKLOW": fix(min(limit.values()), 3), "LEAKHIGH": fix(max(limit.values()), 3), "LEAKP": fix(limit[1], 3), "LEAKM": fix(limit[-1], 3),
        "CROSSP": fix(crossing[1], 3), "CROSSM": fix(crossing[-1], 3), "RATIOP": fix(ratio(up), 1), "RATIOM": fix(ratio(down), 1), "RATIOPNET": fix(net(up), 1), "RATIOONE": fix(up["largest ratio found for one state of the level"], 1),
        "SIGNTABLE": "\n".join("| %s number of charges | %s |" % (w, " | ".join("plus" if s > 0 else "minus" for s in table["ports 1 and 2"][w])) for w in ("even", "odd")),
        "CROSSINGS": comma(play["crossings"]), "RINGS": str(play["rings of six"]), "DRIFT10": str(moved["10"]), "DRIFT100": str(moved["100"]),
        "SIZES": "\n".join("| %d | %s |" % (r[0], size(r)) for r in rows), "ENDLESS": size([None] + endless), "A": fix(A, 4).replace("−", "-"), "B": fix(B, 4), "C": fix(1e4 * C, 1),
        "ORDERS": "| grip above zero | %s |\n| grip below zero | %s |" % (order(up), order(down)), "HALFSTATES": comma(2 ** 16), "CLASSLEAD": "%.0f" % (100 * lead), "CLASSTWIST": "%.0f" % (100 * twist),
        "JOINWIDE": sci(wide["least cost of a turned contact in GeV"] / wide["hop in GeV"]), "JOINPLANCK": sci(close["least cost of a turned contact in GeV"] / close["hop in GeV"]),
        "K3": "%.0f to %.0f" % tuple(k3), "K3BIG": "on 128 voxels %.0f" % abs(larger), "KG": "%.2f to %.2f" % tuple(kg),
        "KMEV": "%.0f" % wide["K in MeV"], "TURNED": "%.1f" % wide["least cost of a turned contact in GeV"], "GMIN": sci(least["least grip in hops"], 1), "GWIDE": sci(wide["least grip in hops"]), "WRONG": "%.0f" % wrong,
        "BIGSTATES": comma(J("check_whole_4_0.2_0.1")["states"]), "SPREAD": fix(big["spread of the 16 levels"], 2), "SHARE": fix(100 * big["its share of the spread"], 1), "SHARE1": fix(100 * small["its share of the spread"], 1), "FALL": "%.0f" % fall, "STRONG": fix(100 * strong["its share of the spread"], 1), "STRONGTWO": fix(100 * strong["share if worked to second order only"], 1),
        "SECONDSTATES": comma(second["states of the charges"]), "SECONDCHAINS": str(second["ring"]["chains"] + second["join"]["chains"]), "TWICE": open(twice, encoding="utf-8").read().strip(),
        "SOURCES": "\n".join('- `%s`:%d: "%s"' % (f, find(f, q), q) for f, q in src)}
t = open(os.path.join(HERE, "lo_note_template.txt"), encoding="utf-8").read()
for k, v in hold.items():
    assert "<<%s>>" % k in t, k
    t = t.replace("<<%s>>" % k, v)
assert "<<" not in t, re.findall("<<[A-Z0-9]+>>", t)
assert "—" not in t, "a long dash"
open(out, "w", encoding="utf-8").write(t)
print("written", len(t.split("\n")), "lines;", {k: v for k, v in hold.items() if k not in ("FROZEN", "SOURCES", "PREREG", "SIZES", "SIGNTABLE")})
