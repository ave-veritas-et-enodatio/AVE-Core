"""Draws a_balance_moves_the_digits.png from the stored outputs. Left: the store's setting against the given amount for one make of the four-port net, solved whole, with its plateau. Middle and right: how many digits each way to 174 GeV takes, and where they sit.
Usage: python3 ba_picture.py      (needs matplotlib)"""
import json, os, sys
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from scipy.spatial import ConvexHull

HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from ba_phases import cost, trembling
read = lambda *p: json.load(open(os.path.join(HERE, *p)))
INK, SOFT, GRID, BLUE, ORANGE, AQUA = "#191919", "#666666", "#e7e7e7", "#257de0", "#f47230", "#00b894"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 9.8, "axes.edgecolor": "#c2c2c2", "axes.linewidth": .8, "xtick.color": SOFT, "ytick.color": SOFT, "axes.labelcolor": SOFT, "text.color": INK})
dig, lots = read("out", "phases_digits.json"), read("out", "phases_lots.json"); led = read("..", "fade", "out", "ledger.json")["per voxel, GeV"]; rc = trembling()[0]
fig = plt.figure(figsize=(14.6, 6.0), dpi=165); BOX = [(.032, .345), (.500, .225), (.760, .225)]; LOW, HIGH = .11, .66            # left edge and width of each panel


def dress(ax, title, sub):
    for s in ("top", "right"): ax.spines[s].set_visible(False)
    ax.tick_params(length=0); ax.set_axisbelow(True); ax.text(0, 1.045 + .058 * (1 + sub.count("\n")), title, transform=ax.transAxes, fontsize=12, fontweight="bold", va="bottom"); ax.text(0, 1.035, sub, transform=ax.transAxes, fontsize=9.8, color=SOFT, va="bottom", linespacing=1.35)


# 1 the plateau: the first make of the lot whose window is within a tenth of the middle one
rng = np.random.default_rng(1126); n = 60000; r = np.linspace(.05, 5, 4000); T = cost(r); mid = lots["whole search, strengths up to 3"]["window over what trembles: 10, 50 and 90 of 100"][1]
for a, b, c in np.stack([rng.uniform(-3, 3, n), rng.uniform(-3, 3, n), rng.uniform(0, 3, n)], 1):
    e = T + a * r ** 2 + b * r ** 3 + c * r ** 4; h = ConvexHull(np.stack([r, e], 1)); low = sorted(set(h.simplices[h.equations[:, 1] < 0].ravel())); w = [(i, k) for i, k in zip(low, low[1:]) if k - i > 8 and i and k < len(r) - 1]
    if len(w) == 1 and abs((r[w[0][1]] - r[w[0][0]]) / rc / mid - 1) < .1: break
i, k = w[0]; s = -2 * np.gradient(e, r); flat = -2 * (e[k] - e[i]) / (r[k] - r[i]); x = r / rc; on = -2 * (2 * a * rc + 3 * b * rc ** 2 + 4 * c * rc ** 3); print("make", a, b, c, "window", x[i], x[k], "plateau", flat, "switch-on", on)
ax = fig.add_axes([BOX[0][0], LOW, BOX[0][1], HIGH]); ax.plot(x[:i], s[:i], color=BLUE, lw=2.6, zorder=3); ax.plot(x[k:], s[k:], color=BLUE, lw=2.6, zorder=3); ax.plot([x[i], x[k]], [flat, flat], color=ORANGE, lw=3.4, zorder=5, solid_capstyle="round"); ax.plot(x[i:k], s[i:k], color=BLUE, lw=1.3, ls=(0, (4, 3)), zorder=2)
ax.plot([1], [on], "o", ms=9, mfc="white", mec=INK, mew=1.8, zorder=6); hi = max(s[i:k].max(), flat); lo = min(s[i:k].min(), flat); m = hi - lo; ax.set_ylim(lo - .75 * m, hi + 1.05 * m); ax.set_xlim(0, x[k] * 1.42)
ax.annotate("switch-on point:\na small bias only here,\nwithin 1 part in 10$^{21}$", (1, on), (1.32, lo - .62 * m), fontsize=9.6, va="bottom", ha="left", linespacing=1.35, arrowprops=dict(arrowstyle="-", color=SOFT, lw=.9, shrinkB=5))
ax.text((x[i] + x[k]) / 2 + .32, flat - .07 * m, "held steady\nfor nothing", fontsize=9.6, ha="center", va="top", linespacing=1.35, fontweight="bold"); ax.text(x[i] - .16, flat + .35 * m, "bias\noff", fontsize=9.6, ha="right", va="center", color=SOFT, linespacing=1.3); ax.text(x[k] + .22, flat + .02 * m, "bias of the\nvoxel's own size", fontsize=9.6, ha="left", va="center", color=SOFT, linespacing=1.3)
ax.set_yticks([]); ax.set_xlabel("given amount, over what trembles at the switch-on point"); ax.set_ylabel("the store's setting that comes with it"); ax.grid(axis="x", color=GRID, lw=.8); dress(ax, "1. Steady, but at its own value", "One make of the four-port net, solved whole. Like the\ntemperature of ice water against the heat put in")

# 2, 3 the digits
rows = [("set by hand,\nno balance", None), ("boiling: bias on and\noff equally deep", "on and off"), ("ice water, second vacuum\nat 10 million GeV", "second vacuum at 1.0e+7 GeV"), ("ice water, second vacuum\nat a voxel's own level", "own"), ("three vacua\nat once", "three vacua, the third at the voxel's level")]
own = {"3.5e-29 m": "second vacuum at 5.64e+12 GeV", "Planck length": "second vacuum at 1.22e+19 GeV"}
for j, (w, title) in enumerate((("3.5e-29 m", "Voxels 3.5×10$^{-29}$ m apart"), ("Planck length", "Voxels at the Planck length"))):
    ax = fig.add_axes([BOX[1 + j][0], LOW, BOX[1 + j][1], HIGH]); hand = np.log10(led[w]["that share over the bowl"] / 4 * 2)
    for q, (name, key) in enumerate(rows):
        y = len(rows) - 1 - q
        if key is None: parts = [(hand, BLUE)]
        else: b = dig[w]["balances"][own[w] if key == "own" else key]; parts = [(max(b["digits, window"], 0), ORANGE), (b["digits, trim"], AQUA)]
        left = 0
        for v, col in parts:
            if v > 0: ax.barh(y, v - (.12 if left == 0 and len(parts) > 1 and parts[1][0] else 0), left=left, height=.5, color=col, lw=0, zorder=3); left += v
        ax.text(left + .6, y, "%.0f" % left, va="center", fontsize=10.5, fontweight="bold")
    ax.set_xlim(0, 40); ax.set_xticks([0, 10, 20, 30, 40]); ax.set_ylim(-.62, 4.62); ax.set_yticks(range(len(rows)), [a for a, _ in rows[::-1]] if j == 0 else [""] * len(rows), color=INK, fontsize=9.6, linespacing=1.3); ax.spines["left"].set_visible(False); ax.grid(axis="x", color=GRID, lw=.8); ax.set_xlabel("digits that have to be right for a bias of 174 GeV")
    dress(ax, "2. The digits only move" if j == 0 else "3. The same, finer voxels", title)
for t, col, xx in (("in the level itself", BLUE, .500), ("in the amount that is given", ORANGE, .625), ("in another strength of the medium", AQUA, .795)):
    fig.patches.append(plt.Rectangle((xx, .945), .011, .021, transform=fig.transFigure, color=col, lw=0)); fig.text(xx + .016, .9555, t, fontsize=9.8, va="center")
fig.savefig(os.path.join(HERE, "a_balance_moves_the_digits.png")); print("drawn")
