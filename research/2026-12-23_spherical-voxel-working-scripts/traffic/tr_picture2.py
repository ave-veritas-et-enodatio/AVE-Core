"""Draws loads_driven_hard.png: what a hard drive does to a port made of loads only, and where on the frequency axis the 68.5 channels sit.
Usage: tr_picture2.py <out>      (needs matplotlib)

Left: out/drive_port.json and out/drive_all.json, known charges, the row's waves with the tied part 1.39.
Right, upper: what a line gains for each factor e in level, over what one wave of charge one far above its threshold brings. Known kinds by the simple rule at
their thresholds, the three light quarks at the weight that meets the measured sum at 91 GeV, the W with its sign and the Higgs field's charged parts from 161 GeV on.
15 waves a side: out/power_band.json, at the spacing of out/sharp.json (quiet). Three heavy pairs of families: weight and level of out/count.json.
Right, lower: how much of the electron's load is reached by pairs up to a level, first order up to the voxel and third order (tr_power.py)."""
import json, math, os, sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt                              # noqa: E402
import numpy as np                                           # noqa: E402
from scipy.integrate import quad                             # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [HERE]
import tr_count as tc                                        # noqa: E402
import tr_drive as td                                        # noqa: E402
import tr_net as net                                         # noqa: E402
import tr_power as tp                                        # noqa: E402

INK, SOFT, GRID, WASH = "#191919", "#666666", "#e7e7e7", "#f3f3f1"
BLUE, ORANGE, AQUA, VIOLET, GREEN = "#257de0", "#f47230", "#00b894", "#6a4ce2", "#008a17"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 10})
read = lambda n: json.load(open(os.path.join(HERE, "out", n + ".json")))
LIGHT = 1.0                                                  # GeV: pairs of the three light quarks, set below
HEAVY = 2.75                                                 # known kinds above the top quark, in first order: 8 less 5.5 for the W, 1/4 for the Higgs field


def known():
    """Edges in pair level (GeV) and the height above each."""
    seen = tc.REST * .02760 / net.ONE                        # the quarks' measured sum at 91.19 GeV, in nepers times charge squared
    light = math.log(tc.LOW) - (seen - 4 / 3 * math.log(tc.LOW / (2 * 1.67)) - 1 / 3 * math.log(tc.LOW / (2 * 4.78))) / 2
    e = [(2 * tp.ME, 1), (2 * .10566, 1), (math.exp(light), 2), (2 * 1.67, 4 / 3), (2 * 1.777, 1), (2 * 4.78, 1 / 3), (160.7, HEAVY - 8), (345.1, 4 / 3)]
    e.sort()
    return np.array([x for x, _ in e]), np.cumsum([h for _, h in e])


def bare(ax):
    ax.tick_params(length=0, colors=SOFT, pad=6)
    for side in ("top", "right", "left"):
        ax.spines[side].set_visible(False)
    ax.spines["bottom"].set_color("#bdbdbd")
    ax.set_axisbelow(True)


label = dict(color=INK, fontsize=9.6, linespacing=1.3)
line = dict(arrowstyle="-", color=SOFT, lw=.8, shrinkA=2, shrinkB=3)
fig = plt.figure(figsize=(12.6, 6.6), dpi=170)
a, b, c = fig.add_axes([.055, .115, .335, .62]), fig.add_axes([.50, .475, .47, .285]), fig.add_axes([.50, .115, .47, .235])

# one port driven hard
x = np.linspace(0, 1, 400)
a.plot(x, np.sqrt(1 - x * x), color="#cfcfcd", lw=9, solid_capstyle="butt", zorder=2)
for name, color, z in (("drive_all", AQUA, 4), ("drive_port", VIOLET, 5)):
    cos = np.array(read(name)["row, tied part 1.39"]["cosines"])
    th = np.linspace(0, math.radians(read(name)["row, tied part 1.39"]["one family of known charges"]["ceiling at, degrees"]), 400)
    _, _, i, s = td.curves(cos, td.MIX, th)
    a.plot(i / i.max(), s / s[0], color=color, lw=2, zorder=z, solid_capstyle="round")
a.plot([0, 1, 1], [1, 1, 0], color="#9a9a98", lw=1.6, ls=(0, (4, 3)), zorder=1)
a.annotate("one port turned", (.80, .628), (.36, .60), va="center", ha="center", arrowprops=line, **label)
a.annotate("a magnet through\nall rings", (.62, .735), (.24, .77), va="center", ha="center", arrowprops=line, **label)
a.annotate("the books' curve", (.955, .30), (.60, .27), va="center", ha="center", arrowprops=line, **label)
a.text(.5, 1.045, "a coil of the line's own, up to its slip", color=SOFT, fontsize=9.2, ha="center", va="center")
a.set_xlim(0, 1.02)
a.set_ylim(0, 1.09)
a.set_xticks([0, .25, .5, .75, 1], ["0", "25", "50", "75", "100 %"])
a.set_yticks([0, .25, .5, .75, 1], ["0", "25", "50", "75", "100 %"])
a.grid(axis="y", color=GRID, lw=1)
bare(a)
a.set_xlabel("current through the port, against the most it can carry", color=SOFT, fontsize=9.4)

# the load spectrum
band, sharp, count = read("power_band")["tied part 1.39"], read("sharp")["tied part 1.39"]["quiet"], read("count")
N, d = sharp["waves a side"], sharp["spacing, m"]
hop = tc.HOP / d / json.load(open(os.path.join(HERE, "out", "tied.json")))["top speed"]                  # GeV
edges, height = np.array(band["edges of the bins"]) * hop, 16 * N * np.array(band["height of the spectrum, in units of a wave of charge one far above its threshold"])
at, h = known()
ex, ey = np.append(np.repeat(at, 2), 1.2e18), np.append(np.append(.5, np.repeat(h, 2)[:-1]), h[-1])
b.axvspan(6e-4, 209, color=WASH, lw=0, zorder=0)
b.plot(ex, ey, color=INK, lw=2.2, zorder=4, solid_joinstyle="round")
use = slice(6, 72)
b.stairs(np.maximum(height[use], .5) + h[-1], edges[use.start:use.stop + 1], color=BLUE, lw=0, fill=True, alpha=.9, zorder=3)
r = count["order 2"]["3 pairs"]["free"]
b.plot([2 * r["weight, GeV"]] * 2 + [r["level, GeV"]] * 2, [h[-1], h[-1] + 16, h[-1] + 16, .5], color=ORANGE, lw=2, zorder=3, solid_joinstyle="round")
b.set_ylim(.7, 1100)
b.set_yscale("log")
b.set_yticks([1, 10, 100, 1000], ["1", "10", "100", "1000"])
# channels, by the second-order rule: what known kinds bring from rest up to a level, and what is added there
upto = lambda level: (tc.REST - tc.lights(tc.KNOWN[2](math.log(level))[:3])) / 2
side = tc.lights(np.array(sharp["one over the three strengths there"])) / 2
pairs = (tc.REST - tc.lights(tc.TARGET[2]) + r["one over light's strength at 91 GeV"]) / 2 - upto(r["level, GeV"])
b.annotate("%d waves side by side for\neach known kind: %.0f channels" % (N, side), (1.8e14, 200), (3e9, 300), va="center", ha="center", arrowprops=line, **label)
b.text(4e8, 32, "or three heavy pairs of families: %.0f channels" % pairs, va="center", ha="center", **label)
b.text(4e8, 1.45, "known particles: %.0f to %.0f channels" % (upto(tc.HOP / d), upto(r["level, GeV"])), va="center", ha="center", **label)
b.text(.45, 420, "measured", color=SOFT, fontsize=9.2, ha="center", va="center")

# the two orders of the electron's load
top = hop
u = np.geomspace(1.0000001, 1.2e18 / (2 * tp.ME), 700)
R = lambda q: (1 + q / 2) * math.sqrt(1 - q)
first = np.array([quad(lambda v: R(math.exp(-2 * v)), 0, math.log(min(k, top / (2 * tp.ME))), epsabs=0, epsrel=1e-8)[0] for k in u])
third = np.array([quad(lambda z: tp.pairs(1 / z, True), k ** -2, 1, epsabs=0, epsrel=1e-8)[0] for k in u])
c.axvspan(6e-4, 209, color=WASH, lw=0, zorder=0)
c.plot(u * 2 * tp.ME, 100 * first / first[-1], color=INK, lw=2.2, solid_capstyle="round", zorder=3)
c.plot(u * 2 * tp.ME, 100 * third / third[-1], color=GREEN, lw=2.2, solid_capstyle="round", zorder=4)
c.set_ylim(0, 112)
c.set_yticks([0, 50, 100], ["0", "50", "100 %"])
c.text(.3, 88, "third order: nine tenths from pairs below 3 MeV", va="center", ha="left", **label)
c.annotate("first order: every factor in level\nbrings the same", (1e6, 100 * np.interp(1e6, u * 2 * tp.ME, first) / first[-1]), (3e10, 27), va="center", ha="center", arrowprops=line, **label)
for ax in (b, c):
    ax.set_xscale("log")
    ax.set_xlim(6e-4, 1.2e18)
    ax.set_xticks([10. ** p for p in (-3, 0, 3, 6, 9, 12, 15, 18)], ["1 MeV", "1 GeV", "$10^3$", "$10^6$", "$10^9$", "$10^{12}$", "$10^{15}$", "$10^{18}$"])
    ax.minorticks_off()
    ax.grid(axis="y", color=GRID, lw=1)
    bare(ax)
c.set_xlabel("level of the pairs, in GeV", color=SOFT, fontsize=9.4)

fig.text(.02, .95, "Light's line made of loads only, driven hard and read frequency by frequency", color=INK, fontsize=14, fontweight="bold", va="center")
fig.text(.02, .862, "Stiffness that is left as the drive grows.\nNothing was put in to make the line give way.", color=SOFT, fontsize=9.6, va="center", linespacing=1.35)
fig.text(.47, .862, "The load spectrum: what each factor e in level adds, counted in waves of charge one.\nThe area under it has to be 68.5 channels. The missing part can be filled in unlike ways.", color=SOFT, fontsize=9.6, va="center", linespacing=1.35)
fig.text(.47, .393, "How much of the electron's own load is reached by pairs up to a level.", color=SOFT, fontsize=9.6, va="center")
fig.savefig(sys.argv[1])
area = lambda lo, hi: sum(k * max(math.log(min(hi, n) / max(lo, m)), 0) for k, m, n in zip(h, at, np.append(at[1:], 1e30)) if min(hi, n) > max(lo, m)) / (3 * math.pi)
print("channels, second order: known up to the row %.1f, the row %.1f, known up to the pairs' level %.1f, pairs %.1f" % (upto(tc.HOP / d), side, upto(r["level, GeV"]), pairs))
print("first order: known up to 91 GeV %.2f, up to the row's band %.2f channels; the band %.1f; pairs %.1f with the known %.1f" % (area(0, tc.LOW), area(0, 1.73 * hop), 8 * 2 * N * sum(band["load from each bin"]) / 2,
      16 * math.log(r["level, GeV"] / 2 / r["weight, GeV"]) / (3 * math.pi), area(0, r["level, GeV"])), "hop %.3g GeV" % hop, "light quarks from %.2f GeV" % at[2])
