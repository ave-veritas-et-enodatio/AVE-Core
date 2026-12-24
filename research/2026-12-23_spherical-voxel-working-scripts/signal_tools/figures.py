"""Figures for the signal tools. Needs matplotlib; the tools themselves do not."""
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

INK, INK2, GRID, SHADE = "#191919", "#666666", "#e7e7e7", "#efefef"
BLUE, ORANGE = "#257de0", "#f47230"
plt.rcParams.update({"font.size": 10, "font.family": "sans-serif", "axes.edgecolor": INK2, "text.color": INK, "axes.labelcolor": INK2, "xtick.color": INK2, "ytick.color": INK2})


def _plain(ax):
    ax.spines[["top", "right"]].set_visible(False)
    ax.spines[["left", "bottom"]].set_linewidth(0.8)
    ax.grid(axis="y", color=GRID, linewidth=0.8)
    ax.set_axisbelow(True)


def band_figure(path, res, top=None):
    """Two panels on one scale: the electron's wave and light. Gaps in every direction are shaded."""
    names = list(res["lines"])
    fig, axes = plt.subplots(1, 2, figsize=(9.6, 5.4), sharey=True)
    every = [v for q in res["lines"].values() for w in ("electron", "light") for r in q[w] for v in r]
    top = top or min(np.percentile(every, 85), 3.2)
    for ax, who, color, title in ((axes[0], "electron", BLUE, "Electron's wave"), (axes[1], "light", ORANGE, "Light")):
        for side, name in ((-1, names[0]), (1, names[1])):
            x = side * np.array(res["lines"][name]["distance"])
            ax.plot(x, np.array(res["lines"][name][who]), color=color, linewidth=2, solid_capstyle="round")
        reach = [-res["lines"][names[0]]["distance"][-1], res["lines"][names[1]]["distance"][-1]]
        for a, b in res["gaps"][who]:
            if a > top:
                continue
            ax.axhspan(a, min(b, top), color=SHADE, zorder=0, linewidth=0)
            if b - a > 0.08 * top:
                ax.text(0, (a + min(b, top)) / 2, f"stopband {a:.2f} to {b:.2f}", ha="center", va="center", fontsize=9, color=INK2)
            else:
                ax.annotate(f"stopband {a:.2f} to {b:.2f}", (0.72 * reach[1], (a + b) / 2), xytext=(0, 26), textcoords="offset points", ha="center", fontsize=9, color=INK2, arrowprops=dict(arrowstyle="-", color=INK2, linewidth=0.8))
        _plain(ax)
        ax.axvline(0, color=INK2, linewidth=0.8)
        ax.set_xlim(*reach)
        ax.set_ylim(0, top)
        ax.set_title(title, loc="left", fontsize=11, color=INK)
        ax.set_xlabel(f"wave number, 1 / voxel radius\n{names[0]}   |   {names[1]}")
        ax.set_xticks(ax.get_xticks(), [f"{abs(t):g}" for t in ax.get_xticks()])
        ax.set_xlim(*reach)
    axes[0].set_ylabel("rate, surface speed / voxel radius")
    fig.suptitle(f"Bands on the {res['net']}-port film, {100 * res['share inside']:.0f}% of space inside the voxels", x=0.01, ha="left", fontsize=13)
    fig.text(0.01, 0.005, "Shaded: no wave in any direction. Light's speed is set equal to the electron's top speed by hand. Waves above the plotted ones are left out.", fontsize=8.5, color=INK2)
    fig.tight_layout(rect=(0, 0.03, 1, 0.97))
    fig.savefig(path, dpi=200)
    plt.close(fig)


def sweep_figure(path, f, s, res, title, x_label="frequency"):
    """Transmission above, reflection below, both in dB against frequency."""
    fig, axes = plt.subplots(2, 1, figsize=(9.6, 5.6), sharex=True, height_ratios=(2, 1))
    t, r = (20 * np.log10(np.maximum(abs(x), 1e-12)) for x in (s[1], s[0]))
    low = max(t.min() * 1.05, -160)
    for ax, y, color, name in ((axes[0], t, BLUE, "Gets through (S21), dB"), (axes[1], r, ORANGE, "Comes back (S11), dB")):
        ax.plot(f, y, color=color, linewidth=2)
        for a, b in res["stopbands_below_-20_dB"]:
            ax.axvspan(a, b, color=SHADE, zorder=0, linewidth=0)
        _plain(ax)
        ax.set_title(name, loc="left", fontsize=10, color=INK)
    axes[0].set_ylim(low, 8)
    axes[1].set_ylim(max(r.min() * 1.05, -40), 2)
    # name only the tones that are held: a stopband below and another above
    bands = res["stopbands_below_-20_dB"]
    inside = [q for q in res["tones"] if q["Q"] and any(b < q["f"] for _, b in bands) and any(a > q["f"] for a, _ in bands)][:3]
    for q in inside:
        y = float(np.interp(q["f"], f, t))
        axes[0].annotate(f"tone at {q['f']:.3g}, Q = {q['Q']:.3g}", (q["f"], y), xytext=(8, 0), textcoords="offset points", fontsize=9, color=INK2, va="center")
    axes[1].set_xlabel(x_label)
    axes[1].set_xlim(f[0], f[-1])
    fig.suptitle(title, x=0.01, ha="left", fontsize=13)
    fig.text(0.01, 0.005, "Shaded: less than -20 dB gets through.", fontsize=8.5, color=INK2)
    fig.tight_layout(rect=(0, 0.03, 1, 0.97))
    fig.savefig(path, dpi=200)
    plt.close(fig)
