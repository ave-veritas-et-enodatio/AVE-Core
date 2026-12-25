"""Pictures of the step.  usage: picture.py loop | offset"""
import re, sys
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Circle

INK, SOFT, GRID, BLUE, ORANGE, GRAY = "#191919", "#5f5f5f", "#e4e4e4", "#257de0", "#d9571a", "#8c8c8c"
plt.rcParams.update({"font.family": "Inter", "font.size": 11.5, "text.color": INK, "axes.labelcolor": SOFT, "xtick.color": SOFT, "ytick.color": SOFT, "axes.edgecolor": GRID, "axes.spines.top": False, "axes.spines.right": False})

if sys.argv[1] == "loop":
    fig = plt.figure(figsize=(13.6, 7.9)); ax = fig.add_axes((0, 0, 1, 1)); ax.set_xlim(0, 136); ax.set_ylim(0, 79); ax.axis("off")

    def box(x, y, w, h, head, lines, kind):
        edge, face, ls = {"there": (BLUE, "#eaf3fd", "-"), "wrong": (ORANGE, "#fdeee6", "-"), "none": (GRAY, "white", (0, (5, 4))), "plain": ("#b9b9b9", "#f7f7f7", "-")}[kind]
        ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0,rounding_size=1.1", fc=face, ec=edge, lw=1.7, ls=ls))
        ax.text(x + w / 2, y + h - 3.1, head, ha="center", va="center", fontsize=13, fontweight="semibold")
        for i, t in enumerate(lines): ax.text(x + w / 2, y + h - 6.6 - 2.75 * i, t, ha="center", va="center", fontsize=11, color=SOFT)

    def arrow(pts, color=INK, ls="-"):
        p = np.array(pts, float); ax.plot(p[:, 0], p[:, 1], color=color, lw=1.8, ls=ls, solid_capstyle="butt", solid_joinstyle="round", zorder=1)
        ax.annotate("", xy=p[-1], xytext=p[-1] - 1.2 * (p[-1] - p[-2]) / np.linalg.norm(p[-1] - p[-2]), arrowprops=dict(arrowstyle="-|>,head_width=.34,head_length=.62", color=color, lw=1.8, shrinkA=0, shrinkB=0))

    def node(x, y): ax.add_patch(Circle((x, y), 2.0, fc="white", ec=INK, lw=1.6, zorder=3)); ax.text(x, y - .05, "+", ha="center", va="center", fontsize=15, zorder=4)

    ax.text(4, 75.2, "What a loop needs to hold plus and minus equal, and what the foam has", fontsize=16.5, fontweight="semibold", va="center")
    for x, c, f, ls, t in ((4, BLUE, "#eaf3fd", "-", "there"), (17, ORANGE, "#fdeee6", "-", "there, but pushes the wrong way"), (51, GRAY, "white", (0, (4, 3)), "not found")):
        ax.add_patch(FancyBboxPatch((x, 70), 2.6, 1.9, boxstyle="round,pad=0,rounding_size=.5", fc=f, ec=c, lw=1.5, ls=ls)); ax.text(x + 3.7, 70.9, t, fontsize=11.5, color=SOFT, va="center")
    y = 38
    box(4, y - 6, 17, 12, "Setpoint", ["as much plus", "as minus"], "there")
    node(27, y)
    box(33, y - 6, 24, 12, "P  Stiffness", ["each voxel keeps its room.", "How stiff is not known"], "there")
    box(33, y + 13, 24, 12, "I  Sum of the error", ["nothing in this foam", "adds it up"], "none")
    node(63, y)
    box(68, y - 6, 20, 12, "Plus and minus", ["the walls between", "them move"], "plain")
    node(96, y)
    box(104, y - 6, 28, 12, "The electron", ["its weight is the", "difference it reads"], "there")
    box(94, y + 13, 30, 12, "What pushes it off", ["your offset, noise,", "voxels with the wrong sign"], "plain")
    box(66.5, y + 13, 21, 12, "D  Losses", ["pairs of electrons and", "positrons, light"], "there")
    box(20, 2.5, 37, 9.6, "The electron's own filled waves", ["loop gain 1.06 to 1.25"], "wrong")
    box(20, 15, 37, 9.6, "The tension of the walls", ["their area is largest at balance"], "wrong")
    arrow([(21, y), (25, y)]); arrow([(29, y), (33, y)]); arrow([(57, y), (61, y)]); arrow([(65, y), (68, y)]); arrow([(88, y), (94, y)]); arrow([(98, y), (104, y)])
    arrow([(96, y + 13), (96, y + 2)]); arrow([(77, y + 6), (77, y + 13)])
    arrow([(30.2, y), (30.2, y + 19), (33, y + 19)], GRAY, (0, (5, 4))); arrow([(57, y + 19), (63, y + 19), (63, y + 2)], GRAY, (0, (5, 4)))
    arrow([(100.6, y), (100.6, 7.3), (57, 7.3)], ORANGE); arrow([(90.6, y), (90.6, 19.8), (57, 19.8)], ORANGE)
    ax.plot([20, 14, 14], [19.8, 19.8, 7.3], color=ORANGE, lw=1.8); ax.plot([20, 14], [7.3, 7.3], color=ORANGE, lw=1.8)
    arrow([(14, 19.8), (14, 28.6), (63, 28.6), (63, y - 2)], ORANGE)
    arrow([(90.6, y), (90.6, 66.3), (27, 66.3), (27, y + 2)], BLUE); ax.text(24.4, y + 4.6, "\u2212", fontsize=16, ha="center", va="center")
    ax.text(60.3, y - 4.4, "+", fontsize=15, color=ORANGE, ha="center", va="center")
    ax.text(103, 12.6, "Only the electron's waves feel", fontsize=11.5, color=INK); ax.text(103, 9.7, "the offset, and they push", fontsize=11.5, color=INK); ax.text(103, 6.8, "the wrong way.", fontsize=11.5, color=INK)
    fig.savefig("out/loop.png", dpi=170); print("out/loop.png")

if sys.argv[1] == "offset":
    fig, ax = plt.subplots(figsize=(9.6, 6.2)); fig.subplots_adjust(left=.145, right=.97, top=.84, bottom=.12)
    names = {"K1": ("Kelvin's foam, 8 opposite", "#257de0"), "D": ("four-port net", "#d9571a"), "K2": ("Kelvin's foam, 10 opposite", "#158a63"), "G": ("three-port net", "#8a5cc9")}
    ends = {}
    for key, (label, color) in names.items():
        rows = {float(a): float(b) for a, b in re.findall(r"^ +([0-9.]+) depths across:.*?f = ([0-9.]+) \(1 %", open(f"out/offset_{key}.txt").read(), re.M)}
        try: rows.update({float(a): float(b) for a, b in re.findall(r"^ +([0-9.]+) depths across \(.*?f = ([0-9.]+),", open(f"out/strong_{key}.txt").read(), re.M)})
        except FileNotFoundError: pass
        x = np.array(sorted(rows)); y = np.array([rows[q] for q in x]); c = y[-1] * x[-1] ** 2
        far = np.array([x[-1], (c / 2.935e-6) ** .5]); ax.plot(far, c / far ** 2, color=color, lw=1.4, ls=(0, (4, 3))); ax.plot(x, y, color=color, lw=2.2, marker="o", ms=5.5, mec="white", mew=1)
        ends[key] = (far[1], c); print(key, "f x depths^2 at the far end", round(c, 2), "depths for the electron's share", round(far[1]))
    ax.axhline(2.935e-6, color=INK, lw=1.2); ax.text(.5, 3.7e-6, "what the electron needs: 3 parts in a million", fontsize=11.5)
    ax.set_xscale("log"); ax.set_yscale("log"); ax.set_xlim(.42, 4000); ax.set_ylim(1.2e-6, 1.8); ax.grid(True, color=GRID, lw=.8); ax.set_axisbelow(True); ax.tick_params(length=0, which="both")
    ax.set_xticks([1, 10, 100, 1000]); ax.set_xticklabels(["1", "10", "100", "1,000"]); ax.set_yticks([1, 1e-2, 1e-4, 1e-6]); ax.set_yticklabels(["all", "1 in 100", "1 in 10,000", "1 in a million"])
    ax.set_xlabel("size of a voxel, in depths that the wave reaches into it")
    ax.legend([plt.Line2D([], [], color=c, lw=2.2, marker="o", ms=5.5, mec="white") for _, c in names.values()], [l for l, _ in names.values()], loc="lower left", bbox_to_anchor=(.0, .16), frameon=False, fontsize=11.5)
    fig.text(.145, .935, "How much of an offset the electron feels as weight", fontsize=15, fontweight="semibold"); fig.text(.145, .885, "Dots: worked out. Dashed: carried on as one over the square", fontsize=11.5, color=SOFT)
    fig.savefig("out/offset.png", dpi=170); print("out/offset.png")
