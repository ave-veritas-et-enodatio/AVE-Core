"""The figures of the result note, worked from the saved outputs. Every verdict on a fixed line is an assert here. Usage: oc_figures.py <repository root>"""
import json, math, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
load = lambda name: json.load(open(os.path.join(HERE, name + ".json")))
WAVE, APART, SIZE = "common wave", "of it, between voxels that do not touch", "its mean square over its square mean"


def way(name, key=WAVE):
    """How far the loads' common wave has come at every p/t: 0 without plain crossing, 1 without turning."""
    d = load(name)
    top = next(r for r in d["rows"] if r["p"] == "alone")
    rows = sorted((r for r in d["rows"] if r["p"] != "alone"), key=lambda r: r["p"])
    base = {WAVE: d["p next to nothing: " + WAVE], APART: 0.0, SIZE: rows[0][SIZE] + (rows[0][SIZE] - rows[1][SIZE]) * rows[0]["p"] / (rows[1]["p"] - rows[0]["p"])}[key]
    return [0.0] + [r["p"] for r in rows], [0.0] + [(r[key] - base) / (top[key] - base) for r in rows]


def half(name, key=WAVE):
    p, w = way(name, key)
    k = next(i for i, x in enumerate(w) if x > 0.5)
    return p[k - 1] + (p[k] - p[k - 1]) * (0.5 - w[k - 1]) / (w[k] - w[k - 1])


def values(root):
    n, lev, own, un, plain, pub, walk, whole = (load(k) for k in ("net", "levels", "own", "uneven", "plain", "published", "walk", "whole"))
    f = lambda x, d=2: ("%%.%df" % d % x).replace("-", "−")
    ten = lambda x, d=0: "$%s10^{%d}$" % ("%.*f\\times" % (d, x / 10 ** math.floor(math.log10(x))) if d or round(x / 10 ** math.floor(math.log10(x))) > 1 else "", math.floor(math.log10(x)))
    # Q763
    worst = max(v["largest difference"] for v in lev.values()); assert len(lev) == 12 and {v["levels"] for v in lev.values()} == {4096, 6144} and worst < 1e-9
    # Q764
    one = n["one kind"]; rows = one["p, strength of the coat, level, low points"]; pc = one["sets in, found"]
    at_half = next(r[1] for r in rows if r[0] == 0.5); assert round(pc, 2) == .17 and abs(pc / one["sets in, formula"] - 1) < .01 and at_half > .5 and not one["more than one low point anywhere"] and one["largest step of the strength"] < .05
    # Q765
    best, rest = half("sixteen_best"), half("sixteen_rest"); steps, off = [], []
    for name, block in (("sixteen_best", "block of 16, best rings"), ("sixteen_rest", "block of 16, rings at rest")):
        p, w = way(name); steps += [b - a for a, b, q in zip(w, w[1:], p[1:]) if q <= 1]
        assert min(b - a for a, b in zip(w, w[1:])) > 0
        for r in load(name)["rows"]:
            if r["p"] != "alone" and r["p"] <= .5 and "%s, p = %g" % (block, r["p"]) in un:
                mean = un["%s, p = %g" % (block, r["p"])]["even state"]; off.append(r["level"] / 32 / mean - 1); assert off[-1] > 0        # averages give an upper bound
    assert .3 < rest < best < .8 and max(steps) < .25 and max(off) < .08
    # Q766
    sc = n["one kind, turns without a load"]; assert round(sc["formula"], 3) == .176 and 0 < sc["found"] / pc - 1 < .2
    # Q767: the thresholds by formula, found again by the search; and one half of one kind only, from starts drawn by chance
    mixed = [n["mixed rule"][str(N)] for N in range(1, 9)]
    assert [round(m["formula"], 2) for m in mixed[:6]] == [.17, .20, .25, .32, .44, .73] and round(mixed[6]["formula"], 1) == 2.1 and mixed[7]["formula"] is None and mixed[7]["found"] is None and all(abs(m["found"] / m["formula"] - 1) < .06 for m in mixed[:7])
    coats = [v for v in un.values() if v["strength on the voxels, least and most"][0] > .01]
    assert len(coats) >= 10 and all(v["least agreement of direction between voxels"] > 1 - 1e-6 and v["strength on the voxels, least and most"][1] - v["strength on the voxels, least and most"][0] < 1e-6 for v in coats)
    # Q768
    simple = [n["simple rule"][str(N)] for N in range(1, 5)]; second = n["simple rule, two kinds"]["second sets in"]
    assert [round(m["formula"], 2) for m in simple[:3]] == [.17, .27, .78] and round(simple[3]["formula"], 1) == 2.8 and second < 1
    # Q769
    miss = max(abs(v["difference"]) for v in own.values()); assert miss < 1e-9
    # Q770: fails under the mixed rule
    m8, s8 = [[half("eight_%d_%s" % (N, "simple" if N == 1 else rule)) for N in (1, 2, 3)] for rule in ("mixed", "simple")]
    assert m8[0] > m8[1] > m8[2] and s8[0] < s8[1] < s8[2] and s8[2] / s8[0] >= 1.5
    size = [half("eight_%d_%s" % (N, "simple" if N == 1 else "mixed"), SIZE) for N in (1, 2, 3)]; assert size[0] > max(size[1:])                # added after: by the other measure, too, one kind comes last
    grow = [m8[0], half("row_10_1"), half("row_12_1"), best]; assert grow == sorted(grow)
    ten_two = half("row_10_2")
    # Q771
    left = n["two kinds, mixed rule, p = 0.35"]; levels = left["where |g| = 0"]; assert max(levels[:3]) < 1e-9 and .3 < min(levels[3:]) and max(levels[3:]) < 2 and .3 < left["smallest over the net"][3] < 2
    # added after: nothing turns
    top = [r[WAVE] for r in plain]; assert [r["kinds"] for r in plain] == [1, 2, 3, 4] and all(abs(top[k] - top[0] - k) < .02 for k in range(4))
    share = [r["by averages: strength of the coat"] for r in plain]; assert share[3] < 1e-6
    by_mean = []                                                                                    # half-way by averages on the block of 8, where every speed is 2: cos = (t/p + N - 1/2)/3
    for r in plain[:3]:
        c = math.sqrt(1 - r["by averages: strength of the coat"] / 2); by_mean.append(1 / (3 * c - r["kinds"] + .5))
    # second ways
    assert abs(whole["lowest"] - whole["lowest ring pattern"]) < 1e-8 and abs(pub["found"] - .611) < 2e-3 and abs(pub["found "] - .554) < 2e-3
    grids = walk["grid, F, <1/|g|>"]; assert abs(grids[-1][1] - n["F"]) < 1e-5 and grids[0][2] < grids[1][2] < grids[2][2] < n["<1/|g|>"] and n["<1/|g|>"] - grids[2][2] < .005
    c, F = n["<1/|g|>"], n["F"]; alone = [1 / (F ** (2 * N - 2) * (16 * F * c - 4 * F * F)) for N in (2, 3)]; assert [round(x, 2) for x in alone] == [.87, 4.30]
    return {"PC": f(pc), "STRENGTH HALF": f(at_half), "HALF 16": f(best), "HALF 16 REST": f(rest), "HALF 16 FAR": f(half("sixteen_best", APART)), "STEP 16": f(max(steps)), "LEVEL 16": f(100 * max(off), 0), "LEVELS": ten(worst), "SC": f(sc["found"], 3), "SC OVER": f(100 * (sc["found"] / pc - 1), 0),
            "SECOND": "$%s\\,t$" % f(second), "OWN": ten(miss), "MIXED": "%s, %s and %s" % tuple(map(f, m8)), "SIMPLE": "%s, %s and %s" % tuple(map(f, s8)), "SIMPLE RATIO": f(s8[2] / s8[0]), "GAP": f(left["smallest over the net"][3]),
            "ONSETS": " | ".join([f(m["formula"]) for m in mixed[:6]] + [f(mixed[6]["formula"], 1), "none"]), "EXACT 8": " | ".join(map(f, m8)), "MEAN 8": " | ".join([f(by_mean[0]), f(by_mean[1], 1), f(by_mean[2], 1)]),
            "EIGHT": "%s against %s" % (f(n["mixed rule, eight kinds"]["8<1/|g|>"]), f(n["mixed rule, eight kinds"]["17F"])), "PLAIN MOST": "four", "PLAIN MEAN": "%s, %s, %s and nothing" % tuple(map(f, share[:3])),
            "GROW": "%s to %s, %s and %s" % tuple(map(f, grow)), "TEN ONE": f(half("row_10_1")), "TEN TWO": f(ten_two), "SIZE": "%s, %s and %s" % tuple(map(f, size)), "SHEETS": "11.7", "FLAT": f(pub["found"]), "FLAT AXIS": f(pub["found "], 3), "WHOLE": "%.1f million" % (whole["states"] / 1e6)}


def more_sources(note):
    return [(note("2026-12-25_can-voxels-make-the-vacuums-coat*_prereg.md"), "this voxel cannot make the coat for a whole family."),
            (note("2026-12-25_the-electrons-two-halves-can-sit*_result.md"), "sheets between each half and the boundary | 11.7")]


if __name__ == "__main__":
    print(json.dumps(values(sys.argv[1]), indent=1, ensure_ascii=False))
