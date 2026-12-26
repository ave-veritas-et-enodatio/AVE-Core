"""Draws loose_wires.png: what each bundle costs at rest by how loose the wires are, on foams without order. On the left without a gyrator,
on the right with one of one whole unit at each corner. All numbers are from the saved outputs.
Usage: fp_picture.py <folder of the outputs> <picture>"""
import json
import os
import sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

INK, SOFT, RIM, BLUE, ORANGE, PALE = "#191919", "#666666", "#A9B3C1", "#257DE0", "#F47230", "#E3E9F1"
folder, picture = sys.argv[1:3]
foams = [json.load(open(os.path.join(folder, "first_%d.json" % n), encoding="utf-8")) for n in range(10)]
g, c = (np.mean([f[k][0] for f in foams]) for k in ("a unit of line, cost over 4 pi a: mean, least, most", "a partner's end, cost times a over pi: mean, least, most"))
start = np.mean([f["one unit, whole in place"]["foursome and pair are the two cheapest from a push of"] for f in foams])
LIMIT = 6.35                                                    # hops: what a filling can win at most, by the rule of thumb on the cubic net
a = np.logspace(-3, 2, 501)
line, partner = 4 * np.pi * a * g, np.pi / a * c
assert abs((2 * np.pi * c / (4 * np.pi * g)) ** .5 - start) < 2e-3
plt.rcParams["font.family"] = "DejaVu Sans"
fig, axes = plt.subplots(1, 2, figsize=(13.2, 6.1), facecolor="white", sharey=True)
fig.subplots_adjust(left=.075, right=.985, top=.835, bottom=.115, wspace=.1)
mark = lambda ax, x, y, t, **k: ax.text(x, y, t, fontsize=10, color=INK, **{"ha": "left", "va": "center", **k})
for ax, title, words, lone, right in ((axes[0], "Plain wires: the right filling never comes first", "It is dearer than a single end, however loose the wires are.", partner, 2 * line + 2 * partner),
                                      (axes[1], "Gyrator at each corner: cheapest on loose wires", "But cheapest is not enough: nothing found so far holds a foursome together.", partner + line, 2 * partner)):
    ax.set_xscale("log")
    ax.set_yscale("log")
    ax.set_xlim(1e-3, 1e2)
    ax.set_ylim(3e-3, 2e3)
    ax.axhline(LIMIT, color=SOFT, lw=1.2, ls=(0, (4, 3)), zorder=1)
    for x in (1 / 137, 1 / 40):
        ax.plot([x, x], [3e-3, 5.4e-3], color=SOFT, lw=1.2, zorder=1)
    ax.text(1 / 137, 6.3e-3, "light", fontsize=9.5, color=SOFT, ha="center", va="bottom")
    ax.text(1 / 40, 6.3e-3, "strands", fontsize=9.5, color=SOFT, ha="center", va="bottom")
    for y, color, w in ((line, RIM, 2.6), (lone, BLUE, 2.2), (right, ORANGE, 3)):
        ax.plot(a, y, color=color, lw=w, zorder=3, solid_capstyle="round")
    p = ax.get_position()
    fig.text(p.x0, .95, title, fontsize=13.5, fontweight="bold", color=INK, va="center")
    fig.text(p.x0, .897, words, fontsize=10, color=SOFT, va="center")
    ax.set_xticks([1e-3, 1e-2, 1e-1, 1, 10, 100], ["0.001", "0.01", "0.1", "1", "10", "100"])
    ax.set_yticks([.01, .1, 1, 10, 100, 1000], ["0.01", "0.1", "1", "10", "100", "1000"])
    ax.minorticks_off()
    ax.tick_params(colors=SOFT, length=0, labelsize=9.5)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    for s in ("left", "bottom"):
        ax.spines[s].set_color(RIM)
    ax.set_xlabel("how loose the wires are: push between two line ends", color=SOFT, fontsize=10)
axes[0].set_ylabel("price at rest, in hops", color=SOFT, fontsize=10)
axes[0].text(1.15e-3, LIMIT * 1.18, "most a filling can win", fontsize=9.5, color=SOFT, ha="left", va="bottom")
A, B = axes
mark(A, .0125, 1.05e3, "the right filling\n(foursome or pair)", va="top")
for ax, name in ((A, "a partner's end\nalone"), (B, "a partner's end\nwith the line it drags")):
    mark(ax, .0014, 24, name)
    mark(ax, .05, .1, "a line's end alone")
B.axvspan(start, 1e2, color=PALE, lw=0, zorder=0)
mark(B, start * 1.25, 1.05e3, "here the right filling is\nthe cheapest of all, by price", va="top")
mark(B, start * 1.25, .06, "the right filling")
B.plot([start], [2 * np.pi / start * c], "o", ms=8, color=INK, mec="white", mew=1.4, zorder=5)
mark(B, 2.4, 2.9, "from %.2f on, %.0f times\nthe strands' push" % (start, 40 * start))
fig.savefig(picture, dpi=200)
