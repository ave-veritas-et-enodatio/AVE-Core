"""Draws the_trembling_lines_it_up.png: a wall of two-ended pieces before and after, and when its own trembling puts all heavy ends on one side.
Usage: fc_picture.py <folder with ends_full_*_2.json> <out>      (needs matplotlib)"""
import glob, json, os, sys
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

INK, SOFT, GRID, PALE, BLUE, ORANGE = "#191919", "#666666", "#e7e7e7", "#b4b4b4", "#257de0", "#f47230"
GREEN, VIOLET = "#0f9d6e", "#7b56d8"                                          # the two arrangements; blue and orange are the two ends
rows = []
for name in glob.glob(os.path.join(sys.argv[1], "ends_full_*_2.json")):
    r = json.load(open(name)); v = r["rows"]; one = v["all on one side"]; dice = np.mean([x for k, x in v.items() if "random" in k])
    rows.append((r["cross"], 1e3 * (v["by turns"] / one - 1), 1e3 * (dice / one - 1)))
x, turns, dice = np.array(sorted(rows)).T; turn = np.interp(0, -turns, x)
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 10})


def wall(ax, up, middle, bow):
    """Pieces side by side; up says on which side the heavy end is; bow is how far the wall's middle rises."""
    n = len(up); t = np.linspace(-1, 1, n); at = np.c_[5 * t, middle + bow * (1 - t * t)]; way = np.c_[2 * bow * t / 5, np.ones(n)]; way /= np.linalg.norm(way, axis=1)[:, None]
    top, low = at + .33 * way, at - .33 * way
    for i in range(n - 1):
        for a, b in ((top[i], low[i + 1]), (low[i], top[i + 1])): ax.plot(*np.c_[a, b], color=PALE, lw=.9, zorder=1)
    for face in (top, low): ax.plot(*face.T, color=INK, lw=2.4, zorder=2, solid_capstyle="round")
    for a, b, s in zip(top, low, up):
        ax.plot(*np.c_[a, b], color=SOFT, lw=1.3, zorder=2); heavy, light = (a, b) if s > 0 else (b, a)
        ax.plot(*heavy, "o", ms=12.5, color=BLUE, mec="white", mew=1.4, zorder=4); ax.plot(*light, "o", ms=6, color=ORANGE, mec="white", mew=1, zorder=4)


def sketch(ax):
    wall(ax, [1, -1, -1, 1, -1, 1, 1, -1, 1, -1, -1, 1, 1], 3.05, 0); wall(ax, [1] * 13, 0, .62)
    ax.annotate("", (0, 1.5), (0, 2.28), arrowprops=dict(arrowstyle="-|>", color=SOFT, lw=1.6)); ax.text(.22, 1.9, "it trembles, always", color=SOFT, fontsize=9.3, va="center")
    ax.text(-5.2, 3.95, "ends at random: no steady bend", color=INK, fontsize=9.8, va="center"); ax.text(-5.2, -.95, "ends lined up: a small steady bend is left", color=INK, fontsize=9.8, va="center")
    ax.set_xlim(-5.45, 5.45); ax.set_ylim(-1.25, 4.25); ax.axis("off")


def cost(ax):
    ax.axvspan(0, turn, color=INK, alpha=.045, lw=0); ax.axhline(0, color=INK, lw=1.4, zorder=2)
    ax.plot(x, turns, color=VIOLET, lw=2.3, marker="o", ms=4, zorder=3); ax.plot(x, dice, color=GREEN, lw=2.3, marker="o", ms=4, zorder=3)
    ax.text(.20, .83, "heavy ends by turns", color=INK, fontsize=9.3, va="bottom"); ax.text(.075, .31, "at random", color=INK, fontsize=9.3, va="bottom")
    ax.text(1.49, .03, "all heavy ends on one side", color=INK, fontsize=9.3, ha="right", va="bottom")
    ax.text(.03, -.47, "here the trembling\nlines them up", color=INK, fontsize=9.3, va="bottom", linespacing=1.35); ax.text(turn + .04, .80, "here it does not", color=INK, fontsize=9.3, va="bottom")
    ax.set_xlim(0, 1.5); ax.set_ylim(-.53, 1.); ax.set_yticks([-.5, 0, .5, 1], ["−0.5", "0", "0.5", "1"]); ax.set_xticks([0, .5, 1, 1.5], ["0", "half as strong", "as strong", "1.5 times"])
    for side in ("top", "right", "left", "bottom"): ax.spines[side].set_visible(False)
    ax.grid(axis="y", color=GRID, lw=1, zorder=0); ax.set_axisbelow(True); ax.tick_params(length=0, labelcolor=SOFT, labelsize=9)
    ax.set_xlabel("springs from face to face, against the springs within a face", color=SOFT, fontsize=9)


fig = plt.figure(figsize=(11.4, 4.9), dpi=160, facecolor="white"); grid = fig.add_gridspec(1, 2, left=.016, right=.965, top=.78, bottom=.18, wspace=.13, width_ratios=[1.08, 1])
a, b = fig.add_subplot(grid[0, 0]), fig.add_subplot(grid[0, 1]); sketch(a); cost(b)
for ax, title, below in ((a, "One boundary, two slightly different sides", "Every piece has a heavy and a light end. The springs are the same on\nboth faces, so at rest the two sides are exactly alike."),
                         (b, "When its own trembling lines it up", "Extra energy of the trembling, in thousandths, over that of a wall\nwith all heavy ends on one side. The lowest line is the one that wins.")):
    left = ax.get_position().x0 - (0 if ax is a else .03)
    fig.text(left, .945, title, color=INK, fontsize=11.5, fontweight="bold", va="bottom"); fig.text(left, .93, below, color=SOFT, fontsize=9.3, va="top", linespacing=1.35)
fig.text(.016, .02, "Left: a sketch, bend much exaggerated. Thick: springs within a face. Thin: springs from face to face. Right: calculated for 16 by 16 pieces, heavy to light as 2 to 1.\nPut in: that a piece has a heavy and a light end, can turn over, and can change places along the boundary. The bend that is left is what gives the electron its weight here.", color=SOFT, fontsize=8.3, linespacing=1.35)
fig.savefig(sys.argv[2], facecolor="white"); print("crossing at", turn)
