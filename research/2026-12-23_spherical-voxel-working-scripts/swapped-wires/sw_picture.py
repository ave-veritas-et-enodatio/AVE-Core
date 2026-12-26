"""One picture of the result: what a swap of the two wires does to the electron's whirl, and what the electron needs. Writes swap_keeps_the_whirl.png."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Circle, FancyArrowPatch, Rectangle

import sw_common as sw

INK, SOFT, PALE = "#191919", "#666666", "#eef1f4"
RIGHT, LEFT, WIRE = "#257de0", "#f47230", "#9aa7b4"
TOP, LOW = 3.7, 1.1


def whirl(ax, x, y, hand, r=.62):
    """An end with its whirl: a dot, and an arrow that runs round it."""
    c = RIGHT if hand > 0 else LEFT
    ax.add_patch(Circle((x, y), .13, color=INK, zorder=5))
    a = np.radians(np.linspace(60, 60 + hand * 285, 80))
    ax.plot(x + r * np.cos(a), y + r * np.sin(a), color=c, lw=3.4, solid_capstyle="round", zorder=4)
    t = np.array([-np.sin(a[-1]), np.cos(a[-1])]) * hand
    p = np.array([x + r * np.cos(a[-1]), y + r * np.sin(a[-1])])
    n = np.array([-t[1], t[0]])
    ax.add_patch(plt.Polygon([p + .32 * t, p + .2 * n - .05 * t, p - .2 * n - .05 * t], closed=True, color=c, zorder=5))


def wires(ax, title, below):
    ax.set_xlim(0, 10), ax.set_ylim(-1.9, 6.1), ax.set_aspect("equal"), ax.axis("off")
    ax.text(0, 5.75, title, fontsize=14, weight="bold", color=INK, va="center")
    for y, n in ((TOP, "wire 1"), (LOW, "wire 2")):
        ax.text(-.05, y, n, va="center", fontsize=11, color=SOFT)
    ax.text(0, -.55, below, fontsize=11.6, color=INK, va="top", linespacing=1.5)


def swap(ax):
    wires(ax, "What a swap at a wall does", "The power that circles round the electron's end\nmoves to the other wire and circles the same way.")
    ax.add_patch(Rectangle((4.72, .1), .56, 4.6, color=PALE, zorder=0))
    ax.text(5, 4.95, "wall", ha="center", va="center", fontsize=11, color=SOFT)
    for a, b in ((TOP, LOW), (LOW, TOP)):
        ax.plot([1.4, 4.1, 5.9, 8.6], [a, a, b, b], color=WIRE, lw=3, solid_joinstyle="round", zorder=1)
    whirl(ax, 2.6, TOP, 1), whirl(ax, 7.4, LOW, 1)
    ax.add_patch(FancyArrowPatch((3.5, TOP + .45), (6.55, LOW + .55), connectionstyle="arc3,rad=-.28", arrowstyle="-|>", mutation_scale=16, color=INK, lw=1.4, zorder=6))


def need(ax):
    wires(ax, "What the electron needs", "It circles one way in wire 1 and the other way in wire 2,\nand it has to pass from the one to the other.")
    for y in (TOP, LOW):
        ax.plot([1.4, 8.6], [y, y], color=WIRE, lw=3, zorder=1)
    whirl(ax, 5, TOP, 1), whirl(ax, 5, LOW, -1)
    ax.add_patch(FancyArrowPatch((6.0, TOP - .35), (6.0, LOW + .35), connectionstyle="arc3,rad=-.35", arrowstyle="<|-|>", mutation_scale=16, color=INK, lw=1.4, zorder=6))


def main():
    plt.rcParams.update({"font.family": "DejaVu Sans"})
    fig = plt.figure(figsize=(12.4, 5.2), dpi=160, facecolor="white")
    a, b = fig.add_axes([.03, .02, .45, .94]), fig.add_axes([.53, .02, .45, .94])
    swap(a), need(b)
    fig.add_artist(plt.Line2D([.505, .505], [.06, .94], color="#dddddd", lw=1))
    fig.savefig(sw.HERE / "swap_keeps_the_whirl.png")


if __name__ == "__main__":
    main()
