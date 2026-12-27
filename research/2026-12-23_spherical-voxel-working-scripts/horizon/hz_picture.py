"""The picture of test 16: how much of dark energy's bill each payer could cover at the most. Reads out/fits.json, out/more.json and
out/numbers.json and writes who_could_pay_for_new_room.png. The band is from the kindest to the hardest data."""
import json
import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt                                      # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
INK, SOFT, GRID, BLUE, ORANGE = "#191919", "#666666", "#e4e4e4", "#257de0", "#f47230"


def load(name):
    return json.load(open(os.path.join(HERE, "out", name + ".json")))


def per(x):
    """a share in words that need no table"""
    x *= 100
    return f"{x:.0f}" if x >= 9.5 else f"{x:.1f}" if x >= 0.095 else f"{x:.2f}" if x >= 0.0095 else f"{x:.3f}" if x >= 0.00095 else f"{x:.4f}"


def main():
    fits, more, num = load("fits"), load("more"), load("numbers")
    sets = list(fits)
    five = [fits[k]["flows"]["light, from outside | 0.5"]["at most"] for k in sets]
    edge = [more[k]["edge"]["light, from outside"]["at most"] for k in sets]
    ever = [more[k]["keeps coming"]["at most"] for k in sets]
    leave = [fits[k]["leaves"]["at most"]["covers"] for k in sets]
    counts = [x for v in num["counts"].values() for x in v]
    rows = [("Dark energy's own pull", "at the walls of each voxel, on the spot", [1.0], BLUE, "all of it"),
            ("Matter, wherever room grows", "by three counts of the matter there is today", counts, ORANGE, None),
            ("Any flow like light that set in 5 billion years ago", "wherever it might come from", five, ORANGE, None),
            ("A flow in over the horizon that ends today", "it set out 10 billion years ago", edge, ORANGE, None),
            ("Matter that leaves over the horizon", "if a share of it turned into new room", leave, ORANGE, None),
            ("All black holes, emptied", "they would last 3 million years", [num["holes since .5"]], ORANGE, None),
            ("A flow in over the horizon that goes on", "tomorrow's pay has to be on its way now", ever, ORANGE, None),
            ("The oldest light, all that comes in", "50,000 times too weak", [1 / num["oldest light"][1]], ORANGE, None)]
    plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 11, "text.color": INK, "axes.labelcolor": SOFT, "xtick.color": SOFT, "axes.edgecolor": GRID, "axes.linewidth": 1})
    fig, ax = plt.subplots(figsize=(12.6, 7.9), facecolor="white")
    fig.subplots_adjust(left=0.405, right=0.945, top=0.825, bottom=0.185)
    n = len(rows)
    for i, (name, sub, v, col, word) in enumerate(rows):
        y = n - 1 - i
        lo, hi = min(v), max(v)
        ax.plot([2e-6, 1.0], [y, y], color=GRID, lw=1, zorder=1)
        if hi / lo > 1.02:
            ax.plot([lo, hi], [y, y], color=col, lw=7, solid_capstyle="round", zorder=3)
            text = f"{per(lo)} to {per(hi)}%"
        else:
            ax.plot([hi], [y], "o", ms=12 if col == BLUE else 10, color=col, mew=0, zorder=5, clip_on=False)
            text = word or f"{per(hi)}%"
        if col == BLUE:
            ax.text(hi * 0.55, y + 0.02, text, ha="right", va="center", fontsize=12, fontweight="bold", bbox=dict(fc="white", ec="none", pad=2), zorder=4)
        else:
            ax.text(hi * 1.6, y + 0.02, text, ha="left", va="center", fontsize=11, bbox=dict(fc="white", ec="none", pad=1.5), zorder=2)
        ax.text(-0.03, y + 0.17, name, ha="right", va="center", fontsize=11.8, transform=ax.get_yaxis_transform(), fontweight="bold" if col == BLUE else "normal")
        ax.text(-0.03, y - 0.2, sub, ha="right", va="center", fontsize=9.8, color=SOFT, transform=ax.get_yaxis_transform())
    ax.axvline(1.0, color=INK, lw=1.4, zorder=2)
    ax.text(1.0, n - 0.42, "the whole bill", ha="center", va="bottom", fontsize=10.5)
    ax.set_xscale("log")
    ax.set(xlim=(2e-6, 1.0), ylim=(-0.6, n - 0.5))
    ax.set_yticks([])
    ax.set_xticks([1e-5, 1e-4, 1e-3, 1e-2, 1e-1, 1])
    ax.set_xticklabels(["0.001%", "0.01%", "0.1%", "1%", "10%", "100%"])
    ax.minorticks_off()
    ax.set_xlabel("the most it could pay of dark energy's bill, at two sigma (each step is ten times more)")
    for side in ("top", "right", "left"):
        ax.spines[side].set_visible(False)
    ax.tick_params(length=0)
    ratio = num["noise"]["3.5e-29"][2] / num["bill"]
    lead, k = f"{ratio:.1e}".split("e")
    fig.text(0.022, 0.955, "No far-off boundary can pay for new voxels", fontsize=17, fontweight="bold", va="center")
    fig.text(0.022, 0.9, "What new room between the galaxies costs, and who could cover it without having been seen by the surveys. Bands: by set of data.", fontsize=11.3, color=SOFT, va="center")
    fig.text(0.022, 0.066, f"Not on this scale: light's own noise in the same new voxels costs ${lead}\\times10^{{{int(k)}}}$ times more. A flow can carry that only into balls of 0.2 micrometers;\n"
             "in anything larger it would close itself off as a black hole. So that bill has to be settled at the voxel itself.", fontsize=11.3, va="center", linespacing=1.45)
    fig.savefig(os.path.join(HERE, "who_could_pay_for_new_room.png"), dpi=160, facecolor="white")
    print("noise over dark energy's bill", f"{ratio:.2e}")
    for name, _, v, _, _ in rows:
        print(f"{name:52s} {100 * min(v):.4g} to {100 * max(v):.4g} per cent")


if __name__ == "__main__":
    main()
