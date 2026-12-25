"""Draws one_electron_left.png: where the electron's wave sits, how often a flat wall has an electron without weight, and the lowest levels on the
voxels' surface. All from the saved outputs. Usage: sg_picture.py <folder>"""
import json, os, sys

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
from scipy.special import j1

INK, SOFT, FACE, BACK, RIM, BLUE, ORANGE = "#191919", "#666666", "#EEF1F6", "#D5DBE4", "#A9B3C1", "#257DE0", "#F47230"
folder = sys.argv[1]
read = lambda name: json.load(open(os.path.join(folder, name + ".json"), encoding="utf-8"))
wall = {flow: read("wall_%s_24_12_full" % flow) for flow in ("shared", "electric")}


def axes(ax, x, y):
    ax.set_xlim(*x)
    ax.set_ylim(*y)
    ax.tick_params(length=0, labelsize=9, colors=SOFT)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    for s in ("left", "bottom"):
        ax.spines[s].set_color(RIM)


def place(ax):
    """What an end costs on the two sides of the surface, and where the wave of the lightest end sits."""
    share = np.array(wall["shared"]["where the four waves nearest nought sit at rest, grain by grain, for each wall"])
    deep = wall["shared"]["grains to each side"]
    assert abs(share.sum() - 2) < 1e-9
    side = 6
    p = share[deep - side:deep + side]                                                            # the first half of the layers is the gap side, the second the voxel side
    ax.add_patch(Rectangle((0, -.95), side, 2.2, facecolor=BACK, alpha=.55, edgecolor="none", zorder=0))
    ax.add_patch(Rectangle((-side, -.95), side, 2.2, facecolor=FACE, alpha=.6, edgecolor="none", zorder=0))
    for n, v in enumerate(p):
        ax.add_patch(Rectangle((n - side + .06, 0), .88, v, facecolor=BLUE, edgecolor="none", zorder=3))
    ax.plot((-side, 0, 0, side), (.5, .5, -.5, -.5), color=INK, lw=2, zorder=4, solid_joinstyle="miter")
    ax.axhline(0, color=RIM, lw=1, zorder=2)
    ax.text(-side + .25, .56, "costs ½", color=INK, fontsize=10, va="bottom")
    ax.text(side - .2, -.57, "costs −½: ends come\nup in pairs by themselves", color=INK, fontsize=10, va="top", ha="right", linespacing=1.3)
    ax.text(-side + .25, 1.17, "gap", color=SOFT, fontsize=10, va="top")
    ax.text(side - .2, 1.17, "voxel", color=SOFT, fontsize=10, va="top", ha="right")
    ax.text(1.35, .35, "the electron's wave\n(share in each grain)", color=INK, fontsize=9.5, va="center", linespacing=1.3)
    axes(ax, (-side, side), (-.95, 1.25))
    ax.set_xticks((-4, -2, 0, 2, 4))
    ax.set_yticks(())
    ax.set_xlabel("grains from the voxel's surface", color=SOFT, fontsize=9)


def along(ax):
    """The levels nearest nought, up and down, for waves that run slantwise along a flat wall."""
    top = 4.45
    for flow, color in (("shared", BLUE), ("electric", ORANGE)):
        k, e = np.array(wall[flow]["the least level along the slant, from rest to the shortest wave"]).T
        for s in (1, -1):
            ax.plot(k, s * e, color=color, lw=2.2, zorder=4, solid_capstyle="round")
    x = np.linspace(0, top, 200)
    for s in (1, -1):
        ax.plot(x, s * 2 * j1(x), color=SOFT, lw=1.5, ls=(0, (4, 3)), zorder=3)
    ax.axhline(0, color=RIM, lw=1, zorder=2)
    for at, color in ((0, BLUE), (3.832, "white")):
        ax.plot(at, 0, "o", ms=8.5, mfc=color, mec=BLUE if at == 0 else SOFT, mew=1.6, zorder=6, clip_on=False)
    ax.text(.14, 2.33, "electric current:\nnone", color=INK, fontsize=10, va="bottom", linespacing=1.25)
    ax.text(.3, -.0, "one", color=INK, fontsize=10, va="center", fontweight="bold")
    ax.text(3.83, .33, "last step:\na twin", color=SOFT, fontsize=9.5, va="bottom", ha="center", linespacing=1.25)
    ax.text(2.42, -2.72, "flow like power\n(same for + and −)", color=INK, fontsize=10, va="center", ha="left", linespacing=1.25)
    ax.plot((2.12, 2.36), (-2.72, -2.72), color=BLUE, lw=2.2)
    axes(ax, (0, top), (-3.2, 3.2))
    ax.set_xticks((0, 1, 2, 3, 4))
    ax.set_yticks((-2, 0, 2))
    ax.set_yticklabels(("−2", "0", "2"))
    ax.set_xlabel("wavenumber × one step", color=SOFT, fontsize=9)
    ax.set_ylabel("level, in top speed / grain", color=SOFT, fontsize=9, labelpad=2)


def surface(ax):
    """The levels nearest nought on the voxels' surface itself, up and down, in units of top speed over voxel radius."""
    full, hollow, none = read("net_10_full_shared_2p5"), read("skin_20_0p5240_0p20_2p8"), read("net_10_full_electric_5")
    assert none["levels there"] == 0 and none["level nearest nought in v/R"] > 10
    ax.axhline(0, color=RIM, lw=1, zorder=1)
    for x, run in ((0, full), (1, hollow)):
        assert run["looked within, in v/R"] >= 2.5
        for e in [e for e in run["levels there in v/R, each up and down"] if abs(e) < 2.5]:
            near = abs(e) < .3
            for s in (1, -1):
                ax.plot((x - .3, x + .3), (s * e, s * e), color=BLUE if near else RIM, lw=3.4 if near else 2.2, zorder=4 if near else 3, solid_capstyle="butt")
    ax.text(2, 0, "nothing\nhere: the\nnearest\nis at 11", color=INK, fontsize=9.5, ha="center", va="center", linespacing=1.3, bbox=dict(facecolor="white", edgecolor="none", pad=2), zorder=5)
    ax.text(.5, .42, "one\nelectron", color=INK, fontsize=9.5, va="bottom", ha="center", linespacing=1.2, fontweight="bold")
    axes(ax, (-.45, 2.5), (-2.5, 2.5))                                                            # as far as both runs looked
    ax.set_xticks((0, 1, 2))
    ax.set_xticklabels(("flow like\npower", "the same,\nhollow voxel", "electric\ncurrent"), color=INK, fontsize=9, linespacing=1.25)
    ax.set_yticks((-2, -1, 0, 1, 2))
    ax.set_yticklabels(("−2", "−1", "0", "1", "2"))
    ax.set_ylabel("level, in top speed / voxel radius", color=SOFT, fontsize=9, labelpad=2)


shows = [(place, "An end costs nothing just\nat the voxel's surface", "There the electron's wave sits. It reaches a few\ngrains into voxel and gap."),
         (along, "On a flat patch it is one.\nWith an electric current, none", "A circle is an electron without weight. Dashed: an\nend that only walks on the surface."),
         (surface, "On the voxels' surface:\none again, or none", "Each bar is a level. An electron has two up and two\ndown, one for each spin.")]
fig = plt.figure(figsize=(12.6, 5.0), dpi=170, facecolor="white")
for n, (draw, head, foot) in enumerate(shows):
    left = .012 + .335 * n
    draw(fig.add_axes((left + .035, .245, .262, .575)))
    fig.text(left, .975, head, color=INK, fontsize=11.5, fontweight="bold", va="top", linespacing=1.3)
    fig.text(left, .095, foot, color=SOFT, fontsize=9.8, va="top", linespacing=1.4)
fig.savefig(os.path.join(folder, "one_electron_left.png"), facecolor="white", bbox_inches="tight", pad_inches=.12)
