"""The list's fourth entry: N lanes a side at each port for each known kind, all at the voxel's own level, and nothing of the line's own.

A row of N places on each side of the boundary holds 2 N waves of every kind. For a charge of one it puts on light's line, at the voxel's level,
  2 N a + c - 5 / (9 pi),
a: the load of one wave of an endless row (out/tool.json and out/tied.json, worked here), c: what the row's two ends and the light wave there add (taken from
../ohms/out/ceiling.json), and the last term the usual rule's offset for a light wave in open space. Whole families load the three lines alike, so each line has
three times that at the voxel. Carried down to 91.19 GeV by the known particles alone, in second order, with the rule of tr_count.py.

Also: how much traffic there is at the voxel, against the marks at which a line freezes. Q1304's mark and the second way, and the published count of quarks.

Writes out/lanes.json."""
import json, math, os, sys

import numpy as np
from scipy.optimize import minimize_scalar

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [HERE]
import tr_count as tc                                        # noqa: E402

read = lambda *name: json.load(open(os.path.join(HERE, *name)))
OPEN = 5 / (9 * math.pi)
SIDES = ("electric", "magnetic")

tool, tied, ohms = read("out", "tool.json"), read("out", "tied.json"), read("..", "ohms", "out", "ceiling.json")
LOADS = {"tied part 1": (dict(zip(SIDES, tool["endless row, edge"]["long light"])), ohms["ends"]),
         "tied part 1.39": (dict(zip(SIDES, tied["load of one wave, electric and magnetic"])), ohms["one setting changed"]["tied 1.4"]["ends"])}


def put(N, side, how):
    """One over a strength at the voxel's level, for N lanes a side."""
    a, c = LOADS[how]
    return 3 * (2 * N * a[side] + c[side] - OPEN)


def full(y, side, how):
    a, c = LOADS[how]
    return (y / 3 + OPEN - c[side]) / (2 * a[side])


def down(y, level):
    """From one common value at the voxel's level to 91.19 GeV, known particles only."""
    return tc.carry(0, tc.LOW * 1.01, level, 2, y)


def score(y, level):
    e = tc.miss(down(y, level), 2)
    return float(abs(e).max()), e.tolist()


def main():
    out = {"load of one wave": {h: v[0] for h, v in LOADS.items()}}
    for size, d in tc.SIZES.items():
        level = tc.HOP / d
        y = tc.KNOWN[2](math.log(level))[:3]
        r = {"lanes a side that fill": {h: {s: dict(zip(tc.NAMES + ("light",), [full(v, s, h) for v in y] + [full(tc.lights(y) * 3 / 8, s, h)])) for s in SIDES} for h in LOADS}}
        # the best common value, and the best whole number of lanes on the magnetic side
        ys = np.linspace(20, 60, 401)
        m = [score(v, level)[0] for v in ys]
        r["least miss with any common value"] = {"miss": min(m), "one over the strength at the voxel": float(ys[int(np.argmin(m))])}
        for h in LOADS:
            got = {N: score(put(N, "magnetic", h), level) for N in range(8, 21)}
            N = min(got, key=lambda n: got[n][0])
            r["best whole number, " + h] = {"lanes a side": N, "miss": got[N][0], "errors": dict(zip(tc.NAMES, got[N][1]))}
        out[size] = r
    # the voxel's size left free as well: for each whole number a coarse look over the levels, then closer
    best = {}
    for h in LOADS:
        table = {}
        for N in range(12, 20):
            f = lambda x, N=N: score(put(N, "magnetic", h), math.exp(x))[0]
            xs = np.linspace(math.log(1e13), math.log(1.2e19), 15)
            x = xs[int(np.argmin([f(v) for v in xs]))]
            r = minimize_scalar(f, bounds=(max(x - 1, xs[0]), min(x + 1, xs[-1])), method="bounded", options=dict(xatol=1e-3))
            m, e = score(put(N, "magnetic", h), math.exp(r.x))
            table[N] = {"miss": m, "spacing, m": float(tc.HOP / math.exp(r.x)), "errors": dict(zip(tc.NAMES, e))}
        N = min(table, key=lambda n: table[n]["miss"])
        best[h] = {"lanes a side": N, **table[N], "whole numbers within 10 per cent": [n for n in table if table[n]["miss"] < .10], "each": table}
    out["size left free"] = best
    # traffic at the voxel, in waves of unit charge, against the marks
    mark = read("out", "mark.json")
    row, row_tied = mark["waves at the mark"]["row"], read("out", "least_tied.json")["a wave of the endless row"]["waves of unit charge at the mark"]
    second = mark["jitter at the freezing point, time without steps"] / mark["the mark fixed beforehand"]
    marks = {"tied part 1": {"as fixed": row, "worked alike": row / second}, "tied part 1.39": {"as fixed": row_tied, "worked alike": row_tied / second}}
    out["waves of unit charge at the mark"] = marks
    out["known kinds, one light wave each"] = 8.
    out["pairs needed for the mark"] = {k: (v - 8) / (16 / 3) for k, v in marks["tied part 1"].items()}
    out["pairs needed for 52 kinds of quark"] = (52 - 6) / 4
    out["lanes a side needed for the mark"] = {h: {k: v / 16 for k, v in m.items()} for h, m in marks.items()}
    out["lanes a side needed for 52 kinds of quark"] = 52 / 12
    out["waves of unit charge with 15 lanes a side"] = 16 * 15
    json.dump(out, open(os.path.join(HERE, "out", "lanes.json"), "w"), indent=1)
    print(json.dumps(out, indent=1))


if __name__ == "__main__":
    main()
