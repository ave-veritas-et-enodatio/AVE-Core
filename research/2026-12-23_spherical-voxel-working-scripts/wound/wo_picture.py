"""Draws the_wall_has_to_be_wound.png from the saved numbers: the electron's weight by the wall's thickness, and where its two halves sit.
Usage: wo_picture.py <out>      (needs matplotlib)"""
import json, math, os, sys

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

import wo_strand

HERE = os.path.dirname(os.path.abspath(__file__))
INK, SOFT, GRID, WALL, BLUE, ORANGE = "#191919", "#666666", "#e7e7e7", "#f3f3f1", "#257de0", "#f47230"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 10})
load = lambda name: json.load(open(os.path.join(HERE, "out", name + ".json")))


def weights(ax):
    r = load("layer")["Q902: weight by sheets of layer a side"]
    plain, wound = [{int(k): v for k, v in r[name].items()} for name in ("layer not wound", "layer wound up to the meeting")]
    ax.axhline(2.94e-6, color=GRID, lw=6, zorder=1)
    ax.plot(list(plain), list(plain.values()), "o", color=SOFT, ms=5.2, mec="white", mew=.8, zorder=4)
    few = [L for L in wound if wound[L] > 3e-13]
    ax.plot(few, [wound[L] for L in few], "-o", color=INK, lw=1.8, ms=6.8, mec="white", mew=1.2, zorder=5)
    ax.text(40.6, .17, "voxel and gap wound, the wall not:\nhardly lighter, however thick", color=INK, fontsize=9.8, ha="right", va="center", linespacing=1.3)
    ax.text(11.4, 3e-10, "the wall wound as well:\nninefold lighter with each sheet", color=INK, fontsize=9.8, ha="left", va="center", linespacing=1.3)
    ax.text(40.6, 6e-6, "what the electron asks for", color=SOFT, fontsize=9.4, ha="right", va="bottom")
    ax.set_yscale("log")
    ax.set_xlim(0, 41)
    ax.set_ylim(1e-13, 1.6)
    ax.set_yticks([1, 1e-3, 1e-6, 1e-9, 1e-12], ["1", "a thousandth", "a millionth", "a billionth", "a trillionth"])
    ax.yaxis.set_minor_locator(matplotlib.ticker.NullLocator())
    ax.set_xticks([1, 10, 20, 30, 40])
    ax.set_xlabel("sheets of wall on each side of its middle", color=SOFT, fontsize=9)
    ax.grid(axis="y", color=GRID, lw=1, zorder=0)
    ax.set_axisbelow(True)


def coil(ax, a, b, hand, y, size=.021, pitch=1.):
    """A strand wound left (hand 1) or right (hand -1), seen from the side: what is in front is drawn dark, what is behind light."""
    turns = int(round((b - a) / pitch))
    for i in range(2 * turns):
        t = np.linspace(i * math.pi, (i + 1) * math.pi, 40)
        front = (i % 2 == 0) == (hand < 0)
        ax.plot(a + (b - a) * t / (2 * math.pi * turns), y + size * np.cos(t), color=INK if front else "#bdbdbd", lw=2.1 if front else 1.2, zorder=6 if front else 5, solid_capstyle="round")


def halves(ax, L=5):
    M = wo_strand.stores(L)
    n = len(M)
    H = wo_strand.strand(np.zeros(3), M, wo_strand.hands(M, "all"), 1.)
    e, V = np.linalg.eigh(H)
    P = V[:, np.argsort(abs(e))[:4]]
    voxel = np.r_[np.ones(8 * n), np.zeros(8 * n)]
    _, R = np.linalg.eigh(P.conj().T @ (voxel[:, None] * P))
    amount = (abs(P @ R) ** 2).reshape(2 * n, 8, 4).sum(1)
    x = np.r_[-np.arange(n, 0, -1) + .5, np.arange(n, 0, -1) - .5]
    o = np.argsort(x)
    face = L + (4.8 - 4) / .2 - .5                           # where the store passes 4.8, in sheets from the meeting
    ax.axvspan(-face, face, color=WALL, lw=0, zorder=0)
    top = amount.max()
    for a, color, name, at in ((amount[:, 2:].mean(1), BLUE, "left half", -face), (amount[:, :2].mean(1), ORANGE, "right half", face)):
        ax.bar(x[o], a[o], .78, color=color, zorder=4)
        ax.text(at, top * 1.05, name, color=INK, fontsize=10, ha="center", va="bottom")
    ax.axvline(0, ymax=.93, color=INK, lw=1.2, zorder=5)
    y = top * 1.5
    coil(ax, -face, -.12, 1, y)
    coil(ax, .12, face, -1, y)
    ax.text(-face / 2, y - .036, "wound left", color=SOFT, fontsize=9.2, ha="center", va="top")
    ax.text(face / 2, y - .036, "wound right", color=SOFT, fontsize=9.2, ha="center", va="top")
    for at, name in ((-(n + face) / 2, "voxel"), (0, "the wall between them"), ((n + face) / 2, "gap")):
        ax.text(at, -.012, name, color=INK if at else SOFT, fontsize=10 if at else 9.2, ha="center", va="top")
    ax.set_xlim(-n, n)
    ax.set_ylim(0, y + .04)
    ax.set_xticks([])
    ax.set_yticks([])
    return top, np.sort(abs(e))[:6], face


if __name__ == "__main__":
    fig = plt.figure(figsize=(11.4, 5.0), dpi=160, facecolor="white")
    grid = fig.add_gridspec(1, 2, left=.088, right=.985, top=.79, bottom=.165, wspace=.1, width_ratios=[1.06, 1])
    a, b = fig.add_subplot(grid[0, 0]), fig.add_subplot(grid[0, 1])
    weights(a)
    print("largest bar, levels, face", *halves(b))
    for ax in (a, b):
        for s in ("top", "right", "left", "bottom"):
            ax.spines[s].set_visible(False)
        ax.tick_params(which="both", length=0, labelcolor=SOFT, labelsize=9)
    for left, title, below in ((.015, "The electron gets light only if the wall is wound", "Its weight, as a share of the contact that joins the two sides, by the\nthickness of the wall. Each dot is one thickness."),
                               (b.get_position().x0, "Its two halves sit on the two faces of that wall", "How much of each half is on each of 30 sheets. The wall is wound left on\nthe voxel's side, right on the gap's, like two coils of equally many turns.")):
        fig.text(left, .935, title, color=INK, fontsize=11.5, fontweight="bold", va="bottom")
        fig.text(left, .92, below, color=SOFT, fontsize=9.3, va="top", linespacing=1.35)
    fig.text(.015, .02, "Calculated on paper and not checked by anyone else. Put in by hand: that there is such a wall, that it is a stack of sheets, and how strongly each step in it is wound.", color=SOFT, fontsize=8.3)
    fig.savefig(sys.argv[1], facecolor="white")
