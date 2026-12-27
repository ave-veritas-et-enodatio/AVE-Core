"""The picture of the result: why a voxel's own field does not count, and what the own field adds to an electron's weight. Reads out/, writes what_an_electrons_own_field_adds.png."""
import json
import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt                                                                               # noqa: E402
import numpy as np                                                                                            # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
INK, SOFT, GRID, BLUE, ORANGE = "#191919", "#666666", "#e4e4e4", "#257de0", "#f47230"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 11, "text.color": INK, "axes.labelcolor": SOFT, "xtick.color": SOFT, "ytick.color": SOFT, "axes.edgecolor": GRID, "axes.linewidth": 1})


def head(ax, title, under):
    ax.text(0, 1.135, title, transform=ax.transAxes, fontsize=14, fontweight="bold", va="bottom")
    ax.text(0, 1.115, under, transform=ax.transAxes, fontsize=10.5, color=SOFT, va="top", linespacing=1.35)


def rails(ax, y, up, color, seed, name, note):
    """a node that sits on one of two rails; up: the share of time on the upper one"""
    rng = np.random.default_rng(seed)
    t, v, s = [0.0], [], 1
    while t[-1] < 1:
        v.append(s)
        t.append(t[-1] + (0.055 * (up if s > 0 else 1 - up) * rng.uniform(0.6, 1.4)) * 2)
        s = -s
    t[-1] = 1.0
    x = np.repeat(t, 2)[1:-1]
    for r in (-1, 1):
        ax.plot([0, 1], [y + 0.28 * r] * 2, color=GRID, lw=1.4, zorder=1)
    ax.plot(x, y + 0.28 * np.repeat(v, 2), color=color, lw=2, solid_joinstyle="round", zorder=3)
    ax.text(-0.02, y + 0.28, "+½", ha="right", va="center", color=SOFT)
    ax.text(-0.02, y - 0.28, "−½", ha="right", va="center", color=SOFT)
    ax.text(0, y + 0.47, name, fontsize=11, va="bottom")
    ax.text(1.035, y, note, va="center", fontsize=11, linespacing=1.4)


def main():
    lim, even, st = (json.load(open(os.path.join(HERE, "out", f + ".json"))) for f in ("limits", "even", "stages"))
    beat, rest, left = lim["beat"], lim["rest_J"], lim["left"]["J"]
    fig, (a, b) = plt.subplots(1, 2, figsize=(14, 6.1), facecolor="white", gridspec_kw=dict(width_ratios=(1, 1.12)))
    fig.subplots_adjust(left=0.035, right=0.985, top=0.80, bottom=0.115, wspace=0.17)

    head(a, "A voxel's own field is there either way", "A sketch over time, for one of the four electron waves on a voxel. It always sits half a\ncharge up or half a charge down, and the field stores the same on both")
    y = 2.55
    a.plot([0, 0.45, 0.45, 1], [y - 0.28, y - 0.28, y + 0.28, y + 0.28], color=ORANGE, lw=2, solid_joinstyle="round")
    a.text(-0.02, y + 0.28, "1", ha="right", va="center", color=SOFT)
    a.text(-0.02, y - 0.28, "0", ha="right", va="center", color=SOFT)
    a.text(0, y + 0.47, "A quiet voxel, and a count is put on it and held", fontsize=11, va="bottom")
    a.text(1.035, y, "%.1f J more\nin its field" % lim["held"]["J"][0], va="center", fontsize=11, linespacing=1.4)
    rails(a, 1.25, 0.5, BLUE, 5, "A real voxel, nobody there", "belongs to the\nresting level")
    rails(a, -0.05, 0.72, BLUE, 8, "The same with an electron there: only the odds shift (drawn far too large)", "nothing more\nin its field")
    a.set(xlim=(-0.06, 1.3), ylim=(-0.5, 3.3))
    a.axis("off")

    for side in ("top", "right"):
        b.spines[side].set_visible(False)
    b.grid(True, axis="y", color=GRID, lw=1)
    b.set_axisbelow(True)
    b.tick_params(length=0)
    head(b, "What its own field adds to an electron's weight", "On voxels of $3.5\\times10^{-29}$ m, by the number of stages inside a voxel that keep the\nelectron's two halves apart. One stage is our present tie")
    N = np.array(sorted(int(k) for k in even["row"] if int(k) <= 48))
    push = np.array([even["e2"] * sum(even["row"][str(k)]) * beat for k in N])
    b.plot(N, push + left, color=BLUE, lw=2, solid_capstyle="round", zorder=3)
    foam = [r for r in st["table"] if r["n"] == 64]
    b.plot([r["N"] for r in foam], [r["weight"]["mean"] * beat for r in foam], "o", color=ORANGE, ms=8, mec="white", mew=1.4, zorder=4)
    b.axhline(rest, color=SOFT, lw=1.5, dashes=(6, 4))
    b.text(0.6, rest / 2.2, "the electron's whole weight", color=SOFT, fontsize=10.5, va="top")
    b.text(16.6, 5e-6, "voxels in good order", fontsize=11)
    b.text(12.9, 1.0e-4, "uneven voxels, worked up to 12 stages", fontsize=11, va="center")
    b.text(2.1, 1.1e2, "our present tie: 31 J in good order, 43 to 46 J on uneven voxels", fontsize=11, va="center")
    n = lim["row"]["first_under"]
    b.annotate("from %d stages on\nit costs less than its weight" % n, (n, rest), xytext=(37, 6e-9), ha="center", fontsize=10.5, linespacing=1.35, arrowprops=dict(arrowstyle="-", color=SOFT, lw=1))
    b.text(48, left / 2.4, "left over: 13% of its weight", ha="right", va="top", fontsize=11)
    b.set(yscale="log", xlim=(0, 48.5), ylim=(3e-16, 1e3))
    b.set_xticks([1, 10, 20, 30, 40])
    b.set_yticks([1e-15, 1e-12, 1e-9, 1e-6, 1e-3, 1, 1e3], ["$10^{-15}$ J", "$10^{-12}$", "$10^{-9}$", "$10^{-6}$", "$10^{-3}$", "1", "$10^{3}$ J"])
    b.set_xlabel("stages")
    b.minorticks_off()
    fig.savefig(os.path.join(HERE, "what_an_electrons_own_field_adds.png"), dpi=160, facecolor="white")


if __name__ == "__main__":
    main()
