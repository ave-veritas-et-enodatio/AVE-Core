"""The picture of the result note: a line on a foam's seam with its two ends and three sides, the three phases around the seam, one family of particles on the five places, and what a stray third costs.
Orange is an end, blue a side. Usage: fo_picture.py [folder for the picture]"""
import json
import math
import os
import sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Circle, FancyArrowPatch, Polygon

import fo_figures as fig_values

HERE = os.path.dirname(os.path.abspath(__file__))
folder = sys.argv[1] if len(sys.argv) > 1 else HERE
INK, SOFT, PAPER, RULE, PALE, SIDE, END = "#1f2430", "#5d6675", "#fcfcfb", "#c9ced6", "#e9edf3", "#257de0", "#f47230"
plt.rcParams.update({"font.family": "DejaVu Sans", "text.color": INK})
W, H = 12.8, 8.5
fig = plt.figure(figsize=(W, H), dpi=200, facecolor=PAPER)
a = fig.add_axes([0, 0, 1, 1], facecolor="none")
a.set_xlim(0, W)
a.set_ylim(0, H)
a.axis("off")
a.text(.45, H - .27, "A line along a seam of foam has two ends and three sides", fontsize=17, weight="bold", va="top")
a.text(.45, H - .66, "Voxels that fill space meet three at a time along a seam and four at a time at a corner. If each voxel and each corner keeps its count of lines,\neach end holds exactly a half and each side exactly a third the other way. Nothing was put in as a three.",
       fontsize=11.3, color=SOFT, va="top", linespacing=1.4)
head = lambda x, y, t: a.text(x, y, t, fontsize=13.3, weight="bold", va="top")
top = 7.12

# ---- one seam with its three walls, seen from the side
head(.45, top, "One seam")
x0, y0, h, R = 2.12, 4.32, 1.78, 1.28
flat = lambda t: np.array([R * math.cos(math.radians(t)) + .42 * R * math.sin(math.radians(t)), .36 * R * math.sin(math.radians(t))])
for t, shade in ((78, "#d9e0ea"), (198, PALE), (318, "#eff2f6")):
    d = flat(t)
    a.add_patch(Polygon([(x0, y0), (x0 + d[0], y0 + d[1]), (x0 + d[0], y0 + d[1] + h), (x0, y0 + h)], closed=True, fc=shade, ec=SOFT, lw=1.0, alpha=.92, zorder=1 if t == 78 else 2))
a.plot([x0, x0], [y0, y0 + h], color=INK, lw=5, solid_capstyle="round", zorder=4)
for y in (y0, y0 + h):
    a.add_patch(Circle((x0, y), .125, fc=END, ec=PAPER, lw=1.6, zorder=5))
a.text(x0 - .16, y0 + h + .24, "end: ½", fontsize=11.5, weight="bold", ha="center", va="center")
a.text(x0 - .16, y0 - .34, "end: ½", fontsize=11.5, weight="bold", ha="center", va="center")
for x, y, t in ((x0 - 1.60, y0 + h + .24, "side: ⅓"), (x0 - 1.60, y0 - .34, "side: ⅓"), (x0 + 1.02, y0 + .62, "side: ⅓")):
    a.add_patch(Circle((x, y), .08, fc=SIDE, ec="none", zorder=6))
    a.text(x + .15, y, t, fontsize=11.5, weight="bold", va="center", zorder=6)
a.text(.45, 3.72, "A corner at each end, a voxel at each side.\nTwo halves and three thirds cancel.", fontsize=10.3, va="top", linespacing=1.4)

# ---- the same seam end on, with a field that turns
x1 = 4.42
head(x1, top, "Seen end on, as in a generator")
cx, cy, r = x1 + 1.42, 5.62, .98
for t in (90, 210, 330):
    a.plot([cx, cx + r * math.cos(math.radians(t))], [cy, cy + r * math.sin(math.radians(t))], color=SOFT, lw=2.2, zorder=2)
a.add_patch(Circle((cx, cy), .085, fc=INK, ec="none", zorder=4))
arc = np.radians(np.linspace(-60, 220, 80))
a.plot(cx + .27 * np.cos(arc), cy + .27 * np.sin(arc), color=INK, lw=1.7, zorder=4)
tip = math.radians(222)
a.add_patch(FancyArrowPatch((cx + .27 * math.cos(tip - .35), cy + .27 * math.sin(tip - .35)), (cx + .27 * math.cos(tip + .30), cy + .27 * math.sin(tip + .30)), arrowstyle="-|>,head_width=3.2,head_length=5.5", color=INK, lw=0, zorder=5, shrinkA=0, shrinkB=0))
for k, t in enumerate((30, 150, 270)):
    px, py = cx + .72 * r * math.cos(math.radians(t)), cy + .72 * r * math.sin(math.radians(t))
    a.add_patch(Circle((px, py), .19, fc=PAPER, ec=SIDE, lw=1.6, zorder=3))
    q = math.radians(90 - 120 * k)
    a.add_patch(FancyArrowPatch((px - .13 * math.cos(q), py - .13 * math.sin(q)), (px + .17 * math.cos(q), py + .17 * math.sin(q)), arrowstyle="-|>,head_width=2.4,head_length=4", color=INK, lw=1.4, zorder=4, shrinkA=0, shrinkB=0))
    off = ((.34, .10), (-.34, .10), (.33, -.10))[k]
    a.text(px + off[0], py + off[1], "abc"[k], fontsize=11.5, weight="bold", ha="center", va="center")
s = np.linspace(-.25, 1.2, 300)
at = lambda v: x1 + .05 + 2.75 * (v + .25) / 1.45
for k in range(3):
    a.plot(at(s), 4.17 + .22 * np.cos(2 * math.pi * (s - k / 3)), color=SIDE, lw=2, zorder=3)
    a.text(at(k / 3), 4.46, "abc"[k], fontsize=10.5, weight="bold", ha="center")
a.text(x1, 3.72, "A field that turns about the seam reaches\nthe three voxels a third of a cycle apart.", fontsize=10.3, va="top", linespacing=1.4)

# ---- one family on the five places
x2 = 8.12
head(x2, top, "One family on the five places")
a.text(x2 + 1.98, 6.70, "ends", fontsize=9.8, color=SOFT, ha="center")
a.text(x2 + 2.73, 6.70, "sides", fontsize=9.8, color=SOFT, ha="center")
a.text(x2 + 3.45, 6.70, "charge", fontsize=9.8, color=SOFT, ha="center")
a.text(x2 + 4.12, 6.70, "ways", fontsize=9.8, color=SOFT, ha="center")
rows = (("electron, left half", (0, 1), 3), ("electron, right half", (0, 0), 3), ("neutrino, left", (1, 0), 3), ("neutrino, right", (1, 1), 3), ("up quark, left", (1, 0), 1), ("up quark, right", (1, 1), 1), ("down quark, left", (0, 1), 1), ("down quark, right", (0, 0), 1))
said = {-3: "−1", 0: "0", 2: "⅔", -1: "−⅓"}
for k, (name, ends, sides) in enumerate(rows):
    y = 6.45 - .305 * k
    if k < 2:
        a.add_patch(Polygon([(x2 - .08, y - .15), (x2 + 4.38, y - .15), (x2 + 4.38, y + .15), (x2 - .08, y + .15)], closed=True, fc="#e7eefb", ec="none", zorder=0))
    a.text(x2, y, name, fontsize=10.6, va="center", weight="bold" if k < 2 else "normal")
    for i in range(2):
        a.add_patch(Circle((x2 + 1.87 + .22 * i, y), .083, fc=END if ends[i] else PAPER, ec=END, lw=1.4, zorder=3))
    for i in range(3):
        a.add_patch(Circle((x2 + 2.51 + .22 * i, y), .083, fc=SIDE if i < sides else PAPER, ec=SIDE, lw=1.4, zorder=3))
    charge = 3 * ends[0] - sides
    a.text(x2 + 3.45, y, said[charge], fontsize=10.6, va="center", ha="center", weight="bold" if k < 2 else "normal")
    a.text(x2 + 4.12, y, "1" if sides == 3 else "3", fontsize=10.6, va="center", ha="center")
a.text(x2, 3.95, "A marked side counts −⅓, the first end +1, the second 0.\nElectron: the three sides are alike.\nQuark: one side is odd, so it comes in three ways.\nLeft half: the two ends differ. Right half: they are alike.", fontsize=10.1, va="top", linespacing=1.42)
a.plot([.45, W - .45], [2.98, 2.98], color=RULE, lw=1)

# ---- what a stray third costs
head(.45, 2.80, "But counting alone does not hold the thirds in")
a.text(.45, 2.46, "price of one stray third for each layer of voxels it crosses, in exact tubes of Kelvin’s foam", fontsize=9.4, color=SOFT, va="top")
b = fig.add_axes([.074, .62 / H, .425, 1.42 / H], facecolor="none")
price = fig_values.prices()
b.set_yscale("log")
b.set_xlim(2, 13.6)
b.set_ylim(2e-6, 3e-2)
b.plot([n for n, *_ in price], [p for _, p, *_ in price], "o", ms=8, color=SIDE, mec=PAPER, mew=1.2, zorder=3)
for n, p, v, _ in price:
    t = "%.4f" % p if p > 1e-3 else ("%.1f" if p < 1e-5 else "%.0f") % (1e6 * p) + " in a million"
    up = {(6, True): 1, (6, False): -1, (12, True): 1, (12, False): -1}.get((n, p == max(q for m, q, *_ in price if m == n)), 0)
    b.annotate(t, (n, p), xytext=(9, 5 * up), textcoords="offset points", fontsize=9.4, va="center", color=INK)
b.set_xticks([3, 6, 9, 12], ["3", "6", "9", "12 voxels to a layer"], fontsize=9.6, color=SOFT)
b.set_yticks([1e-2, 1e-3, 1e-4, 1e-5], ["0.01", "0.001", "0.0001", "0.00001"], fontsize=9.2, color=SOFT)
b.minorticks_off()
b.tick_params(length=0)
for side in ("top", "right", "left"):
    b.spines[side].set_visible(False)
b.spines["bottom"].set_color(RULE)
b.grid(axis="y", color=RULE, lw=.6, alpha=.7)

# ---- what is put in, and what is missing
x3 = 7.02
head(x3, 2.80, "What is put in, and what is missing")
lines = (("Put in", "that lines run along seams, and that voxels and\ncorners keep count, phase by phase, label by label"),
         ("Known since 1974", "that two places and three make one family; new is\nonly where the two and the three come from"),
         ("Missing", "what holds the thirds in, spin and hand, the weight,\nand why there are three families"))
y = 2.38
for name, t in lines:
    a.text(x3, y, name, fontsize=10.1, weight="bold", va="top", linespacing=1.38)
    a.text(x3 + 1.62, y, t, fontsize=10.1, va="top", linespacing=1.38)
    y -= .60
fig.savefig(os.path.join(folder, "seam_two_ends_three_sides.png"), facecolor=PAPER)
