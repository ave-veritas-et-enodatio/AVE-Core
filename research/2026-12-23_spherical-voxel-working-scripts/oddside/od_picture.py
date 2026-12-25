"""The pictures of the two result notes. Blue is color, the ways in which three phases differ; orange is light, the three in step. Usage: od_picture.py [folder for the pictures]"""
import json
import math
import os
import sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.collections import LineCollection
from matplotlib.patches import Circle, FancyArrowPatch, Rectangle

import od_figures as fv

HERE = os.path.dirname(os.path.abspath(__file__))
folder = sys.argv[1] if len(sys.argv) > 1 else HERE
INK, SOFT, PAPER, RULE, PALE, ODD, STEP = "#1f2430", "#5d6675", "#fcfcfb", "#c9ced6", "#e9edf3", "#257de0", "#f47230"
plt.rcParams.update({"font.family": "DejaVu Sans", "text.color": INK})


def sheet(w, h, title, under):
    fig = plt.figure(figsize=(w, h), dpi=200, facecolor=PAPER)
    a = fig.add_axes([0, 0, 1, 1], facecolor="none")
    a.set_xlim(0, w)
    a.set_ylim(0, h)
    a.axis("off")
    a.text(.45, h - .27, title, fontsize=17, weight="bold", va="top")
    a.text(.45, h - .66, under, fontsize=11.3, color=SOFT, va="top", linespacing=1.4)
    return fig, a


def bare(b, keep=("bottom",)):
    for s in ("top", "right", "left", "bottom"):
        b.spines[s].set_visible(s in keep)
        b.spines[s].set_color(RULE)
    b.tick_params(length=0)


def switches():
    w, h = 12.8, 8.75
    fig, a = sheet(w, h, "An electron is the switch state that a motor cannot feel",
                   "Three half bridges make eight switch states. Let every phase that is switched on count −⅓. The eight are then a neutrino, a down quark in three ways,\nan anti-up quark in three ways, and an electron. With the rails exchanged they are the opposites.")
    head = lambda x, y, t: a.text(x, y, t, fontsize=13.3, weight="bold", va="top")
    top = h - 1.42
    # what the motor feels
    head(.45, top, "What the motor feels: alpha and beta")
    cx, cy, r = 2.75, top - 2.02, 1.18
    a.add_patch(Circle((cx, cy), r, fc="none", ec=RULE, lw=1, zorder=0))
    for t in (0, 120, 240):
        u = np.array([math.cos(math.radians(t)), math.sin(math.radians(t))])
        a.add_patch(FancyArrowPatch((cx + .17 * u[0], cy + .17 * u[1]), (cx + r * u[0], cy + r * u[1]), arrowstyle="-|>,head_width=4,head_length=7", color=ODD, lw=2.6, shrinkA=0, shrinkB=0, zorder=3))
        a.add_patch(FancyArrowPatch((cx - .17 * u[0], cy - .17 * u[1]), (cx - r * u[0], cy - r * u[1]), arrowstyle="-|>,head_width=4,head_length=7", color=ODD, lw=1.4, ls=(0, (4, 2.4)), shrinkA=0, shrinkB=0, zorder=2))
    a.add_patch(Circle((cx, cy), .13, fc=STEP, ec=PAPER, lw=1.5, zorder=5))
    for t, name in ((0, "a on"), (120, "b on"), (240, "c on")):
        u = np.array([math.cos(math.radians(t)), math.sin(math.radians(t))])
        a.text(cx + (r + .30) * u[0] + (.06 if t == 0 else 0), cy + (r + .19) * u[1], name, fontsize=10.6, weight="bold", ha="center", va="center")
    for t, name in ((180, "b, c on"), (300, "a, b on" if False else "a, c on"), (60, "a, b on")):
        u = np.array([math.cos(math.radians(t)), math.sin(math.radians(t))])
        a.text(cx + (r + .36) * u[0] - (.10 if t == 180 else 0), cy + (r + .19) * u[1], name, fontsize=10.2, color=SOFT, ha="center", va="center")
    a.text(.45, top - 3.66, "Solid: one phase on, a down quark. Its three colors are\nthe three phasors, 120° apart. Dashed: two on, an anti-up.\nIn the middle: all off or all on. Nothing on alpha or beta.", fontsize=10.3, va="top", linespacing=1.4)
    # what it does not feel
    x1 = 5.35
    head(x1, top, "What it does not feel: the common mode")
    rows = ((0, "all off", "neutrino", "0"), (1, "one on, 3 ways", "down quark", "−⅓"), (2, "two on, 3 ways", "anti-up quark", "−⅔"), (3, "all on", "electron", "−1"))
    a.text(x1 + 3.62, top - .46, "charge, and share of the supply", fontsize=9.6, color=SOFT, ha="left", va="top")
    a.text(x1, top - .46, "switches", fontsize=9.6, color=SOFT, va="top")
    a.text(x1 + 2.14, top - .46, "particle", fontsize=9.6, color=SOFT, va="top")
    for on, ways, name, charge in rows:
        y = top - 1.02 - .62 * on
        strong = on == 3
        if strong:
            a.add_patch(Rectangle((x1 - .10, y - .27), 7.12, .54, fc="#fdeee5", ec="none", zorder=0))
        for i in range(3):
            a.add_patch(Circle((x1 + .10 + .25 * i, y), .092, fc=(STEP if strong else ODD) if i < on else PAPER, ec=STEP if strong else ODD, lw=1.5, zorder=3))
        a.text(x1 + .86, y, ways, fontsize=9.8, va="center", color=SOFT)
        a.text(x1 + 2.14, y, name, fontsize=11, va="center", weight="bold" if strong else "normal")
        a.plot([x1 + 3.64, x1 + 6.34], [y, y], color=PALE, lw=9, solid_capstyle="butt", zorder=1)
        if on:
            a.plot([x1 + 3.64, x1 + 3.64 + .9 * on], [y, y], color=STEP, lw=9, solid_capstyle="butt", zorder=2)
        a.text(x1 + 6.5, y, charge, fontsize=11, va="center", weight="bold" if strong else "normal")
    a.text(x1, top - 3.66, "Light goes by the common mode alone, so charge comes in thirds of the supply.\nAll on and all off look alike to the motor. Only a drive’s bearings know them apart.\nThis sorting of the charges is known (Harari and Shupe, 1979).", fontsize=10.3, va="top", linespacing=1.4)
    line = top - 4.52
    a.plot([.45, w - .45], [line, line], color=RULE, lw=1)
    # sync
    head(.45, line - .17, "Feeders can only share a load while they are in sync")
    a.text(.45, line - .50, "what is left of the phase after one trip round a ring of voxels, by the size of the ring", fontsize=9.6, color=SOFT, va="top")
    b = fig.add_axes([.062, .56 / h, .485, 1.42 / h], facecolor="none")
    color, light = fv.sync()
    size = np.array([c[0] for c in color]) * 1e-15
    b.set_xscale("log")
    b.set_xlim(2e-29, 3e-13)
    b.set_ylim(0, 1.06)
    b.axvline(.84e-15, color=SOFT, lw=1, ls=(0, (3, 3)))
    b.plot([3.5e-29, 1e-13], [light, light], color=STEP, lw=2.4)
    b.plot(size, [c[1] for c in color], color=ODD, lw=2.4)
    b.text(3e-19, light - .045, "in step: light, the same at every size", fontsize=10, va="top", ha="center")
    b.text(1.6e-23, .47, "differences: color.\nUsed up doubling by doubling", fontsize=10, va="top", ha="center", linespacing=1.3)
    b.text(1.4e-15, .52, "size of a\nproton", fontsize=9.6, color=SOFT, va="center", ha="left", linespacing=1.3)
    b.set_xticks([1e-28, 1e-24, 1e-20, 1e-16], ["10⁻²⁸ m", "10⁻²⁴", "10⁻²⁰", "10⁻¹⁶"], fontsize=9.6, color=SOFT)
    b.set_yticks([0, .5, 1], ["0", "½", "all"], fontsize=9.6, color=SOFT)
    b.minorticks_off()
    b.grid(axis="y", color=RULE, lw=.6, alpha=.7)
    bare(b)
    # wye
    x2 = 7.62
    head(x2, line - .17, "Three quarks: a wye")
    px, py, q = x2 + .98, line - 1.62, .80
    spots = [(px + q * math.cos(math.radians(t)), py + q * math.sin(math.radians(t))) for t in (90, 210, 330)]
    for i in range(3):
        s, e = spots[i], spots[(i + 1) % 3]
        a.plot([s[0], e[0]], [s[1], e[1]], color=RULE, lw=1.4, ls=(0, (4, 3)), zorder=1)
    for i, s in enumerate(spots):
        a.plot([px, s[0]], [py, s[1]], color=ODD, lw=4.2, solid_capstyle="round", zorder=2)
        a.add_patch(Circle(s, .165, fc=PAPER, ec=ODD, lw=2, zorder=4))
        a.text(s[0], s[1] - .01, "abc"[i], fontsize=10.6, weight="bold", ha="center", va="center", zorder=5)
    a.add_patch(Circle((px, py), .07, fc=INK, ec="none", zorder=5))
    a.text(x2 + 2.18, line - .62, "Far apart, whole lines meet in one joint.\nA side of a delta would have to carry\nhalf a line. The three phases add to\nnothing at the joint, so the wye needs\nno neutral wire.", fontsize=10.1, va="top", linespacing=1.4)
    a.text(x2 + 2.18, line - 1.82, "Close in, each pair pulls for itself.\nPublished calculations find just that:\na delta to about 0.7 fm, a wye far out.", fontsize=10.1, va="top", linespacing=1.4, color=SOFT)
    fig.savefig(os.path.join(folder, "electron_as_a_switch_state.png"), facecolor=PAPER)
    plt.close(fig)


def walls():
    w, h = 12.8, 8.9
    fig, a = sheet(w, h, "What can hold a quark in: walls that stay shut to a weak field",
                   "Field lines from one load to its opposite, eight voxels apart, through the walls of an uneven foam. Plain walls let the lines spread, and either\nload can go free. If every wall keeps back a small fixed voltage, the lines stay in a bundle, and every further voxel costs the same.")
    head = lambda x, y, t: a.text(x, y, t, fontsize=13.3, weight="bold", va="top")
    top = h - 1.42
    wide, tall = 5.75, 3.05
    for k, (name, title) in enumerate((("plain", "Plain walls: the lines spread"), ("shut", "Walls shut to a weak field: they stay bundled"))):
        x0 = .45 + 6.15 * k
        head(x0, top, title)
        d = json.load(open(os.path.join(HERE, "lines_%s.json" % name)))
        b = fig.add_axes([x0 / w, (top - .42 - tall) / h, wide / w, tall / h], facecolor="#f5f7fa")
        mid = 12
        b.set_xlim(mid - 7.2, mid + 7.2)
        b.set_ylim(mid - 7.2 * tall / wide, mid + 7.2 * tall / wide)
        parts, thick = [], []
        for i, j, f in d["walls"]:
            p, q = d["places"][str(i)], d["places"][str(j)]
            if abs(f) > 3e-4:
                parts.append([(p[0], p[1]), (q[0], q[1])])
                thick.append(min(15 * abs(f) ** .75, 6.5))
        b.add_collection(LineCollection(parts, linewidths=thick, colors=STEP if name == "plain" else ODD, capstyle="round", alpha=.85))
        for v, sign in zip(d["voxels"], "+−"):
            p = d["places"][str(v)]
            b.add_patch(Circle((p[0], p[1]), .52, fc=INK, ec=PAPER, lw=1.4, zorder=5))
            b.text(p[0], p[1] - .03, sign, color=PAPER, fontsize=13, weight="bold", ha="center", va="center", zorder=6)
        b.set_xticks([])
        b.set_yticks([])
        bare(b, ())
    a.text(.45, top - .42 - tall - .10, "An electron: three phases in step. Its walls stay plain at every size.", fontsize=10.3, va="top")
    a.text(6.6, top - .42 - tall - .10, "A quark: three phases that differ. Its walls shut some 10¹³ voxels out.", fontsize=10.3, va="top")
    line = top - 4.02
    a.plot([.45, w - .45], [line, line], color=RULE, lw=1)
    # cost of one more voxel
    head(.45, line - .17, "What one more voxel of distance costs")
    a.text(.45, line - .50, "against its cost at two to four voxels", fontsize=9.6, color=SOFT, va="top")
    b = fig.add_axes([.062, .56 / h, .365, 1.72 / h], facecolor="none")
    box = json.load(open(os.path.join(HERE, "check_1.json")))
    for law, tint, text, at in (("plain", STEP, "plain walls: falls to nothing", (9.2, .24)), ("shut", ODD, "shut walls: settles at the wall’s own voltage", (7.4, .88))):
        mean = [(p + q) / 2 for p, q in zip(fv.steps(1, law), fv.steps(2, law))]
        near, far = box[law]["steps at 2 to 4, 4 to 6, 6 to 8"], box[law]["steps at 12 to 16, 16 to 20, 20 to 24"]
        b.plot([3, 5, 7, 14, 18, 22], [x / near[0] for x in near + far], color=tint, lw=2.2, zorder=2)
        b.plot([3, 5, 7], [x / mean[0] for x in mean], "o", ms=8, color=tint, mec=PAPER, mew=1.3, zorder=3)
        b.text(*at, text, fontsize=10, va="center")
    b.set_xlim(2, 23)
    b.set_ylim(0, 1.08)
    b.set_xticks([4, 8, 12, 16, 20], ["4", "8", "12", "16", "20 voxels apart"], fontsize=9.6, color=SOFT)
    b.set_yticks([0, .5, 1], ["0", "½", "1"], fontsize=9.6, color=SOFT)
    b.grid(axis="y", color=RULE, lw=.6, alpha=.7)
    bare(b)
    a.text(.80, .16, "dots: the foam. Lines: the same law without any foam", fontsize=9.2, color=SOFT)
    # channels
    x2 = 6.60
    head(x2, line - .17, "Why color’s walls shut and light’s do not")
    a.text(x2, line - .50, "channels left, one over twice the strength, by size, from measured strengths", fontsize=9.6, color=SOFT, va="top")
    b = fig.add_axes([(x2 + .42) / w, .56 / h, .405, 1.72 / h], facecolor="none")
    import od_numbers as n
    y = np.array([0.6 * (1 - n.SPLIT) * n.LIGHT, n.SPLIT * n.LIGHT, 1 / n.STRONG])
    gev = np.logspace(np.log10(n.VOXEL_GEV), np.log10(n.Z), 40)
    at = np.array([n.three(n.Z, y, g) if g > n.Z * 1.001 else y for g in gev])
    size = n.HBARC * 1e-15 / gev
    low = np.logspace(np.log10(n.Z), np.log10(1.0), 14)[1:]
    color = np.concatenate([at[:, 2] / 2, [1 / (2 * n.strong(n.Z, n.STRONG, g)) for g in low]])
    b.set_xscale("log")
    b.set_xlim(2e-29, 2e-13)
    b.set_ylim(0, 74)
    b.axvline(.84e-15, color=SOFT, lw=1, ls=(0, (3, 3)))
    b.plot(size, (5 / 3 * at[:, 0] + at[:, 1]) / 2, color=STEP, lw=2.4)
    b.plot([size[-1], 3.86e-13], [n.LIGHT / 2, 137.036 / 2], color=STEP, lw=2.4)
    b.plot(np.concatenate([size, n.HBARC * 1e-15 / low]), color, color=ODD, lw=2.4)
    b.text(2.6e-22, 52, "light: phases in step just add up", fontsize=10, ha="center", va="top")
    b.text(1.2e-23, 30, "color: phases that mix lose a little\nat every doubling", fontsize=10, ha="center", va="center", linespacing=1.3)
    b.text(1.3e-15, 22, "size of a\nproton", fontsize=9.6, color=SOFT, va="center", ha="left", linespacing=1.3)
    b.set_xticks([1e-28, 1e-24, 1e-20, 1e-16], ["10⁻²⁸ m", "10⁻²⁴", "10⁻²⁰", "10⁻¹⁶"], fontsize=9.6, color=SOFT)
    b.set_yticks([0, 20, 40, 60], ["0", "20", "40", "60"], fontsize=9.6, color=SOFT)
    b.minorticks_off()
    b.grid(axis="y", color=RULE, lw=.6, alpha=.7)
    bare(b)
    fig.savefig(os.path.join(folder, "walls_shut_to_a_weak_field.png"), facecolor=PAPER)
    plt.close(fig)


if __name__ == "__main__":
    switches()
    walls()
