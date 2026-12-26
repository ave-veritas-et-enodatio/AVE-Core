"""One picture of the result: a map of the two numbers that nobody has measured, and what is left of it if nothing outruns light.

Usage: ts_picture.py            reads out/map_*.json and out/cap.json, writes two_free_numbers.png
Drawn for walls all alike, the harder case for the footprints; the level line for walls by area is dashed.
"""
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from scipy.interpolate import PchipInterpolator

HERE = Path(__file__).resolve().parent
INK, SOFT, FAINT = "#191919", "#5f5f5f", "#d9d9d9"
GOES, GRAY, LIGHT = "#d3e5fa", "#efefef", "#c8480f"


def main():
    load = lambda w: sorted((json.loads(p.read_text()) for p in (HERE / "out").glob("map_%s_*.json" % w)), key=lambda x: x["ratio"])
    alike, area = load("alike"), load("area")
    cap = json.loads((HERE / "out" / "cap.json").read_text())["alike"]["cap"]
    r = np.array([x["ratio"] for x in alike])
    curve = lambda rows, k: PchipInterpolator([x["ratio"] for x in rows], [x[k]["inertia"] for x in rows])
    level, clear, floor, level2 = curve(alike, "level"), curve(alike, "clear"), curve(alike, "floor"), curve(area, "level")
    x = np.linspace(r[0], r[-1], 400)
    top = 2.
    plt.rcParams["font.family"] = "DejaVu Sans"
    fig, ax = plt.subplots(figsize=(11, 8.6), dpi=150)
    fig.subplots_adjust(left=.09, right=.975, bottom=.1, top=.8)
    ax.fill_between(x, clear(x), top, color=GOES, lw=0, zorder=1)
    ax.fill_between(x, 0, level(x), color=GRAY, lw=0, zorder=1)
    ax.plot(x, level(x), color=INK, lw=2, zorder=3)
    ax.plot(x, level2(x), color=INK, lw=1.4, ls=(0, (5, 3)), zorder=3)
    # what light forbids
    y = x[x <= cap]
    ax.plot([cap, cap], [floor(cap), top], color=LIGHT, lw=2.6, zorder=5)
    ax.plot(y, floor(y), color=LIGHT, lw=2.6, zorder=5)
    ax.plot([cap, cap], [0, floor(cap)], color=LIGHT, lw=1.2, ls=(0, (2, 3)), zorder=4)
    ax.plot(x[x > cap], floor(x[x > cap]), color=LIGHT, lw=1.2, ls=(0, (2, 3)), zorder=4)
    ax.plot([cap], [floor(cap)], "o", ms=9, color=LIGHT, mec="white", mew=2, zorder=6)
    say = lambda a, b, s, **k: ax.text(a, b, s, **{**dict(fontsize=12.5, color=INK, ha="center", va="center", linespacing=1.45, zorder=7), **k})
    mid = (r[0] + cap) / 2
    say(mid, 1.77, "All that is left if\nnothing outruns\nlight", weight="bold")
    say(mid, 1.45, "Footprints form and\nvanish everywhere,\nthe electron runs free", fontsize=12)
    say(1.3, 1.74, "Footprints win here too,\nbut short electron waves\nwould outrun light", color=SOFT)
    say(1.56, .38, "Too few footprints:\nthe electron hangs on its trail", color=SOFT)
    say(1.72, float(level(1.72) + clear(1.72)) / 2, "too close to call", color=SOFT, rotation=21, fontsize=12)
    say(cap + .015, .12, "to the right of this line short\nelectron waves outrun light", color=LIGHT, ha="left", fontsize=11.5)
    say(1.985, float(floor(1.7)) - .115, "below this line a voxel's rim outruns light,\nif its spin is a turning of its body", color=LIGHT, ha="right", fontsize=11.5)
    say(.515, float(level(.6)) + .085, "24 kinds just enough", fontsize=11.5, ha="left", rotation=11)
    say(1.84, float(level2(1.84)) - .062, "the same with walls by area", fontsize=11, color=SOFT, rotation=19)
    ax.set_xlim(r[0], r[-1]), ax.set_ylim(0, top)
    ax.set_yticks([0, .5, 1, 1.5, 2], ["0", "0.5", "1", "1.5", "2"])
    ax.set_xticks([.5, .75, 1, 1.25, 1.5, 1.75, 2], ["0.5", "0.75", "1", "1.25", "1.5", "1.75", "2"])
    ax.set_xlabel("How strong an electron's steps over a wall are, against the pairs made there", fontsize=12.5, color=SOFT, labelpad=8)
    ax.set_ylabel("How hard a voxel is to turn  (ħ × voxel width ÷ light's speed)", fontsize=12.5, color=SOFT, labelpad=8)
    ax.tick_params(colors=SOFT, labelsize=11.5, length=0, pad=8)
    for side in ("top", "right"):
        ax.spines[side].set_visible(False)
    for side in ("left", "bottom"):
        ax.spines[side].set_color(FAINT)
    head = fig.text(.03, .955, "The safe operating area of the electron's footprints", fontsize=18, weight="bold", color=INK, va="center")
    sub = fig.text(.03, .88, "An electron leaves a footprint on every wall that it crosses. It runs free only if the 24 known kinds of particle\n"
                   "keep the vacuum full of footprints. Whether they do hangs on two numbers that nobody has measured.", fontsize=12.3, color=SOFT, va="center", linespacing=1.5)
    fig.canvas.draw()
    wide = fig.bbox.width
    for t in (head, sub):
        assert t.get_window_extent().x1 < .98 * wide, ("too wide", t.get_text())
    fig.savefig(HERE / "two_free_numbers.png", facecolor="white")


if __name__ == "__main__":
    main()
