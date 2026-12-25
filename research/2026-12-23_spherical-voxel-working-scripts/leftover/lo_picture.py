"""Draws ring_or_lined_up.png: a crossing turns over two signs of a closed ring and leaves their product alone, and how much a pointer may move by itself before the left-over halves line up.
All from the saved outputs. Usage: lo_picture.py <folder of the outputs> <a> <b> <c> <picture>"""
import json, math, os, sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, FancyArrowPatch

INK, SOFT, RIM, BLUE, ORANGE, PALE = "#191919", "#666666", "#A9B3C1", "#257DE0", "#F47230", "#E3E9F1"
folder, picture = sys.argv[1], sys.argv[-1]
strengths = "_".join(sys.argv[2:5])
read = lambda name: json.load(open(os.path.join(folder, name + ".json"), encoding="utf-8"))
AT = [(math.cos(math.radians(90 + 60 * i)), math.sin(math.radians(90 + 60 * i))) for i in range(6)]


def ring(ax, state, turned, crossing, word):
    """Six voxels in a ring, each with its sign; the charge that crosses, if there is one."""
    ax.add_patch(plt.Polygon(AT, closed=True, fc="none", ec=RIM, lw=2.2, zorder=1))
    for (x, y), v in zip(AT, state):
        ax.plot((x, 1.34 * x), (y, 1.34 * y), color=RIM, lw=2.2, zorder=0)                          # contacts that lead away from the ring
        plus = v["sign"] > 0
        ax.add_patch(Circle((x, y), .215, fc=BLUE if plus else "white", ec=BLUE, lw=1.8, zorder=3))
        ax.text(x, y - .012, "+" if plus else "−", color="white" if plus else INK, fontsize=17, fontweight="bold", ha="center", va="center", zorder=4)
        if v["voxel"] in turned:
            ax.add_patch(Circle((x, y), .285, fc="none", ec=ORANGE, lw=1.8, zorder=3))
    if crossing:
        on = [v["voxel"] for v in state]
        (x0, y0), (x1, y1) = AT[on.index(crossing["from"])], AT[on.index(crossing["to"])]
        mx, my = (x0 + x1) / 2, (y0 + y1) / 2
        far = 1 + .27 / math.hypot(mx, my)
        s = .30 / math.hypot(x1 - x0, y1 - y0)
        ax.add_patch(FancyArrowPatch((mx * far - s * (x1 - x0), my * far - s * (y1 - y0)), (mx * far + s * (x1 - x0), my * far + s * (y1 - y0)), arrowstyle="-|>", mutation_scale=13, color=ORANGE, lw=2, zorder=5))
        ax.text(mx * (far + .13), my * (far + .13), "an electron\ncrosses", color=INK, fontsize=9.6, ha="right", va="bottom", linespacing=1.2)
    minus = sum(v["sign"] < 0 for v in state)
    total = math.prod(v["sign"] for v in state)
    ax.text(0, 0, "%s\nminuses" % {1: "one", 2: "two", 3: "three", 4: "four", 5: "five"}[minus] if minus > 1 else "one\nminus", color=SOFT, fontsize=9.6, ha="center", va="center", linespacing=1.25)
    ax.text(0, -1.62, word, color=INK, fontsize=10.2, ha="center", va="center")
    ax.text(0, -1.86, "all six multiplied: " + ("plus" if total > 0 else "minus"), color=INK, fontsize=10.2, fontweight="bold", ha="center", va="center")
    ax.set_xlim(-1.62, 1.62)
    ax.set_ylim(-2.0, 1.5)
    ax.set_aspect("equal", anchor="N")
    ax.axis("off")
    return total


def leak(ax):
    for sign, color, name, at in ((1, BLUE, "two pointers at a contact\npush each other away", (.0905, .53)), (-1, ORANGE, "they pull each\nother in", (.0705, .53))):
        d = read("leak_%s_%d" % (strengths, sign))
        rows = [r for r in d["drift over grip, mean sign of a ring, states at the lowest level, next level above it, order at the waves"] if r[0] <= .2]
        ax.plot([r[0] for r in rows], [r[1] for r in rows], color=color, lw=2, marker="o", ms=4.6, mec="white", mew=.8, zorder=3)
        ax.text(*at, name, color=INK, fontsize=9.8, ha="left" if sign > 0 else "right", va="center", linespacing=1.25)
    ax.text(.032, .80, "tied round\nclosed rings:\nno direction", color=INK, fontsize=10.2, ha="center", va="center", linespacing=1.3)
    ax.text(.158, .82, "lined up:\nspace has a direction,\nand none is seen", color=INK, fontsize=10.2, ha="center", va="center", linespacing=1.3)
    ax.set_xlim(0, .203)
    ax.set_ylim(0, 1.03)
    ax.set_xticks((0, .05, .1, .15, .2))
    ax.set_xticklabels(("0", "0.05", "0.1", "0.15", "0.2"))
    ax.set_yticks((0, .5, 1))
    ax.set_yticklabels(("0", "0.5", "1"))
    ax.tick_params(length=0, labelsize=9, colors=SOFT)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    for s in ("left", "bottom"):
        ax.spines[s].set_color(RIM)
    ax.set_xlabel("how strongly a pointer moves by itself, as a share of the grip between two pointers", color=SOFT, fontsize=9)
    ax.set_ylabel("how surely a ring keeps its sign", color=SOFT, fontsize=9, labelpad=3)


plt.rcParams["font.family"] = "DejaVu Sans"
fig = plt.figure(figsize=(13.6, 5.0))
left = fig.add_gridspec(1, 2, left=-.005, right=.495, top=.80, bottom=.02, wspace=.0)
right = fig.add_gridspec(1, 1, left=.575, right=.995, top=.80, bottom=.115)
moments = read("example")["moments"]
before, crossing, after = moments[:3]
a = ring(fig.add_subplot(left[0, 0]), before, (), crossing, "before")
b = ring(fig.add_subplot(left[0, 1]), after, (crossing["from"], crossing["to"]), None, "after: two signs have turned over")
assert a == b and [x["sign"] != y["sign"] for x, y in zip(before, after)].count(True) == 2
leak(fig.add_subplot(right[0, 0]))


def head(x, title, sub):
    fig.text(x, .915, title, fontsize=12.6, fontweight="bold", color=INK, ha="left", va="bottom")
    fig.text(x, .895, sub, fontsize=9.9, color=SOFT, ha="left", va="top")


head(.012, "A closed ring of voxels keeps a sign that no electron can change", "A ring of six. Each voxel's sign is read off its pointer and its number of charges")
head(.545, "The halves stay tied if a pointer wanders less than about a twelfth", "Lowest state of the left-over halves on 16 voxels")
fig.savefig(picture, dpi=200, facecolor="white", bbox_inches="tight", pad_inches=.18)
