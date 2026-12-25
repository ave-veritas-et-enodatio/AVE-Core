"""Draws two_rules.png from the saved numbers in out/ and ../hidden/out/: left, how heavy the leftover halves are against how hard the turning itself pulls
neighboring rotors into step, for patches of several sizes and two shapes; right, what is left of the two pulls if each voxel reaches only so far.
Usage: cg_picture.py <out>      (needs matplotlib)"""
import json, os, sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
INK, SOFT, GRID, FILL, BLUE, ORANGE, AQUA = "#191919", "#666666", "#e7e7e7", "#eeeeea", "#257de0", "#f47230", "#00b894"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 10})
read = lambda *p: json.load(open(os.path.join(HERE, *p)))
band, ledger = read("..", "hidden", "out", "band.json"), read("out", "ledger.json")
fig, (ax, bx) = plt.subplots(1, 2, figsize=(12.4, 6.1), dpi=200)

boxes = ("16_2", "16_4", "24_6", "24_8")
weigh = {2: {float(k): v for k, v in band["smooth, 2 (the lines)"]["lowest level by KD/v"].items()}, 8: {float(k): v for k, v in band["thin walls, 8"]["lowest level by KD/v"].items()}}
weigh[8][read("out", "box_lowest_16_2_8.json")["K"]] = read("out", "box_lowest_16_2_8.json")["mean"]
for sharp, color, mark in ((2, BLUE, "o"), (8, ORANGE, "D")):
    rows = [read("out", f"box_pairs_{b}_{sharp}.json") for b in boxes]
    x = [r["over the lock's edge"] for r in rows]
    y = [weigh[sharp][min(weigh[sharp], key=lambda k: abs(k - r["K"]))] for r in rows]
    ax.plot(x, y, color=color, lw=2.2, marker=mark, ms=8.5, mec="white", mew=1.4, zorder=4)
    for r, a, b in zip(rows, x, y):
        ax.annotate(f"{r['K']:.1f}", (a, b), xytext=(-7, 7) if sharp == 8 else (8, -12), textcoords="offset points", color=SOFT, fontsize=9, ha="right" if sharp == 8 else "left")
    ax.annotate("patches with thin walls" if sharp == 8 else "smooth patches", (x[-1], y[-1]), xytext=(-4, 24) if sharp == 8 else (6, 14), textcoords="offset points", color=INK, fontsize=9.8, ha="right")
ax.axvspan(.3, 1, color=FILL, zorder=0)
ax.axvline(1, color=INK, lw=1.2, zorder=3)
ax.text(.545, .75, "wanted:\nheavy\nand free", color=INK, fontsize=10.4, ha="center", va="center", linespacing=1.45)
ax.text(.545, .1, "rotors\nstay free", color=SOFT, fontsize=9, ha="center", va="bottom", linespacing=1.35)
ax.text(1.12, .97, "to the right of this line the turning itself\nlocks the rotors, however slow they are", color=SOFT, fontsize=9, va="top", linespacing=1.4)
ax.set_xscale("log"); ax.set_xlim(.3, 400); ax.set_ylim(0, 1)
ax.set_xticks([1, 10, 100], ["1", "10", "100"]); ax.minorticks_off()
ax.set_yticks([0, .25, .5, .75, 1], ["0", "¼", "½", "¾", "1"])
ax.set_xlabel("pull that comes from the turning itself, over the pull that locks\n(small numbers: width of a patch, in the leftovers' own length)", color=SOFT, fontsize=9, linespacing=1.4)
ax.set_title("Why the second rule is needed: weight of the leftover halves,\nas a share of what they weigh if all rotors are alike", color=INK, fontsize=10.8, loc="left", pad=8)

d = read("out", "rest_reach_72.json")["found"]["found"]
R = sorted({r for v in d.values() for r in v["by reach"]}, key=float)
x = np.array([float(r) for r in R])
rest = np.array([[a for v in d.values() for a in v["by reach"][r]["left of the pull at rest"]] for r in R])
turn = np.array([[v["by reach"][r]["left of the change in turning"] for v in d.values()] for r in R])
for y, color, mark in ((rest, BLUE, "o"), (turn, AQUA, "s")):
    bx.fill_between(x, y.min(1), y.max(1), color=color, alpha=.15, lw=0, zorder=2)
    bx.plot(x, np.exp(np.log(y).mean(1)), color=color, lw=2.2, marker=mark, ms=7.5, mec="white", mew=1.3, zorder=4)
need = [v for k, v in ledger["reach in ports"].items() if "at once" in k]
a, b = [np.mean([v[k] for v in need]) for k in ("levels at one energy, 1 part in 150 left", "waves carried along, pull in turning at the edge")]
at = lambda y, r: float(np.exp(np.interp(r, x, np.log(y).mean(1))))
for r, y in ((a, rest), (b, turn)):
    bx.plot([r, r], [1e-3, at(y, r)], color=SOFT, lw=1, ls=(0, (2, 2)), zorder=1)
one = [v["levels at one energy, 1 part in 150 left"] for v in need]
bx.text(15.6, .1, "first rule: all filled levels at one\nenergy. The pull at rest is small\nenough if a voxel reaches %.0f to %.0f\nports, some ten thousand voxels" % (min(one), max(one)), color=INK, fontsize=9.2, linespacing=1.4, va="bottom")
bx.text(8.3, .0027, "second rule: rotors\ncarry their waves\nalong, 9 to 10\nports far", color=INK, fontsize=9.2, linespacing=1.4, va="center", ha="right")
assert all(9 < v["waves carried along, pull in turning at the edge"] < 10 for v in need)
bx.set_yscale("log"); bx.set_xlim(0, 30); bx.set_ylim(1e-3, 1.4)
bx.set_yticks([1, .1, .01, .001], ["all", "1 in 10", "1 in 100", "1 in 1,000"]); bx.minorticks_off()
bx.set_xticks([0, 5, 10, 15, 20, 25, 30])
bx.set_xlabel("how far each voxel reaches directly, in ports. A voxel that only touches its neighbors: 1", color=SOFT, fontsize=9)
bx.set_title("What both rules ask of a voxel: what is left of the two\npulls if the rules act only so far", color=INK, fontsize=10.8, loc="left", pad=8)
for c in (ax, bx):
    c.grid(axis="y", color=GRID, lw=1, zorder=0)
    c.set_axisbelow(True)
    c.tick_params(length=0, colors=SOFT, labelsize=9)
    for s in ("top", "right", "left"):
        c.spines[s].set_visible(False)
    c.spines["bottom"].set_color(GRID)
fig.text(.012, .012, "Paper estimate with fixed patterns, not a run in time. Left: a box in empty space; in the electron's own row of waves the turning pulls %.0f times harder still. One family of 16 waves." % ledger["the row's pull in turning over the box's"], color=SOFT, fontsize=8.6)
fig.tight_layout(rect=(0, .03, 1, 1), w_pad=3)
fig.savefig(sys.argv[1])
