"""The step's two pictures, from stored outputs: the shield round a line's end with its two waves, and what leaks through wall and holes."""
import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from scipy.ndimage import gaussian_filter, zoom

from sh_lib import HERE, load

INK, SOFT, GRID, BLUE, ORANGE, WALL = "#191919", "#666666", "#e4e4e4", "#257de0", "#f47230", "#dcdcdc"
plt.rcParams.update({"font.size": 11, "font.family": "DejaVu Sans", "text.color": INK, "axes.labelcolor": SOFT, "xtick.color": SOFT, "ytick.color": SOFT, "axes.edgecolor": GRID})
rgb = lambda c: np.array([int(c[i:i + 2], 16) for i in (1, 3, 5)]) / 255

# ---- the shield and its two waves; the count
s = load("net_slice")
n, fine = s["steps a side"], 16
big = lambda key: zoom(np.array(s[key]), fine, order=3)
soft = lambda key: gaussian_filter(zoom(np.array(s[key]), fine, order=1), 0.35 * fine)
inner, outer = big("distance beyond the inner face"), big("distance beyond the outer face")
one, other = soft("one hand"), soft("other hand")
if one[inner < 0].sum() < other[inner < 0].sum():
    one, other = other, one
picture = np.ones(inner.shape + (3,))
picture[(inner > 0) & (outer < 0)] = rgb(WALL)
for wave, color in ((one, BLUE), (other, ORANGE)):
    a = np.clip(wave / np.quantile(wave, 0.985), 0, 1)[..., None] ** 0.8
    picture = picture * (1 - a) + rgb(color) * a
fig, (left, right) = plt.subplots(1, 2, figsize=(12.6, 5.9), gridspec_kw=dict(width_ratios=[1, 1.15], wspace=0.2))
half = n / 2
left.imshow(picture.transpose(1, 0, 2), origin="lower", extent=(-half, half, -half, half), interpolation="bilinear")
for t in np.radians([15, 75, 135, 195, 255, 315]):
    left.annotate("", xy=(13.2 * np.cos(t), 13.2 * np.sin(t)), xytext=(0.7 * np.cos(t), 0.7 * np.sin(t)), arrowprops=dict(arrowstyle="-|>", color="#8a8a8a", lw=0.9, shrinkA=0, shrinkB=0))
left.plot([0], [0], "o", ms=9, color=INK, mec="white", mew=1.5)
left.text(0, -1.3, "line's end", ha="center", va="top", fontsize=10)
left.set_xlim(-14, 14); left.set_ylim(-14, 14); left.axis("off")
left.set_title("One line ends inside a lumpy shield", loc="left", fontsize=13, pad=12)
handles = [plt.Line2D([], [], marker="s", ls="", ms=10, color=c) for c in (BLUE, ORANGE, WALL)]
left.legend(handles, ["wave on the inner face", "wave on the outer face", "wall"], loc="upper left", bbox_to_anchor=(0.02, 0.02), ncol=1, frameon=False, fontsize=10.5, handletextpad=0.3, labelspacing=0.35)

groups = {k: v for f in ("0_2", "2_4", "4_6", "6_8") for k, v in load("net_shells_" + f).items()}
rng = np.random.default_rng(1)
for lines in (0, 1, 2):
    for shell in groups.values():
        row, x = shell["%d lines" % lines], lines + rng.uniform(-0.13, 0.13)
        right.plot([x], [row["next"]], "o", ms=8, color="#9a9a9a", mec="white", mew=1.2)
        right.plot([x] * len(row["near nought"]), row["near nought"], "o", ms=9, color=BLUE, mec="white", mew=1.2, zorder=4, clip_on=False)
right.set_xlim(-0.5, 2.5); right.set_ylim(0, 0.165)
right.set_xticks([0, 1, 2]); right.set_xticklabels(["no line", "one line", "two lines"], fontsize=11, color=INK)
right.tick_params(axis="x", pad=11)
right.set_yticks([0, 0.05, 0.1, 0.15]); right.grid(axis="y", color=GRID, lw=1); right.set_axisbelow(True)
right.text(0, 0.006, "none near zero", ha="center", fontsize=10.5)
right.text(1, 0.006, "2 waves near zero,\none on each face", ha="center", fontsize=10.5)
right.text(2, 0.006, "4 waves near zero,\ntwo on each face", ha="center", fontsize=10.5)
right.text(1.0, 0.128, "gray: the next waves up", va="center", ha="center", fontsize=10.5, color=SOFT)
right.set_ylabel("rate of the wave over the wall's own strength")
right.set_title("Eight lumpy shields, drawn at random", loc="left", fontsize=13, pad=12)
for ax in (right,):
    for side in ("top", "right", "left"):
        ax.spines[side].set_visible(False)
    ax.tick_params(length=0)
fig.savefig(os.path.join(HERE, "out", "shield.png"), dpi=125, bbox_inches="tight", facecolor="white")

# ---- wall and holes
leak = load("leak")
goal = leak["electron over the bias's level; thickness for it in own lengths; dB; change of the rate for one per cent of thickness"][0]
own = load("audit")["the measured bias joins the halves: depths by (1+x)e^-x, dB of e^-x; the overlap integral over (1+x)e^-x at 3 and 12 depths"][0]
fig, ax = plt.subplots(figsize=(9.2, 5.6))
w, radius = np.linspace(0, 20, 400), 40.0
ax.axhline(goal, color="#8a8a8a", lw=1.2, ls=(0, (5, 4)))
ax.plot(w, np.exp(-w), color=BLUE, lw=2.4)
ax.plot(w, (1 + w) * np.exp(-w), color=INK, lw=2.0)
for d, shade in ((2.0, "#f9b48d"), (3.0, "#f47230"), (4.0, "#b34a12")):
    ax.plot(w, np.exp(-w) + d / (2 * radius ** 2) * np.exp(-w / (2 * d)), color=shade, lw=2.2)
    ax.text(20.2, d / (2 * radius ** 2) * np.exp(-20 / (2 * d)), "hole %g depths in radius" % d, va="center", fontsize=10.5)
ax.text(20.2, np.exp(-20) * 1.0, "closed wall, by itself", va="center", fontsize=10.5)
ax.text(20.2, 21 * np.exp(-20) * 1.25, "closed wall, if only the\n174 GeV joins the waves", va="center", fontsize=10.5)
ax.plot([own], [goal], "o", ms=9, color=INK, mec="white", mew=2, zorder=5)
ax.annotate("an electron's weight, 3 parts in a\nmillion of the 174 GeV: %.1f depths" % own, xy=(own, goal), xytext=(3.2, 2e-8), fontsize=10.5, arrowprops=dict(arrowstyle="-", color="#8a8a8a", lw=1))
ax.set_yscale("log"); ax.set_ylim(1e-9, 1.5); ax.set_xlim(0, 20)
ax.set_xticks([0, 5, 10, 15, 20]); ax.set_yticks([1, 1e-2, 1e-4, 1e-6, 1e-8]); ax.minorticks_off(); ax.grid(axis="y", color=GRID, lw=1); ax.set_axisbelow(True)
ax.set_xlabel("thickness of the wall, in depths")
ax.set_ylabel("share of what joins the two waves that gets through")
ax.set_title("A hole wider than a depth or two leaks more than the whole wall", loc="left", fontsize=13, pad=12)
for side in ("top", "right", "left"):
    ax.spines[side].set_visible(False)
ax.tick_params(length=0)
fig.savefig(os.path.join(HERE, "out", "leak.png"), dpi=125, bbox_inches="tight", facecolor="white")
