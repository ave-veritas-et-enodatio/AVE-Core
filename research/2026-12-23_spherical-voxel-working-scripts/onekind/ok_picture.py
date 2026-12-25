"""Draws one_kind_of_voxel.png: what turning is worth by angle, from how many places on a voxel it pays, and the one place where filled and empty levels of the
vacuum meet. All numbers from the saved outputs. Usage: ok_picture.py <folder of the outputs> <picture>"""
import glob, json, os, sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

INK, SOFT, RIM, BLUE, ORANGE, SEA = "#191919", "#666666", "#A9B3C1", "#257DE0", "#F47230", "#E3EBF6"
folder, picture = sys.argv[1:3]
read = lambda name: json.load(open(os.path.join(folder, name + ".json"), encoding="utf-8"))


def axes(ax, x, y):
    ax.set_xlim(*x)
    ax.set_ylim(*y)
    ax.tick_params(length=0, labelsize=9, colors=SOFT)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    for s in ("left", "bottom"):
        ax.spines[s].set_color(RIM)


def by_angle(ax):
    for units, color, words, at in (("0.5", BLUE, "half a unit\nof turning", (133, .125)), ("1", ORANGE, "a whole unit", (122, .80))):
        d = sorted((json.load(open(f)) for f in glob.glob(os.path.join(folder, "star_%s_*.json" % units))), key=lambda d: d["degrees"])
        ax.plot([r["degrees"] for r in d], [r["lowest"] - r["excluding, lowest"] for r in d], color=color, lw=2.2, zorder=3)
        ax.text(*at, words, color=INK, fontsize=9.8, ha="left", va="bottom", linespacing=1.25)
    ax.plot([120], [0], "o", color=BLUE, ms=9, mec="white", mew=1.2, zorder=5, clip_on=False)
    ax.annotate("a third of a turn", (120, .008), (94, .035), color=INK, fontsize=9.8, ha="right", va="center", fontweight="bold", arrowprops=dict(arrowstyle="-", color=SOFT, lw=.9, shrinkB=5))
    ax.text(4, .775, "no turn", color=SOFT, fontsize=9.5, ha="left", va="bottom")
    axes(ax, (0, 180), (0, .85))
    ax.set_xticks((0, 60, 120, 180))
    ax.set_yticks((0, .2, .4, .6, .8))
    ax.set_xlabel("turn at each crossing, in degrees", color=SOFT, fontsize=9)
    ax.set_ylabel("lowest level above the best one, in hops", color=SOFT, fontsize=9, labelpad=3)


def by_places(ax):
    d = read("places")
    gain = [next(v["gain by turning"] for k, v in d.items() if k.startswith("star, %d places" % n)) for n in (1, 2, 3, 4)]
    ax.axhline(0, color=RIM, lw=1, zorder=1)
    for n, g in enumerate(gain, 1):
        ax.bar(n, g, width=.52, color=BLUE if g > 0 else ORANGE, zorder=2)
        ax.text(n, g + (.07 if g > 0 else -.07), ("+%.2f" if g > 0 else "−%.2f") % abs(g), color=INK, fontsize=10, ha="center", va="bottom" if g > 0 else "top")
    ax.text(.68, 1.35, "one place:\nthe voxel of\nthe last step", color=SOFT, fontsize=9.3, ha="left", va="center", linespacing=1.25)
    ax.plot([1, 1], [.92, .08], color=SOFT, lw=.9)
    axes(ax, (.5, 4.5), (-.8, 2.95))
    ax.spines["bottom"].set_visible(False)
    ax.set_xticks((1, 2, 3, 4))
    ax.set_yticks((0, 1, 2))
    ax.set_xlabel("places for charges on a voxel", color=SOFT, fontsize=9)
    ax.set_ylabel("gained by turning, in hops", color=SOFT, fontsize=9, labelpad=3)


def one_place(ax):
    cuts = read("cut_4")["cuts"]
    for name, style, words, where in (("along a port", "-", "along a port", None), ("along a cube axis", (0, (5, 2)), "along a cube axis", None), ("along a face diagonal", (0, (1.2, 1.6)), "along a face diagonal", None)):
        k, e = cuts[name]["wave number"], [r[0] for r in cuts[name]["levels"]]
        both, up = [-x for x in k[::-1]] + k, e[::-1] + e
        for s in (1, -1):
            ax.plot(both, [s * x for x in up], color=BLUE if s < 0 else ORANGE, lw=2, ls=style, zorder=3, label=words if s < 0 else None)
    ax.axhspan(-9, 0, color=SEA, zorder=0, lw=0)
    ax.plot([0], [0], "o", color=INK, ms=8, mec="white", mew=1.2, zorder=6)
    ax.text(0, 5.55, "empty", color=SOFT, fontsize=9.5, ha="center", va="center")
    ax.text(0, -5.55, "filled", color=SOFT, fontsize=9.5, ha="center", va="center")
    ax.annotate("the one\nlight electron", (0, .12), (0, 2.75), color=INK, fontsize=9.8, ha="center", va="bottom", fontweight="bold", linespacing=1.2, arrowprops=dict(arrowstyle="-", color=SOFT, lw=.9, shrinkB=4))
    axes(ax, (-2.72, 2.72), (-6.6, 6.6))
    ax.set_xticks((-2, 0, 2))
    ax.set_xticklabels(("−2", "0", "2"))
    ax.set_yticks((-4, 0, 4))
    ax.set_yticklabels(("−4", "0", "4"))
    ax.set_xlabel("wave number × contact length", color=SOFT, fontsize=9)
    ax.set_ylabel("level, in hops", color=SOFT, fontsize=9, labelpad=1)
    lines = [plt.Line2D([], [], color=SOFT, lw=1.6, ls=s) for s in ("-", (0, (5, 2)), (0, (1.2, 1.6)))]
    ax.legend(lines, ("port", "cube axis", "face diagonal"), title="waves along a", loc="upper center", bbox_to_anchor=(.5, -.16), ncol=3, frameon=False, fontsize=8.8, title_fontsize=8.8, labelcolor=SOFT, handlelength=2.1, columnspacing=1.1, handletextpad=.5)


plt.rcParams["font.family"] = "DejaVu Sans"
fig, ax = plt.subplots(1, 3, figsize=(13.2, 4.9), gridspec_kw={"wspace": .27, "left": .05, "right": .985, "top": .80, "bottom": .22, "width_ratios": (1.05, .85, 1.0)})
for a, f, head, sub in zip(ax, (by_angle, by_places, one_place), ("The vacuum gains when voxels turn", "Two places on a voxel are enough", "One light electron, and no other"),
                           ("One voxel with its four neighbors", "The same five voxels, plain hops only", "Levels of the endless net, voxels turning")):
    f(a)
    a.set_title(head + "\n", loc="left", fontsize=12.2, fontweight="bold", color=INK, pad=10)
    a.text(0, 1.035, sub, transform=a.transAxes, fontsize=9.8, color=SOFT, ha="left", va="bottom")
fig.savefig(picture, dpi=200, facecolor="white", bbox_inches="tight", pad_inches=.18)
