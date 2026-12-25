"""Draws pushed_gaps.png: a cut through voxels and gaps with a new voxel starting in every gap, the levels at the middle as the push grows, and what eight gaps
that push by unequal amounts do to the voxels between them. All numbers from the saved outputs. Usage: fr_picture.py <folder>"""
import glob, json, math, os, sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Circle, FancyArrowPatch, Rectangle

INK, SOFT, FACE, BACK, RIM, BLUE, ORANGE = "#191919", "#666666", "#EEF1F6", "#D5DBE4", "#A9B3C1", "#257DE0", "#F47230"
folder = sys.argv[1]
read = lambda name: json.load(open(os.path.join(folder, name + ".json"), encoding="utf-8"))


def axes(ax, x, y):
    ax.set_xlim(*x)
    ax.set_ylim(*y)
    ax.tick_params(length=0, labelsize=9, colors=SOFT)
    ax.minorticks_off()
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    for s in ("left", "bottom"):
        ax.spines[s].set_color(RIM)


def cut(ax):
    """The four-port surface on a plane that holds the middles of voxels, of gaps and of the necks between them. In one stuff the pull is the same at every grain."""
    alike = read("stress_20")["one stuff"]["all gaps alike"]
    assert alike["spread there over its mean"] < 1e-6 and abs(alike["mean pull in voxels"] / alike["mean push in gaps"] - 1) < 1e-6
    wide, low, high = 2 * math.pi, -.75 * math.pi, 1.0 * math.pi                                  # one row of voxels and one of gaps, and a little more
    u, z = np.meshgrid(np.linspace(0, wide, 700), np.linspace(low, high, 500))
    value = lambda u, z: np.cos(u) ** 2 * np.cos(z) - np.sin(u) ** 2 * np.sin(z)
    r2 = math.sqrt(2)                                                                             # the plane runs along a diagonal, so lengths along it are longer by this
    ax.contourf(u * r2, z, value(u, z), levels=(-2, 0, 2), colors=(ORANGE, BLUE), alpha=.30, zorder=1)
    ax.contour(u * r2, z, value(u, z), levels=(0,), colors=(RIM,), linewidths=1.6, zorder=2)
    spots = [(u, z, 1 if value(u, z) > 0 else -1) for u in np.arange(0, 2.01, .5) * math.pi for z in np.arange(-1, 1.51, .5) * math.pi if abs(abs(value(u, z)) - 1) < 1e-9]
    for u, z, side in spots:
        if side < 0 and .5 < u * r2 < wide * r2 - .5 and low + .9 < z < high - .9:
            ax.add_patch(Circle((u * r2, z), .42, facecolor="white", edgecolor=INK, lw=1.2, ls=(0, (3, 2)), zorder=4))
            for a in np.radians((45, 135, 225, 315)):
                ax.add_patch(FancyArrowPatch((u * r2 + .50 * math.cos(a), z + .50 * math.sin(a)), (u * r2 + .98 * math.cos(a), z + .98 * math.sin(a)), arrowstyle="-|>", mutation_scale=9, color=INK, lw=1.2, zorder=4))
    ax.set_xlim(0, wide * r2)
    ax.set_ylim(low, high)
    ax.set_aspect("equal")
    ax.set_xticks(())
    ax.set_yticks(())
    for s in ax.spines.values():
        s.set_color(RIM)
    return spots


def levels(ax):
    """All levels at the middle as the push grows, the four lowest ways to stand; and the four near nought with all 24 ways."""
    room = read("window")["short"]["room for the push"] * 5
    rows = sorted((d["push in v/R"], d["levels there in v/R, each up and down"]) for d in (json.load(open(f)) for f in glob.glob(os.path.join(folder, "push_10_short_*.json"))))
    ax.add_patch(Rectangle((room, -3), 20, 6, facecolor=FACE, edgecolor="none", zorder=0))
    for x, e in rows:
        near = sorted(abs(v) for v in e)[:2] if x < room else [-1, -1]
        for v in sorted(set(round(abs(v), 6) for v in e)):
            for way in (1, -1):
                ax.plot(x, way * v, "o", ms=5.5 if v <= near[1] + 1e-6 else 4, color=INK if v <= near[1] + 1e-6 else RIM, mec="white", mew=.6, zorder=4 if v <= near[1] + 1e-6 else 3)
    line = [(x, min(abs(v) for v in e)) for x, e in rows if x < room]
    for way in (1, -1):
        ax.plot([x for x, _ in line], [way * v for _, v in line], color=INK, lw=1.8, zorder=2)
    ax.text(8.6, .52, "one light electron", color=INK, fontsize=10, ha="center", fontweight="bold")
    ax.text(19.9, 2.62, "more\nwaves", color=INK, fontsize=9.5, ha="center", va="top", linespacing=1.2)
    ax.text(4.6, 1.72, "other levels", color=SOFT, fontsize=9.5, ha="left", va="top")
    axes(ax, (-.6, 21.4), (-2.7, 2.7))
    ax.set_xticks((0, 5, 10, 15, 20))
    ax.set_yticks((-2, -1, 0, 1, 2))
    ax.set_yticklabels(("−2", "−1", "0", "1", "2"))
    ax.set_ylabel("level, in v/R", color=SOFT, fontsize=9, labelpad=2)
    ax.set_xlabel("push, in v/R", color=SOFT, fontsize=9)


def unequal(ax):
    """Push in the eight gaps and pull in the eight voxels, for one drawing, in units of the voxels' pull."""
    d = read("gaps_10_0")
    push = [2 * a - 1 for a in d["pushes over their mean"]]
    pull = d["pull in the voxels, least and greatest over the mean"]
    assert abs(pull[0] - 1) < 1e-6 and abs(pull[1] - 1) < 1e-6 and abs(sum(push) - 8) < 1e-6
    for i, v in enumerate(push):
        ax.bar(i, v, width=.72, color=ORANGE if v > 0 else BLUE, zorder=3)
    for i in range(8):
        ax.bar(9.4 + i, -1, width=.72, color=BLUE, zorder=3)
    ax.plot((-.7, 17.1), (0, 0), color=RIM, lw=1.2, zorder=4)
    ax.text(3.5, -2.0, "eight gaps", color=INK, fontsize=10, ha="center", va="center")
    ax.text(12.9, -2.0, "eight voxels", color=INK, fontsize=10, ha="center", va="center")
    ax.text(12.9, .22, "all pulled alike", color=INK, fontsize=10, ha="center", va="bottom", fontweight="bold")
    axes(ax, (-.9, 17.2), (-2.3, 3.6))
    ax.spines["bottom"].set_visible(False)
    ax.set_xticks(())
    ax.set_yticks((-1, 0, 1, 2, 3))
    ax.set_yticklabels(("−1", "0", "1", "2", "3"))
    ax.set_ylabel("pull (down) and push (up)", color=SOFT, fontsize=9, labelpad=2)


shows = [(cut, "New voxels that start in the gaps push.\nThe voxels between them are pulled", "A cut through the net. Same stuff on both sides: only the\ndashed new voxels, never finished, make them unlike."),
         (levels, "Exactly one light electron stays,\nover a wide range of push", "R is a voxel's radius, v the electron's top speed. At no push\nit is light as well, but not bound to the voxels' surface."),
         (unequal, "They need not start evenly: every\nvoxel feels the same pull", "One of three drawings by lot. Each of the three leaves\none light electron too.")]
fig = plt.figure(figsize=(12.9, 5.0), dpi=170, facecolor="white")
for n, (draw, head, foot) in enumerate(shows):
    left = .012 + .338 * n
    ax = fig.add_axes((left + (0 if n == 0 else .035), .235 if n else .20, .297 if n == 0 else .262, .565 if n else .62))
    draw(ax)
    if n == 0:
        for x, color, words in ((0, ORANGE, "gap, pushed"), (.40, BLUE, "voxel, pulled")):
            ax.add_patch(Rectangle((x, -.115), .035, .055, facecolor=color, alpha=.30, edgecolor=RIM, transform=ax.transAxes, clip_on=False))
            ax.text(x + .055, -.088, words, color=INK, fontsize=10, va="center", transform=ax.transAxes)
    fig.text(left, .975, head, color=INK, fontsize=11.5, fontweight="bold", va="top", linespacing=1.3)
    fig.text(left, .095, foot, color=SOFT, fontsize=9.8, va="top", linespacing=1.4)
fig.savefig(os.path.join(folder, "pushed_gaps.png"), facecolor="white", bbox_inches="tight", pad_inches=.12)
