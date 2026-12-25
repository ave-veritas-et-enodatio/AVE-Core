"""Fills ck_exclusion_template.txt from the outputs of ck_exclusion.py and writes the correction note on the three steps on exclusion.
Usage: ck_exclusion_mknote.py <folder of the outputs> <repository root> <clock> <out>"""
import glob, json, os, re, sys

F, root, clock, out = sys.argv[1:]
HERE = os.path.dirname(os.path.abspath(__file__))
J = lambda n: json.load(open(os.path.join(F, n + ".json"), encoding="utf-8"))
minus = lambda t: t.replace("-", "−")
fix = lambda x, n=2: minus("%.*f" % (n, x))
signed = lambda x, n=2: minus("%+.*f" % (n, x))


def one(p):
    r = glob.glob(os.path.join(root, "research", p))
    assert len(r) == 1, (p, r)
    return os.path.relpath(r[0], root)


# voxels of another kind
p = {n: J("patch_%d" % n) for n in (6, 8, 10)}
star = J("patch_star")["charges 2"]
one_by_one = J("four")["what each further one costs, the best pair"]
assert all(p[n]["one does not"] > .3 and p[n]["none turns"] < -.5 for n in p) and p[6]["two that touch do not, least and most"][0] < 0 and p[10]["two that touch do not, least and most"][1] < 0 and min(one_by_one) > 0
V = {"STAR": fix(star["the voxel in the middle turns"] - star["it does not"]), "FOUR": "%s, %s, %s and %s" % tuple(fix(x) for x in one_by_one)}
for n in p:
    a, b = p[n]["two that touch do not, least and most"]
    V.update({"P%dA" % n: signed(p[n]["one does not"]), "P%dB" % n: signed(a), "P%dD" % n: signed(p[n]["none turns"])})
    if n == 6:
        V["P6C"] = signed(b)
    else:
        assert abs(a - b) < 1e-6

# no limit to the charges on a voxel, and the pair
for k, d in J("limit").items():
    if k != "seconds":
        v, n = re.findall(r"\d+", k)
        V["L" + v + n], V["E" + v + n] = fix(d["no limit, with the notch"]), "0" if abs(d["charges that exclude"]) < 1e-9 else fix(d["charges that exclude"])
pair = J("pair")
for n in (2, 3, 4):
    side = min(("largest difference from charges that exclude, signs that multiply to plus", "to minus"), key=lambda s: pair["%d charges, with the minus" % n][s])
    assert pair["%d charges, with the minus" % n][side] < 1e-12
    V["OWN%d" % n] = fix(pair["%d charges, without the minus" % n][side])

# the angle, blocks that can not show it, other fillings
share = {n: J("angle_" + n)["share of these states by angle"] for n in ("8", "8b", "8c", "8d", "10")}
assert all(min(share[n][str(d)] for d in range(90, 151, 10)) > .5 for n in share if n != "10") and min(share[n][d] for n in share for d in ("100", "140")) > .5
for n in ("8", "8b", "8c", "8d"):
    V["A" + n] = " | ".join(fix(share[n][d]) for d in ("85", "90", "100", "140", "150", "165"))
V["A10"] = "| a block of ten | | %s | |" % " | ".join(fix(share["10"][d]) for d in ("90", "100", "140", "150"))
V["TEN"] = "the share is %s at 90 degrees and %s at 150" % (fix(share["10"]["90"]), fix(share["10"]["150"]))
blind = J("blind")
key = "plain charges with the same signs from charges that exclude, over the better pairing of the halves"
assert max(d[key] for k, d in blind.items() if "block of 4" in k) < 1e-13 and max(d["largest difference from charges that exclude, the better half"] for k, d in blind.items() if "hands" in k) < 1e-13
six = [blind["block of 6 of section 9CG, %d charges" % n][key] for n in (2, 3, 4)]
V["SIXLOW"], V["SIXHIGH"] = fix(min(six)), fix(max(six))
fill = {float(k): v for k, v in J("filling")["energy for each voxel with half a turn through every ring of six, less that at rest, by charges for each voxel"].items()}
assert min(fill, key=fill.get) == .25 and all((v < 0) == (.2 <= k <= .35) for k, v in fill.items())
V["FILL"] = fix(-fill[.25], 3)

# light
tile = {}
for f in glob.glob(os.path.join(F, "step_*.json")):
    d = json.load(open(f))
    tile[d["swap"], d["voxels in a tile"]] = d
KEY, ALONE, MEAN = "what runs in step in the tile for each unit around it, strongest", "level of the tile alone, for one voxel", "lowest level if every voxel runs in step on its own, for one voxel"
swaps = [s for s in (.5, 1, 1.25, 1.5, 2, 2.5, 3, 3.5, 4, 6, 10)]
assert max(d[KEY] for (s, n), d in tile.items() if n == 4) < .986 and max(d[KEY] for (s, n), d in tile.items() if n == 2) < 1
V["SWAPS"], V["SWAPRULE"] = " | ".join("%g" % s for s in swaps), "---|" * len(swaps)
for n in (1, 2, 4):
    V["T%d" % n] = " | ".join(fix(tile[s, n][KEY]) if (s, n) in tile else "" for s in swaps)
for s, name in ((1.5, "15"), (2, "2"), (3, "3")):
    V["S" + name], V["N" + name] = fix(tile[s, 1][MEAN]), fix(tile[s, 4][ALONE])

# the closed block of four
b = J("block")
REST = "((1, 1, 1, 1), 1)"
for name, d in (("B", b["charges that exclude"]), ("O", b["charges that keep the voxel's own rule only"])):
    V[name + "REST"], V[name + "BEST"] = fix(d[REST], 3), fix(min(d.values()), 3)
V["GREST"] = fix((b["charges that keep the voxel's own rule only"][REST] - b["charges that exclude"][REST]) / 4)
V["GBEST"] = fix((min(b["charges that keep the voxel's own rule only"].values()) - min(b["charges that exclude"].values())) / 4)
first, climb = [], []
for name, way in (("X", "x"), ("Z", "z"), ("P", "a port")):
    d = b["charges that count plain, up and down along " + way]
    V[name + "REST"], V[name + "BEST"] = fix(d["signs alike"], 3), fix(d["best signs"], 3)
    first.append(min(d["first voxel with both rules, best signs"].values()) - d["best signs"])
    climb.append(d["all opened to 60 degrees"] - d["best signs"])
    V["F" + name], V["H" + name] = fix(first[-1]), fix(climb[-1])
assert min(first + climb) > 1
assert abs(min(b["charges that exclude"].values()) - b["charges that count plain, up and down along x"]["best signs"]) < 1e-6
V["FIRSTLOW"], V["FIRSTHIGH"], V["HILLLOW"], V["HILLHIGH"] = (fix(f(x), 1) for x in (first, climb) for f in (min, max))
chain = [d for k, d in J("chain").items() if k != "seconds"]
V["C1"], V["C2"] = (fix(sum(d[k] for d in chain) / 2) for k in ("the first gains", "the second gains"))
hill = [d["climb for one voxel"] for k, d in J("hill_port").items() if k != "seconds"]
assert len(hill) == 1 and .05 < hill[0] < .15
V["HILL"] = fix(hill[0])
rule = json.load(open(os.path.join(HERE, "..", "onekind", "rule_block.json")))
alone, neither = (min(v for k, v in rule.items() if k.startswith(w)) for w in ("turning, no own rule", "not turning, no own rule"))
V["TURNALONE"] = fix(neither - alone, 1)

miss = {k: d["miss"] for k, d in J("misses").items() if k != "seconds"}
assert [fix(miss[k], 3) for k in ("4_0.5_4", "4_1_4")] == ["0.012", "0.033"]
V["M2"], V["M35"] = fix(miss["4_2_4"], 3), fix(miss["3.5_1.5_4"], 3)

V.update(CLOCK=clock, NOTCH=one("2026-12-25_a-voxel-with-four-fixed-ports-and-half-a-unit*_result.md"), ONE=one("2026-12-25_one-kind-of-voxel-with*_result.md"), ITSELF=one("2026-12-25_on-this-voxel-exclusion*_result.md"))
t = open(os.path.join(HERE, "ck_exclusion_template.txt"), encoding="utf-8").read()
for k, v in V.items():
    assert "<<%s>>" % k in t, k
    t = t.replace("<<%s>>" % k, v)
assert "<<" not in t, re.findall("<<[A-Za-z0-9]+>>", t)
assert "—" not in t, "a long dash"
open(out, "w", encoding="utf-8").write(t)
print("written", len(t.split("\n")), "lines;", {k: v for k, v in V.items() if len(v) < 60})
