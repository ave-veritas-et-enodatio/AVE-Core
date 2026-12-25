"""The bias twisted round a point, without the weak force's own field (Q1606, Q1607).

Three numbers: the bias points outward everywhere and passes through nought at the middle, P(r) alone. Four numbers: it keeps to its level or
dips, and turns through half a turn from the middle outward, S = level x cos F, P = level x sin F, F from pi to nought.
"""
import sys

import numpy as np

from le_lib import save
from le_sector import bisect, grid_levels, meet, outer_straight, outer_twisted

PART = sys.argv[1]                  # three, four or plain, so that the parts can run side by side
rng = np.random.default_rng(20261225)
N = 200
out = {}

if PART == "three":
    # three numbers, 200 shapes at random: anything at all inside, one far out
    size = 10 ** rng.uniform(-1.3, 0.7, N)
    amp, phase = rng.uniform(-2, 2, (N, 4)), rng.uniform(0, 2 * np.pi, (N, 4))


    def three(r):
        core = np.exp(-(r / size) ** 2)
        wild = sum(amp[:, k] * np.cos((k + 1) * r / size + phase[:, k]) for k in range(4))
        return 0.0, (1 - core) + core * wild


    eps = 1e-5
    r_out = 40.0
    ends = [meet(np.full(N, w), three, outer_twisted(np.full(N, w)), 1e-5, 1.0, r_out) for w in (-eps, eps)]
    crossed = int(np.sum(np.sign(ends[0]) != np.sign(ends[1])))
    other = 0
    scan = np.linspace(-0.98, 0.98, 50)
    signs = np.array([np.sign(meet(np.full(N, w), three, outer_twisted(np.full(N, w)), 1e-5, 1.0, r_out, steps=700)) for w in scan])
    changes = (np.diff(signs, axis=0) != 0).sum(axis=0)
    exact = []
    for k in range(6):
        one = lambda r, k=k: (0.0, 1 - np.exp(-(r / size[k]) ** 2) + np.exp(-(r / size[k]) ** 2) * sum(amp[k, m] * np.cos((m + 1) * r / size[k] + phase[k, m]) for m in range(4)))
        lev, mid, left = grid_levels(one, 30.0, 6000)
        pick = np.argmax(mid - 10 * abs(lev))
        exact.append([float(lev[pick]), float(mid[pick]), float(left[pick])])
    out = {
        "shapes": N, "shapes whose rate lies within 1e-5 of nought": crossed,
        "shapes by number of trapped rates between -0.98 and 0.98": {str(k): int(v) for k, v in zip(*np.unique(changes, return_counts=True))},
        "six of them on a grid: rate, share of the wave in the inner half, share of the left half": exact}

if PART == "three":
    # a twist with no size of its own: the bias points outward at full level from the middle on. Closed: 1 - 1/n^2 is the square of the rate
    lev, mid, left = grid_levels(lambda r: (0.0, np.ones_like(r)), 120.0, 9000, count=14, near=0.0)
    ups = sorted({round(float(v), 4) for v, m in zip(lev, mid) if v > -1e-3 and m > 0.9})[:4]
    out["a twist with no size of its own: rates on the grid, closed sqrt(1 - 1/n^2)"] = [ups, [float(np.sqrt(1 - 1 / n ** 2)) for n in (1, 2, 3, 4)]]
    del out["shapes by number of trapped rates between -0.98 and 0.98"]
    out["shapes with more trapped waves besides, at -0.98 to 0.98"] = int(np.sum(changes > 1))

if PART == "four":
    # four numbers: random shapes, each at sizes over four decades
    kinds = 3
    share = rng.dirichlet(np.ones(kinds), N)
    wide, steep, dip = rng.uniform(0.3, 3.0, (N, kinds)), rng.uniform(1.5, 6.0, (N, kinds)), rng.uniform(0, 1, N) * (rng.random(N) < 0.5)


    def turn(r):
        return np.pi * sum(share[:, k] / (1 + (r / wide[:, k]) ** steep[:, k]) for k in range(kinds))


    half = bisect(lambda x: turn(x) - np.pi / 2, np.full(N, 1e-3), np.full(N, 1e3), 60)     # radius of a quarter turn


    def four(scale):
        def shape(r):
            u = r / scale * half                         # the quarter turn sits at r = scale
            level = 1 - dip * np.exp(-(r / scale) ** 2)
            F = turn(u)
            return level * np.cos(F), level * np.sin(F)
        return shape


    def seen(w, scale):
        w = np.broadcast_to(np.asarray(w, float), np.shape(scale))
        far = np.maximum(60.0, 25 * scale)
        return meet(w, four(scale), outer_straight(w, far), 1e-4 * np.minimum(scale, 1), np.minimum(np.maximum(scale, 0.3), 3.0), far, steps=700)


    scales = np.geomspace(0.01, 100, 41)
    sig = np.sign(seen(0.0, np.repeat(scales[:, None], N, axis=1)))
    cross = (np.diff(sig, axis=0) != 0)
    count = cross.sum(axis=0)
    first = np.argmax(cross, axis=0)
    good = count == 1
    ask = np.array([-0.01, 0.0, 0.01])[:, None] * np.ones(N)
    spots = bisect(lambda x: seen(ask, x), np.tile(scales[np.maximum(first - 1, 0)], (3, 1)), np.tile(scales[np.minimum(first + 2, 40)], (3, 1)), 24)
    at = dict(zip((-0.01, 0.0, 0.01), spots))
    window = np.abs(np.log(at[0.01] / at[-0.01])) / np.log(1e4)
    out = {
        "shapes": N, "shapes by number of sizes, over four decades, at which the rate is nought": {str(k): int(v) for k, v in zip(*np.unique(count, return_counts=True))},
        "that size in own lengths: least, middle, largest": [float(v) for v in (at[0.0][good].min(), np.median(at[0.0][good]), at[0.0][good].max())],
        "share of the four decades within a hundredth of nought: mean, largest": [float(window[good].mean()), float(window[good].max())],
    "shapes with that size over 2.5; of these the ones whose bias keeps its level": [int((at[0.0] > 2.5).sum()), int(((at[0.0] > 2.5) & (dip == 0)).sum())],
    "that size for shapes that keep their level: least, middle, largest": [float(v) for v in (at[0.0][dip == 0].min(), np.median(at[0.0][dip == 0]), at[0.0][dip == 0].max())]}

if PART == "plain":
    # one plain shape F = 2 atan(R^2/r^2), its rate by size, two ways
    plain = lambda scale: (lambda r: (np.cos(2 * np.arctan((scale / r) ** 2)), np.sin(2 * np.arctan((scale / r) ** 2))))
    curve_sizes = np.geomspace(0.3, 6, 27)


    def plain_seen(w):
        far = 400.0
        return meet(w, plain(curve_sizes), outer_straight(w, far), 1e-4, np.minimum(np.maximum(curve_sizes, 0.3), 3.0), far, steps=700)


    edges = np.linspace(-0.9995, 0.9995, 80)
    table = np.sign(plain_seen(np.repeat(edges[:, None], 27, axis=1)))
    rate = []
    for k in range(27):
        spots = np.nonzero(np.diff(table[:, k]))[0]
        rate.append([float(edges[i]) for i in spots])
    lo = np.array([v[0] if v else np.nan for v in rate])
    fine = bisect(plain_seen, np.where(np.isnan(lo), -0.9995, lo), np.where(np.isnan(lo), 0.9995, lo + edges[1] - edges[0]), 20)
    fine = np.where(np.isnan(lo), np.nan, fine)
    tried = np.array([0.6, 0.9, 1.2, 2.0])
    met = bisect(lambda w: meet(w, plain(tried), outer_straight(w, 200.0), 1e-4, np.maximum(tried, 0.3), 200.0, 1200), np.full(4, -0.9995), np.full(4, 0.9995), 30)
    second = {}
    for s, own in zip(tried, met):
        lev, mid, left = grid_levels(plain(s), 40.0, 5000, count=6)
        second["%.1f" % s] = {"grid": [float(l) for l, m in zip(lev, mid) if m > 0.9][:3], "meeting": float(own)}
    nought = bisect(lambda x: meet(np.zeros(1), plain(x), outer_straight(np.zeros(1), 200.0), 1e-4, 1.0, 200.0, 1200), [1.0], [2.0], 24)
    out = {
        "size": [float(v) for v in curve_sizes], "rate": [None if np.isnan(v) else float(v) for v in fine], "levels found per size": [len(v) for v in rate], "size at which the rate is nought": float(nought[0]), "second way": second}
save("twist_" + PART, out)
