"""Draws what_a_small_bias_costs.png from the stored outputs. Left: how closely the bias has to be set against how fast every grip on it fades, with the proven limit. Right: how fast the bias may fade so that a particle's grip can still start at a voxel, for two voxel sizes.
Usage: python3 fa_picture.py      (needs matplotlib)"""
import json, os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__)); read = lambda n: json.load(open(os.path.join(HERE, "out", n + ".json")))
INK, SOFT, GRID, FILL, BLUE, PALE, ORANGE = "#191919", "#666666", "#e7e7e7", "#eeeeea", "#257de0", "#b5d4f7", "#f47230"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 9.6, "axes.edgecolor": "#c2c2c2", "axes.linewidth": .8, "xtick.color": SOFT, "ytick.color": SOFT, "axes.labelcolor": SOFT, "text.color": INK})
g, c, lim = read("grips"), read("check"), read("limit_high"); F, P = "3.5e-29 m", "Planck length"
fig = plt.figure(figsize=(14.2, 6.7), dpi=165); gs = fig.add_gridspec(1, 3, width_ratios=[1.12, 1, 1], wspace=.2, left=.052, right=.985, top=.755, bottom=.105)


def dress(ax, title, sub):
    for s in ("top", "right"): ax.spines[s].set_visible(False)
    ax.tick_params(length=0); ax.set_axisbelow(True); ax.text(0, 1.115, title, transform=ax.transAxes, fontsize=12, fontweight="bold", va="bottom"); ax.text(0, 1.035, sub, transform=ax.transAxes, fontsize=9.6, color=SOFT, va="bottom")


# 1 the price
ax = fig.add_subplot(gs[0]); dec = g["what a small bias costs"][F]["near"]["decades"]; e = np.linspace(0, 2.2, 600); top = np.maximum(0, 4 - (2 + 3.119 * e + .398 * (1 - np.exp(-12 * e)))) * dec
ax.fill_between(20 * e, 0, top, color=FILL, lw=0, zorder=1); ax.plot(20 * e[top > 0], top[top > 0], color=BLUE, lw=2.4, zorder=3, solid_capstyle="round")
pts = [(20 * (float(k) - 1), max(0, 4 - v["order 21"]) * dec) for k, v in lim.items() if isinstance(v, dict) and v["order 21"] < 4]
ax.plot(*zip(*pts), "o", ms=7.5, mfc="white", mec=BLUE, mew=1.8, zorder=4)
ax.plot([0], [2 * dec], "o", ms=11, color=INK, zorder=6, clip_on=False); ax.text(1.6, 2 * dec + .1, "a plain bias: nothing fades,\nbut it is set by hand to 19 digits", fontsize=9.6, va="center", linespacing=1.35)
ax.plot([20, 40], [0, 0], color=INK, lw=6, solid_capstyle="round", zorder=5, clip_on=False); ax.text(30, .75, "known pushes of the\nstrong force's kind", fontsize=9.6, ha="center", va="bottom", linespacing=1.35)
ax.text(.55, 2.6, "no such\nvacuum\n(proven)", fontsize=9.6, color=SOFT, ha="left", va="center", linespacing=1.35)
f = g["what a small bias costs"][F]["near"]["least fade, dB a decade"]; ax.plot([f, f], [0, 9.2], color=ORANGE, lw=1.8, zorder=4); ax.text(f + .6, 8.6, "set no closer than 1 in 1,000:\nevery grip loses at least %.1f dB\non each decade of scale" % f, fontsize=9.6, va="center", linespacing=1.35)
ax.text(12.6, 5.0, "rings: my own code\nline: published", fontsize=8.8, color=SOFT, va="center", linespacing=1.35)
ax.set_xlim(-.6, 42); ax.set_ylim(0, 20.6); ax.set_xticks([0, 10, 20, 30, 40]); ax.set_yticks([0, 5, 10, 15, 20]); ax.grid(color=GRID, lw=.8); ax.set_xlabel("how fast every grip on the bias fades, dB on each decade of scale"); ax.set_ylabel("digits to which the bias has to be set by hand")
dress(ax, "1. What a small bias costs", "Voxels 3.5×10$^{-29}$ m apart")

# 2, 3 who can pay
names = ["electron", "up", "down", "strange", "muon", "charm", "tau", "bottom", "top"]; show = {"up": "up quark", "down": "down quark", "strange": "strange quark", "charm": "charm quark", "bottom": "bottom quark", "top": "top quark"}
fast = c["fastest fade that still lets a grip start at the voxel, dB a decade: strength one and near end, strength 4 pi and far end"]
for j, (w, title) in enumerate(((F, "Voxels 3.5×10$^{-29}$ m apart"), (P, "Voxels at the Planck length"))):
    ax = fig.add_subplot(gs[1 + j])
    for i, k in enumerate(names):
        a, b = fast[w][k]; y = len(names) - 1 - i; ax.barh(y, b, height=.5, color=PALE, zorder=2, lw=0); ax.barh(y, a, height=.5, color=BLUE, zorder=3, lw=0)
    lo, hi = g["what a small bias costs"][w]["far"]["least fade, dB a decade"], g["what a small bias costs"][w]["near"]["least fade, dB a decade"]; ax.axvspan(lo, hi, color=ORANGE, lw=0, zorder=4)
    ax.axvline(20, color=INK, lw=1.4, ls=(0, (5, 3.4)), zorder=4); ax.set_xlim(0, 22.5); ax.set_ylim(-.62, 9.75); ax.set_yticks(range(len(names)), [show.get(k, k) for k in names[::-1]] if j == 0 else [""] * len(names), color=INK, fontsize=9.8); ax.set_xticks([0, 5, 10, 15, 20]); ax.grid(axis="x", color=GRID, lw=.8); ax.spines["left"].set_visible(False)
    ax.text(hi + .35, 9.35, "small for nothing:\nat least this fast", fontsize=9.2, va="center", linespacing=1.3); ax.text(19.6, 3.2, "known pushes\nof the strong\nforce's kind:\nat least this fast", fontsize=9.2, ha="right", va="center", linespacing=1.3)
    ax.set_xlabel("dB on each decade of scale"); dress(ax, "2. Who can pay it" if j == 0 else "3. The same, finer voxels", title)
fig.text(.4015, .952, "How fast may the bias fade so that a particle's grip can still start at a voxel?", fontsize=10.6, color=INK)
fig.text(.4015, .912, "Dark: with a contact of strength one. Pale: with the strongest contact there can be. A bar has to reach the orange line.", fontsize=9.6, color=SOFT)
fig.savefig(os.path.join(HERE, "what_a_small_bias_costs.png")); print("drawn")
