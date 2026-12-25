"""The picture of the result note: what one voxel with four ports can do with one line to a port, how many strands each number of ports leaves an electron, and where its line lets it run free.
Blue is a quark's strand, orange the electron's. The chart shows the exact layers of five and six voxels and the averages of the endless net (Q775, Q776). Usage: fp_picture.py [folder for the picture]"""
import json, math, os, sys
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Circle, FancyArrowPatch, Rectangle

HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import fp_figures as fig_of                                                                        # noqa: E402

folder = sys.argv[1] if len(sys.argv) > 1 else HERE
INK, SOFT, PAPER, RULE, PALE, QUARK, ELECTRON = "#1f2430", "#5d6675", "#fcfcfb", "#c9ced6", "#f1f3f6", "#2a78d6", "#eb6834"
plt.rcParams.update({"font.family": "DejaVu Sans", "text.color": INK, "axes.edgecolor": RULE, "xtick.color": SOFT, "ytick.color": SOFT})
W, H = 12.8, 7.4
fig = plt.figure(figsize=(W, H), dpi=200, facecolor=PAPER)
fig.text(.035, .965, "Four ports, one line to a port", fontsize=17, weight="bold", va="top")
fig.text(.035, .912, "If a port takes only one line, a voxel can tie together the electron’s line and exactly three others: a proton’s three quarks.", fontsize=11.5, color=SOFT, va="top")

a = fig.add_axes([.035, .03, .47, .84], facecolor=PAPER); a.set_xlim(0, .47 * W); a.set_ylim(0, .84 * H); a.axis("off")
R, REACH = .50, 1.32                                                                               # voxel, and how far its contacts are drawn
SPOKES = [math.radians(t) for t in (135, 45, 225, 315)]


def voxel(x, y, ports, end=None):
    """ports: for each spoke None (empty) or (color, way): way -1 comes in, +1 goes out."""
    for t, p in zip(SPOKES, ports):
        u = np.array([math.cos(t), math.sin(t)]); c = np.array([x, y])
        if p is None:
            q, r = c + R * u, c + REACH * u
            a.plot([q[0], r[0]], [q[1], r[1]], color=SOFT, lw=1.6, ls=(0, (2.2, 2.6)), zorder=1)
            continue
        color, way = p
        q, r = c + .17 * u, c + REACH * u
        a.plot([q[0], r[0]], [q[1], r[1]], color=color, lw=3.4, solid_capstyle="round", zorder=3)
        m, tip = (c + 1.04 * u, c + .82 * u) if way < 0 else (c + .84 * u, c + 1.06 * u)
        a.add_patch(FancyArrowPatch(m, tip, arrowstyle="-|>,head_width=4.2,head_length=7", color=color, lw=0, zorder=4, shrinkA=0, shrinkB=0))
    a.add_patch(Circle((x, y), R, fc=PALE, ec=SOFT, lw=1.3, zorder=2))
    if end:
        a.plot([x], [y], "o", ms=17, color=end, mec=PALE, mew=2, zorder=5)
    else:
        a.plot([x], [y], "o", ms=11, mfc=PAPER, mec=INK, mew=1.8, zorder=5)


blue, orange = (QUARK, -1), (ELECTRON, -1)
top, low = 5.02, 1.98
voxel(1.30, top, [blue, blue, blue, orange])
a.text(2.75, top + 1.05, "Four lines let go together", fontsize=13.5, weight="bold", va="top")
a.text(2.75, top + .68, "A proton’s three quark lines (blue) and\nthe electron’s (orange) come in by the\nfour ports and end. Nothing is left over.\nA fifth or sixth line finds no port.", fontsize=11, va="top", linespacing=1.45)
voxel(1.30, low, [(QUARK, -1), (QUARK, 1), None, (ELECTRON, 1)], end=ELECTRON)
a.text(2.75, low + 1.05, "An electron by itself", fontsize=13.5, weight="bold", va="top")
a.text(2.75, low + .68, "Its own line leaves by one port. Any other\nline can only pass, and that takes two.\nSo one port is always empty, or three.\nWhere all four are taken, no lone\nelectron can be.", fontsize=11, va="top", linespacing=1.45)

# ---- ports against strands ----
b = fig.add_axes([.555, .50, .42, .37], facecolor=PAPER); b.set_xlim(0, .42 * W); b.set_ylim(0, .37 * H); b.axis("off")
b.text(0, .37 * H, "What the number of ports leaves an electron", fontsize=13.5, weight="bold", va="top")
heads = (("ports", 0), ("lines that can\nlet go together", .95), ("partners", 2.75), ("charge of a quark", 3.95))
for t, x in heads:
    b.text(x, 2.24, t, fontsize=10.5, color=SOFT, va="top", linespacing=1.25)
rows = (("2 or 3", "2 or 3 at most", "none fits", "no light electron"), ("4", "4", "3", "2/3 and −1/3"), ("5", "4", "3", "2/3 and −1/3"), ("6", "4 or 6", "3 or 5", "thirds or fifths"))
for k, r in enumerate(rows):
    y = 1.52 - .40 * k
    if k == 1:
        b.add_patch(Rectangle((-.08, y - .20), 5.40, .40, fc="#e7eefb", ec="none", zorder=0))
    for t, (_, x) in zip(r, heads):
        b.text(x, y, t, fontsize=11.5, va="center", weight="bold" if k == 1 else "normal")

# ---- where a lone end runs free ----
c = fig.add_axes([.592, .095, .345, .262], facecolor=PAPER)
fig.text(.555, .452, "A lone electron runs free on a net that is partly full", fontsize=13.5, weight="bold", va="top")
fig.text(.555, .412, "Cost of stretching its line by one layer, times the voxels of a layer. Where the size\nof the layer makes no difference, it is free. Exact for layers of 5 and 6 voxels.", fontsize=9.6, color=SOFT, va="top", linespacing=1.35)
five, six, ends = fig_of.curve(5), fig_of.curve(6), fig_of.endless()
c.plot(*zip(*[p for p in ends if p[1] < 2.6]), color=SOFT, lw=2, ls=(0, (4, 2)), zorder=2)
c.plot(*zip(*five), color=ELECTRON, lw=2, marker="o", ms=6, mec=PAPER, mew=1, zorder=3)
c.plot(*zip(*six), color=INK, lw=0, marker="s", ms=6.5, mfc="none", mec=INK, mew=1.6, zorder=4)
c.set_xlim(.28, .92); c.set_ylim(0, 2.6); c.set_yticks([0, 1, 2]); c.set_xticks([.3, .4, .5, .6, .7, .8, .9])
c.annotate("5 voxels", (.85, dict(five)[.85]), (-9, 3), textcoords="offset points", fontsize=10, ha="right")
c.annotate("6 voxels", (.6, dict(six)[.6]), (0, 12), textcoords="offset points", fontsize=10, ha="center")
c.annotate("endless net,\nby averages", (.85, dict((round(p, 3), q) for p, q in ends)[.85]), (24, 0), textcoords="offset points", fontsize=10, va="center", linespacing=1.2, annotation_clip=False)
for s in ("top", "right"):
    c.spines[s].set_visible(False)
c.grid(axis="y", color=RULE, lw=.6); c.set_axisbelow(True); c.tick_params(length=0, labelsize=10)
c.set_xlabel("weight of a line on a contact, against an empty one", fontsize=10, color=SOFT)
fig.text(.035, .052, "Put in: that a port takes only one line. The strength of light speaks for many lines to a port.", fontsize=10, color=SOFT, va="top")
fig.savefig(os.path.join(folder, "four_ports.png"), facecolor=PAPER)
print("saved")
