"""Draws heavy_or_free.png from the saved numbers in out/: left, how heavy a leftover half is if one rotor looks after a whole patch of voxels, with and
without an offset in the grip; right, how far the pull of the vacuum's own filled levels lies over what locks the rotors of neighboring patches.
Usage: hd_picture.py <out>      (needs matplotlib)"""
import glob, json, os, sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
INK, SOFT, GRID, FILL, BLUE, ORANGE, AQUA = "#191919", "#666666", "#e7e7e7", "#eeeeea", "#257de0", "#f47230", "#00b894"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 10})
get = lambda name: json.load(open(os.path.join(HERE, "out", name + ".json")))
sizes = ("16_2", "16_4", "24_6", "24_8", "24_12")
half = get("band")["smooth, 2 (the lines)"]["half the weight at KD/v"]

fig, (ax, bx) = plt.subplots(1, 2, figsize=(12.4, 6.1), dpi=200)
for tail, color, mark, name in (("", BLUE, "o", "no offset in the grip"), ("_offset", ORANGE, "D", "a quarter turn of offset in the grip")):
    rows = [get(f"free_{s}{tail}") for s in sizes if os.path.exists(os.path.join(HERE, "out", f"free_{s}{tail}.json"))]
    x, y = [r["KD/v"] for r in rows], [np.mean(r["lowest level over D"]) for r in rows]
    for r in rows:
        ax.scatter([r["KD/v"]] * len(r["lowest level over D"]), r["lowest level over D"], s=16, color=color, alpha=.45, lw=0, zorder=3)
    ax.plot(x, y, color=color, lw=2.2, marker=mark, ms=8.5, mec="white", mew=1.4, zorder=4)
    ax.text(x[-1] + .15, .15 if tail else y[-1] - .055, name, color=INK, fontsize=9.8, ha="right", va="bottom" if tail else "top", linespacing=1.35)
ax.axhline(1, color=SOFT, lw=1.1, ls=(0, (4, 3)), zorder=1)
ax.text(1.05, 1.018, "all rotors alike: full weight, but color or the weak force is shorted out", color=SOFT, fontsize=8.9, va="bottom")
ax.plot([half, half], [0, .5], color=SOFT, lw=1, ls=(0, (2, 2)), zorder=1)
ax.plot([1, half], [.5, .5], color=SOFT, lw=1, ls=(0, (2, 2)), zorder=1)
ax.text(half + .14, .36, "half the weight takes patches 5 lengths\nwide, one rotor for some 5,000 voxels", color=INK, fontsize=9.2, linespacing=1.4, va="center")
assert 5e3 < min(v["voxels in a patch"] for v in get("ledger").values()) < max(v["voxels in a patch"] for v in get("ledger").values()) < 6e3
ax.set_xlim(1, 10); ax.set_ylim(0, 1.09)
ax.set_yticks([0, .25, .5, .75, 1], ["0", "¼", "½", "¾", "1"])
ax.set_title("Rotors that turn freely: weight of the leftover halves,\nas a share of what they weigh if all rotors are alike", color=INK, fontsize=10.8, loc="left", pad=8)

edge = get("pull_edge")["found"]
K = [1.587, 3.175, 4.762, 6.35, 9.524]
slow = np.array([edge[f"own, D 0.8, KD/v {k}, families 1"]["pull over the lock's edge"] for k in K])
xi = get("pull_shape")["found"]["length over which the direction is forgotten, over K"]
fast = slow / (xi * np.array(K)) / 2
bx.fill_between(K, fast, slow, color=BLUE, alpha=.13, lw=0, zorder=2)
bx.plot(K, slow, color=BLUE, lw=2.2, marker="o", ms=8.5, mec="white", mew=1.4, zorder=4)
bx.plot(K, fast, color=AQUA, lw=2.2, marker="s", ms=8, mec="white", mew=1.4, zorder=4)
bx.text(K[2] - .1, slow[2] * 1.55, "rotors that turn slowly", color=INK, fontsize=9.8, ha="right")
bx.text(K[-1] + .1, fast[-1] / 1.75, "rotors so quick that the\nleftovers barely follow", color=INK, fontsize=9.8, ha="right", va="top", linespacing=1.35)
bx.axhspan(.3, 1, color=FILL, zorder=0)
bx.axhline(1, color=INK, lw=1.2, zorder=3)
bx.text(1.12, .56, "under this line the rotors stay free", color=INK, fontsize=9.8, va="center")
bx.set_yscale("log"); bx.set_xlim(1, 10); bx.set_ylim(.3, 1000)
bx.set_yticks([1, 10, 100, 1000], ["1", "10", "100", "1,000"])
bx.minorticks_off()
bx.set_title("Pull of the vacuum's own filled levels between neighboring\nrotors, over the pull that locks them", color=INK, fontsize=10.8, loc="left", pad=8)
for a in (ax, bx):
    a.set_xlabel("width of the patch that one rotor looks after, in the leftovers' own length", color=SOFT, fontsize=9)
    a.set_xticks([2, 4, 6, 8, 10])
    a.grid(axis="y", color=GRID, lw=1, zorder=0)
    a.set_axisbelow(True)
    a.tick_params(length=0, colors=SOFT, labelsize=9)
    for s in ("top", "right", "left"):
        a.spines[s].set_visible(False)
    a.spines["bottom"].set_color(GRID)
fig.text(.012, .012, "Paper estimate with fixed patterns, not a run in time. Patches packed as Kelvin's foam, rotors with ten directions, one family of 16 waves. Small dots: single draws.", color=SOFT, fontsize=8.6)
fig.tight_layout(rect=(0, .03, 1, 1), w_pad=3)
fig.savefig(sys.argv[1])
