"""A new corner that comes in undecided and settles, and what a full turn may cost it. Writes a_new_corner_falls_into_the_rule_by_itself.png from the stored runs of
co_twist.py on the net of four ports (question 157i). The left end of the curve is by hand (result note, section 6), and so are both ends of the shaded part: where a new ring
settles too, and where the rings of a wide foam let go (section 12, after the blind check)."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Circle, FancyArrowPatch

from co_common import HERE, OUT, load
from co_picture import BLUE, INK, ORANGE, PALE, RIM, SOFT, corner

PAIR, AGE, HBAR = 1769., 4.35e17, 1.0546e-34
FIRST, FITS = .415, 1e-3                                                                    # what one wrong corner costs, in pairs; how much of the changed vacuum fits, a guess


def curl(ax, start, end, size, color=INK, lw=2.):
    """An arrow round the middle, from one angle to another in degrees, that winds out a little."""
    a = np.radians(np.linspace(start, end, int(abs(end - start)) + 1))                      # a point for each degree
    r = size * (1 + .16 * abs(a - a[0]) / (2 * np.pi))
    x, y = r * np.cos(a), r * np.sin(a)
    ax.plot(x[:-14], y[:-14], color=color, lw=lw, zorder=8, solid_capstyle="butt")
    ax.add_patch(FancyArrowPatch((x[-20], y[-20]), (x[-1], y[-1]), arrowstyle="-|>,head_length=.55,head_width=.28", mutation_scale=15, color=color, lw=0, zorder=9, shrinkA=0, shrinkB=0))


def cartoon(ax, k, title, words):
    ends = corner(ax, walls=False)
    ax.add_patch(Circle((0, 0), .2, fc="white", ec=INK, lw=2, zorder=7))
    if k == 0:
        ax.text(0, -.01, "?", ha="center", va="center", fontsize=17, fontweight="bold", zorder=9)
    if k == 1:
        for e, (u, v) in zip(ends, ((.62, .78), (.62, .77), (.62, .8), (.74, .97))):
            for c, h in (u, BLUE), (v, ORANGE):
                ax.add_patch(Circle(e * c, .065, color=h, zorder=6))
        curl(ax, 100, -110, .3), curl(ax, 130, 235, .3)
    if k == 2:
        curl(ax, 90, 90 - 700, .29, BLUE, 2.4)
        ax.text(0, -.01, "2", ha="center", va="center", fontsize=14, fontweight="bold", zorder=9)
    ax.set_xlim(-1.15, 1.15), ax.set_ylim(-.85, 1.1), ax.set_aspect("equal"), ax.axis("off")
    ax.set_title(title, fontsize=12.5, fontweight="bold", pad=3)
    ax.text(0, -.88, words, ha="center", va="top", fontsize=11, color=SOFT, linespacing=1.35)


def main():
    plt.rcParams.update({"font.size": 11.5, "text.color": INK, "axes.labelcolor": INK})
    fig = plt.figure(figsize=(8.6, 9.2), dpi=200)
    fig.text(.5, .972, "A new corner falls into the flip rule by itself", ha="center", va="center", fontsize=18, fontweight="bold")
    for k, (title, words) in enumerate((("1  It comes in undecided", "half: home after one full turn,\nhalf: home only after two"), ("2  The flicker winds it", "electrons and positrons that come\nand go turn it forth and back"),
                                        ("3  It settles", "home only after two full turns:\nthen electrons keep apart"))):
        cartoon(fig.add_axes([.02 + .325 * k, .655, .31, .245]), k, title, words)

    ax = fig.add_axes([.115, .105, .86, .41])
    low = 4 * np.sqrt(HBAR * FIRST * PAIR / (2 * np.pi * FITS * AGE))
    x = np.logspace(-30.6, -19.5, 300)
    ax.plot(x, 100 - 50 * np.exp(-(x / low) ** 2), color=BLUE, lw=2.2, ls=(0, (4, 2.5)), zorder=3)
    runs = {}
    for f in sorted(OUT.glob("twist_cost_*_ports4_0.5_1_0.25_2_4.json")):
        for r in load(f.name):
            runs.setdefault(r["cost"] * PAIR, []).append(100 * np.mean(r["two"]))
    t = np.array(sorted(runs))
    mean = np.array([np.mean(runs[c]) for c in t])
    y = np.logspace(-19.5, np.log10(t[0]), 300)                                             # below the runs what is lost goes as the cost squared
    ax.plot([*y, *t], [*(100 - (100 - mean[0]) * (y / t[0]) ** 2), *mean], color=BLUE, lw=2.2, zorder=3)
    for c, m in zip(t, mean):
        ax.plot([c, c], [min(runs[c]), max(runs[c])], color=BLUE, lw=2, solid_capstyle="round", zorder=4), ax.plot(c, m, "o", ms=8, color=BLUE, mec="white", mew=1.4, zorder=5)
    ax.axhline(50, color=RIM, lw=1.2, zorder=1)
    ax.axvspan(1e-10, 620, color=PALE, lw=0, zorder=0)
    ax.text(2.5e-4, 79, "anything in here\nwill do: up to some\n600 joules, and more\nif more kinds of\nparticle flicker", ha="center", va="center", linespacing=1.4)
    ax.text(1e-15, 79, "a corner settles,\nthe new ring that\ncomes with it\nperhaps not", ha="center", va="center", color=SOFT, linespacing=1.35)
    ax.text(3e-31, 79, "too little:\na corner never\nsettles\n(by hand,\nroughly)", ha="left", va="center", color=SOFT, linespacing=1.35)
    ax.text(3e5, 79, "too much:\nan electron\nhangs on a\nstring and\ncan't leave", ha="left", va="center", color=SOFT, linespacing=1.35)
    ax.text(2.5e-4, 51, "50: undecided", ha="center", va="bottom", color=SOFT, fontsize=10.5)
    ax.set_xscale("log"), ax.set_xlim(5e-32, 1e12), ax.set_ylim(46, 104)
    ax.set_xticks([1e-30, 1e-24, 1e-18, 1e-12, 1e-6, 1, 1e4], ["$10^{-30}$", "$10^{-24}$", "$10^{-18}$", "$10^{-12}$", "$10^{-6}$", "1", "10,000"]), ax.minorticks_off()
    ax.set_yticks([50, 75, 100])
    ax.set_xlabel("what being wound up by one full turn costs a corner, joules (widest voxel, one kind of particle)\ndots: a small net of four corners; both ends of the shaded part by hand")
    ax.set_title("How much may a full turn cost? Corners that keep the rule, in 100", fontsize=13.5, fontweight="bold", loc="left", pad=10)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    for s in ("left", "bottom"):
        ax.spines[s].set_color(RIM)
    ax.tick_params(colors=SOFT)
    fig.savefig(HERE / "a_new_corner_falls_into_the_rule_by_itself.png", facecolor="white")


if __name__ == "__main__":
    main()
