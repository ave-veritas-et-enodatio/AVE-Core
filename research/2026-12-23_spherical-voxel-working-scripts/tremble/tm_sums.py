"""Adds up the half quanta from the runs of the other scripts: what the shaking does to the valley, to a neck, to the electron and to
light, and what offset it leaves. Lines Q538 to Q542, and two checks.

A count of N means the N slowest waves for each voxel, over all phases. "Surface out" brings every sum back to the surface of the
level film. The trend uses a count without an edge: each wave is weighed by exp(-(rate over a top rate)^3), at a fixed number so
counted, and scaled so that evenly spaced rates give what a sharp count gives.

The rates themselves are not kept here: five megabytes, and each run takes from seconds to a few minutes. The runs that are read:
    tm_shake.py ripples 20 4 <share> 240 voxels      share 0.0, 0.025, 0.05, 0.1 and the first three with a minus sign
    tm_shake.py ripples 20 4 <share> 240 both, none  share 0.0, 0.025, 0.05, 0.1
    tm_shake.py ripples 14 6 <share> 100 voxels, and 14 4 <share> 500 voxels      share 0.0, 0.05, -0.05, 0.1, -0.1
    tm_shake.py necks 14 4 100 voxels, 20 4 100 voxels, 14 4 100 both
    tm_waves.py light, sea <grid> 4 <share> 90       grid 14 and 20, share 0.0, 0.05, 0.1
    tm_shapes.py modes <grid> 83 voxels, both, none and draws <grid> 40 voxels 10. 60 541      grid 14 and 20
    tm_offset.py bend <grid> 4 voxels 240 <part> <of>, bend <grid> 0 voxels 100, stiff <grid> voxels      grid 14, 20 (and 28 for the first)
    tm_offset.py bend 20 0 both 100, bend 20 0 none 100

Usage: tm_sums.py <folder with those runs> <out>"""
import glob, json, math, os, sys
import numpy as np
from scipy.optimize import brentq

FOLDER = sys.argv[1]


def load(head):
    """Rates by phase, how often each phase counts, and the film's surface for each voxel."""
    runs = [json.load(open(f)) for f in glob.glob(os.path.join(FOLDER, head + "*.json"))]
    assert runs, head
    rows = sum([r["rows"] for r in runs], [])
    times = np.array([r["times"] for r in rows], float)
    return np.sqrt(np.clip([r["squares"] for r in rows], 0, None)), times / times.sum(), runs[0]["surface"]


def sharp(w, times, N):
    """Half the sum of the N slowest rates for each voxel; a repeat holds two voxels."""
    edge = w[:, -1].min()
    t = np.repeat(times[:, None], w.shape[1], 1).ravel(); w = w.ravel(); o = np.argsort(w); w, t = w[o], t[o]
    c = np.cumsum(t); n = int(np.searchsorted(c, 2 * N))
    assert w[n] < edge, "more rates are needed"
    return ((w[:n] * t[:n]).sum() + w[n] * (2 * N - c[n - 1])) / 4


def weights(w, times, N, p=3):
    F = lambda top: np.exp(-(w / top) ** p) * times[:, None]
    return F(brentq(lambda top: F(top).sum() - 2 * N, 1, w.max()))


def edgeless(w, times, N, p=3):
    zero, one = math.gamma(1 / p) / p, math.gamma(2 / p) / p
    return (w * weights(w, times, N, p)).sum() / 4 * zero ** 2 / (2 * one)


def logs(w, times, N):
    """The sum of the logarithms of the rates, which is what heat works on."""
    return (np.log(np.clip(w, 1e-9, None)) * weights(w, times, N)).sum() / 2


def valley(name, held, count, numbers, power=1.):
    """The change of a sum with the share, over its square, averaged over the two sides, surface out."""
    level = load(name % "0.0" + held)
    out = {}
    for off in ("0.025", "0.05", "0.1"):
        try:
            sides = [load(name % off + held)]
        except AssertionError:
            continue
        try:
            sides.append(load(name % ("-" + off) + held))
        except AssertionError:                                             # the covering is the same both ways round
            pass
        out[off] = []
        for N in numbers:
            start = count(level[0], level[1], N)
            each = [count(w, t, N) + N * math.log(a / level[2]) if count is logs else count(w, t, N) * (a / level[2]) ** power for w, t, a in sides]
            out[off].append((sum(each) / len(each) - start) / float(off) ** 2)
    return out


def line(numbers, values):
    slope, start = np.polyfit(numbers, values, 1)                          # and how far the values scatter round the line
    return {"for each further ripple": float(slope), "at nought": float(start), "scatter": float((np.array(values) - slope * numbers - start).std())}


out = {}
few = [10, 15, 20, 25, 30, 35, 40, 50, 60]
out["sharp count, voxels held, grid 20: counts"] = few
out["sharp count, voxels held, grid 20: over x^2"] = valley("ripples_20_4_%s_240_", "voxels", sharp, few)
out["sharp count, voxels held, grid 14, finer phases: over x^2, counts to 40"] = valley("ripples_14_6_%s_100_", "voxels", sharp, few[:7])
out["sharp count, voxels held, grid 14, coarser phases: over x^2, counts to 40"] = valley("ripples_14_4_%s_500_", "voxels", sharp, few[:7])
fine = np.arange(8, 60.1, .5)
for off, v in valley("ripples_20_4_%s_240_", "voxels", sharp, fine).items():
    out["straight line through the sharp counts from 8 to 60, off by " + off] = line(fine, v)
    out["sharp counts from 8 to 60 in steps of a half, off by " + off] = [round(q, 2) for q in v]
steps = np.array([10, 15, 20, 25, 30, 35, 40.])
for held in ("voxels", "none", "both"):
    v = valley("ripples_20_4_%s_240_", held, edgeless, steps)
    out["count without an edge, grid 20, held: " + held] = {"counts": steps.tolist(), "over x^2": v, "straight lines": {k: line(steps, q) for k, q in v.items()}}
v = valley("ripples_14_4_%s_500_", "voxels", edgeless, steps[:5])
out["count without an edge, grid 14, voxels held"] = {"counts": steps[:5].tolist(), "over x^2": v}
warm = np.array([10, 14, 20, 28, 40.])
out["warm film: loss for each factor of e in the number of ripples, published 5.66"] = {
    held: {k: float(-np.polyfit(np.log(warm), q, 1)[0]) for k, q in valley("ripples_20_4_%s_240_", held, logs, warm).items()} for held in ("voxels", "none")}
for kind, sign in (("light", 1), ("sea", -2)):
    for grid in (14, 20):
        v = valley("waves_" + kind + "_" + str(grid) + "_4_%s_90", "", sharp, few[:7], .5)
        out[kind + ", grid %d: counts, over x^2" % grid] = [few[:7], {k: [sign * q for q in w] for k, w in v.items()}]


def one(name):
    return json.load(open(os.path.join(FOLDER, name + ".json")))


for held in ("voxels", "both", "none"):
    out["slowest ripple at any phase, grid 20, held: " + held] = float(load("ripples_20_4_0.0_240_" + held)[0].min())

# the swing of a neck, over R and over the root of the stillness
for name in ("14_4_100_voxels", "20_4_100_voxels", "14_4_100_both"):
    d = one("necks_" + name); t = np.array([r["times"] for r in d["rows"]], float); t /= t.sum()
    w = np.sqrt([r["squares"] for r in d["rows"]]); path = np.array([r["path squared over twice the rate"] for r in d["rows"]]); row = {}
    for N in (10, 20, 30, 40):
        o = np.argsort(w.ravel()); c = np.cumsum(np.repeat(t[:, None], w.shape[1], 1).ravel()[o]); n = int(np.searchsorted(c, 2 * N))
        assert w.ravel()[o][n] < w[:, -1].min()
        row[str(N)] = float(np.sqrt((path * t[:, None]).ravel()[o][:n].sum()))
    out["swing of a neck, over R, times the root of the stillness: " + name] = row

# what each ripple at rest does, over the stillness: surface, average bend, electron's level, electron's speed squared, light's carrying
direct = {}
for grid in (14, 20):
    for held in ("voxels", "both", "none"):
        d = one("shapes_modes_%d_83_%s" % (grid, held)); level = np.array(d["level"], float); rows = d["rows"]
        rate, size = np.sqrt([r["square"] for r in rows]), np.array([r["size"] for r in rows])
        up, down = (np.array([r[k] for r in rows], float) for k in ("up", "down"))
        second = np.cumsum((up + down - 2 * level) / 2 / size[:, None] ** 2 / (2 * rate)[:, None], 0)
        first = np.cumsum(((up - down) / 2 / size[:, None] / np.sqrt(2 * rate)[:, None]) ** 2, 0)
        direct[grid, held] = second
        at = lambda N, i: float(second[2 * N - 1, i])
        out["ripples alike in every repeat, grid %d, held: %s" % (grid, held)] = {
            "level film: surface, bend, electron's level, its overlap, its speed squared, light's carrying, share": level.tolist(),
            "surface gained, over itself": {str(N): at(N, 0) / level[0] for N in (10, 20, 30, 40)},
            "electron's speed lost, over itself": {str(N): -at(N, 4) / level[4] / 2 for N in (10, 20, 30, 40)},
            "light's speed lost, over itself": {str(N): at(N, 5) / level[5] / 2 for N in (10, 20, 30, 40)},
            "average bend and electron's level left over": {str(N): [at(N, 1), at(N, 2)] for N in (10, 20, 30, 40)},
            "spread of the electron's level, of the bend, of the share, times the root of the stillness": {str(N): [float(first[2 * N - 1, i] ** .5) for i in (2, 1, 6)] for N in (10, 20, 40)}}
        slope = lambda i, f: f * (at(40, i) - at(10, i)) / 30 / level[i]
        out["for each further ripple between 10 and 40 a voxel, grid %d, held: %s" % (grid, held)] = {"surface": slope(0, 1), "electron's speed lost": slope(4, -.5), "light's speed lost": slope(5, .5)}

# shapes drawn from the shaking
weight = 4.98e-16                                                          # the electron's own, at a spacing of 5e-28 m, in v/R
for grid in (14, 20):
    d = one("shapes_draws_%d_40_voxels_10._60_541" % grid); up, down = (np.array([r[k] for r in d["rows"]], float) for k in ("up", "down")); n = len(up)
    lev, avg = up[:, 2], up[:, 1]; both = (up[:, 2] + down[:, 2]) / 2
    out["shapes drawn at a stillness of 10, grid %d" % grid] = {
        "drawn": n, "root mean square move, R": float(np.mean([r["root mean square move"] for r in d["rows"]])), "mean level": float(lev.mean()), "its standard error": float(lev.std(ddof=1) / n ** .5),
        "spread": float(lev.std(ddof=1)), "spread over the electron's own weight": float(lev.std(ddof=1) / weight), "level less bend, root mean square over the spread": float(((lev - avg) ** 2).mean() ** .5 / lev.std(ddof=1)),
        "half the sum of a shape and its opposite, mean and standard error": [float(both.mean()), float(both.std(ddof=1) / n ** .5)]}


# the offset left when only the voxels are held, over the stillness (added after the lines were fixed)
def pushed(name):
    runs = [json.load(open(f)) for f in sorted(glob.glob(os.path.join(FOLDER, "offset_" + name + "*.json")))]
    t = np.array(sum([r.get("times", [1]) for r in runs], []), float); r = runs[0]
    return [np.array(sum([q[k]["rates"] for q in runs], [])) for k in ("+1", "-1")], t / t.sum(), (r["+1"]["bend"] - r["-1"]["bend"]) / 2 / r["share"], r["share"], r.get("surface")


def slopes(name, count, N):
    w, t, turn, share, surface = pushed(name)
    return (count(w[0], t, N) - count(w[1], t, N)) / 2 / share, turn, surface


for grid in (14, 20):
    surface = out["ripples alike in every repeat, grid %d, held: voxels" % grid]["level film: surface, bend, electron's level, its overlap, its speed squared, light's carrying, share"][0]
    rows = {}
    for N in (15, 20, 25, 30, 35, 40):
        a, turn, _ = slopes("bend_%d_0_voxels" % grid, sharp, N); b, stiff, _ = slopes("stiff_%d_voxels" % grid, sharp, N)
        rows[str(N)] = [-a / (4 * turn * surface), float(direct[grid, "voxels"][2 * N - 1, 1]) - b / (4 * stiff * surface)]
    out["average bend left over, ripples alike in every repeat, grid %d: first way, second way" % grid] = rows
out["the same with both sides held, and with neither"] = [slopes("bend_20_0_" + h, sharp, 20)[0] for h in ("both", "none")]
for grid in (14, 20, 28):
    rows = {}
    for N in (10, 20, 30, 40):
        rows[str(N)] = [-a / (4 * turn * surface) for a, turn, surface in (slopes("bend_%d_4_voxels_240" % grid, c, N) for c in (sharp, edgeless))]
    out["average bend left over, all phases, grid %d: sharp count, count without an edge" % grid] = rows
v = {}
for off in ("0.025", "0.05"):
    up, down = (load("ripples_20_4_%s%s_240_voxels" % (sign, off)) for sign in ("", "-"))
    v[off] = {str(N): (edgeless(up[0], up[1], N) - edgeless(down[0], down[1], N)) / 2 / float(off) for N in (10, 20, 30, 40)}
out["slope of the half quanta with the share, stiff films, voxels held, all phases"] = v
json.dump(out, open(sys.argv[2], "w"), indent=1)
print(len(out), "entries written")
