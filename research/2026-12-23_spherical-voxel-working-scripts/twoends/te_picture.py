"""Draws two_ends.png: a line's end beside its partner line's end at a corner of a foam, its levels, how near a swap comes to half a turn, and how long a nuclear spin would last in an uneven foam. All numbers are from the saved
outputs; the top left is a sketch. Usage: te_picture.py <folder of the outputs> <picture>"""
import glob
import json
import os
import sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Circle

INK, SOFT, RIM, BLUE, ORANGE, PALE = "#191919", "#666666", "#A9B3C1", "#257DE0", "#F47230", "#E3E9F1"
folder, picture = sys.argv[1:3]
load = lambda name: json.load(open(os.path.join(folder, name + ".json"), encoding="utf-8"))
plt.rcParams["font.family"] = "DejaVu Sans"
fig = plt.figure(figsize=(12.6, 8.8), facecolor="white")


def head(x, y, title, words):
    fig.text(x, y, title, fontsize=14, fontweight="bold", color=INK, va="center")
    fig.text(x, y - .031, words, fontsize=10, color=SOFT, va="center")


def bare(ax, left=True):
    ax.tick_params(colors=SOFT, length=0, labelsize=9.5)
    for side in ("top", "right") + (() if left else ("left",)):
        ax.spines[side].set_visible(False)
    for side in ("left", "bottom"):
        ax.spines[side].set_color(RIM)


# ---------------------------------------------------------------- the sketch
head(.03, .965, "Two ends at one corner of the foam", "Four voxels meet there. Seen from the front, the fourth lies behind.")
ax = fig.add_axes([.03, .53, .40, .37])
at = [(-1.12, -.62), (1.12, -.62), (0, 1.25)]
ax.add_patch(Circle((0, .02), 1.02, fc="white", ec=RIM, lw=1.2, ls=(0, (4, 3)), zorder=1))
for x, y in at:
    ax.add_patch(Circle((x, y), 1.06, fc=PALE, ec=RIM, lw=1.4, zorder=2, alpha=.93))
for a in (90, 210, 330):                                        # seams between two voxels in front and the one behind
    dx, dy = np.cos(np.radians(a + 180)), np.sin(np.radians(a + 180))
    ax.annotate("", (1.62 * dx, .02 + 1.62 * dy), (.14 * dx, .02 + .14 * dy), arrowprops=dict(arrowstyle="-|>", color=ORANGE, lw=2.4, shrinkA=0, shrinkB=0, mutation_scale=15), zorder=4)
ax.add_patch(Circle((0, .02), .15, fc=ORANGE, ec="white", lw=1.5, zorder=6))
ax.plot([-3.3, -1.12], [-.98, -.62], color=BLUE, lw=3.2, solid_capstyle="butt", zorder=5)
ax.add_patch(Circle(at[0], .15, fc=BLUE, ec="white", lw=1.5, zorder=6))
ax.text(-3.3, -1.32, "a line's end,\nin a voxel", color=INK, fontsize=10.5, ha="left", va="top")
ax.annotate("its partner line's end,\nat the corner: one whole turn\nof phase goes out along four\nseams, one of them toward you", (.13, .06), (2.35, .95), color=INK, fontsize=10.5, ha="left", va="center", arrowprops=dict(arrowstyle="-", color=SOFT, lw=1, shrinkB=2), zorder=7)
ax.set_xlim(-3.4, 5.1)
ax.set_ylim(-2.2, 2.45)
ax.set_aspect("equal", anchor="W")
ax.axis("off")

# ---------------------------------------------------------------- levels
ALIKE, AREA, LOW, GAP = "crossings alike", "crossings by wall area", "lowest level, middle", "split, least, middle, mean, most"
kelvin, none = load("corner_Kelvin")[AREA], [load("corner_%d" % s)[AREA] for s in range(1, 11)]
head(.54, .965, "Half a unit, where the foam is even", "The lowest levels of the line's end, in hops. Crossings go by wall area.")
ax = fig.add_axes([.575, .575, .40, .315])
alone, two = kelvin["without the partner's end, middle"], kelvin[LOW]
low, split = np.median([d[LOW] for d in none]), np.median([d[GAP][1] for d in none])


def level(x, y, color, n=1):
    for k in range(n):
        w = .62 / n
        ax.plot([x - .31 + k * w + .02 * (n > 1), x - .31 + (k + 1) * w - .02 * (n > 1)], [y, y], color=color, lw=4, solid_capstyle="butt", zorder=3)


level(0, alone, BLUE)
level(1, two, ORANGE, 2)
level(2, low, ORANGE)
level(2, low + split, ORANGE)
ax.text(0, alone + .16, "one", color=INK, fontsize=10, ha="center")
ax.text(1, two + .16, "two alike", color=INK, fontsize=10, ha="center")
ax.annotate("", (2, low + .05), (2, low + split - .05), arrowprops=dict(arrowstyle="<|-|>", color=SOFT, lw=1.1, shrinkA=0, shrinkB=0, mutation_scale=9))
ax.text(2.07, low + split / 2, "%.1f hops apart" % split, color=INK, fontsize=10, ha="left", va="center")
ax.set_xlim(-.55, 2.95)
ax.set_ylim(-3.75, -.45)
ax.set_xticks([0, 1, 2], ["Kelvin's foam,\nline's end alone", "Kelvin's foam,\nboth ends", "foam without order,\nboth ends"])
ax.set_yticks([-3, -2, -1], ["−3", "−2", "−1"])
bare(ax)

# ---------------------------------------------------------------- the swap
head(.03, .445, "Two of them trade places: minus", "How far a swap is off half a turn. Each dot is one swap.")
ax = fig.add_axes([.075, .085, .37, .29])
rng = np.random.default_rng(0)
for kind, color, dx in (("Kelvin", BLUE, -.16), ("none", ORANGE, .16)):
    for p in sorted(glob.glob(os.path.join(folder, "swap_*.json"))):
        if ("Kelvin" in p) != (kind == "Kelvin"):
            continue
        d = json.load(open(p))
        y = [100 * x["off half a turn, mean over the voxels, in shares of half a turn"] for x in d["swaps"]]
        ax.scatter(d["arm at least"] + dx + rng.uniform(-.09, .09, len(y)), y, s=26, color=color, ec="white", lw=.6, zorder=3)
ax.axhline(0, color=RIM, lw=1.2, zorder=1)
ax.text(5.0, -7.6, "Kelvin's foam", color=INK, fontsize=10, ha="left", va="center")
ax.scatter([4.8], [-7.6], s=34, color=BLUE)
ax.text(8.1, -7.6, "foams without order", color=INK, fontsize=10, ha="left", va="center")
ax.scatter([7.9], [-7.6], s=34, color=ORANGE)
ax.text(11, .3, "half a turn", color=SOFT, fontsize=9.5, ha="center", va="bottom")
ax.set_xlim(3.3, 13.7)
ax.set_ylim(-10, 10)
ax.set_xticks([4, 6, 9, 13])
ax.set_yticks([-8, -4, 0, 4, 8], ["−8", "−4", "0", "+4", "+8"])
ax.set_xlabel("length of the way they come, in distances of neighbors", color=SOFT, fontsize=10)
ax.set_ylabel("off, in parts of 100", color=SOFT, fontsize=10)
bare(ax)

# ---------------------------------------------------------------- how long a spin lasts
head(.54, .445, "An uneven foam must not stand still", "How long a nucleus keeps the way of its spin, by the distance of voxels.")
ax = fig.add_axes([.635, .085, .34, .29])
spins = load("numbers")["spins"]
rows = [("the Planck length", "1.6 × 10⁻³⁵ m"), ("1e-31 m", "10⁻³¹ m"), ("3.5e-29 m", "3.5 × 10⁻²⁹ m")]
for i, (key, words) in enumerate(rows):
    r = spins["a nucleon, " + key]
    for name, color, dy in (("a foam that stands still, s", ORANGE, .14), ("a new pattern after 10 beats, s", BLUE, -.14)):
        a, b = np.log10(r[name])
        ax.plot([a, b], [2 - i + dy] * 2, color=color, lw=9, solid_capstyle="round", zorder=3)
seen = np.log10(spins["a nucleon, 1e-31 m"]["seen, s"])
ax.axvline(seen, color=INK, lw=1.3, zorder=2)
ax.text(seen - .35, 2.62, "seen: 60 hours", color=INK, fontsize=9.8, ha="right", va="center")
ax.text(-2.2, 2.14, "still foam", color=INK, fontsize=9.8, ha="left", va="center")
ax.text(seen + .55, 1.42, "a new pattern\nevery 10 beats", color=INK, fontsize=9.8, ha="left", va="center")
ax.set_ylim(-.55, 2.8)
ax.set_xlim(-12.5, 19.5)
ax.set_yticks([2, 1, 0], [rows[0][1], rows[1][1], rows[2][1]])
ax.set_xticks([-12, -6, 0, 6, 12, 18], ["10⁻¹²", "10⁻⁶", "1", "10⁶", "10¹²", "10¹⁸ s"])
bare(ax, left=False)
fig.savefig(picture, dpi=200)
