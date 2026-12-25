"""The picture of the result note: an electron, a hydrogen atom and three such sets on a voxel with four ports and three lanes at each, the same with one lane, and what the number of
lanes at a port allows. Blue is a quark's strand, orange the electron's. Usage: tw_picture.py [folder for the picture]"""
import json, math, os, sys
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Circle, FancyArrowPatch, Rectangle

HERE = os.path.dirname(os.path.abspath(__file__))
folder = sys.argv[1] if len(sys.argv) > 1 else HERE
counts = json.load(open(os.path.join(HERE, "counts.json")))
INK, SOFT, PAPER, RULE, PALE, QUARK, ELECTRON = "#1f2430", "#5d6675", "#fcfcfb", "#c9ced6", "#f1f3f6", "#2a78d6", "#eb6834"
plt.rcParams.update({"font.family": "DejaVu Sans", "text.color": INK})
W, H = 12.8, 7.86
fig = plt.figure(figsize=(W, H), dpi=200, facecolor=PAPER)
fig.text(.035, 1 - .27 / H, "Why does a hydrogen atom not vanish?", fontsize=17, weight="bold", va="top")
fig.text(.035, 1 - .65 / H, "It has one line end on each of four strands, so its charges add to nought. But the vacuum takes lines back only twelve at a time.", fontsize=11.5, color=SOFT, va="top")

a = fig.add_axes([0, 0, 1, 1], facecolor="none"); a.set_xlim(0, W); a.set_ylim(0, H); a.axis("off")
SPOKES = [math.radians(t) for t in (135, 45, 225, 315)]


def voxel(x, y, lanes, ends, R=.60, reach=1.28, step=.20, wide=3.0):
    """lanes: for each of the four ports a list with one color, or None for an empty place, for every lane."""
    for t, port in zip(SPOKES, lanes):
        u, n = np.array([math.cos(t), math.sin(t)]), np.array([-math.sin(t), math.cos(t)])
        for k, color in enumerate(port):
            c = np.array([x, y]) + (k - (len(port) - 1) / 2) * step * n
            inner = math.sqrt(R * R - ((k - (len(port) - 1) / 2) * step) ** 2)
            if color is None:
                q, r = c + inner * u, c + reach * u
                a.plot([q[0], r[0]], [q[1], r[1]], color="#9aa3b0", lw=1.3, ls=(0, (2.0, 2.4)), zorder=1)
                continue
            q, r = c + .40 * u, c + reach * u
            a.plot([q[0], r[0]], [q[1], r[1]], color=color, lw=wide, solid_capstyle="round", zorder=3)
            m, tip = c + 1.06 * u, c + .84 * u
            a.add_patch(FancyArrowPatch(m, tip, arrowstyle="-|>,head_width=3.6,head_length=6", color=color, lw=0, zorder=4, shrinkA=0, shrinkB=0))
    a.add_patch(Circle((x, y), R, fc=PALE, ec=SOFT, lw=1.3, zorder=2))
    spots = {1: [(0, 0)], 4: [(-.12, .12), (.12, .12), (-.12, -.12), (.12, -.12)]}
    if not ends:
        a.plot([x], [y], "o", ms=11, mfc=PAPER, mec=INK, mew=1.8, zorder=5)
    for (dx, dy), color in zip(spots.get(len(ends), []), ends):
        a.plot([x + dx], [y + dy], "o", ms=15 if len(ends) == 1 else 9.5, color=color, mec=PALE, mew=1.2, zorder=5)


Q, E, O = QUARK, ELECTRON, None
top = 5.62
columns = (1.62, 5.86, 10.10)
voxel(columns[0], top, [[O, O, O], [O, O, O], [O, O, O], [O, E, O]], [E])
voxel(columns[1], top, [[O, Q, O], [O, Q, O], [O, Q, O], [O, E, O]], [Q, Q, Q, E])
voxel(columns[2], top, [[Q, Q, Q], [Q, Q, Q], [Q, Q, Q], [E, E, E]], [])
words = (("An electron", "one place of twelve", "The end of one line. The line has to\nlead somewhere, so an electron by\nitself cannot vanish."),
         ("A hydrogen atom", "four places of twelve", "Three quark ends and the electron, one\non each strand. They would add to nought,\nbut the voxel does not let go of them."),
         ("Three such sets together", "twelve places of twelve", "One set for each of nature’s three\nfamilies. Only now can the lines end\nand leave nothing behind."))
for x, (head, sub, text) in zip(columns, words):
    left = x - 1.17
    a.text(left, top - 1.32, head, fontsize=13.5, weight="bold", va="top")
    a.text(left, top - 1.62, sub, fontsize=10.5, color=SOFT, va="top")
    a.text(left, top - 1.93, text, fontsize=10.5, va="top", linespacing=1.42)
a.plot([.45, W - .45], [2.86, 2.86], color=RULE, lw=1)

# ---- one lane ----
a.text(.45, 2.66, "With room for only one line at a port", fontsize=13.5, weight="bold", va="top")
voxel(1.45, 1.22, [[Q], [Q], [Q], [E]], [Q, Q, Q, E], R=.46, reach=1.02)
one = counts["one at a time"]
life, far = one["life at 5e-28 m, years"], one["spacing for the known life, m"]
sup = lambda v: "%.0f × 10$^{%d}$" % (v / 10 ** math.floor(math.log10(v)), math.floor(math.log10(v)))
a.text(2.72, 2.20, "A hydrogen atom fills the voxel, and it could\nvanish there by itself. With voxels 5 × 10$^{-28}$ m\napart it would last some %s years. Its\nproton is known to last more than 2.4 × 10$^{34}$.\nSo voxels would have to be closer than %s m." % (sup(life), sup(far)), fontsize=10.5, va="top", linespacing=1.5)

# ---- lanes against what they allow ----
x0 = 6.98
a.text(x0, 2.66, "What the number of lanes at a port allows", fontsize=13.5, weight="bold", va="top")
heads = (("lanes", 0), ("lines let go at a time, if\nthe weak push has to fit", .85), ("hydrogen lasts,\nat 5 × 10$^{-28}$ m", 2.93), ("partners of\nthe electron", 4.28))
for t, dx in heads:
    a.text(x0 + dx, 2.24, t, fontsize=10, color=SOFT, va="top", linespacing=1.25)
rows = (("1", "4", "no", "3"), ("2", "4", "no", "3, 5 or 7"), ("3 or 4", "12", "yes", "3"), ("5", "12", "yes", "3 or 5"))
for k, r in enumerate(rows):
    y = 1.60 - .33 * k
    if k == 2:
        a.add_patch(Rectangle((x0 - .08, y - .165), 5.38, .33, fc="#e7eefb", ec="none", zorder=0))
    for t, (_, dx) in zip(r, heads):
        a.text(x0 + dx, y, t, fontsize=11, va="center", weight="bold" if k == 2 else "normal")
fig.text(.035, .18 / H, "Put in: that a voxel lets go only of whole sets, one line of every strand. The twelve are known physics, though nobody has seen it happen.", fontsize=9.8, color=SOFT)
fig.savefig(os.path.join(folder, "twelve_lines.png"), facecolor=PAPER)
