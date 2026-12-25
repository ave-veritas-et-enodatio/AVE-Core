"""Draws what_loads_lights_line.png: light's 377 ohms as loads side by side, and its 68.5 channels counted from a standing electron down to the voxel.
Usage: tr_picture.py <out>      (needs matplotlib)

Down to 91 GeV the curve is drawn by the simple rule with each particle's threshold, the three light quarks at one common weight that makes it meet the
measured value there. From 91 GeV on by the second-order rule of tr_count.py, and for the entries of the list from the voxel's level up to 91 GeV, so
that what they miss at 91 GeV shows."""
import json, math, os, sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt                              # noqa: E402
import numpy as np                                           # noqa: E402
from scipy.integrate import solve_ivp                        # noqa: E402
from scipy.optimize import brentq                            # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [HERE]
import tr_count as tc                                        # noqa: E402
import tr_lanes as tl                                        # noqa: E402

INK, SOFT, GRID, WASH = "#191919", "#666666", "#e7e7e7", "#f3f3f1"
BLUE, ORANGE, AQUA = "#257de0", "#f47230", "#00b894"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 10})
count, lanes = (json.load(open(os.path.join(HERE, "out", n + ".json"))) for n in ("count", "lanes"))
length = lambda x: tc.HOP / np.exp(x)


def low():
    """Channels from rest to 91.19 GeV."""
    parts = [(510998.95e-9, 1.), (.1056584, 1.), (1.77693, 1.), (1.27, 4 / 3), (4.18, 1 / 3)]
    x = np.linspace(math.log(1e-4), math.log(tc.LOW), 400)
    f = lambda m, at: tc.REST - 2 / (3 * math.pi) * sum(q * np.maximum(at - math.log(w), 0) for w, q in parts + [(m, 2.)])
    m = brentq(lambda m: float(f(m, x[-1])) - tc.lights(tc.TARGET[2]), .001, 5.)
    return x, f(m, x) / 2


def path(k, weight, level, y):
    """Channels from the voxel's level down to 91.19 GeV, starting with one over the strengths y."""
    xs, ys = [], []
    for a, b, n in ((level, weight, k), (weight, tc.LOW, 0)):
        if a > b * 1.0001:
            f = lambda x, z, n=n: tc.slope(np.maximum(z, 1e-9), n, 2, 0. if n else float(tc.KNOWN[2](x)[3]) ** 2)
            s = solve_ivp(f, (math.log(a), math.log(b)), y, rtol=1e-8, atol=1e-10, method="LSODA", t_eval=np.linspace(math.log(a), math.log(b), 200))
            xs, ys, y = xs + list(s.t), ys + [tc.lights(v) / 2 for v in s.y.T], s.y[:, -1]
    return np.array(xs), np.array(ys)


def junction(ax, x, y, color):
    """A reverse-biased junction with its two plates, standing across the line."""
    ax.plot([x, x], [y + .55, y + 1.5], color=color, lw=2, solid_capstyle="round")
    ax.plot([x, x], [y - .55, y - 1.5], color=color, lw=2, solid_capstyle="round")
    ax.fill([x - .33, x + .33, x], [y - .55, y - .55, y + .08], color=color, lw=0)
    for s in (.12, .5):
        ax.plot([x - .36, x + .36], [y + s, y + s], color=color, lw=2.4, solid_capstyle="round")
    ax.plot([x, x], [y + .5, y + .6], color=color, lw=2)


fig = plt.figure(figsize=(12.6, 6.1), dpi=170)
left, ax = fig.add_axes([.02, .10, .37, .70]), fig.add_axes([.465, .125, .515, .675])

# the circuit
size = count["fill"]["3.5e-29 m"]
known = size["known particles, with the W"] / 2
heavy = size["one over light's strength at the voxel"] / 2
ohms = lambda n: format(25812.807 / n, ",.0f")
left.set_xlim(0, 10)
left.set_ylim(0, 10)
left.axis("off")
for y in (8.6, 4.4):
    left.plot([.9, 9.1], [y, y], color=INK, lw=2, solid_capstyle="round")
for y in (8.6, 4.4):
    left.plot([.9], [y], "o", color=INK, ms=7, mec="white", mew=1.4, zorder=5)
for x, color in ((5.3, INK), (8.3, BLUE)):
    left.plot([x, x], [8.6, 7.9], color=color, lw=2)
    left.plot([x, x], [4.4, 5.1], color=color, lw=2)
    junction(left, x, 6.5, color)
left.plot([2.5, 2.5], [8.6, 7.15], color="#bdbdbd", lw=1.6)
left.plot([2.5, 2.5], [4.4, 5.85], color="#bdbdbd", lw=1.6)
left.text(2.5, 6.5, "nothing", color=SOFT, fontsize=10, ha="center", va="center")
for x, name, first, second in ((2.5, "the line's own", "no coil,", "no capacitor"), (5.3, "known particles", ohms(known) + " ohms", "%.1f channels" % known), (8.3, "heavy waves,\nnot seen", ohms(heavy) + " ohms", "%.1f channels" % heavy)):
    left.text(x, 3.75, name, color=INK, fontsize=10, ha="center", va="top", linespacing=1.25, fontweight="bold")
    left.text(x, 2.45, first + "\n" + second, color=INK if x > 3 else SOFT, fontsize=10, ha="center", va="top", linespacing=1.35)
left.text(.55, 6.5, "377\nohms", color=INK, fontsize=11.5, ha="center", va="center", fontweight="bold", linespacing=1.2)
left.text(5.0, .62, "Each load works like a reverse-biased junction: a capacitor up to\nits pair voltage (electron: 1.022 MV), a conductor above it.", color=SOFT, fontsize=9.2, ha="center", va="center", linespacing=1.4)

# the count
x0, y0 = low()
x1 = np.linspace(math.log(tc.LOW), math.log(tc.HOP / tc.SIZES["Planck's length"]), 400)
y1 = np.array([tc.lights(tc.KNOWN[2](x)[:3]) / 2 for x in x1])
ax.axvspan(3e-12, tc.HOP / tc.LOW, color=WASH, lw=0, zorder=0)
ax.text(8e-16, 73.2, "measured", color=SOFT, fontsize=9.2, ha="center", va="center")
for d, words in ((3.5e-29, "$3.5\\times10^{-29}$ m,\nfour ports' most"), (tc.SIZES["Planck's length"], "Planck's\nlength")):
    ax.plot([d, d], [0, 69.5], color="#bdbdbd", lw=1, zorder=1)
    ax.text(d, 73.2, words, color=SOFT, fontsize=8.8, ha="center", va="center", linespacing=1.2)
ax.plot(np.concatenate([length(x0), length(x1)]), np.concatenate([y0, y1]), color=INK, lw=2.4, solid_capstyle="round", zorder=4)

free = lanes["size left free"]["tied part 1.39"]
N, d = free["lanes a side"], free["spacing, m"]
begin = tl.put(N, "magnetic", "tied part 1.39")
x, y = path(0, tc.LOW, tc.HOP / d, np.full(3, begin))
ax.plot(np.append([d], length(x)), np.append([0], y), color=BLUE, lw=2, solid_capstyle="round", solid_joinstyle="round", zorder=5)
ax.plot([d], [0], "o", color=BLUE, ms=8, mec="white", mew=1.6, zorder=6, clip_on=False)
at = {}
for n, color in ((3, ORANGE), (10, AQUA)):
    r = count["order 2"]["%d pairs" % n]["free"]
    x, y = path(2 * n, r["weight, GeV"], r["level, GeV"], np.full(3, .01))
    ax.plot(length(x), y, color=color, lw=2, solid_capstyle="round", zorder=5)
    ax.plot([r["spacing, m"]], [0], "o", color=color, ms=8, mec="white", mew=1.6, zorder=6, clip_on=False)
    at[n] = lambda h, x=x, y=y: float(length(np.interp(h, y[:200], x[:200])))
label = dict(color=INK, fontsize=9.6, va="center", linespacing=1.3)
line = dict(arrowstyle="-", color=SOFT, lw=.8, shrinkA=2, shrinkB=3)
ax.text(2.2e-35, 47.2, "known particles\nonly", ha="right", **label)
ax.annotate("%d waves side by side\nfor each known kind" % N, (d, 8), (3e-27, 8), ha="right", arrowprops=line, **label)
ax.annotate("three heavy pairs\nof families", (at[3](41), 41), (4.5e-23, 35), ha="right", arrowprops=line, **label)
ax.annotate("ten pairs,\nfar heavier", (at[10](20), 20), (1.2e-33, 29), ha="center", arrowprops=line, **label)
ax.text(2e-12, 2.6, "0: nothing left, the line is all loads", color=SOFT, fontsize=9.2, va="center")
ax.set_xscale("log")
ax.set_xlim(3e-12, 6e-36)
ax.set_ylim(0, 77)
ax.set_xticks([10. ** -p for p in (12, 16, 20, 24, 28, 32)], ["$10^{-%d}$" % p for p in (12, 16, 20, 24, 28, 32)])
ax.minorticks_off()
ax.set_yticks([0, 20, 40, 60, 68.5], ["0", "20", "40", "60", "68.5"])
ax.grid(axis="y", color=GRID, lw=1, zorder=0)
ax.set_axisbelow(True)
ax.tick_params(length=0, colors=SOFT, pad=7)
for side in ("top", "right", "left"):
    ax.spines[side].set_visible(False)
ax.spines["bottom"].set_color("#bdbdbd")
ax.set_xlabel("length in meters, from an electron's own down to the voxel's", color=SOFT, fontsize=9.4)

fig.text(.02, .945, "Light's 377 ohms as loads side by side, and nothing of the line's own", color=INK, fontsize=14, fontweight="bold", va="center")
fig.text(.02, .885, "The circuit at a port, voxels $3.5\\times10^{-29}$ m apart. One channel is one over\n25,813 ohms, and channels side by side add.", color=SOFT, fontsize=9.6, va="center", linespacing=1.35)
fig.text(.44, .885, "Channels that light's line still needs once every load longer than this length is taken off.\nEach curve with unseen waves starts at the voxel, and what it misses shows at 91 GeV.", color=SOFT, fontsize=9.6, va="center", linespacing=1.35)
fig.savefig(sys.argv[1])
