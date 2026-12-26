"""The picture of section 9CR: magnet and weight when pushed against the rest energy, and the offset between the two halves.
Usage: mg_picture.py <folder of the outputs> <out.png>"""
import json
import sys
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt     # noqa: E402
import numpy as np                  # noqa: E402

INK, SOFT, RIM, BLUE, ORANGE, PALE = "#191919", "#666666", "#A9B3C1", "#257DE0", "#F47230", "#E3E9F1"
src, out = Path(sys.argv[1]), sys.argv[2]
load = lambda name: json.loads((src / name).read_text())
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 9, "axes.edgecolor": RIM, "axes.labelcolor": SOFT, "xtick.color": SOFT, "ytick.color": SOFT, "text.color": INK})

fig, axes = plt.subplots(1, 3, figsize=(13.4, 5.3), dpi=200)
fig.subplots_adjust(left=.035, right=.985, top=.75, bottom=.115, wspace=.16)
fig.text(.035, .945, "The end of a line with two wires behaves like an electron once it is light", fontsize=15, weight="bold")
fig.text(.035, .893, "On paper. The 2 and the 1 were not put in. The price that makes the end light was set by hand.", fontsize=10, color=SOFT)

kelvin = [r for r in load("kelvin_price.json")["above"] if r["rest energy"] < 9]
own = [load("foam_own_%d_%d.json" % x) for x in [(30, s) for s in range(1, 7)] + [(60, 1), (60, 2)]]
rows = [r for f in own for r in f["above the balance"]]


def dress(ax, title, under):
    ax.set_title(title, loc="left", fontsize=11, weight="bold", pad=22)
    ax.text(0, 1.03, under, transform=ax.transAxes, fontsize=8.6, color=SOFT)
    ax.spines[["top", "right"]].set_visible(False)
    ax.tick_params(length=0)
    ax.grid(axis="y", color=PALE, lw=.8)
    ax.set_axisbelow(True)


def against_weight(ax, key, factor, law, name, top):
    ax.axhline(law, color=INK, lw=1, ls=(0, (4, 3)), zorder=2)
    y = np.array([r[key] if np.ndim(r[key]) else [r[key]] * 1 for r in rows]) * factor
    x = np.array([[r["rest energy"]] * y.shape[1] for r in rows])
    ax.plot(x.ravel(), y.ravel(), "o", ms=4.6, mfc=ORANGE, mec="white", mew=.5, zorder=3)
    k = "half of g" if "g" in key.split() else key
    ax.plot([r["rest energy"] for r in kelvin], [r[k] * factor for r in kelvin], color=BLUE, lw=2, zorder=4)
    ax.set_xscale("log")
    ax.set_xlim(3e-4, 12)
    ax.set_ylim(0, top)
    ax.set_xticks([1e-3, 1e-2, 1e-1, 1, 10], ["0.001", "0.01", "0.1", "1", "10"])
    ax.minorticks_off()
    ax.set_xlabel("rest energy, in units of one step from place to place")
    ax.text(3.6e-4, law + top * .02, name, fontsize=8.6)
    ax.annotate("", (3.1e-4, top * .09), (1.1e-3, top * .09), arrowprops=dict(arrowstyle="->", color=SOFT, lw=1))
    ax.text(1.3e-3, top * .09, "a real electron lies far out this way,\nnear $10^{-17}$ if voxels are $3.5\\times10^{-29}$ m apart", fontsize=8, color=SOFT, va="center")


ax = axes[0]
dress(ax, "Magnet: 2 once it is light", "g, from how fast its spin turns in a magnetic field")
against_weight(ax, "half of g along three axes", 2, 2, "an electron: 2", 10)
ax.plot([.00062], [8.75], "o", ms=5.5, mfc=ORANGE, mec="white", mew=.5)
ax.text(.0009, 8.75, "eight foams without order,\nthree directions each", fontsize=8.6, va="center")
ax.plot([.00047, .0008], [7.7, 7.7], color=BLUE, lw=2)
ax.text(.0009, 7.7, "Kelvin's foam, in good order", fontsize=8.6, va="center")

ax = axes[1]
dress(ax, "Weight: pushed as at rest once it is light", "inertia times own top speed squared, over rest energy")
against_weight(ax, "inertia times own speed squared over rest energy", 1, 1, "an electron: 1", 1.25)

ax = axes[2]
dress(ax, "Two halves: level if the foam has no hand", "how far one lies above nought, the other below, in 1/1000 step")
trend = load("trend.json")
s = trend["offset times the root of the voxels: mean, its error, root mean square"][2] * 1e3
n = np.geomspace(24, 300, 60)
ax.fill_between(n, -s / n ** .5, s / n ** .5, color=PALE, lw=0, zorder=1)
ax.axhline(0, color=INK, lw=1, ls=(0, (4, 3)), zorder=2)
for m, seeds in ((30, 16), (60, 12), (120, 8), (240, 4)):
    o = [load("foam_uneven_%d_%d.json" % (m, i))["offset, counted along the hand"] * 1e3 for i in range(seeds)]
    ax.plot(m * np.linspace(.95, 1.05, seeds), o, "o", ms=4.8, mfc=ORANGE, mec="white", mew=.5, zorder=3)
for m, k in ((30, 6), (60, 2)):
    o = [load("foam_own_%d_%d.json" % (m, i))["offset, counted along the hand"] * 1e3 for i in range(1, k + 1)]
    ax.plot([m * 1.21] * k, o, "s", ms=6, mfc="white", mec=INK, mew=1.4, zorder=5)
ax.set_xscale("log")
ax.set_xlim(24, 300)
ax.set_xticks([30, 60, 120, 240], ["30", "60", "120", "240"])
ax.minorticks_off()
ax.set_ylim(-9, 9)
ax.set_xlabel("voxels in the box")
ax.text(86, 7.7, "thrown by chance,\neach with a hand of its own", fontsize=8.6, va="center")
ax.plot([80], [7.7], "o", ms=5.5, mfc=ORANGE, mec="white", mew=.5)
ax.text(86, 5.9, "its own mirror image: level", fontsize=8.6, va="center")
ax.plot([80], [5.9], "s", ms=6, mfc="white", mec=INK, mew=1.4)
ax.text(86, -6.6, "shaded: falls as one over\nthe root of the number", fontsize=8, color=SOFT, va="center")
fig.savefig(out)
print(out)
