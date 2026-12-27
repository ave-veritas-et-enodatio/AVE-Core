"""The picture of the result: how wide a voxel may be for each handoff rule, and for any at all. Reads out/limits.json, writes how_wide_the_crab_lets_a_voxel_be.png."""
import json
import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt                                                                               # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
INK, SOFT, GRID, BLUE, ORANGE = "#191919", "#666666", "#e4e4e4", "#257de0", "#f47230"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 11, "text.color": INK, "axes.labelcolor": SOFT, "xtick.color": SOFT, "ytick.color": SOFT, "axes.edgecolor": GRID, "axes.linewidth": 1})


def main():
    d = json.load(open(os.path.join(HERE, "out", "limits.json")))
    R, wide, cap = d["rules"], d["widest"], d["cap"]
    span = lambda *names: (min(R[n]["least"]["m"] for n in names), max(R[n]["most"]["m"] for n in names))
    pick = lambda *words: [n for n in R if all(w in n for w in words)]
    q = d["quoted"]
    rows = [
        ("Simplest hop, uneven foam", span("simplest hop, foam as it fell, strength 1"), BLUE),
        ("Row of 28 stages", span(*pick("row of 28")), BLUE),
        ("Simplest hop with the electron's own field", (q["simplest hop with its own field, strength 1"]["m"],) * 2, BLUE),
        ("Simplest hop, strength set by hand to 1%", span(*pick("the same, strength set")), BLUE),
        ("Clean corners of test 7, with a stop", span(*pick("test 7, stop")), BLUE),
        ("Clean corners of test 7, straight through", span(*pick("test 7, through")), BLUE),
        ("Tie over two voxels, set by hand to 1%", span(*pick("neighbors' neighbors")), BLUE),
        ("A perfect handoff", (cap["as they fell, area over gap"]["perfect"],) * 2, ORANGE),
        ("Any handoff at all", (cap["as they fell, area over gap"]["any"],) * 2, ORANGE),
        ("Any at all, with everything read the kindest way", (d["kindest of all"]["m"],) * 2, ORANGE),
    ]
    fig, ax = plt.subplots(figsize=(12.8, 6.7), facecolor="white")
    fig.subplots_adjust(left=0.33, right=0.80, top=0.79, bottom=0.115)
    n = len(rows)
    for i, (name, (lo, hi), color) in enumerate(rows):
        y = n - 1 - i - (0.45 if color == ORANGE else 0)
        ax.plot([1e-32, 1e-28], [y, y], color=GRID, lw=1, zorder=1)
        ax.plot([lo, hi], [y, y], color=color, lw=9, solid_capstyle="round", zorder=4)
        ax.plot([lo], [y], "o", color=color, ms=9, mew=0, zorder=4)                            # a range of no length has no caps
        ax.text(0.78e-32, y, name, ha="right", va="center", fontsize=11.5)
        a, b = (2300 * (s / wide) ** 0.5 for s in (lo, hi))
        if "kindest" in name:
            txt = "%.0f, of 1,030 needed" % (1030 * (hi / wide) ** 0.5)
        else:
            txt = "%.0f" % a if round(a) == round(b) else "%.0f to %.0f" % (a, b)
        ax.text(1.35e-28, y, txt, ha="left", va="center", fontsize=11.5)
    ax.axvline(wide, color=INK, lw=1.6, dashes=(6, 4), zorder=2)
    ax.text(wide, n - 0.42, "the widest voxel,\n" + r"$3.5\times10^{-29}$ m", ha="center", va="bottom", fontsize=10.5, linespacing=1.3)
    ax.text(1.35e-28, n - 0.42, "top energy there in TeV,\nwhere 2,300 are needed", ha="left", va="bottom", fontsize=10.5, color=SOFT, linespacing=1.3)
    c = cap["as they fell, area over gap"]["any"]
    yc = n - 1 - 8 - 0.45
    ax.annotate("", (wide * 0.93, yc), (c * 1.17, yc), arrowprops=dict(arrowstyle="<->", color=SOFT, lw=1.2, shrinkA=3, shrinkB=0))
    ax.text((c * wide) ** 0.5, yc + 0.13, "%.0f times too wide" % (wide / c), ha="center", va="bottom", fontsize=10.5, color=SOFT)
    for side in ("top", "right", "left"):
        ax.spines[side].set_visible(False)
    ax.set(xscale="log", xlim=(1e-32, 1e-28), ylim=(-1.0, n - 0.5))
    ax.set_yticks([])
    ax.set_xticks([1e-32, 1e-31, 1e-30, 1e-29, 1e-28])
    ax.minorticks_off()
    ax.tick_params(length=0)
    ax.set_xlabel("how wide a voxel may be, in meters, if the Crab's 2.3 PeV electrons are to get through")
    fig.text(0.022, 0.955, "No handoff gets the Crab's electrons across the widest voxel", fontsize=16, fontweight="bold", va="center")
    fig.text(0.022, 0.905, "Blue: our own rules. Orange: what no rule can beat, because light itself falls behind on voxels that stand still", fontsize=11.5, color=SOFT, va="center")
    fig.savefig(os.path.join(HERE, "how_wide_the_crab_lets_a_voxel_be.png"), dpi=160, facecolor="white")


if __name__ == "__main__":
    main()
