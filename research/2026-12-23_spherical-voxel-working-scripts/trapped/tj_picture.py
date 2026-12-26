"""One picture: the three places where a half turn can hold a wave, side by side, and what each gives. Reads nothing but tj_row.py's steps.
Writes where_a_half_turn_holds_a_wave.png."""
import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt                                                                               # noqa: E402
import numpy as np                                                                                            # noqa: E402

import tj_row as tr                                                                                           # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
INK, SOFT, FAINT, RIGHT, LEFT, SHADE = "#191919", "#666666", "#d9d9d9", "#257de0", "#f47230", "#efefef"
plt.rcParams.update({"font.family": "Inter", "font.size": 11, "text.color": INK, "axes.edgecolor": FAINT, "xtick.color": SOFT, "ytick.color": SOFT,
                     "axes.spines.top": False, "axes.spines.right": False})

fig = plt.figure(figsize=(13.6, 7.7), dpi=200, facecolor="white")
grid = fig.add_gridspec(1, 3, left=0.045, right=0.985, top=0.745, bottom=0.385, wspace=0.17)
one, all_, row = (fig.add_subplot(grid[0, i]) for i in range(3))
fig.text(0.045, 0.95, "Where can a half turn hold one half of an electron? Not between voxels, but inside a port.", fontsize=17.5, weight="semibold")
fig.text(0.045, 0.912, "A half turn is a place where the vacuum's grip changes sign, from + to −. A lone electron in a Josephson junction at half a turn is held the same way.",
         fontsize=11.5, color=SOFT)

z = np.linspace(-3.5, 3.5, 1401)
X = 1 / 0.6                                                                   # drawn for a trap 0.6 of a voxel deep


def cells(ax, flips):
    for n in range(-3, 4):
        plus = (n % 2 == 0) if flips == "all" else n >= 1
        ax.axvspan(n - 0.5, n + 0.5, color="white" if plus else SHADE, lw=0, zorder=0)
        ax.text(n, 1.12, "+" if plus else "−", ha="center", va="center", color=SOFT, fontsize=13)
    for w in np.arange(-3.5, 4):
        ax.axvline(w, color=FAINT, lw=0.8, zorder=1)
    ax.set(xlim=(-3.5, 3.5), ylim=(0, 1.22), xticks=[], yticks=[])
    ax.spines["left"].set_visible(False)


def halves(ax, a):
    ax.fill_between(z, 0, a / 2, color=LEFT, lw=0, zorder=2)
    ax.fill_between(z, a / 2, a, color=RIGHT, lw=0, zorder=2)
    ax.plot(z, a / 2, color="white", lw=1.6, zorder=3)


cells(one, "one")
halves(one, np.exp(-2 * abs(z - 0.5) * X))
one.text(0.72, 0.62, "the wave", color=INK, fontsize=11, va="center", bbox=dict(fc="white", ec="none", pad=2), zorder=4)
one.set_xlabel("seven voxels in a line, walls between them", color=SOFT, labelpad=8)

cells(all_, "all")
half = np.where(np.round(z).astype(int) % 2 == 0, 1.0, -1.0)
all_.axhspan(0.40, 0.66, color=RIGHT, lw=0, zorder=2)
all_.axhspan(0.08, 0.34, color=LEFT, lw=0, zorder=2)
for y, to, name in ((0.53, 1, "right half runs one way"), (0.21, -1, "left half runs the other way")):
    all_.annotate("", (3.2 * to, y), (2.35 * to, y), arrowprops=dict(arrowstyle="-|>", color="white", lw=2, mutation_scale=18), zorder=4)
    all_.text(0, y, name, ha="center", va="center", color=INK, fontsize=11, bbox=dict(fc="white", ec="none", pad=4), zorder=4)
all_.text(0, 0.83, "flat, over some 30 billion voxels", ha="center", va="center", color=INK, fontsize=11, bbox=dict(fc="white", ec="none", pad=4), zorder=4)
all_.set_xlabel("the same seven voxels", color=SOFT, labelpad=8)

N = 28
u, s, vh = np.linalg.svd(tr.steps(N))
L, R = abs(u[:, -1]), abs(vh[-1])
place = np.arange(1, N + 1)
row.axvspan(0.5, N + 0.5, color=SHADE, lw=0, zorder=0)
for a, c, name, x, y, ha in ((R, RIGHT, "right half", 3.4, -2, "left"), (L, LEFT, "left half", 25.6, -2, "right")):
    on = a > 1e-9 * a.max()
    row.plot(place[on], 20 * np.log10(a[on] / a.max()), "-o", color=c, lw=2, ms=6, mec="white", mew=1, zorder=3)
    row.text(x, y, name, color=INK, ha=ha, va="center", fontsize=11, weight="semibold")
row.set(xlim=(-2.2, 31.2), ylim=(-118, 14), xticks=[1, 7, 14, 21, 28], yticks=[0, -50, -100])
row.set_yticklabels(["0 dB", "−50", "−100"])
row.tick_params(length=0)
row.text(14.5, 9, "−", color=SOFT, ha="center", va="center", fontsize=13)
for x in (-0.9, 29.9):
    row.text(x, 9, "+", color=SOFT, ha="center", va="center", fontsize=13)
row.set_xlabel("28 waves in a row, the same in every voxel", color=SOFT, labelpad=5)

heads = (("At one wall between two voxels", "Held at the wall. It can't get off it."),
         ("At every wall between voxels", "Both halves run free, and nothing holds them."),
         ("Inside a port: the isolation transformer", "Each half is held at its own end."))
asks = ("Held in place?", "Runs from voxel to voxel\nas fast as light?", "A true half,\nleft or right only?")
says = (("yes", "no, only along the wall", "no, half and half"), ("no, the flips cancel", "yes, if spread this thin", "yes"), ("yes", "yes", "yes"))
for i, ax in enumerate((one, all_, row)):
    b = ax.get_position()
    fig.text(b.x0, 0.835, heads[i][0], fontsize=13, weight="semibold")
    fig.text(b.x0, 0.803, heads[i][1], fontsize=11.5, color=SOFT)
    for j, (q, a) in enumerate(zip(asks, says[i])):
        y = 0.288 - 0.070 * j
        fig.add_artist(plt.Line2D([b.x0, b.x1], [y + 0.030, y + 0.030], color=FAINT, lw=0.8))
        fig.text(b.x0, y, q, color=SOFT, fontsize=10.5, va="center", linespacing=1.15)
        good = a.startswith("yes")
        fig.text(b.x0 + 0.132, y, ("✓ " if good else "✗ "), family="DejaVu Sans", fontsize=13, va="center", color="#006c10" if good else "#dc3c3d")
        fig.text(b.x0 + 0.149, y, a, fontsize=11, va="center", weight="semibold")
fig.text(0.045, 0.092, "The catch: half turns come in pairs. Once the weak force grips only the left half, the row has to be cut, and two partner waves show up at the cut "
         "that nobody has seen.", fontsize=11, va="center")
fig.text(0.045, 0.040, "Orange: left half. Blue: right half. First picture drawn for a trap about as deep as a voxel is wide; the second for the coat's 174 GeV and voxels "
         "3.5×10⁻²⁹ m apart.\nThird: the row of waves with the steps of section 9DP, which are put in. Known physics in all three, no evidence for voxels.",
         fontsize=9.5, color=SOFT, linespacing=1.4, va="center")
fig.savefig(os.path.join(HERE, "where_a_half_turn_holds_a_wave.png"), facecolor="white")
