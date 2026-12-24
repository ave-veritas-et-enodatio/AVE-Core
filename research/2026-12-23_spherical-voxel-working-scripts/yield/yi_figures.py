"""Draws the three figures of the two result notes from level.json, heat.json and the published values in yi_common.py.

Run after yi_level.py and yi_heat.py: python yi_figures.py   (needs numpy, scipy, matplotlib)
"""
import json
import math

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from scipy.optimize import brentq

from yi_common import ELL, HERE, L_PLANCK, M, MSUN_LEN, PC, UAS, val

BLUE, ORANGE, AQUA = "#257de0", "#f47230", "#00b894"
INK, SOFT, GRID, AXIS = "#191919", "#666666", "#e7e7e7", "#c2c2c2"
plt.rcParams.update({"font.family": "sans-serif", "font.sans-serif": ["Liberation Sans", "DejaVu Sans"], "font.size": 11,
                     "text.color": INK, "axes.edgecolor": AXIS, "axes.labelcolor": SOFT, "xtick.color": SOFT, "ytick.color": SOFT,
                     "mathtext.fontset": "custom", "mathtext.rm": "Liberation Sans", "mathtext.it": "Liberation Sans:italic", "mathtext.cal": "Liberation Sans", "axes.spines.top": False, "axes.spines.right": False, "axes.linewidth": 1, "figure.facecolor": "white"})
level = json.loads((HERE / "level.json").read_text())["numbers"]
heat = json.loads((HERE / "heat.json").read_text())["numbers"]


def grid(ax, axis="both"):
    ax.grid(True, axis=axis, color=GRID, lw=1)
    ax.set_axisbelow(True)
    ax.tick_params(length=0)


def title(ax, head, sub):
    ax.set_title(head, loc="left", fontsize=13, fontweight="bold", color=INK, pad=26)
    ax.text(0, 1.03, sub, transform=ax.transAxes, fontsize=10.5, color=SOFT, va="bottom")


# ------------------------------------------------------------ 1. what sets the edge
fig, ax = plt.subplots(figsize=(9.0, 5.4), dpi=160)
m0 = val("mass_SgrA")
suns = np.logspace(1, 10, 200)
ring_over_edge = math.sqrt(27) / 2                                    # standard: the ring's width over the edge's
km = lambda k: val(f"ring_{k}_uas") * UAS * val(f"dist_{k}_pc") * PC / ring_over_edge / 1e3
w0 = 4 * MSUN_LEN * m0 / 1e3
for power, col, name in ((1, BLUE, "if a level sets it"), (0.5, ORANGE, "if the pull sets it"), (1 / 3, AQUA, "if the density sets it")):
    ax.plot(suns, w0 * (suns / m0)**power, color=col, lw=2, solid_capstyle="round", zorder=2)
    ax.annotate(name, (1e10, w0 * (1e10 / m0)**power), (8, 0), textcoords="offset points", va="center", annotation_clip=False)
for k, name, off in (("SgrA", "the one in our own galaxy", (8, -18)), ("M87", "M87*", (-46, 6))):
    mass = val("mass_SgrA") if k == "SgrA" else val("mass_M87_stars")
    dy = km(k) * M[f"ring_{k}_uas"][1] / M[f"ring_{k}_uas"][0]
    ax.errorbar(mass, km(k), yerr=dy, color=INK, lw=1.5, zorder=3)
    ax.plot(mass, km(k), "o", ms=9, mfc=INK, mec="white", mew=2, zorder=4)
    ax.annotate(name, (mass, km(k)), off, textcoords="offset points")
ax.annotate("", (35, 55), (35, 350), arrowprops=dict(arrowstyle="-|>", color=INK, lw=1.5), zorder=4)
ax.plot(35, 350, "_", ms=16, mew=2.5, color=INK, zorder=4)
ax.annotate("35 suns: narrower than 350 km,\nstill two bodies at that distance", (35, 350), (34, -4), textcoords="offset points", va="top")
ax.set(xscale="log", yscale="log", xlim=(10, 1.3e10), ylim=(20, 1e12), xlabel="mass, in suns", ylabel="width of the edge, km")
grid(ax)
title(ax, "The edge is set by a level", "Three rules, all made to fit the black hole in our own galaxy. Only one fits the other two.")
fig.tight_layout()
fig.subplots_adjust(right=0.83)
fig.savefig(HERE / "what_sets_the_edge.png")
plt.close(fig)

# ------------------------------------------------------------ 2. pinch-off and the edge
fig, (a, b) = plt.subplots(1, 2, figsize=(10.4, 4.9), dpi=160)
flux = lambda y: y * math.sqrt(2 * (1 - y))                           # level y in units of the swing
x = np.linspace(-1.6, 1.6, 321)
lev = np.array([brentq(lambda q: flux(q) - flux(2 / 3) / (1 + t * t), *((2 / 3, 1 - 1e-14) if t < 0 else (1e-12, 2 / 3))) for t in x])
a.plot(x, np.sqrt(2 * (1 - lev)), color=BLUE, lw=2)
a.plot(x, np.sqrt(lev), color=ORANGE, lw=2)
a.axvspan(0, 1.6, color="#f4f4f4", zorder=0, lw=0)
a.annotate("the carriers", (0.62, 1.15), (6, -16), textcoords="offset points")
a.annotate("a signal through them", (-1.55, 1.0), (0, 6), textcoords="offset points")
a.set(xlim=(-1.6, 1.6), xlabel="place along the channel (its own length = 1)", ylabel="speed (a signal at the gate's full swing = 1)")
r = np.linspace(3, 0.45, 300)
b.plot(r, r**-0.5, color=BLUE, lw=2)
b.plot(r, np.ones_like(r), color=ORANGE, lw=2)
b.axvspan(1, 0.45, color="#f4f4f4", zorder=0, lw=0)
b.annotate("the medium, running in", (2.95, 0.585), (0, -17), textcoords="offset points")
b.annotate("light through it", (2.95, 1.0), (0, 6), textcoords="offset points")
b.set(xlim=(3, 0.45), xticks=[3, 2.5, 2, 1.5, 1, 0.5], xlabel="distance from the center (the edge = 1)", ylabel="speed (light = 1)")
for ax_, h, s, at, words in ((a, "A transistor's channel", "The carriers outrun a signal through them", (0, math.sqrt(2 / 3)), "the choke: a third of\nthe swing is used up"),
                             (b, "A black hole, read as a flow", "The medium outruns light through it", (1, 1), "the edge: the whole\nlevel is used up")):
    ax_.set_ylim(0, 1.5)
    grid(ax_)
    ax_.tick_params(axis="x", pad=6)
    title(ax_, h, s)
    ax_.plot(*at, "o", ms=9, mfc=INK, mec="white", mew=2, zorder=4)
    ax_.annotate(words, at, (-10, 1.22), textcoords=("offset points", "data"), ha="right", va="bottom",
                 arrowprops=dict(arrowstyle="-", color=SOFT, lw=1, shrinkA=0, shrinkB=6, relpos=(1, 0)))
    ax_.text(0.985, 0.03, "no signal gets back out of here", transform=ax_.transAxes, ha="right", fontsize=10, color=SOFT)
fig.tight_layout(w_pad=3)
fig.savefig(HERE / "pinch_off_and_the_edge.png")
plt.close(fig)

# ------------------------------------------------------------ 3. where the entropy sits
rows = [("the edge of what we can ever see", 2.6e122), ("heaviest black holes, in the centers of galaxies", 3.1e104), ("black holes left by stars", 5.9e97),
        ("light, nearly all of it the oldest", 5.40e89), ("neutrinos", 5.16e89), ("gas between the stars and galaxies", 7.1e81), ("stars", 9.5e80)]
books = 4 * math.log(2) * (L_PLANCK / ELL)**2                         # the books' count over the standard one, at 2GM/c^2
fig, ax = plt.subplots(figsize=(9.2, 4.7), dpi=160)
ys = np.arange(len(rows))[::-1]
for y, (name, s) in zip(ys, rows):
    ax.plot(s, y, "o", ms=10, mfc=BLUE, mec="white", mew=2, zorder=3)
    ax.annotate(f"$10^{{{round(math.log10(s))}}}$", (s, y), (9, -4), textcoords="offset points", color=INK)
    if "black holes" in name:
        ax.plot(s * books, y, "D", ms=8, mfc=ORANGE, mec="white", mew=2, zorder=3)
        ax.annotate(f"$10^{{{round(math.log10(s * books))}}}$", (s * books, y), (9, -4), textcoords="offset points", color=INK)
ax.set_yticks(ys, [n for n, _ in rows], color=INK)
ax.set(xscale="log", xlim=(1e48, 1e128), ylim=(-0.7, len(rows) - 0.3), xlabel="entropy inside what we can see, in units of $k_B$")
ax.set_xticks([10.0**k for k in range(50, 130, 10)])
ax.minorticks_off()
grid(ax, "x")
ax.spines["left"].set_visible(False)
ax.plot([], [], "o", ms=9, mfc=BLUE, mec="white", mew=2, label="standard count")
ax.plot([], [], "D", ms=8, mfc=ORANGE, mec="white", mew=2, label="the same black holes by the books' count")
ax.legend(loc="lower left", bbox_to_anchor=(-0.02, 0.98), ncol=2, frameon=False, fontsize=10.5, handletextpad=0.3, columnspacing=1.6)
fig.suptitle("Where the universe's entropy sits", x=0.012, ha="left", fontsize=13, fontweight="bold")
fig.tight_layout()
fig.savefig(HERE / "where_the_entropy_sits.png")
plt.close(fig)
print("books' count over the standard one", f"{books:.3g}", "supermassive by the books", f"{3.1e104*books:.2g}", "stellar", f"{5.9e97*books:.2g}")
