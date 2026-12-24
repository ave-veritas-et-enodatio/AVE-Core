"""Draws steam_and_dial.png: what a boil holds and what it leaves loose, and the electron's weight against the dial for three grain sizes when voxel and gap are exactly alike.
Usage: bo_picture.py          (needs setting_{10,14,20}_{0,1,2,3}.json)"""
import json, os
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = os.path.dirname(os.path.abspath(__file__))
INK, SOFT, GRID, WAVE = "#191919", "#666666", "#e7e7e7", "#f47230"
RAMP = ["#5b9ff0", "#257de0", "#0f4f9e"]                                                         # one hue, finer grain darker
WARM_WATER, BOIL_AWAY, WARM_STEAM = 4.22, 2257., 2.08                                             # kJ for a kilogram and a degree, kJ for a kilogram, at one atmosphere (standard)
load = lambda name: json.load(open(os.path.join(HERE, name + ".json")))
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 10})


def plain(ax):
    for side in ("top", "right", "left"): ax.spines[side].set_visible(False)
    ax.spines["bottom"].set_color(GRID); ax.tick_params(color=GRID, labelcolor=SOFT, labelsize=9)


def pot(top, low):
    """A kilogram of water in an open pot, heated steadily."""
    q = np.linspace(-420, BOIL_AWAY + 210, 800); T = np.where(q < 0, 100 + q / WARM_WATER, np.where(q > BOIL_AWAY, 100 + (q - BOIL_AWAY) / WARM_STEAM, 100.)); steam = np.clip(q / BOIL_AWAY, 0, 1) * 100
    for ax, y, tone, ticks, lim in ((top, T, INK, [0, 100, 200], (-20, 225)), (low, steam, WAVE, [0, 50, 100], (-8, 112))):
        ax.axvspan(0, BOIL_AWAY, color="#f3f2ee", lw=0, zorder=0); ax.plot(q, y, color=tone, lw=2.2, zorder=3); ax.set_xlim(q[0], q[-1]); ax.set_ylim(*lim); ax.set_yticks(ticks); plain(ax)
    top.set_xticks([]); top.set_yticks([0, 100, 200], ["0", "100", "200 °C"]); low.set_yticks([0, 50, 100], ["0", "50", "100%"]); low.set_xticks([]); low.set_xlabel("heat put in", color=SOFT, fontsize=9)
    top.text(BOIL_AWAY / 2, 116, "temperature: held", ha="center", va="bottom", color=INK, fontsize=9.8); low.text(60, 99, "share of steam:\ngoes with the heat", ha="left", va="top", color=INK, fontsize=9.8, linespacing=1.35)
    low.text(BOIL_AWAY * .97, 3, "while it boils", ha="right", va="bottom", color=SOFT, fontsize=8.8)


def dial(ax):
    ax.axhline(0, color="#b9b9b9", lw=1, zorder=1)
    for tone, m in zip(RAMP, (10, 14, 20)):
        d, w = [], []
        for part in (1, 2, 3): r = load("setting_%d_%d" % (m, part)); d += r["dial, v/a"]; w += r["level nearest nought among the even waves, v/R"]
        d, w = np.array(d), np.array(w); o = np.argsort(d); keep = (d[o] > -.31) & (d[o] < .16); x, y = d[o][keep], w[o][keep]; ax.plot(x, y, color=tone, lw=2.2, zorder=3); r = load("setting_%d_0" % m)
        ax.plot([r["setting of the dial, v/a"]], [0], marker="o", ms=9, color=WAVE, mec="white", mew=1.6, zorder=6); ax.plot([0], [r["weight with the dial at nought, v/R"]], marker="o", ms=6.5, color=tone, mec="white", mew=1.3, zorder=5)
        ax.text(x[-1] + .008, y[-1], "%d%s" % (r["radius in grains"], " grains to a radius" if m == 10 else ""), color=INK, fontsize=9, va="center")
    ax.annotate("weighs nothing\nonly here", (-.0865, -.07), (-.045, -1.35), color=INK, fontsize=9.3, va="top", ha="left", arrowprops=dict(arrowstyle="-", color="#8a8a8a", lw=1, shrinkA=2, shrinkB=5))
    ax.axvline(0, color=GRID, lw=1, zorder=0); ax.set_xlim(-.315, .30); ax.set_ylim(-2.15, 2.6); ax.set_xticks([-.3, -.2, -.1, 0, .1], ["-0.3", "-0.2", "-0.1", "0", "0.1"]); ax.set_yticks([-2, -1, 0, 1, 2]); plain(ax)
    ax.set_xlabel("the dial (what the likeness leaves free), in speed over grain", color=SOFT, fontsize=9); ax.text(-.312, 2.55, "electron's weight, in\nspeed over voxel radius", color=SOFT, fontsize=8.8, va="top")


fig = plt.figure(figsize=(11.4, 4.8), dpi=160, facecolor="white"); grid = fig.add_gridspec(2, 2, left=.06, right=.988, top=.79, bottom=.135, wspace=.13, hspace=.16)
top, low, right = fig.add_subplot(grid[0, 0]), fig.add_subplot(grid[1, 0]), fig.add_subplot(grid[:, 1]); pot(top, low); dial(right)
for x, title, below in ((.014, "Boiling holds the temperature, not the steam", "The push between voxel and gap is like the temperature.\nThe electron's weight is like the amount of steam."),
                        (.531, "Exactly alike, and still a dial to set", "Here each gap is its voxel with time run backward. There is one electron,\nand it weighs nothing at one setting only. A finer grain makes it steeper.")):
    fig.text(x, .945, title, color=INK, fontsize=11.5, fontweight="bold", va="bottom"); fig.text(x, .93, below, color=SOFT, fontsize=9.3, va="top", linespacing=1.35)
fig.text(.014, .018, "Left: a kilogram of water in an open pot (standard figures). Right: calculated on the four-port net. Nothing found so far sets the dial.", color=SOFT, fontsize=8.3)
fig.savefig(os.path.join(HERE, "steam_and_dial.png"), facecolor="white")
