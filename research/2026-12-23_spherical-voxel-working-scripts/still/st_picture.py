"""Draws tied_alike_voxels_heavier.png: a sketch of the one way of holding the voxels that passes all three hurdles, and how much of the
offset is left for voxels of different weight. Usage: st_picture.py <folder with offsets_28_3_*_4.json> <out>      (needs matplotlib)"""
import glob, json, os, sys
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch

INK, SOFT, GRID, PALE, BLUE, ORANGE = "#191919", "#666666", "#e7e7e7", "#a8a8a8", "#257de0", "#f47230"
SURFACE, COUNT = 7.683, 20                                                   # a voxel's own boundary in R^2, ripples a voxel
files = sorted(glob.glob(os.path.join(sys.argv[1], "offsets_28_3_*_4.json"))); rows = sum([json.load(open(f))["rows"] for f in files], [])
at = json.load(open(files[0]))["numbers"].index(COUNT); held = [r["offset"][at] for r in rows if r["kind"] == "held"][0]
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 10})


def curve(kind, speed):
    return np.array(sorted((r["lump"] / SURFACE, 100 * r["offset"][at] / held) for r in rows if r["kind"] == kind and r["speed"] == speed)).T


def spring(ax, a, b, y, tone):
    """A zigzag from a to b at the height y."""
    turns = 7; x = np.concatenate([[a], np.linspace(a + .22, b - .22, 2 * turns + 1), [b]]); up = np.zeros(len(x)); up[2:-2:2] = .15; up[3:-2:2] = -.15
    ax.plot(x, y + up, color=tone, lw=1.5, solid_joinstyle="round", zorder=3)


def sketch(ax):
    x = np.linspace(0, 10, 900); wave = lambda s: .82 * np.sin(2 * np.pi * x / 3.2) * (1 + s * .07) + .075 * s * np.sin(2 * np.pi * x / .53 + 2 * s)
    level = wave(0); ax.fill_between(x, level, 3.2, color=BLUE, alpha=.085, lw=0, zorder=0); ax.fill_between(x, -3.2, level, color=ORANGE, alpha=.10, lw=0, zorder=0)
    for s in (-1.6, -.8, .8, 1.6): ax.plot(x, wave(s), color=PALE, lw=1, alpha=.9, zorder=1)
    ax.plot(x, level, color=INK, lw=2.2, zorder=2)
    for side, tone, first, size in ((1, BLUE, 2.4, .86), (-1, ORANGE, .8, .34)):
        y = 1.95 * side; spots = np.arange(first, 10, 3.2); ends = np.concatenate([[first - 3.2], spots, [spots[-1] + 3.2]])
        for a, b in zip(ends[:-1], ends[1:]): spring(ax, a + size / 2 if a in spots else a + .17, b - size / 2 if b in spots else b - .17, y, tone)
        for p in spots:
            for off in (-.55, 0, .55):                                       # a place is the average of its own piece of boundary
                foot = .82 * np.sin(2 * np.pi * (p + off) / 3.2); ax.plot([p, p + off], [y, foot], color=tone, lw=.8, alpha=.7, zorder=2)
            ax.add_patch(FancyBboxPatch((p - size / 2, y - size / 2), size, size, boxstyle="round,pad=0,rounding_size=.08", fc=tone, ec="white", lw=1.4, zorder=5))
    ax.set_xlim(0, 10); ax.set_ylim(-3.2, 3.2); ax.axis("off")
    ax.text(.18, 2.92, "voxels: heavy", color=INK, fontsize=9.8, va="top"); ax.text(.18, -2.92, "gaps: light", color=INK, fontsize=9.8, va="bottom")
    ax.text(9.82, 2.92, "the same links on both sides", color=SOFT, fontsize=9, ha="right", va="top"); ax.text(9.82, -2.92, "the boundary trembles", color=SOFT, fontsize=9, ha="right", va="bottom")


def shares(ax):
    ax.axhline(100, color=GRID, lw=1.2, zorder=1); ax.axhline(10, color=INK, lw=1, ls=(0, (4, 3)), zorder=1); ax.axhline(0, color=GRID, lw=1.2, zorder=1)
    for (kind, speed), tone in ((("lumps", 0), PALE), (("links on both", 1), BLUE)):
        w, s = curve(kind, speed); ax.plot(w, s, color=tone, lw=2.3, marker="o", ms=4.2, zorder=3)
    k = int(np.argmax(s)); ax.plot([w[k]], [s[k]], marker="o", ms=10, color=BLUE, mec="white", mew=1.7, zorder=6)
    alone = 100 * [r["offset"][at] for r in rows if r["kind"] == "links on voxels" and r["speed"] == 1][0] / held
    ax.set_xscale("log"); ax.set_xlim(.062, 210); ax.set_ylim(-13, 107); nought = .075
    ax.plot([nought], [alone], marker="s", ms=7.5, color=ORANGE, mec="white", mew=1.3, zorder=5)
    for a, b in ((.062, .089), (.1, 210)): ax.plot([a, b], [-13, -13], color=GRID, lw=1.6, clip_on=False, zorder=1)      # nought stands apart from the scale
    ax.set_xticks([nought, 1, 10, 100], ["0", "1", "10", "100"]); ax.set_xticks([], minor=True); ax.set_yticks([0, 50, 100], ["0", "50%", "100%"])
    for side in ("top", "right", "left", "bottom"): ax.spines[side].set_visible(False)
    ax.tick_params(length=0, labelcolor=SOFT, labelsize=9)
    ax.set_xlabel("how much heavier a voxel is than a gap, in weights of its own boundary", color=SOFT, fontsize=9)
    ax.text(205, 102, "voxels held fast", color=SOFT, fontsize=9, ha="right", va="bottom")
    ax.text(5, 11.5, "a tenth is what I had asked for", color=INK, fontsize=9, ha="center", va="bottom")
    ax.text(205, 79, "heavier voxels, no links:\nsound would be too slow", color=INK, fontsize=9.2, ha="right", va="top", linespacing=1.35)
    ax.text(w[k] * 1.12, s[k] - 8, "linked alike, sound as\nfast as light: %.0f%% at best" % s[k], color=INK, fontsize=9.2, va="top", ha="center", linespacing=1.35)
    ax.text(.1, alone - 1, "only the voxels linked, no extra weight: %.0f%%" % alone, color=INK, fontsize=9.2, va="center", bbox=dict(fc="white", ec="none", pad=1.2), zorder=4)
    return s[k]


fig = plt.figure(figsize=(11.4, 4.8), dpi=160, facecolor="white"); grid = fig.add_gridspec(1, 2, left=.016, right=.985, top=.79, bottom=.165, wspace=.11, width_ratios=[1, 1.16])
a, b = fig.add_subplot(grid[0, 0]), fig.add_subplot(grid[0, 1]); sketch(a); best = shares(b)
for ax, title, below in ((a, "Alike at rest, unlike in motion", "Both sides have the same springs, so standing still they are exactly\nequal. Only the trembling can tell which side is heavier."),
                         (b, "How much of the offset is left", "The offset is the electron's weight. Here it is a share of what voxels\nheld fast would give. The links needed for fast sound cost some of it.")):
    x = ax.get_position().x0 - (0 if ax is a else .028)
    fig.text(x, .945, title, color=INK, fontsize=11.5, fontweight="bold", va="bottom"); fig.text(x, .93, below, color=SOFT, fontsize=9.3, va="top", linespacing=1.35)
fig.text(.016, .018, "Left: a sketch, not to scale. Right: calculated on the four-port net with %d ripples a voxel. The links and the extra weight are assumptions about what holds and loads a voxel,\nput in to see whether the idea can stand. Nothing yet says why a voxel should be heavier than a gap." % COUNT, color=SOFT, fontsize=8.3, linespacing=1.35)
fig.savefig(sys.argv[2], facecolor="white"); print("best share", best)
