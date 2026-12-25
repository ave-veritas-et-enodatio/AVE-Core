"""Picture for the step on the sag: how far each way of spreading it reaches, and the energy ledger of one falling kilogram."""

import os

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import FancyBboxPatch
from net import ROOM, place, shells
from spring_on_the_net import endless, green

HERE = os.path.dirname(os.path.abspath(__file__))
INK, SOFT, GRID = "#191919", "#666666", "#dddddd"
BLUE, ORANGE, AQUA, YELLOW, RED = "#257de0", "#f47230", "#00b894", "#f2a600", "#ec4647"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 12.5, "text.color": INK, "axes.edgecolor": GRID, "axes.labelcolor": SOFT,
                     "xtick.color": SOFT, "ytick.color": SOFT, "axes.linewidth": 1})


def reach(ax):
    sh = shells(20)
    sites = list(sh)
    n = np.array([sh[x] for x in sites])
    r = np.array([np.linalg.norm(place(*x)) for x in sites])
    u = endless(sites)
    first = u[n == 1].mean()
    steps = [1, 2, 3, 4, 5, 6, 8, 10, 13, 16, 20]
    rr = np.array([r[n == m].mean() for m in steps])
    ax.plot(rr, [u[n == m].mean() / first for m in steps], "-o", color=BLUE, lw=2, ms=8, mec="white", mew=1.6, zorder=5)
    # a level spring of 1/100 of k: reach 8.2 d
    a, b = green(96, 0.01)
    v = np.array([(b if s else a)[c[0] % 96, c[1] % 96, c[2] % 96] for s, c in sites])
    far = np.geomspace(rr[0], 60, 60)
    lam = np.sqrt(2 / 3 / 0.01)
    ax.plot(far, (v[n == 1].mean() / first) * np.exp(-(far - 1) / lam) / far, color=ORANGE, lw=2, zorder=4)
    # no closed rings: a third at each step; steps set beside the distance they lie at on our net
    m = np.arange(1, 13)
    ax.plot([r[n == i].mean() for i in m], 3.0 ** -(m - 1), color=AQUA, lw=2, zorder=3)
    # the vacuum's own light waves: energy of the pull falls as the seventh power; drawn from the smooth law, one at one step
    w = np.geomspace(1, 6, 20)
    ax.plot(w, w**-7.0, color=YELLOW, lw=2, zorder=2)
    ax.plot([rr[-1], 60], [u[n == 20].mean() / first, u[n == 20].mean() / first * rr[-1] / 60], color=BLUE, lw=2, zorder=5)
    ax.set_xscale("log")
    ax.set_yscale("log")
    ax.set_xlim(0.9, 75)
    ax.set_ylim(1e-5, 2)
    ax.set_xticks([1, 3, 10, 30], ["1", "3", "10", "30"])
    ax.set_yticks([1, 1e-1, 1e-2, 1e-3, 1e-4, 1e-5], ["1", "1/10", "1/100", "1/1,000", "1/10,000", "1/100,000"])
    ax.minorticks_off()
    ax.grid(True, color=GRID, lw=0.8)
    ax.set_axisbelow(True)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    ax.set_xlabel("distance from the load, in spacings between voxels")
    ax.set_ylabel("sag, compared with the next voxel")
    box = dict(fc="white", ec="none", pad=1.5)
    ax.text(9.5, 0.27, "neighbors tied, only\ndifferences count: 1/r", bbox=box, zorder=6)
    ax.text(6.4, 0.0009, "the same, and each\nvoxel held to a\nlevel of its own", bbox=box, zorder=6)
    ax.text(7.9, 2.6e-5, "a net with no\nclosed rings", bbox=box, zorder=6)
    ax.text(1.02, 3e-5, "passed on by the\nvacuum's own waves", bbox=box, zorder=6)


def ledger(ax):
    rows = [("rest energy of the\nkilogram", -62.6), ("rest energy of the\nEarth", -62.6), ("held in the sag\nbetween them", 62.6), ("comes out as motion,\nthen heat", 62.6)]
    for i, (name, val) in enumerate(rows):
        y = -i
        color = BLUE if val > 0 else RED
        x0 = min(0, val)
        ax.add_patch(FancyBboxPatch((x0, y - 0.17), abs(val), 0.34, boxstyle="round,pad=0,rounding_size=1.6", mutation_aspect=0.022, fc=color, ec="none", zorder=3))
        ax.add_patch(plt.Rectangle((0 if val > 0 else -5, y - 0.17), 5, 0.34, fc=color, ec="none", zorder=3))
        ax.text(val + (3 if val > 0 else -3), y, ("+" if val > 0 else "\u2212") + "62.6", ha="left" if val > 0 else "right", va="center", fontsize=13)
        ax.text(-4 if val > 0 else 4, y, name, ha="right" if val > 0 else "left", va="center", fontsize=13)  # on the empty side
    ax.plot([0, 0], [-3.35, 0.35], color=SOFT, lw=1, zorder=4)
    ax.set_xlim(-100, 100)
    ax.set_ylim(-4.15, 0.85)
    ax.axis("off")
    ax.text(0, -3.95, "sum: nothing. The fall is paid by the rest energies.", ha="center", va="center", fontsize=13, weight="bold")


def main():
    fig, (a, b) = plt.subplots(1, 2, figsize=(15, 7.6), dpi=110, gridspec_kw={"width_ratios": [1.25, 1], "wspace": 0.14})
    fig.subplots_adjust(left=0.085, right=0.985, top=0.8, bottom=0.1)
    reach(a)
    ledger(b)
    fig.text(0.02, 0.945, "Gravity as a sag of the whole line: L and C up together, so everything there runs slow", fontsize=19, weight="bold")
    fig.text(0.02, 0.845, "How far a sag reaches on the four-port net.\nOnly a tie that counts differences gives one over distance.", fontsize=13, color=SOFT, linespacing=1.4)
    fig.text(0.585, 0.845, "Energy ledger, in megajoules: one kilogram falls to the\nground from far away and comes to rest.", fontsize=13, color=SOFT, linespacing=1.4)
    fig.savefig(os.path.join(HERE, "how_far_a_sag_reaches_and_who_pays.png"))


if __name__ == "__main__":
    main()
