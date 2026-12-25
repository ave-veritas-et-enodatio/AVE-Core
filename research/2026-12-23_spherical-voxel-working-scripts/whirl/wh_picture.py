"""One picture from out/flow.json, out/light.json and out/sway.json: why nothing may lie behind the voxels, what their motions cost, and whether the foam freezes."""
import json
import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt                                                                               # noqa: E402
import numpy as np                                                                                            # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
load = lambda n: json.load(open(os.path.join(HERE, "out", n + ".json")))
INK, SOFT, GRID, BLUE, ORANGE = "#191919", "#666666", "#e6e6e6", "#257de0", "#f47230"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 9.5, "text.color": INK, "axes.labelcolor": SOFT, "xtick.color": SOFT, "ytick.color": SOFT,
                     "axes.edgecolor": GRID, "axes.linewidth": 1})
fig, (a, b, c) = plt.subplots(1, 3, figsize=(14.6, 5.0), dpi=200, gridspec_kw=dict(width_ratios=[1.12, 0.95, 1]))
fig.subplots_adjust(left=0.045, right=0.99, top=0.755, bottom=0.125, wspace=0.17)
for ax in (a, b, c):
    ax.spines[["top", "right", "left"]].set_visible(False)
    ax.set_axisbelow(True)
    ax.tick_params(length=0)


def head(ax, title, sub, x=0.0):
    ax.text(x, 1.185, title, transform=ax.transAxes, fontsize=11.3, fontweight="bold")
    ax.text(x, 1.055, sub, transform=ax.transAxes, color=SOFT, fontsize=9, linespacing=1.35)


# ---- a: the two demands on a voxel's weight, if there is a space behind
f = load("flow")
step, reach = f["steps and spin"]["least_weight_eV"], f["reach"]["most weight of a voxel in eV at 3.5e-29 m"]
x = np.logspace(-60, 6, 3)
a.fill_between([1e-60, 1e6], 1e-9, 1, color=BLUE, alpha=0.08, lw=0)
a.plot(x, step / x, color=BLUE, lw=2.4)
a.plot(x, x / reach, color=ORANGE, lw=2.4)
a.set_xscale("log")
a.set_yscale("log")
a.set_xlim(1e-60, 1e6)
a.set_ylim(1e-9, 1e62)
a.set_yticks([1, 1e20, 1e40, 1e60])
a.set_yticklabels(["1", "$10^{20}$", "$10^{40}$", "$10^{60}$"])
a.set_xticks([1e-60, 1e-40, 1e-20, 1])
a.set_xticklabels(["$10^{-60}$", "$10^{-40}$", "$10^{-20}$", "1"])
a.minorticks_off()
a.grid(axis="y", color=GRID, lw=1)
a.set_xlabel("weight of one voxel, eV")
a.text(2e-51, 1e54, "whole steps too coarse for\nthe whirl round the Earth", fontsize=9)
a.text(3e-13, 2e42, "drags on the orbit\nof two stars", fontsize=9, ha="right")
a.text(1e-44, 2e-6, "allowed: both lines would have to be in here", fontsize=9)
head(a, "With a space behind the voxels, no weight would do", "How many times too much, for voxels $3.5\\times10^{-29}$ m apart\nthat flow through a space that is there without them")

# ---- b: what the motions cost
L = load("light")["432 bubbles"]
names = [("all moved together", "drift"), ("all turned", "turning"), ("all swollen alike", "swelling"), ("all paced alike", "pace"), ("slid, slantwise", "slant"),
         ("slid, along the cube", "along the cube")]
y = np.arange(len(names))[::-1]
v = np.array([L[k] for _, k in names])
b.barh(y, v, height=0.52, color=BLUE)
for yi, vi, (nm, _) in zip(y, v, names):
    b.text(-0.012, yi, nm, ha="right", va="center", fontsize=9.5)
    b.text(vi + 0.012, yi, "nothing" if vi < 1e-9 else f"{vi:.2f}", va="center", fontsize=9.5, color=INK)
b.axvline(0, color=SOFT, lw=1)
b.set_xlim(-0.33, 0.53)
b.set_ylim(-0.7, 5.6)
b.set_yticks([])
b.set_xticks([0, 0.2, 0.4])
b.set_xlabel("inertia, in $\\hbar/(c\\,s^2)$ a cubic meter", x=0.68)
head(b, "Light's noise resists only sliding", "What it costs to move the voxels of a foam in good\norder, if light's noise is all that resists")

# ---- c: does it freeze
S = load("sway")["54 bubbles"]
ties = [0.3, 0.5, 0.6]
hi = np.array([S[f"tie {t}, 24 seas"]["strays"] for t in ties])
c.axvspan(0.65, 1.05, color=ORANGE, alpha=0.10, lw=0)
c.axhspan(0.26, 0.30, color="#d9d9d9", alpha=0.75, lw=0)
c.axhline(S["light alone"]["strays"], color=BLUE, lw=2.4)
c.plot(ties, hi, "o-", color=ORANGE, lw=2, ms=8, mec="white", mew=1.5)
c.set_xlim(0.2, 1.05)
c.set_ylim(0, 0.6)
c.set_yticks([0, 0.2, 0.4, 0.6])
c.set_yticklabels(["0", "20%", "40%", "60%"])
c.set_xticks([0.3, 0.5, 0.7, 1.0])
c.grid(axis="y", color=GRID, lw=1)
c.set_xlabel("strength of the electron's second tie")
c.text(0.22, 0.522, "light alone: a liquid", fontsize=9)
c.text(0.22, 0.272, "helium melts here", fontsize=9, color=INK)
c.text(0.22, 0.06, "all known waves:\nfrozen", fontsize=9)
c.text(0.67, 0.10, "all known waves:\ngood order runs\naway by itself", fontsize=9)
head(c, "With all known waves, no liquid is found", "How far a voxel strays, over the way to its nearest\nneighbor, with all 54 of a small foam swaying")
fig.savefig(os.path.join(HERE, "no_space_behind_the_voxels_and_what_freezes_a_foam.png"))
