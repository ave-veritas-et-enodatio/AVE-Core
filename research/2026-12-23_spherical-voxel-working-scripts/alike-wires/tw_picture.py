"""Draws alike_wires.png. On the left an end in wire 1 and its film image in wire 2. In the middle how far uneven corners part the two
states of an end's half unit, with one wire and with two. On the right how much more strongly the kind of filling that this needs
holds together than the other kind. All numbers are from the saved outputs.
Usage: tw_picture.py <folder of the outputs> <picture>"""
import json
import os
import sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Arc, Circle

INK, SOFT, RIM, BLUE, ORANGE, PALE = "#191919", "#666666", "#A9B3C1", "#257DE0", "#F47230", "#E3E9F1"
folder, picture = sys.argv[1:3]
load = lambda name: json.load(open(os.path.join(folder, name + ".json"), encoding="utf-8"))
plt.rcParams["font.family"] = "DejaVu Sans"
fig = plt.figure(figsize=(14.6, 5.6), facecolor="white")


def head(x, title, words):
    fig.text(x, .945, title, fontsize=13.5, fontweight="bold", color=INK, va="center")
    fig.text(x, .885, words, fontsize=10, color=SOFT, va="center")


def bare(ax, left=True):
    ax.tick_params(colors=SOFT, length=0, labelsize=9.5)
    for side in ("top", "right") + (() if left else ("left",)):
        ax.spines[side].set_visible(False)
    for side in ("left", "bottom"):
        ax.spines[side].set_color(RIM)


# ---------------------------------------------------------------- the two wires
head(.02, "One half unit of spin, two wires", "Up sits in wire 1, down in wire 2.")
ax = fig.add_axes([.01, .03, .29, .80])
ax.set_xlim(-3.1, 3.1)
ax.set_ylim(-3.45, 3.0)
ax.set_aspect("equal")
ax.axis("off")
for x, color, name, way in ((-1.62, BLUE, "wire 1", 1), (1.62, ORANGE, "wire 2", -1)):
    y = .75
    for a in (90, 210, 330):
        ax.add_patch(Circle((x + .78 * np.cos(np.radians(a)), y + .78 * np.sin(np.radians(a))), .56, fc=PALE, ec=RIM, lw=1.2, zorder=1))
    ax.add_patch(Arc((x, y), 1.56, 1.56, theta1=118, theta2=422, color=color, lw=2.6, zorder=3))
    tip = np.radians(62 if way > 0 else 118)                    # the arrow runs along the ring
    at = np.array([x + .78 * np.cos(tip), y + .78 * np.sin(tip)])
    along = way * np.array([-np.sin(tip), np.cos(tip)])
    ax.annotate("", at + .26 * along, at - .02 * along, arrowprops=dict(arrowstyle="-|>", color=color, lw=2.6, mutation_scale=17, shrinkA=0, shrinkB=0), zorder=4)
    ax.add_patch(Circle((x, y), .13, fc=INK, ec="white", lw=1.2, zorder=4))
    ax.add_patch(Circle((x + .78 * np.cos(np.radians(210 if way > 0 else 330)), y - .39), .16, fc=color, ec="white", lw=1.4, zorder=5))
    ax.text(x, 2.55, name, color=INK, fontsize=11, ha="center", va="center")
ax.annotate("", (.36, 1.0), (-.36, 1.0), arrowprops=dict(arrowstyle="-|>", color=SOFT, lw=1.4, mutation_scale=12))
ax.annotate("", (-.36, .5), (.36, .5), arrowprops=dict(arrowstyle="-|>", color=SOFT, lw=1.4, mutation_scale=12))
ax.text(0, 1.24, "+", color=INK, fontsize=12, ha="center", va="center")
ax.text(0, .24, "−", color=INK, fontsize=12, ha="center", va="center")
ax.text(0, -1.62, "The line's end (color) runs round its partner's end\n(black), one way in wire 1, the other way in wire 2.\nA film run backwards swaps the two, so no\njunction can tell them apart. It changes wires only\non a step, and the way back counts minus.", color=INK, fontsize=9.6, ha="center", va="center", linespacing=1.45)

# ---------------------------------------------------------------- the split
head(.335, "No uneven foam parts up from down", "At 13,021 corners of ten foams without order.")
ax = fig.add_axes([.345, .125, .285, .69])
tie = load("tie")
assert tie["corners"] == 13021
got = tie["crossings alike"]["corners by split, from 0 in steps of 0.1 hop"]["one wire"]
x = np.arange(len(got)) * .1
part = 100 * np.array(got) / sum(got)
ax.bar(x + .05, part, width=.082, color=RIM, lw=0, zorder=2)
zero = max(tie["crossings alike"]["odd"]["tie of %g hops" % g]["two lowest apart"]["most"] for g in (.01, .1, 1, 10))
assert zero < 1e-12
for at, color in ((-.02, BLUE), (.02, ORANGE)):                 # both wires' states, side by side to be seen
    ax.plot([at, at], [0, 17.4], color=color, lw=3.6, solid_capstyle="butt", zorder=3, clip_on=False)
ax.text(.12, 16.4, "two wires: not parted, at every corner", color=INK, fontsize=10, ha="left", va="center")
ax.text(1.55, 8.4, "one wire: parted by\n%.1f hop in the middle" % tie["crossings alike"]["one wire: split"]["middle"], color=INK, fontsize=10, ha="left", va="center")
ax.set_xlim(0, 3)
ax.set_ylim(0, 17.6)
ax.set_xticks([0, 1, 2, 3])
ax.set_yticks([0, 5, 10, 15], ["0", "5", "10", "15%"])
ax.set_xlabel("how far spin up and spin down stand apart, in hops", color=SOFT, fontsize=10)
ax.set_ylabel("share of the corners", color=SOFT, fontsize=10)
bare(ax)

# ---------------------------------------------------------------- the filling
head(.68, "But the filling only leans that way", "How much stronger the filling it needs holds than the other.")
ax = fig.add_axes([.695, .125, .285, .69])
kinds = {f: load("kind_%d" % f) for f in range(1, 11)}
rows = ((3, "the split is small", "crossings alike"), (2.45, "the split is small", "crossings by wall area"), (1.2, "the split is large", "crossings alike"), (.65, "the split is large", "crossings by wall area"))
for y, case, kind in rows:
    r = np.array([k[kind][case]["odd over even"] for k in kinds.values()])
    ax.plot([r.min(), r.max()], [y, y], color=PALE, lw=11, solid_capstyle="round", zorder=2)
    ax.plot(r, np.full(10, y), "o", ms=6.5, color=INK, mec="white", mew=1, zorder=3)
ax.axvline(1, color=SOFT, lw=1.3, zorder=1)
ax.axvline(1.5, color=SOFT, lw=1.3, ls=(0, (4, 3)), zorder=1)
ax.text(1.012, 4.08, "alike", color=SOFT, fontsize=9.5, ha="left", va="center")
ax.text(1.512, 4.08, "my guess", color=SOFT, fontsize=9.5, ha="left", va="center")
ax.text(1.03, 3.46, "if the filling moves easily", color=INK, fontsize=10, ha="left", va="center")
ax.text(1.03, 1.66, "if the foam's split is the stronger", color=INK, fontsize=10, ha="left", va="center")
ax.text(1.14, 3, "all walls alike", color=INK, fontsize=9.6, ha="left", va="center")
ax.text(1.14, 2.45, "large walls cross more", color=INK, fontsize=9.6, ha="left", va="center")
ax.text(1.30, 1.2, "all walls alike", color=INK, fontsize=9.6, ha="right", va="center")
ax.text(1.30, .65, "large walls cross more", color=INK, fontsize=9.6, ha="right", va="center")
ax.set_xlim(.96, 1.72)
ax.set_ylim(0, 4.3)
ax.set_yticks([])
ax.set_xticks([1, 1.1, 1.2, 1.3, 1.4, 1.5, 1.6, 1.7], ["1", "", "1.2", "", "1.4", "", "1.6 times", ""])
ax.set_xlabel("ten foams, one dot each", color=SOFT, fontsize=10)
bare(ax, left=False)
fig.savefig(picture, dpi=200)
